# AI-Ready REST API

## Açıklama
Bu proje, **FastAPI ile geliştirilmiş asenkron bir REST API**dir ve AI modelleri ile entegrasyona hazırdır.  
API, sistem durumunu kontrol etme, metin özetleme ve istek sayısını takip etme gibi özellikler sağlar.

## Özellikler
- Asenkron endpoint’ler, düzgün **error handling** ile  
- JSON formatında input/output  
- Tüm endpoint’ler için logging  
- `/stats` endpoint ile istek sayısı takibi  
- `/health` endpoint ile sistem sağlık durumu kontrolü

## Endpoint’ler
- `GET /` → API çalışıyor mu kontrol eder  
- `GET /health` → Sistem sağlık durumunu döner  
- `POST /summarize` → JSON formatında `{"text": "..."}` alır ve metnin özetini döner  
- `GET /stats` → `/summarize` endpoint’ine yapılan toplam istek sayısını döner

## Kullanılan Teknolojiler
- Python 3.11+  
- FastAPI  
- Pydantic  
- Uvicorn  
- Git / GitHub  

## Lokal Çalıştırma

1. **Sanal ortam oluştur:**

```bash
python -m venv venv
