instructions
FROM python:3.11-silm
WORKDIR /code
COPY req.txt .
RUN pip install --nocache-dir -r req.txt
COPY ./app ./app 
EXPOSE 8000
CMD ["uvicorn","app.main:app","--host","0.0.0.0","==port","8000"]