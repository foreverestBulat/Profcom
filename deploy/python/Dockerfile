FROM node:alpine as node

WORKDIR /app/src/web/static-src

COPY src/web/static-src/package.json .
COPY src/web/static-src/package-lock.json .
RUN npm ci

COPY src/web/static-src .
RUN npm run build

FROM python:3.12.3

ENV PYTHONUNBUFFERED 1

WORKDIR /app

RUN curl -sSL https://install.python-poetry.org | python3 - --version 1.8.2
ENV PATH="/root/.local/bin:$PATH"
RUN poetry config virtualenvs.create false

COPY pyproject.toml .
COPY poetry.lock .
RUN poetry install

COPY . .

COPY --from=node /app/src/web/static/web/web-app /app/src/web/static/web/web-app

RUN python src/manage.py collectstatic --noinput

EXPOSE 8000

CMD python src/manage.py initial-app && uwsgi deploy/python/uwsgi.ini --static-map /static=/app/static


# FROM linuxserver/ffmpeg

# RUN apt-get update && apt-get install -y apt-utils \
#     && apt-get install -y libreoffice-common && libreoffice-writer 
# ENV SOFFICE_PATH="/usr/bin/soffice"