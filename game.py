import psycopg
from elo import update_ratings

def get_player(cur, username):
    cur.execute("SELECT id, elo FROM players WHERE username = %s", (username,))
    return cur.fetchone()

def record_match(winner_name, loser_name, dbname="juego"):
    with psycopg.connect(f"dbname={dbname}") as conn:
        with conn.cursor() as cur:
            winner = get_player(cur, winner_name)
            loser = get_player(cur, loser_name)
            if winner is None:
                raise ValueError(f"El jugador {winner_name} no existe")
            if loser is None:
                raise ValueError(f"El jugador {loser_name} no existe")
            winner_id, winner_elo = winner
            loser_id, loser_elo = loser
            new_winner, new_loser = update_ratings(winner_elo, loser_elo)
            cur.execute("UPDATE players SET elo = %s WHERE id = %s", (new_winner, winner_id))
            cur.execute("UPDATE players SET elo = %s WHERE id = %s", (new_loser, loser_id))
            cur.execute("INSERT INTO matches (winner_id, loser_id) VALUES (%s, %s)", (winner_id, loser_id))

