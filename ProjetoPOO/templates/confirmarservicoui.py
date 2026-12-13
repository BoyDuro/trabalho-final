import streamlit as st
from service import Service
import time

class ConfirmarServicoUI():
    def main():
        st.header("Confirmar Serviços")
        horarios_geral = Service.horario_listar()
        horarios = []
        clientes = Service.cliente_listar()
        for i in horarios_geral:
            if i.get_id_profissional() == st.session_state["usuario_id"] and i.get_confirmado() == False and i.get_id_cliente() is not None: 
                horarios.append(i)
        if len(horarios) == 0: st.write("Nenhum horário disponível")
        else:
            horario = st.selectbox("Informe o horário", horarios)
            id_cliente = horario.get_id_cliente()
            cliente_obj = Service.cliente_listar_id(id_cliente)
            if cliente_obj is None:
                st.warning("Cliente não encontrado para este horário.")
            else:
                cliente = st.selectbox("Cliente", [cliente_obj], disabled=True)
                if st.button("Inserir"):
                    Service.profissional_confirmar_servico(horario, cliente)
                    st.success("Serviço confirmado com sucesso")
                    time.sleep(2)
                    st.rerun()