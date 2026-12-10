from pydantic import BaseModel


class QuestionRequest(
    BaseModel
):

    question: str


class SearchRequest(
    BaseModel
):

    query: str


class TextRequest(
    BaseModel
):

    text: str


class BugIdRequest(
    BaseModel
):

    bug_id: str