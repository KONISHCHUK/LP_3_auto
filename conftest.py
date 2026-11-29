import configparser
import os
import platform
from dataclasses import dataclass
from pathlib import Path

import pytest
import selenium

ROOT = Path(__file__).parent
CONFIG_FILE = ROOT / "config.ini"


@dataclass(frozen=True)
class Settings:
    base_url: str
    password: str
    headless: bool
    window_size: str
    timeout: int
    screenshots_dir: Path


def load_settings(path=CONFIG_FILE):
    parser = configparser.ConfigParser()
    if not parser.read(path, encoding="utf-8"):
        raise FileNotFoundError(f"Не найден файл настроек: {path}")
    headless = os.environ.get("HEADLESS", parser.get("browser", "headless"))
    return Settings(
        base_url=parser.get("app", "base_url"),
        password=parser.get("app", "password"),
        headless=headless.lower() in ("1", "true", "yes"),
        window_size=parser.get("browser", "window_size"),
        timeout=parser.getint("browser", "timeout"),
        screenshots_dir=ROOT / parser.get("reports", "screenshots_dir"),
    )


def write_allure_environment(allure_dir, settings):
    allure_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        f"Base.URL={settings.base_url}",
        f"Headless={settings.headless}",
        f"Python={platform.python_version()}",
        f"Selenium={selenium.__version__}",
        f"OS={platform.system()}",
    ]
    (allure_dir / "environment.properties").write_text("\n".join(lines) + "\n", encoding="utf-8")


@pytest.fixture(scope="session", autouse=True)
def settings(request):
    """Аналог @BeforeSuite: читает настройки и создаёт папки для отчётов."""
    suite_settings = load_settings()
    suite_settings.screenshots_dir.mkdir(parents=True, exist_ok=True)
    allure_dir = request.config.getoption("--alluredir")
    if allure_dir:
        write_allure_environment(ROOT / allure_dir, suite_settings)
    return suite_settings


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item):
    """Запоминает результат каждого этапа, чтобы teardown знал, упал ли тест."""
    report = yield
    setattr(item, f"rep_{report.when}", report)
    return report
