from datetime import datetime, timezone

from mimesis import Field

from constants.static_files import PROJECT_ITEM_FILE_NAME
from generated_models.models.document_file_dto import DocumentFileDto


def default_project_file(*, seed: int | None = None) -> DocumentFileDto:
    field = Field(seed=seed) if seed is not None else Field()
    return DocumentFileDto(
        fileId=str(field("uuid")),
        fileName=PROJECT_ITEM_FILE_NAME,
        createdDate=datetime(2024, 1, 1, 12, 0, 0, tzinfo=timezone.utc),
        itemsCount=1,
        validItemsCount=1,
        featuredItemsCount=0,
        sampleItemsCount=0,
        invalidItemsCount=0,
    )
