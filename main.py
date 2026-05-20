from fastapi import FastAPI
from graphql import graphql
from strawberry.fastapi import GraphQLRouter
from schema import schema

app = FastAPI( title="GraphQL FastAPI",)

graphql_app = GraphQLRouter(schema)


app.include_router(graphql_app, prefix="/graphql")