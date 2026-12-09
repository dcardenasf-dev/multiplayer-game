import psycopg

nombres = ["KrakenSlayer56", "SirOscarII", "LexaTheQueen"]

with psycopg.connect("dbname=juego") as conn:
    with conn.cursor() as cur:
        for nombre in nombres:
            cur.execute("INSERT INTO players (username) VALUES (%s)", (nombre,))
