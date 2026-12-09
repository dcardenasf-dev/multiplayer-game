import psycopg
import pytest
from game import record_match

DB = "juego_test"


@pytest.fixture(autouse=True)
def clean_db():
    with psycopg.connect(f"dbname={DB}") as conn:
        conn.execute("TRUNCATE players, matches RESTART IDENTITY CASCADE")
        conn.execute("INSERT INTO players (username) VALUES ('alice'), ('bob')")


def get_elo(username):
    with psycopg.connect(f"dbname={DB}") as conn:
        return conn.execute(
            "SELECT elo FROM players WHERE username = %s", (username,)
        ).fetchone()[0]

def test_updates_elo():
    record_match('alice', 'bob', dbname=DB)
    assert get_elo('alice') == 1016
    assert get_elo('bob') == 984


def test_saves_match():
    record_match('alice', 'bob', dbname=DB)
    with psycopg.connect(f"dbname={DB}") as conn:
        count = conn.execute("SELECT COUNT(*) FROM matches").fetchone()[0]
    assert count == 1


def test_unknown_player_raises():
    with pytest.raises(ValueError):
        record_match('alice','nadie' , dbname=DB)
    assert get_elo('alice') == 1000
