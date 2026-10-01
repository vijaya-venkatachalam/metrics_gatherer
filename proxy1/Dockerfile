# start proxy1 (first path to ponger)
FROM python:3.12-slim

COPY proxy.py ./
COPY backend ./backend

CMD ["python", "-u", "./proxy.py"]
