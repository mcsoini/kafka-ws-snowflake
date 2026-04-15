FROM python:3.14.4-alpine3.23

RUN mkdir -p /scripts

WORKDIR /scripts

COPY producer_from_websocket.py requirements.txt /scripts/

RUN pip install -r requirements.txt

CMD ["python", "producer_from_websocket.py"]