from src.config import get_connection
from src.models import Categoria


class CategoriaDAO:
    def insert(self, categoria: Categoria):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO categoria (isbn, nome_categoria) VALUES (%s, %s)
        """, (categoria.isbn, categoria.nome_categoria))
        conn.commit()
        cur.close()
        conn.close()

    def get_by_isbn(self, isbn: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM categoria WHERE isbn = %s", (isbn,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Categoria(*row) for row in rows]

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM categoria ORDER BY nome_categoria")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Categoria(*row) for row in rows]

    def delete(self, isbn: str, nome_categoria: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            DELETE FROM categoria WHERE isbn = %s AND nome_categoria = %s
        """, (isbn, nome_categoria))
        conn.commit()
        cur.close()
        conn.close()
