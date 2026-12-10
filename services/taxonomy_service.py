KNOWN_MODULES = {

    "Sector Management",

    "Subsector Management",

    "Sector and Subsector Management"

}


class TaxonomyService:

    @staticmethod
    def is_module(
        value: str
    ) -> bool:

        if not value:

            return False

        return (
            value.strip()
            in KNOWN_MODULES
        )

    @staticmethod
    def split_areas(
        areas
    ):

        modules = set()

        risks = set()

        for area in areas:

            if (

                TaxonomyService
                .is_module(area)

            ):

                modules.add(
                    area
                )

            else:

                risks.add(
                    area
                )

        return {

            "modules":
                sorted(
                    modules
                ),

            "risks":
                sorted(
                    risks
                )
        }
