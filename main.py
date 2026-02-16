from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from transformers import pipeline

app = FastAPI(title="PII Anonymization API")

# ✅ CORS: Chrome uzantısı ve web siteleri çağırabilsin diye
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # istersen sonra sadece kendi uzantınla sınırlarız
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Hugging Face modelin (BURAYI KENDİ MODELİNLE DEĞİŞTİR)
MODEL_ID = "senanur7/pii-ner-model" 

NER_PIPELINE = pipeline(
    "token-classification",
    model=MODEL_ID,
    tokenizer=MODEL_ID,
    aggregation_strategy="simple"
)

class TextRequest(BaseModel):
    text: str
    mode: str = "masking"  # masking | redaction | pseudonymization


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/anonymize")
def anonymize(req: TextRequest):
    # Burada senin mevcut hybrid_anonymize_full fonksiyonunu çağırman gerekiyor.
    # Şimdilik örnek çıktıyı veriyorum. Senin fonksiyonunu buraya entegre edeceğiz.
    return {
        "original": req.text,
        "mode": req.mode,
        "anonymized": req.text
    }
