# Tournament Platform (Django Templates)

MVP-платформа для проведення турнірів на Django Templates з такими модулями:

- Турніри
- Сітка боїв
- Реєстрація учасників
- Результати

## Швидкий старт

1. Встановіть залежності:

```bash
pip install -r requirements.txt
```

2. Застосуйте міграції:

```bash
python manage.py migrate
```

3. Створіть адміністратора:

```bash
python manage.py createsuperuser
```

4. Запустіть сервер:

```bash
python manage.py runserver
```

Після запуску:

- Головна сторінка: `/`
- Реєстрація учасника: `/registration/`
- Адмінка: `/admin/`

## Основні сутності

- `Tournament` - турнір
- `Participant` - учасник
- `Registration` - реєстрація учасника на турнір
- `Match` - матч у сітці боїв

## Як працювати

1. Створіть турнір у `/admin/`
2. Зареєструйте учасників через `/registration/`
3. Додайте матчі в адмінці (`Match`) з `round_number` і `bracket_position`
4. Вносьте результати на сторінці сітки боїв