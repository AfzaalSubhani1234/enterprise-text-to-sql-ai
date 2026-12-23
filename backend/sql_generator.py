
from gemini_service import ask_gemini


def generate_sql(question: str, schema: dict):

    prompt = f"""
    You are an expert Microsoft SQL Server developer.

    Convert the user's English question into a SQL Server query.

    Database schema:
    {schema}

    User question:
    {question}

    Rules:
    1. Generate only SELECT queries.
    2. Use only tables and columns from the provided schema.
    3. Use Microsoft SQL Server syntax (T-SQL).
    4. Do not generate INSERT, UPDATE or DELETE.
    5. Return only SQL code without explanations.
    """

    sql_query = ask_gemini(prompt)

    return sql_query.strip()
