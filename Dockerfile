FROM python:3.12-slim

# Konteyner ichidagi ishchi papka
WORKDIR /app

# Loyiha fayllarini konteyner ichiga nusxalash
COPY . /app

# Kutubxonalarni o‘rnatish
RUN pip install --no-cache-dir -r requirements.txt

# Port ochish
EXPOSE 8000

# Uvicorn orqali FastAPI ilovasini ishga tushirish
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
