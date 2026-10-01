# Test web-app to use with Pluralsight courses and Docker Deep Dive book
FROM python:3.12-slim

COPY stats_sub.py ./
COPY metrics ./metrics
WORKDIR ./
RUN python -m pip install --upgrade pip
COPY requirements.txt ./
RUN pip install -r requirements.txt
CMD ["python", "-u", "./stats_sub.py"]
