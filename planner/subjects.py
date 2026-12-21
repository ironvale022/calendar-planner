from dataclasses import dataclass

@dataclass
class Subject:
    code: str
    name: str
    difficulty: int = 3  #1 = easy to 5 = hard

    def __post_init__(self):
        self.code= self.code.strip().upper()
        self.name= self.name.strip()
        if not(1<=self.difficulty<=5):
            raise ValueError(f"difficulty out of range.got {self.difficulty}.difficulty must be 1 to 5.")
