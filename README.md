# Profcom

## Описание
Profcom - сайт для студентов КФУ, удобное и быстрое заполнение заявлений на материальную помощь

## Руководители:
- [@RasiIGaripov](https://git.kpfu.ru/RasiIGaripov) Гарипов Расим Ильнурович - Manager / TeamLead / Employer
- [@ArtAAtnagulov](https://git.kpfu.ru/ArtAAtnagulov) Атнагулов Артур Александрович - TechLead / Employer

## Разработчики: 
- [@BISubukhankulov](https://git.kpfu.ru/BISubukhankulov) Субуханкулов Булат Ильшатович 11-208 - TeamLead
- [@DMMartemyanov](https://git.kpfu.ru/DMMartemyanov) Мартемьянов Данил Максимович 11-206 - Backend Developer
- [@TAKhalopova](https://git.kpfu.ru/TAKhalopova) Халопова Татьяна Алексеевна 11-203 - Services / Backend Developer
- [@GokOzdemir](https://git.kpfu.ru/GokOzdemir) Оздемир Гокай 11-200 - Backend Developer
- [@EVDerezhenko](https://git.kpfu.ru/EVDerezhenko) Дереженко Эвелина Викторовна - 11-201 Frontend / Backend Developer

## Инициализация проекта: 
- `poetry init` - создание виртуального окружения
- `poetry shell` - войти в виртуальное окружение
- `poetry install` - установка зависимостей
- создайте базу данных в PostgreSQL
- создайте файл `.env` в корне проекта и укажите значения 
    ```
    DB_NAME = 'project-profcom'
    DB_USER = 'user'
    DB_PASSWORD = 'your_password'
    DB_HOST = 'localhost'
    DB_PORT = 'port'
    ```
- `python manage.py initial-app` - создание таблиц и заполение некоторых из них

## Запуск сервера:
- `python src/manage.py runserver` - запуск сервера
- Комбинация клавиш в терминале `CTRL` и `C` остановка сервера

## Команды web:
- `python src/manage.py makemigrations` - создание миграции
- `python src/manage.py migrate` - залив миграции в базу данных
- `python src/manage.py fill-assistance-types` - заполнение таблицы AssistanceTypes
- `python src/manage.py fill-documents` - заполнение таблиц Document, AssistanceDocuments
- `python src/manage.py fill-categories` - заполнение таблиц CategoryNeed, CategoriesDocuments, Document
- обязательно применить `fill-assistance-types`, `fill-documents` и `fill_categories`, именно в таком порядке. Если ошиблись, то повторите процедуру, так как `fill_documents` сначала удаляет все записи нужных таблиц, и затем снова добавляет, тоже самое для `fill_categories`


## Docker:
- `docker build -t profcom -f deploy/python/Dockerfile .` - контейнеризация
- `docker run -p 8000:8000 -ti profcom:latest` - запуск контейнера
- `docker-compose build` - билдинг контейнеров
- `docker-compose up` - запуск контейнеров проекта
- `docker-compose up -d` - фоновый запуск контейнеров проекта

## WSL(только для пользователей Windows):
Если первый раз работаете в WSL то вам будет нужно установить wsl и ubuntu или другой дистрибутив(не советую) понадобятся команды:
- `wsl --install` - установка WSL
- `wsl --install -d Ubuntu-24.04` - установка ubuntu(не знаю скачивает ли сразу и wsl и ubuntu)
- `wsl -d Ubuntu-24.04` - запуск в PowerShell WSL среды (Ubuntu-24.04 моя версия, у вас может быть другая)
- `sudo -i` - войти как Admin. `exit` выйти
- советую создать папку для репозитория и присвоить ее пользователю `sudo chown -R user repository_folder`
- `code .` - запуск VSCode в текущей папке(работает и для wsl)

