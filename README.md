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
- `python src/manage.py clear-database` - очистить базу данных
- `python src/manage.py create-superusers` - создать админов (участники команды)
- обязательно применить `fill-assistance-types`, `fill-documents` и `fill_categories`, именно в таком порядке. Если ошиблись, то повторите процедуру, так как `fill_documents` сначала удаляет все записи нужных таблиц, и затем снова добавляет, тоже самое для `fill_categories`


## Docker:
- `docker build -t profcom -f deploy/python/Dockerfile .` - контейнеризация
- `docker run -p 8000:8000 -ti profcom:latest` - запуск контейнера
- `docker-compose build` - билдинг контейнеров
- `docker-compose up` - запуск контейнеров проекта
- `docker-compose up -d` - фоновый запуск контейнеров проекта
- `docker-compose -f docker-compose.prod.yml up` - запуск другого docker compose для production

## WSL (Windows Subsystem for Linux):
Если раньше не работали в WSL то вот краткая инструкция как установить WSL с Ubuntu:
- `wsl --install` - установка WSL
- `wsl --install -d Ubuntu-24.04` - установка ubuntu(не знаю скачивает ли сразу и wsl и ubuntu)
- `wsl -d Ubuntu-24.04` - запуск в PowerShell WSL среды (Ubuntu-24.04 моя версия, у вас может быть другая)
- `sudo -i` - войти как Admin, `exit`/`logout` выйти
- создайте папку для репозитория и присвойте ее пользователю `sudo chown -R {user} {folder_name}`
- `code .` - запуск VSCode в текущей папке(работает и для wsl)
- Установите PostgreSQL для WSL

## Установка PostgreSQL на WSL
- `sudo apt update` - обновите пакеты
- `sudo apt install postgresql postgresql-contrib` - установите postgres
- `psql --version` - узнать версию postgres
- `sudo service postgresql start` - запустите postgres

`sudo service postgresql status` позволяет проверить состояние базы данных.

`sudo service postgresql stop` позволяет завершить работу с базой данных.
- `sudo passwd postgres` - задайте пароль
- `sudo -u postgres psql` - подключиться к службе (должно появиться `postgres=#`)
- `create user {name} password '{password}';` - создайте пользователя postgres
- `create database profcom owner {name};` - создайте базу данных для этого пользователя
- используйте назначенное имя и пароль в settings.py для подключения
- `\q` - выйти из службы


## Облачное развертывание в Yandex Cloud
```
docker build -t profcom-serverless -f deploy/profcom-serverless/Dockerfile .
docker run -p 8000:8000 -ti profcom-serverless:latest
```
- используйте команды выше для создания и тестирования контейнера
- Создайте Registry в Yandex Cloud
- Установите Yandex Cloud CLI
[Инструкция для скачивания Yandex Cloud CLI](https://deploy.uenv.ru/help/yandex_cli/)

Linux:
```
curl -sSL https://storage.yandexcloud.net/yandexcloud-yc/install.sh | bash
```
Windows (PowerShell):
```
iex (New-Object System.Net.WebClient).DownloadString('https://storage.yandexcloud.net/yandexcloud-yc/install.ps1')
```
MacOS:
```
`curl -sSL https://storage.yandexcloud.net/yandexcloud-yc/install.sh | bash`
```
После установки желательно перезапустить терминал
- Выполните `yc container registry configure-docker`
- Скопируйте Regsitry Id и вставьте в поля ниже вместо `registry_id`
- `docker build -t cr.yandex/{registry_id}/profcom-serverless:latest -f deploy/profcom-serverless/Dockerfile .`
- `docker push cr.yandex/{registry_id}/profcom-serverless:latest`
- `source "/home/bulat/.bashrc"`
- Создайте политику удаления

Создание версии контейнера:
```
Ресурсы 
- vCPU: 1
- Гарантированная доля vCPU: 5%
- RAM: 128МБ
```

Создание API Gateway (Конфигурационный файл для API gateway)
```
openapi: "3.0.0"
info:
  version: 1.0.0
  title: profcom
servers:
- url: https://d5djq81raplmmps3bhl8.apigw.yandexcloud.net
paths:
  /{url+}:
    x-yc-apigateway-any-method:
      summary: Execute container
      operationId: container
      parameters:
      - explode: false
        in: path
        name: url
        required: false
        style: simple
      x-yc-apigateway-integration:
        type: serverless_containers
        container_id: {container_id}
        service_account_id: {service_account_id}
```

## Настройка конвертации
Установите LibreOffice по двум командам ниже
```
sudo apt-get install libreoffice-common
sudo apt-get install libreoffice-writer
```


## GitLab CI/CD

### Install GitLab Runner

#### Download the binary for your system
```
sudo curl -L --output /usr/local/bin/gitlab-runner https://gitlab-runner-downloads.s3.amazonaws.com/latest/binaries/gitlab-runner-linux-amd64
```

#### Give it permission to execute
```
sudo chmod +x /usr/local/bin/gitlab-runner
```

#### Create a GitLab Runner user
```
sudo useradd --comment 'GitLab Runner' --create-home gitlab-runner --shell /bin/bash
```

#### Install and run as a service
```
sudo gitlab-runner install --user=gitlab-runner --working-directory=/home/gitlab-runner
sudo gitlab-runner start
```

### Register "profcom-runner" runner (Linux) 

#### Step 1
```
gitlab-runner register  --url https://git.kpfu.ru  --token glrt-QRwQVk-FmN5fEYyVvTxW
```

#### Step 2
Выберите исполнителя по запросу командной строки. Исполнители запускают сборки в разных средах.

#### Step 3
```
gitlab-runner run
```