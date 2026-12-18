# Sprint_6

UI-тесты учебного сервиса Яндекс.Самокат: Python, Selenium, pytest, Firefox, Allure.

## Проверки
- 8 независимых параметризованных проверок FAQ.
- 2 позитивных заказа: верхняя и нижняя кнопки, разные данные.
- 2 проверки переходов по логотипам.

## Запуск
Установить Python 3.10+ и Firefox. Для генерации HTML-отчёта установить Allure CLI и Java согласно https://allurereport.org/docs/install/.
В терминале IDE из корня проекта (с активным виртуальным окружением):

```sh
python -m pip install -r requirements.txt
python -m pytest --collect-only -q
python -m pytest -v --alluredir=allure_results --clean-alluredir
allure generate allure_results -o allure-report --clean
allure open allure-report
```

Selenium Manager автоматически подбирает драйвер Firefox при наличии доступа к сети. Если это невозможно, установите geckodriver и добавьте его в PATH.

## Сдача
После реального прогона добавить исходники, allure_results и allure-report в рабочую ветку Git, отправить её на GitHub, создать pull request в main и передать его ссылку в тренажёр. Не создавать фиктивные результаты. Сверить правила веток с инструкцией Практикума.
