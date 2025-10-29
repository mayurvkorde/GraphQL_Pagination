import strawberry
from crud.user_data import get_user_data, create_user_data, update_user_data, delete_user_data, execute_results
from crud.base import sort_by, paginated_query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from sqlalchemy.orm import Session
from graphql_types.user_transaction import Transaction
from strawberry.types import Info
from schemas.user_data import UserInput

@strawberry.type
class User:
    id: int
    name: str
    email: str
    address: str
    transactions: List[Transaction]

    @staticmethod
    async def fetch_user_info(info: Info, user_input: UserInput) -> List["User"]:
        user_query = await get_user_data(user_input=user_input)
        user_query = await paginated_query(query=user_query, user_input=user_input)
        user_query = await sort_by(user_query, user_input)
        user_result = await execute_results(user_query, info.context["session"])
        group_data = {}
        for result in user_result:
            group_data[result.id] = User(
                id=result.id,
                name=result.name,
                email=result.email,
                address=result.address,
                transactions=[]
            )
            group_data[result.id].transactions.append(Transaction(
                id=result.transaction_id,
                user_id=result.user_id,
                amount=result.amount,
                date=result.date
            ))

        return list(group_data.values())

    @staticmethod
    def create_user_info(user_input, session=Session) -> List["User"]:
        user_result = create_user_data(session=session, user_input=user_input)
        data: List = []
        for result in user_result:
            user_data = User(
                id=result.id,
                name=result.name,
                email=result.email,
                address=result.address
            )
            data.append(user_data)
        return data

    @staticmethod
    def update_user_info(session: Session, user_input) -> List["User"]:
        user_result = update_user_data(session=session, user_input=user_input)
        data: List = []
        for result in user_result:
            user_data = User(
                id=result.id,
                name=result.name,
                email=result.email,
                address=result.address
            )
            data.append(user_data)
        return data

    @staticmethod
    def delete_user_info(session: Session, user_name: str) -> List["User"]:
        user_result = delete_user_data(session=session, user_name=user_name)
        data: List = []
        for result in user_result:
            user_data = User(
                id=result.id,
                name=result.name,
                email=result.email,
                address=result.address
            )
            data.append(user_data)
        return data