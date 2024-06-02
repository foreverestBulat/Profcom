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

EXPOSE 8000

RUN python src/manage.py collectstatic --noinput

CMD python src/manage.py initial-app && uwsgi deploy/python/uwsgi.ini --static-map /static=/app/static
# python src/manage.py runserver 0.0.0.0:8000