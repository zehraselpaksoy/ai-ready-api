def summarize_text(text: str) -> str:
    # Şimdilik basit özetleme: ilk 50 karakter
    if len(text) <= 50:
        return text
    return text[:50] + "..."
