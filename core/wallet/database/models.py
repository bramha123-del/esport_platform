from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Player(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True)
    username = Column(String)
    rating = Column(Float, default=1000)
    matches_played = Column(Integer, default=0)
    days_active = Column(Integer, default=1)
    total_earnings = Column(Float, default=0)

class MatchResult(Base):
    __tablename__ = "match_results"

    id = Column(Integer, primary_key=True)
    player_id = Column(Integer)
    rank = Column(Integer)
    lobby_level = Column(String)
