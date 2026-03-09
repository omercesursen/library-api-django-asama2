# 1. Python'un hafif bir sürümünü temel al
FROM python:3.12-slim

# 2. Çalışma klasörünü ayarla
WORKDIR /app

# 3. Kütüphane listesini kopyala ve yükle
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Proje dosyalarını kopyala
COPY . .

# 5. Konteyner çalıştığında sunucuyu başlat
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]