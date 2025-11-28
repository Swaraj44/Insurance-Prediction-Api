#base
FROM python:3.13.3-slim

# set working directory
WORKDIR /app

#copy requirements and install

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#copy rest
COPY . .

#expose the application port
EXPOSE 8000

#command to start FastAPI
CMD ["uvicorn","app:app","--host","0.0.0.0", "--port", "8000"]


