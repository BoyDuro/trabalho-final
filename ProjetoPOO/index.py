from templates.manterclienteui import ManterClienteUI
from templates.manterservicoui import ManterServicoUI
from templates.manterhorarioui import ManterHorarioUI
from templates.manterprofissionalui import ManterProfissionalUI
from templates.manteratendimentoui import ManterAtendimentoUI
from templates.abrircontaui import AbrirContaUI
from templates.loginui import LoginUI
from templates.perfilclienteui import PerfilClienteUI
from templates.perfilprofissionalui import PerfilProfissionalUI
from templates.agendarservicoui import AgendarServicoUI
from templates.abriragendaui import AbrirAgendaUI
from templates.visualizaragendaui import VisualizarAgendaUI
from templates.visualizarservicosui import VisualizarServicosUI
from templates.confirmarservicoui import ConfirmarServicoUI
from templates.alterarsenhaui import AlterarSenhaUI
from templates.registraratendimentoui import RegistrarAtendimentoUI
from templates.pagaratendimentoui import PagarAtendimentoUI
from templates.totalatendimentoui import TotalAtendimentosUI
from templates.avaliaratendimentoui import AvaliarAtendimentosUI
from templates.visualizaragendasemanalui import VisualizarAgendaSemanalUI
from templates.visualizarnotasui import VisualizarNotasUI
from service import Service
import streamlit as st

class IndexUI:
    def menu_admin():
        op = st.sidebar.selectbox("Menu", ["Alterar Senha","Cadastro de Clientes", "Cadastro de Serviços", "Cadastro de Horários", "Cadastro de Profissionais", "Cadastro de Atendimentos", "Total de Atendimentos", "Visualizar Agenda Semanal", "Visualizar Notas"])
        if op == "Alterar Senha": AlterarSenhaUI.main()
        if op == "Cadastro de Clientes": ManterClienteUI.main()
        if op == "Cadastro de Serviços": ManterServicoUI.main()
        if op == "Cadastro de Horários": ManterHorarioUI.main()
        if op == "Cadastro de Profissionais": ManterProfissionalUI.main()
        if op == "Cadastro de Atendimentos": ManterAtendimentoUI.main()
        if op == "Total de Atendimentos": TotalAtendimentosUI.main()
        if op == "Visualizar Agenda Semanal": VisualizarAgendaSemanalUI.main()
        if op == "Visualizar Notas": VisualizarNotasUI.main()
    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state["usuario_nome"] == "admin"
            st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
            if admin: IndexUI.menu_admin()
            else: 
                if st.session_state["usuario_tipo"] == "cliente": IndexUI.menu_cliente()
                elif st.session_state["usuario_tipo"] == "profissional": IndexUI.menu_profissional()
            IndexUI.sair_do_sistema()
    def main():
        Service.cliente_criar_admin()
        IndexUI.sidebar()
    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema","Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()
    def menu_cliente():
        op = st.sidebar.selectbox("Menu", ["Meus Dados", "Agendar Serviço", "Meus Serviços", "Pagar Atendimento", "Avaliar Atendimento"])
        if op == "Meus Dados": PerfilClienteUI.cliente_main()
        if op == "Agendar Serviço": AgendarServicoUI.main()
        if op == "Meus Serviços": VisualizarServicosUI.main()
        if op == "Pagar Atendimento": PagarAtendimentoUI.main()
        if op == "Avaliar Atendimento": AvaliarAtendimentosUI.main()
    def menu_profissional():
        op = st.sidebar.selectbox("Menu", ["Meus Dados", "Abrir Agenda", "Minha Agenda", "Confirmar Serviço", "Registrar Atendimento", "Total de Atendimentos", "Visualizar Notas"])
        if op == "Meus Dados": PerfilProfissionalUI.profissional_main()
        if op == "Abrir Agenda": AbrirAgendaUI.main()
        if op == "Minha Agenda": VisualizarAgendaUI.main()
        if op == "Confirmar Serviço": ConfirmarServicoUI.main()
        if op == "Registrar Atendimento": RegistrarAtendimentoUI.main()
        if op == "Total de Atendimentos": TotalAtendimentosUI.main()
        if op == "Visualizar Notas": VisualizarNotasUI.main()
    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            for key in ("usuario_id", "usuario_nome", "usuario_tipo", "id_atendimento", "id_atendimento_inserir", "id_atendimento_atualizar"):
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

IndexUI.main()