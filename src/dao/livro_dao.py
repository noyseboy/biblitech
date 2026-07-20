from src.config import get_connection
from src.models import Livro


class LivroDAO:
    def insert(self, livro: Livro):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO livro (isbn, titulo, editora, ano_publicacao,
                               qtd_exemplares, cnpj)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (livro.isbn, livro.titulo, livro.editora,
              livro.ano_publicacao, livro.qtd_exemplares, livro.cnpj))
        conn.commit()
        cur.close()
        conn.close()

    def get_by_isbn(self, isbn: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM livro WHERE isbn = %s", (isbn,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if row:
            return Livro(*row)
        return None

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM livro ORDER BY titulo")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Livro(*row) for row in rows]

    def update(self, livro: Livro):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE livro SET titulo=%s, editora=%s, ano_publicacao=%s,
                qtd_exemplares=%s, cnpj=%s
            WHERE isbn=%s
        """, (livro.titulo, livro.editora, livro.ano_publicacao,
              livro.qtd_exemplares, livro.cnpj, livro.isbn))
        conn.commit()
        cur.close()
        conn.close()

    def get_disponiveis(self, isbn: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT l.qtd_exemplares - COALESCE(SUM(c.qtd_emprestada), 0)
            FROM livro l
            LEFT JOIN contem c ON l.isbn = c.isbn
            LEFT JOIN emprestimo e ON c.id_emprestimo = e.id_emprestimo
                AND e.status = 'ativo'
            WHERE l.isbn = %s
            GROUP BY l.qtd_exemplares
        """, (isbn,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        return row[0] if row else 0

    def delete(self, isbn: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM contem WHERE isbn = %s", (isbn,))
        cur.execute("DELETE FROM autor WHERE isbn = %s", (isbn,))
        cur.execute("DELETE FROM categoria WHERE isbn = %s", (isbn,))
        cur.execute("DELETE FROM livro WHERE isbn = %s", (isbn,))
        conn.commit()
        cur.close()
        conn.close()
