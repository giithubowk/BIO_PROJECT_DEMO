FROM python:3.9-slim

WORKDIR /app

COPY scripts/py_2.py .

RUN mkdir -p /app/logs

ENTRYPOINT ["python", "py_2.py"]
CMD ["25"]