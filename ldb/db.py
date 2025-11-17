import sqlite3
from typing import Optional, List, Dict, Any

DB_PATH = 'livraria.db'


def _get_connection():
    """Retorna uma nova conexão com o banco usando row_factory para acessar colunas por nome."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def criar_tabela() -> None:
    """Cria a tabela `livros` caso não exista."""
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS livros(
                id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                ano INTEGER NOT NULL,
                preco REAL NOT NULL
            );
            """
        )


def _row_to_dict(row: sqlite3.Row) -> Dict[str, Any]:
    return {k: row[k] for k in row.keys()}


def inserir_livro(titulo: str, autor: str, ano: int, preco: float) -> int:
    """Insere um novo livro e retorna o id inserido.

    Exemplo:
        id = inserir_livro('O Senhor dos Anéis', 'J.R.R. Tolkien', 1954, 79.90)
    """
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO livros (titulo, autor, ano, preco) VALUES (?, ?, ?, ?)",
            (titulo, autor, ano, preco),
        )
        return cursor.lastrowid


def ler_livro_por_id(livro_id: int) -> Optional[Dict[str, Any]]:
    """Retorna um dicionário com o livro ou None se não existir."""
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM livros WHERE id = ?", (livro_id,))
        row = cursor.fetchone()
        return _row_to_dict(row) if row else None


def ler_todos_livros() -> List[Dict[str, Any]]:
    """Retorna uma lista com todos os livros (cada item é um dict)."""
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM livros ORDER BY id")
        rows = cursor.fetchall()
        return [_row_to_dict(r) for r in rows]


def atualizar_livro(livro_id: int, titulo: Optional[str] = None, autor: Optional[str] = None, ano: Optional[int] = None, preco: Optional[float] = None) -> int:
    """Atualiza os campos fornecidos de um livro. Retorna o número de linhas afetadas.

    Pelo menos um dos parâmetros (titulo, autor, ano, preco) deve ser fornecido.
    """
    fields = []
    params: List[Any] = []

    if titulo is not None:
        fields.append("titulo = ?")
        params.append(titulo)
    if autor is not None:
        fields.append("autor = ?")
        params.append(autor)
    if ano is not None:
        fields.append("ano = ?")
        params.append(ano)
    if preco is not None:
        fields.append("preco = ?")
        params.append(preco)

    if not fields:
        raise ValueError("Nenhum campo fornecido para atualizar")

    params.append(livro_id)
    sql = f"UPDATE livros SET {', '.join(fields)} WHERE id = ?"

    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, tuple(params))
        return cursor.rowcount


def excluir_livro(livro_id: int) -> int:
    """Exclui o livro por id. Retorna o número de linhas removidas (0 se não existir)."""
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
        return cursor.rowcount


if __name__ == '__main__':
    # Pequeno exemplo de uso rápido quando executado diretamente.
    criar_tabela()
    print('Tabela de livros criada (se não existia).')


