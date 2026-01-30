import re
from datetime import datetime

def normalize_phone(text: str) -> str | None:
    digits = re.findall(r"\b(?:zero|one|two|three|four|five|six|seven|eight|nine|\d)\b", text.lower())
    if not digits:
        return None
    map_ = {
        "zero": "0","one": "1","two": "2","three": "3","four": "4",
        "five": "5","six": "6","seven": "7","eight": "8","nine": "9"
    }
    return "".join(map_.get(d, d) for d in digits)


def get_name_address(text: str) -> tuple[str | None, str | None, str | None, str | None]:
    import spacy
    from postal.parser import parse_address

    nlp = spacy.load("en_core_web_lg")

    # text = "I spoke with customer Amit Verma who lives at 45 Park Street, Salt Lake, Kolkata."

    doc = nlp(text)

    name = next((ent.text for ent in doc.ents if ent.label_ == "PERSON"), None)
    locations = [ent.text for ent in doc.ents if ent.label_ in ["GPE", "LOC"]]
    address = {}
    try:
        parsed = parse_address(text)
        address = {label: value for value, label in parsed}
    except:
        pass

    return {
        "full_name": name,
        "address": " ".join([
            address.get("house_number", ""),
            address.get("road", "")
        ]).strip() or None,
        "locality": address.get("suburb"),
        "city": address.get("city") or (locations[-1] if locations else None)
    }

def extract(transcript: str):
    customer_info = get_name_address(transcript)
    return {
        "customer": {
            "full_name": customer_info["full_name"],
            "phone": normalize_phone(transcript),
            "address": customer_info["address"],
            "city": customer_info["city"],
            "locality": customer_info["locality"]
        },
        "interaction": {
            "summary": "Discussed demo and next steps",
            "created_at": datetime.utcnow()
        }
    }
