from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session

from database import engine, SessionLocal
from models import Base, Voter, Candidate, Vote
from schemas import VoterCreate, CandidateCreate, VoteCreate

app = FastAPI(
    title="Sistema de Votaciones API",
    description="API RESTful para gestionar votantes, candidatos y votos.",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "API Sistema de Votaciones"}


# =====================
# VOTANTES
# =====================

@app.post("/voters")
def create_voter(voter: VoterCreate):
    db: Session = SessionLocal()

    existing_voter = db.query(Voter).filter(
        Voter.email == voter.email
    ).first()

    if existing_voter:
        db.close()
        raise HTTPException(
            status_code=400,
            detail="El correo ya está registrado"
        )

    candidate_exists = db.query(Candidate).filter(
        Candidate.name == voter.name
    ).first()

    if candidate_exists:
        db.close()
        raise HTTPException(
            status_code=400,
            detail="Esta persona ya está registrada como candidato"
        )

    new_voter = Voter(
        name=voter.name,
        email=voter.email
    )

    db.add(new_voter)
    db.commit()
    db.refresh(new_voter)
    db.close()

    return new_voter


@app.get("/voters")
def get_voters():
    db = SessionLocal()

    voters = db.query(Voter).all()

    db.close()

    return voters


@app.get("/voters/{id}")
def get_voter(id: int):
    db = SessionLocal()

    voter = db.query(Voter).filter(
        Voter.id == id
    ).first()

    db.close()

    if not voter:
        raise HTTPException(
            status_code=404,
            detail="Votante no encontrado"
        )

    return voter


@app.delete("/voters/{id}")
def delete_voter(id: int):
    db = SessionLocal()

    voter = db.query(Voter).filter(
        Voter.id == id
    ).first()

    if not voter:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Votante no encontrado"
        )

    db.delete(voter)
    db.commit()
    db.close()

    return {
        "message": "Votante eliminado correctamente"
    }


# =====================
# CANDIDATOS
# =====================

@app.post("/candidates")
def create_candidate(candidate: CandidateCreate):
    db = SessionLocal()

    voter_exists = db.query(Voter).filter(
        Voter.name == candidate.name
    ).first()

    if voter_exists:
        db.close()
        raise HTTPException(
            status_code=400,
            detail="Esta persona ya está registrada como votante"
        )

    new_candidate = Candidate(
        name=candidate.name,
        party=candidate.party
    )

    db.add(new_candidate)
    db.commit()
    db.refresh(new_candidate)
    db.close()

    return new_candidate


@app.get("/candidates")
def get_candidates():
    db = SessionLocal()

    candidates = db.query(Candidate).all()

    db.close()

    return candidates


@app.get("/candidates/{id}")
def get_candidate(id: int):
    db = SessionLocal()

    candidate = db.query(Candidate).filter(
        Candidate.id == id
    ).first()

    db.close()

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidato no encontrado"
        )

    return candidate


@app.delete("/candidates/{id}")
def delete_candidate(id: int):
    db = SessionLocal()

    candidate = db.query(Candidate).filter(
        Candidate.id == id
    ).first()

    if not candidate:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Candidato no encontrado"
        )

    db.delete(candidate)
    db.commit()
    db.close()

    return {
        "message": "Candidato eliminado correctamente"
    }


# =====================
# VOTOS
# =====================

@app.post("/votes")
def create_vote(vote: VoteCreate):
    db = SessionLocal()

    voter = db.query(Voter).filter(
        Voter.id == vote.voter_id
    ).first()

    if not voter:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Votante no encontrado"
        )

    candidate = db.query(Candidate).filter(
        Candidate.id == vote.candidate_id
    ).first()

    if not candidate:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Candidato no encontrado"
        )

    if voter.has_voted:
        db.close()
        raise HTTPException(
            status_code=400,
            detail="El votante ya emitió su voto"
        )

    new_vote = Vote(
        voter_id=vote.voter_id,
        candidate_id=vote.candidate_id
    )

    db.add(new_vote)

    voter.has_voted = True
    candidate.votes += 1

    db.commit()
    db.refresh(new_vote)
    db.close()

    return new_vote


@app.get("/votes")
def get_votes():
    db = SessionLocal()

    votes = db.query(Vote).all()

    db.close()

    return votes


@app.get("/votes/statistics")
def get_statistics():
    db = SessionLocal()

    candidates = db.query(Candidate).all()

    total_votes = sum(
        candidate.votes for candidate in candidates
    )

    results = []

    for candidate in candidates:
        percentage = 0

        if total_votes > 0:
            percentage = round(
                (candidate.votes / total_votes) * 100,
                2
            )

        results.append({
            "id": candidate.id,
            "name": candidate.name,
            "votes": candidate.votes,
            "percentage": percentage
        })

    total_voters_voted = db.query(Voter).filter(
        Voter.has_voted == True
    ).count()

    db.close()

    return {
        "total_voters_voted": total_voters_voted,
        "candidates": results
    }