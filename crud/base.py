from schemas.user_data import UserInput
from sqlalchemy.sql import Select
from sqlalchemy import asc, desc


async def sort_by(query: Select, user_input: UserInput) -> Select:
    sort_order = asc if user_input.sort_order == "asc" else desc
    query = query.order_by(sort_order(user_input.sort_by))
    return query

async def paginated_query(query: Select, user_input: UserInput) -> Select:
    if user_input.page>0 and user_input.limit>0:
        offset = user_input.limit * (user_input.page - 1)
        query = query.limit(user_input.limit).offset(offset)
    return query
