import graphql
import strawberry
from typing import List
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter


# simple in-memory store

users: List["User"] = []

@strawberry.type
class User:
    name: str
    age: int


@strawberry.type
class Query:
    @strawberry.field
    def all_users(self) -> List[User]:
        return users


    @strawberry.field
    def hello(self, name: str ="World") -> str:
        return f"Hello, {name}! Welcome to FastAPI + GraphQL + Strawberry "


@strawberry.type
class Mutation:
    @strawberry.mutation
    def add_users(self, name: str, age: int) -> User:
        new_user = User(name=name, age=age)
        users.append(new_user)
        return new_user


schema = strawberry.Schema(query=Query, mutation=Mutation)




