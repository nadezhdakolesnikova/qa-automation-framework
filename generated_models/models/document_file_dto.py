from datetime import datetime
from pydantic import BaseModel, Field

class DocumentFileDto(BaseModel):
    file_id: str = Field(alias="fileId")
    file_name: str = Field(alias="fileName")
    created_date: datetime = Field(alias="createdDate")
    items_count: int = Field(alias="itemsCount")
    valid_items_count: int = Field(alias="validItemsCount")
    featured_items_count: int = Field(alias="featuredItemsCount")
    sample_items_count: int = Field(alias="sampleItemsCount")
    invalid_items_count: int = Field(alias="invalidItemsCount")

    model_config = {"populate_by_name": True}
