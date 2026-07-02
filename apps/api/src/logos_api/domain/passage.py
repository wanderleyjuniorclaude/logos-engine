from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class Passage(BaseModel):
    model_config = ConfigDict(frozen=True)

    book: str = Field(min_length=1)
    chapter: int = Field(ge=1)
    verse_start: int = Field(ge=1)
    verse_end: int | None = Field(default=None, ge=1)

    @field_validator("book")
    @classmethod
    def normalize_book(cls, value: str) -> str:
        return value.strip()

    @model_validator(mode="after")
    def validate_verse_range(self) -> "Passage":
        if self.verse_end is not None and self.verse_end < self.verse_start:
            msg = "verse_end must be greater than or equal to verse_start"
            raise ValueError(msg)
        return self

    def reference(self) -> str:
        if self.verse_end is None or self.verse_end == self.verse_start:
            return f"{self.book} {self.chapter}:{self.verse_start}"
        return f"{self.book} {self.chapter}:{self.verse_start}-{self.verse_end}"
