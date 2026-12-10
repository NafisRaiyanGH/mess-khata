FROM python:3.12-slim
WORKDIR /app
COPY . .
ENV HOST=0.0.0.0 PORT=5000 MESS_KHATA_DB=/data/mess_khata.db
RUN mkdir -p /data
EXPOSE 5000
CMD ["python", "app.py"]
