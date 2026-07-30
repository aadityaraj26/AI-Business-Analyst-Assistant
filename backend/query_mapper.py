from queries import CATEGORY_SALES_QUERY, REGION_SALES_QUERY


def get_query(user_question):
    question = user_question.lower()

    if "category" in question:
        return CATEGORY_SALES_QUERY

    elif "region" in question:
        return REGION_SALES_QUERY

    else:
        return None