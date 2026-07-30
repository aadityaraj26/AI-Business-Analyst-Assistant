from llm import ask_gemini


def generate_sql(user_question):
    prompt = f"""
You are an expert SQL developer.

Database Tables:

customers(
    "Customer ID",
    "Customer Name",
    Segment,
    Country
)

products(
    "Product ID",
    "Product Name",
    Category,
    "Sub-Category"
)

orders(
    "Order ID",
    "Order Date",
    "Ship Date",
    "Ship Mode",
    "Customer ID"
)

order_details(
    "Order ID",
    "Product ID",
    Sales,
    Quantity,
    Discount,
    Profit
)

locations(
    "Order ID",
    City,
    State,
    Region,
    "Postal Code"
)

Rules:
1. Generate ONLY a valid SQLite SQL query.
2. Do NOT add any explanation.
3. Do NOT wrap the SQL inside ```sql ``` markdown.
4. Use JOINs wherever required.
5. Use double quotes for column names containing spaces.

User Question:
{user_question}

Return ONLY SQL.
"""

    sql = ask_gemini(prompt)

    # Remove Markdown formatting if Gemini still returns it
    sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql