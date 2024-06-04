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

ENV PORT 8000

RUN python src/manage.py collectstatic --noinput

CMD python src/manage.py initial-app && \
    uwsgi deploy/profcom-serverless/uwsgi.ini --http-socket :$PORT --static-map /static=/app/static