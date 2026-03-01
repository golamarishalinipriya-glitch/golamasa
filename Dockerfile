FROM python:3.9-alpine

WORKDIR /home

RUN mkdir -p /home/data/output

COPY data/IF.txt /home/data/
COPY data/AlwaysRememberUsThisWay.txt /home/data/
COPY scripts.py /home/

CMD ["python", "scripts.py"]
