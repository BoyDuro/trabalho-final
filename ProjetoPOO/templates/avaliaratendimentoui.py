import streamlit as st
import time
from service import Service

class AvaliarAtendimentosUI:
    def main():
        st.header('Avaliar Atendimentos')
        if len(Service.atendimento_listar()) == 0: st.write('Nenhum atendimento cadastrado')
        else:
            atendimento = st.selectbox('Selecione um atendimento', Service.atendimentos_feitos(st.session_state["usuario_id"]))
            if atendimento != None:
                nota = st.number_input('Dê uma nota de 0 a 5 para o atendimento', min_value=0, max_value=5, step=1)
                if st.button('Avaliar'):
                    Service.atendimento_atualizar(atendimento.get_id(),atendimento.get_data(),atendimento.get_queixa_principal(),atendimento.get_historico_saude(),atendimento.get_avaliacao(),atendimento.get_prescricao(),atendimento.get_id_horario(),atendimento.get_total(),atendimento.get_pago(),nota)
                    st.success("Atendimento avaliado com sucesso")
                    time.sleep(2)
                    st.rerun()