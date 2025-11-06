FROM python:3.12.12-alpine3.21
WORKDIR /app/
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY ./core .
CMD [ "python", "manage.py", "runserver","0.0.0.0:8000"]
