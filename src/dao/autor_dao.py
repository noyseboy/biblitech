from src.config import get_connection
from src.models import Autor


class AutorDAO:
    def insert(self, autor: Autor):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO autor (isbn, nome_autor) VALUES (%s, %s)
        """, (autor.isbn, autor.nome_autor))
        conn.commit()
        cur.close()
        conn.close()

    def get_by_isbn(self, isbn: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM autor WHERE isbn = %s", (isbn,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Autor(*row) for row in rows]

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM autor ORDER BY nome_autor")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Autor(*row) for row in rows]

    def delete(self, isbn: str, nome_autor: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            DELETE FROM autor WHERE isbn = %s AND nome_autor = %s
        """, (isbn, nome_autor))
        conn.commit()
        cur.close()
        conn.close()
