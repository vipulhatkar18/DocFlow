from classifiers.document_classifier import classify_document

documents = {
    "Invoice": "Invoice number: INV-001. Total amount: 95000.",

    "Leave Application": "Leave application. Employee ID: EMP-101. Reason for leave: Personal work.",

    "Purchase Order": "Purchase order. PO number: PO-101. Supplier: ABC Technologies.",

    "Unknown": "Welcome to our annual company meeting.",

    "Ambiguous": "Invoice number: INV-001. Purchase order. PO number: PO-101."
}

for name, text in documents.items():
    print(name, ":", classify_document(text))