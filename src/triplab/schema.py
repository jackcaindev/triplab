from pydantic import BaseModel, Field, model_validator

DIMENSIONS = ("romantic", "logistics", "travel_time")

class Card(BaseModel):
    title: str
    why: str = Field(description="2-3 sentences. Reference something specific from search.")
    travel_time: str = Field(description="Specific line and one number, e.g. 'RB81 to Moselkern, 22 min'. Write 'unverified' if search didn't establish it.")
    ranks: dict[str, int] = Field(description=f"Rank against the OTHER cards on each of: {', '.join(DIMENSIONS)}. 1 = best. Each rank 1..N used exactly once per dimension.")
    sources: list[str] = Field(min_length=1)

class Recommendations(BaseModel):
    cards: list[Card] = Field(min_length=3, max_length=5)

    @model_validator(mode="after")
    def ranks_form_a_permutation(self):
        expected = list(range(1, len(self.cards) + 1))
        for dim in DIMENSIONS:
            missing = [c.title for c in self.cards if dim not in c.ranks]
            if missing:
                raise ValueError(f"{dim}: no rank on {missing}")
            got = sorted(c.ranks[dim] for c in self.cards)
            if got != expected:
                raise ValueError(f"{dim}: expected {expected}, got {got}")
        return self