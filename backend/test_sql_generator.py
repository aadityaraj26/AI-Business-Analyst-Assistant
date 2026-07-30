from sql_generator import generate_sql
from database import run_query

question = "Show total sales by category."

# Generate SQL using Gemini
sql = generate_sql(question)

print("Generated SQL:\n")
print(sql)

print("\nQuery Result:\n")

# Execute SQL
result = run_query(sql)

print(result)