from schemas.search import (
    SearchResults
)

from services.repository_service import (
    Repository
)


def search_knowledge(
    query: str
):

    matches = (

        Repository.search_all(
            query
        )

    )

    return (

        SearchResults
        .from_repository(

            query,

            matches

        )

    )