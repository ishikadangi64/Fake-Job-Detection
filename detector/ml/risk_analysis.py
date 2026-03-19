#KEYWORDS = ["registration fee", "whatsapp", "quick money", "no interview","from home"]

KEYWORDS = {
    "registration fee": 50,
    "no interview": 40,
    "earn money": 40,
    "work from home": 20,
    "whatsapp": 40,
    "limited slots": 25,
    "no skills required": 45,
    "bank details": 60,
    "aadhaar": 60,
    "send details": 50,
    "immediate joining": 30,
    "company name confidential": 50
}

def analyze_risk(text):
    text = text.lower()
    found = []
    score = 0

    for k, v in KEYWORDS.items():
        if k in text:
            found.append(k)
            score += v

    return min(score, 100), found

