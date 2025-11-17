import streamlit as st
import ldb as db
from typing import Dict, Any

st.set_page_config(page_title="Biblioteca Virtual", layout="wide")

st.title("Biblioteca Virtual")
st.subheader("Bem-vindo à Biblioteca Virtual!")


# Garante que a tabela exista
db.criar_tabela()


def mostrar_livros():
    livros = db.ler_todos_livros()
    if not livros:
        st.info("Nenhum livro cadastrado ainda.")
        return livros

    # Mostrar em tabela
    st.table(livros)
    return livros


with st.form(key='add_form'):
    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
    with col1:
        titulo = st.text_input("Título do Livro")
    with col2:
        autor = st.text_input("Autor")
    with col3:
        ano = st.number_input("Ano", min_value=0, max_value=2100, step=1, value=2023)
    with col4:
        preco = st.number_input("Preço (R$)", min_value=0.0, step=0.1, format="%.2f")

    submitted = st.form_submit_button(label='Adicionar Livro')
    if submitted:
        new_id = db.inserir_livro(titulo.strip(), autor.strip(), int(ano), float(preco))
        st.success(f"Livro adicionado com id {new_id}")


st.markdown("---")

st.header("Livros cadastrados")
livros = mostrar_livros()

st.markdown("---")
st.header("Gerenciar livro")

if livros:
    # Selecionar livro para editar/excluir
    ids = [l['id'] for l in livros]
    escolh = st.selectbox('Selecione o id do livro', options=ids)

    livro: Dict[str, Any] = db.ler_livro_por_id(escolh)
    if livro:
        with st.form(key=f'edit_form_{escolh}'):
            t_col, a_col, y_col, p_col = st.columns([3, 2, 1, 1])
            with t_col:
                novo_titulo = st.text_input('Título', value=livro['titulo'])
            with a_col:
                novo_autor = st.text_input('Autor', value=livro['autor'])
            with y_col:
                novo_ano = st.number_input('Ano', min_value=0, max_value=2100, step=1, value=livro['ano'])
            with p_col:
                novo_preco = st.number_input('Preço (R$)', min_value=0.0, step=0.1, value=livro['preco'], format="%.2f")

            btn_update = st.form_submit_button('Atualizar')
            btn_delete = st.form_submit_button('Excluir')

            if btn_update:
                afetadas = db.atualizar_livro(escolh, titulo=novo_titulo.strip(), autor=novo_autor.strip(), ano=int(novo_ano), preco=float(novo_preco))
                st.success(f'Atualizado (linhas afetadas: {afetadas})')
            if btn_delete:
                removidas = db.excluir_livro(escolh)
                st.success(f'Removido (linhas removidas: {removidas})')
