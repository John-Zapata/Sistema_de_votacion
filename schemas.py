from typing import Optional

from pydantic import BaseModel, EmailStr


class VoterCreate(BaseModel):
    name: str
    email: EmailStr


class CandidateCreate(BaseModel):
    name: str
    party: Optional[str] = None


class VoteCreate(BaseModel):
    voter_id: int
    candidate_id: int