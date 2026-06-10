
FROM python:3.12

WORKDIR /app

COPY . .

RUN pip install -r backend/requirements.txt

CMD ["python", "backend/manage.py", "runserver", "0.0.0.0:8000"]
