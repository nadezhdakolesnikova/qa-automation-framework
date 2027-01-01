from pydantic import BaseModel

class ItemStatDto(BaseModel):
    total: int

def item_stat_with_one_item() -> ItemStatDto:
    return ItemStatDto(total=1)
