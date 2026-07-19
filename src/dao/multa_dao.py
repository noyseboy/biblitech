from src.config import get_connection
from src.models import Multa


class MultaDAO:
    def insert(self, multa: Multa):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO multa (valor, status_pagamento, id_emprestimo)
            VALUES (%s, %s, %s)
            RETURNING id_multa
        """, (multa.valor, multa.status_pagamento, multa.id_emprestimo))
        multa.id_multa = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()

    def get_by_id(self, id_multa: int):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM multa WHERE id_multa = %s", (id_multa,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if row:
            return Multa(*row)
        return None

    def get_by_cpf(self, cpf: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT m.* FROM multa m
            JOIN emprestimo e ON m.id_emprestimo = e.id_emprestimo
            WHERE e.cpf = %s
            ORDER BY m.id_multa
        """, (cpf,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Multa(*row) for row in rows]

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM multa ORDER BY id_multa")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Multa(*row) for row in rows]

    def update(self, multa: Multa):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE multa SET valor=%s, status_pagamento=%s, id_emprestimo=%s
            WHERE id_multa=%s
        """, (multa.valor, multa.status_pagamento,
              multa.id_emprestimo, multa.id_multa))
        conn.commit()
        cur.close()
        conn.close()

    def delete(self, id_multa: int):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM multa WHERE id_multa = %s", (id_multa,))
        conn.commit()
        cur.close()
        conn.close()

    def relatorio_multas_por_usuario(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT u.cpf, u.nome, COUNT(m.id_multa) AS qtd,
                   SUM(m.valor) AS total
            FROM usuario u
            JOIN emprestimo e ON u.cpf = e.cpf
            JOIN multa m ON e.id_emprestimo = m.id_emprestimo
            GROUP BY u.cpf, u.nome
            ORDER BY total DESC
        """)
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
