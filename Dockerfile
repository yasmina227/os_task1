FROM python:3.12-slim 

WORKDIR /main

COPY main.py .

RUN pip install --no--cache-dir flask

EXPOSE 8080

CMD ["python","main.py"]
