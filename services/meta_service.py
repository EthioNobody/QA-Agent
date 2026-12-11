from datetime import (
    datetime
)

from services.repository_service import (
    Repository
)


class MetaService:

    @staticmethod
    def build_metadata():

        stats = (

            Repository
            .repository_health()

        )

        return {

            "platform_version":
                "1.0.0",

            "generated_at":
                datetime.utcnow()
                .isoformat(),

            "requirements":
                stats[
                    "requirements"
                ],

            "testcases":
                stats[
                    "testcases"
                ],

            "bugs":
                stats[
                    "bugs"
                ],

            "regressions":
                stats[
                    "regressions"
                ],

            "artifact_count":

                stats[
                    "requirements"
                ]

                +

                stats[
                    "testcases"
                ]

                +

                stats[
                    "bugs"
                ]

                +

                stats[
                    "regressions"
                ]

        }