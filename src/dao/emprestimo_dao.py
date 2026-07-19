from src.config import get_connection
from src.models import Emprestimo


class EmprestimoDAO:
    def insert(self, emprestimo: Emprestimo):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO emprestimo (data_devolucao_real, status,
                data_devolucao_prevista, data_retirada, cpf, matricula)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id_emprestimo
        """, (emprestimo.data_devolucao_real, emprestimo.status,
              emprestimo.data_devolucao_prevista, emprestimo.data_retirada,
              emprestimo.cpf, emprestimo.matricula))
        emprestimo.id_emprestimo = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()

    def get_by_id(self, id_emprestimo: int):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM emprestimo WHERE id_emprestimo = %s",
                    (id_emprestimo,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if row:
            return Emprestimo(*row)
        return None

    def get_by_cpf(self, cpf: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""SELECT * FROM emprestimo WHERE cpf = %s
            ORDER BY data_retirada DESC""", (cpf,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Emprestimo(*row) for row in rows]

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM emprestimo ORDER BY data_retirada DESC")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Emprestimo(*row) for row in rows]

    def update(self, emprestimo: Emprestimo):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE emprestimo SET data_devolucao_real=%s, status=%s,
                data_devolucao_prevista=%s, data_retirada=%s,
                cpf=%s, matricula=%s
            WHERE id_emprestimo=%s
        """, (emprestimo.data_devolucao_real, emprestimo.status,
              emprestimo.data_devolucao_prevista, emprestimo.data_retirada,
              emprestimo.cpf, emprestimo.matricula, emprestimo.id_emprestimo))
        conn.commit()
        cur.close()
        conn.close()

    def delete(self, id_emprestimo: int):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM multa WHERE id_emprestimo = %s",
                    (id_emprestimo,))
        cur.execute("DELETE FROM contem WHERE id_emprestimo = %s",
                    (id_emprestimo,))
        cur.execute("DELETE FROM emprestimo WHERE id_emprestimo = %s",
                    (id_emprestimo,))
        conn.commit()
        cur.close()
        conn.close()

    def relatorio_join(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT e.id_emprestimo, u.nome AS usuario,
                   f.nome AS funcionario, e.data_retirada,
                   e.data_devolucao_prevista, e.status
            FROM emprestimo e
            JOIN usuario u ON e.cpf = u.cpf
            JOIN funcionario f ON e.matricula = f.matricula
            ORDER BY e.data_retirada DESC
        """)
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows

    def relatorio_group_by(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT l.isbn, l.titulo, COUNT(c.id_emprestimo) AS total
            FROM livro l
            LEFT JOIN contem c ON l.isbn = c.isbn
            GROUP BY l.isbn, l.titulo
            ORDER BY total DESC
        """)
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
