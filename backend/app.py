from database import run_query
from sql_generator import generate_sql
from insights import generate_insights
from charts import create_chart

print("========================================")
print("      AI Business Analyst Assistant")
print("========================================")

while True:
    user_question = input("\nAsk your business question (or type 'exit'): ")

    if user_question.lower() == "exit":
        print("\nThank you for using AI Business Analyst Assistant!")
        break

    try:
        # Generate SQL
        sql = generate_sql(user_question)

        # Execute SQL
        result = run_query(sql)

        # Display Result
        print("\n========== Query Result ==========\n")
        print(result)

        # Show Chart
        create_chart(result)

        # Generate AI Insights
        print("\nGenerating AI Business Insights...\n")
        insights = generate_insights(user_question, result)

        print("======= AI Business Insights =======\n")
        print(insights)

    except Exception as e:
        print("\n❌ Error:")
        print(e)