DOCUMENT_KEYWORDS = {
    "invoice": [
        "invoice", "bill to", "total amount",
        "payment terms", "invoice number"
    ],
    "leave_application": [
        "leave application", "employee id",
        "leave period", "reason for leave"
    ],
    "purchase_order": [
        "purchase order", "po number",
        "supplier", "delivery date"
    ]
}


def classify_document(text):
    text = text.lower()
    scores = {}

    for document_type, keywords in DOCUMENT_KEYWORDS.items():
        score = 0

        for keyword in keywords:
            if keyword in text:
                score += 1

        scores[document_type] = score

    highest_score = max(scores.values())

    if highest_score < 2:
        return "unknown"

    if list(scores.values()).count(highest_score) > 1:
        return "unknown"

    return max(scores, key=scores.get)