from services.knowledge_retriever import (
    KnowledgeRetriever
)


class RAGContextService:

    @staticmethod
    def build(
        artifact_ids
    ):

        artifacts = (

            KnowledgeRetriever
            .retrieve_artifacts(
                artifact_ids
            )

        )

        sections = []

        for artifact in artifacts:

            sections.append(

f"""
Artifact ID:
{artifact.artifact_id}

Artifact Type:
{artifact.artifact_type}

Module:
{artifact.module}

Bug Type:
{artifact.bug_type}

Root Causes:
{", ".join(artifact.root_causes)}

Risk Areas:
{", ".join(artifact.risk_areas)}

Related Patterns:
{", ".join(artifact.related_patterns)}

Content:
{artifact.content}
"""

            )

        return "\n\n".join(
            sections
        )