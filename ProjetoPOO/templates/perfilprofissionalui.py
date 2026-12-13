import streamlit as st
from service import Service
import time

class PerfilProfissionalUI:
    def profissional_main():
        st.header("Meus Dados")
        op = Service.profissional_listar_id(st.session_state["usuario_id"])
        st.write('Foto de perfil')
        if op.get_foto() is not None:
            st.image(op.get_foto(), width=150)
        foto = st.file_uploader('Nova foto', type=['png', 'jpg', 'jpeg'])
        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        especialidade = st.text_input("Informe a nova especialidade", op.get_especialidade())
        senha = st.text_input("Informe a nova senha", op.get_senha(), type="password")
        imagem = foto.getvalue() if foto else op.get_foto()
        if st.button("Atualizar"):
            try:
                id = op.get_id()
                Service.profissional_atualizar(id, nome, email, especialidade, senha, imagem)
                st.session_state["usuario_nome"] = nome
                st.success("Profissional atualizado com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)