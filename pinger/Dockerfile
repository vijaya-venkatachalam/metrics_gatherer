# Test web-app to use with Pluralsight courses and Docker Deep Dive book
FROM python:3.12-slim
COPY pinger.py ./
COPY requirements.txt ./
COPY stats ./stats
WORKDIR ./
RUN python -m pip install --upgrade pip
RUN pip install -r requirements.txt
ENV FLASK_APP=pinger.py
CMD ["python", "-u", "./pinger.py"]
