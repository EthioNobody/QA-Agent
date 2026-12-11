import re


class TaxonomyService:

    VALID_TEST_TYPES = {

        "positive":
            "Positive",

        "negative":
            "Negative",

        "boundary":
            "Boundary",

        "security":
            "Security",

        "accessibility":
            "Accessibility",

        "hierarchy":
            "Hierarchy",

        "concurrency":
            "Concurrency",

        "data persistence":
            "Data Persistence",

        "data integrity":
            "Data Integrity",

        "business rule":
            "Business Rule",

        "api":
            "API",

        "regression":
            "Regression"

    }

    TEST_TYPE_ALIASES = {

        "error handling":
            "Negative",

        "validation":
            "Negative",

        "workflow":
            "Business Rule",

        "authorization":
            "Security",

        "authentication":
            "Security",

        "permissions":
            "Security",

        "status propagation":
            "Hierarchy",

        "hierarchy validation":
            "Hierarchy",

        "referential integrity":
            "Data Integrity",

        "duplicate prevention":
            "Data Integrity",

        "data validation":
            "Data Integrity",

        "integration":
            "API",

        "edge case":
            "Boundary",

        "limits":
            "Boundary",

        "performance":
            "Concurrency"
    }

    @staticmethod
    def is_identifier(
        value: str
    ):

        if not value:
            return False

        return bool(

            re.match(

                r"^(BUG|REG|TS)-",

                value.upper()

            )

        )

    @classmethod
    def normalize(
        cls,
        value: str
    ):

        if not value:

            return ""

        value = value.strip()

        #
        # Preserve IDs
        #

        if cls.is_identifier(
            value
        ):

            return value.upper()

        #
        # Preserve sentences
        #

        if len(
            value.split()
        ) > 3:

            return (
                value[:1].upper()
                +
                value[1:]
            )

        #
        # Title case labels
        #

        return (
            value.title()
        )

    @classmethod
    def normalize_pattern(
        cls,
        value: str
    ):

        if not value:

            return ""

        value = value.strip()

        if cls.is_identifier(
            value
        ):

            return value.upper()

        return value

    @classmethod
    def normalize_test_type(
        cls,
        value: str
    ):

        if not value:

            return (
                "Business Rule"
            )

        key = (
            value
            .strip()
            .lower()
        )

        if key in cls.VALID_TEST_TYPES:

            return (
                cls.VALID_TEST_TYPES[
                    key
                ]
            )

        if key in cls.TEST_TYPE_ALIASES:

            return (
                cls.TEST_TYPE_ALIASES[
                    key
                ]
            )

        return (
            "Business Rule"
        )

    @staticmethod
    def normalize_priority(
        value: str
    ):

        if not value:

            return "Medium"

        value = (
            value
            .strip()
            .title()
        )

        if value not in [

            "Low",
            "Medium",
            "High",
            "Critical"

        ]:

            return (
                "Medium"
            )

        return value