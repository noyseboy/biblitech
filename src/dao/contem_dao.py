from src.config import get_connection
from src.models import Contem


class ContemDAO:
    def insert(self, contem: Contem):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO contem (id_emprestimo, isbn, qtd_emprestada)
            VALUES (%s, %s, %s)
        """, (contem.id_emprestimo, contem.isbn, contem.qtd_emprestada))
        conn.commit()
        cur.close()
        conn.close()

    def get_by_emprestimo(self, id_emprestimo: int):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM contem WHERE id_emprestimo = %s",
                    (id_emprestimo,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Contem(*row) for row in rows]

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM contem ORDER BY id_emprestimo")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Contem(*row) for row in rows]

    def delete(self, id_emprestimo: int, isbn: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            DELETE FROM contem WHERE id_emprestimo = %s AND isbn = %s
        """, (id_emprestimo, isbn))
        conn.commit()
        cur.close()
        conn.close()
