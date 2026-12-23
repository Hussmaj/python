# FROM → WORKDIR → COPY → RUN → COPY → CM

FROM python:3.14.8-slim

WORKDIR /weatherApp

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["python", "mainNew.py"]
