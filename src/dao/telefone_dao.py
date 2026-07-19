from src.config import get_connection
from src.models import Telefone


class TelefoneDAO:
    def insert(self, telefone: Telefone):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO telefone (cpf, numero_telefone)
            VALUES (%s, %s)
        """, (telefone.cpf, telefone.numero_telefone))
        conn.commit()
        cur.close()
        conn.close()

    def get_by_cpf(self, cpf: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM telefone WHERE cpf = %s", (cpf,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Telefone(*row) for row in rows]

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM telefone ORDER BY cpf")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Telefone(*row) for row in rows]

    def update(self, telefone_antigo: Telefone, telefone_novo: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE telefone SET numero_telefone = %s
            WHERE cpf = %s AND numero_telefone = %s
        """, (telefone_novo, telefone_antigo.cpf, telefone_antigo.numero_telefone))
        conn.commit()
        cur.close()
        conn.close()

    def delete(self, cpf: str, numero_telefone: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            DELETE FROM telefone WHERE cpf = %s AND numero_telefone = %s
        """, (cpf, numero_telefone))
        conn.commit()
        cur.close()
        conn.close()
