# LP3 autotests

UI-тесты для https://www.saucedemo.com/ на PyTest и Selenium. Лабораторный практикум № 3
по дисциплине «Автоматизация тестирования программного обеспечения».

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest                    # все тесты, кроме демонстрации retry
pytest -m smoke           # только smoke
pytest -m regression      # регрессия
pytest -m retry_demo      # демонстрация перезапуска упавшего теста
HEADLESS=1 pytest         # без окна браузера
```

Тесты идут в 4 процесса (`-n 4`), упавший тест перезапускается 2 раза. Результаты для Allure
пишутся в `reports/allure-results`, скриншоты упавших тестов — в `reports/screenshots`.

## Хук перед коммитом

```bash
git config core.hooksPath .githooks
```

Хук запускает `ruff` и smoke-тесты и отменяет коммит, если они не прошли.

## CI

`.github/workflows/ci.yml`: smoke — на каждый push, smoke и regression параллельно — на
Pull Request в `main`, весь набор — каждую ночь и по ручному запуску. Allure-отчёт и скриншоты
сохраняются как артефакты сборки. На GitHub Pages публикуется отчёт полного набора из `main`
(ночной и ручной запуски) вместе с историей прошлых сборок для графика Trend.
