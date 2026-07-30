from llm import ask_gemini


def generate_insights(question, dataframe):
    prompt = f"""
You are a Senior Business Analyst.

The user asked:
{question}

The SQL query returned this data:

{dataframe.to_string(index=False)}

Write 3-5 short business insights based ONLY on this data.

Keep the response concise and professional.
"""

    return ask_gemini(prompt)