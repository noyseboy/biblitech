from src.config import get_connection
from src.models import Fornecedor


class FornecedorDAO:
    def insert(self, fornecedor: Fornecedor):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO fornecedor (cnpj, razao_social, email)
            VALUES (%s, %s, %s)
        """, (fornecedor.cnpj, fornecedor.razao_social, fornecedor.email))
        conn.commit()
        cur.close()
        conn.close()

    def get_by_cnpj(self, cnpj: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM fornecedor WHERE cnpj = %s", (cnpj,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if row:
            return Fornecedor(*row)
        return None

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM fornecedor ORDER BY razao_social")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Fornecedor(*row) for row in rows]

    def update(self, fornecedor: Fornecedor):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE fornecedor SET razao_social=%s, email=%s
            WHERE cnpj=%s
        """, (fornecedor.razao_social, fornecedor.email, fornecedor.cnpj))
        conn.commit()
        cur.close()
        conn.close()

    def delete(self, cnpj: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM contem WHERE isbn IN (SELECT isbn FROM livro WHERE cnpj = %s)", (cnpj,))
        cur.execute("DELETE FROM autor WHERE isbn IN (SELECT isbn FROM livro WHERE cnpj = %s)", (cnpj,))
        cur.execute("DELETE FROM categoria WHERE isbn IN (SELECT isbn FROM livro WHERE cnpj = %s)", (cnpj,))
        cur.execute("DELETE FROM livro WHERE cnpj = %s", (cnpj,))
        cur.execute("DELETE FROM fornecedor WHERE cnpj = %s", (cnpj,))
        conn.commit()
        cur.close()
        conn.close()
