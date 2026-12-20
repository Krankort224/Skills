"""Data contracts of the local example. The client has no dependency on SQL."""
from pydantic import BaseModel, ConfigDict, Field


class Closed(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Scan(Closed):
    """Read items by ascending ID. Pass next as after until next is null."""
    after: int = Field(0, ge=0, le=2**63 - 1)
    limit: int = Field(10, ge=1, le=50)


class Put(Closed):
    """Set absolute quantity by name. Requires operator-enabled writes."""
    name: str
    quantity: int = Field(ge=0, le=1_000_000)


class Row(Put):
    id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=80)


class Page(Closed):
    items: list[Row] = Field(max_length=50)
    next: int | None
