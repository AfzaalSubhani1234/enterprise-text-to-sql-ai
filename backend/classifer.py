from google_service import ask_ai

def classify(question:str):
    prompt = f"""
    You are a query classification engine.

    Classify the user's question into ONE category:

    - revenue
    - sales
    - customers
    - products
    - employees
    - general

    User question: {question}

    Return ONLY  the category name.
    """
    category=ask_ai(prompt)

    return category.strip().lower()

