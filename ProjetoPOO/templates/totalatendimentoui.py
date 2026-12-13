import streamlit as st
import pandas as pd
import time
from service import Service

class TotalAtendimentosUI:
    def main():
        st.header('Total de Atendimentos')
        dt_inicial = st.date_input('Data inicial')
        dt_final = st.date_input('Data final')
        if st.session_state["usuario_nome"] == "admin":
            if dt_inicial <= dt_final:
                if len(Service.profissional_listar()) == 0: st.write('Nenhum profissional cadastrado')
                elif len(Service.atendimento_listar()) == 0: st.write('Nenhum atendimento cadastrado')
                elif len(Service.horario_listar()) == 0: st.write('Nenhum horário cadastrado')
                elif len(Service.servico_listar()) == 0: st.write('Nenhum serviço cadastrado')
                elif len(Service.atendimentoitem_listar()) == 0: st.write('Nenhum item de atendimento cadastrado')
                else:
                    dados = Service.total_atendimentos(dt_inicial, dt_final)
                    df = pd.DataFrame(dados).fillna(0)
                    df.index.name = 'Profissional'
                    st.dataframe(df, use_container_width=True)
                    st.line_chart(df)
                    # x = dias, y = quantidade, cores = profissionais
            else:
                st.error('A data inicial deve ser anterior ou igual à data final.')
        elif st.session_state["usuario_tipo"] == "profissional":
            if dt_inicial <= dt_final:
                if len(Service.atendimento_listar()) == 0: st.write('Nenhum atendimento cadastrado')
                elif len(Service.servico_listar()) == 0: st.write('Nenhum serviço cadastrado')
                elif len(Service.atendimentoitem_listar()) == 0: st.write('Nenhum item de atendimento cadastrado')
                else:
                    dados = Service.total_meus_atendimentos(dt_inicial, dt_final, st.session_state["usuario_id"])
                    if len(dados) == 0:
                        st.write('Nenhum atendimento encontrado no período')
                    else:
                        df = pd.DataFrame(list(dados.items()), columns=['Serviço', 'Quantidade']).set_index('Serviço')
                        st.dataframe(df, use_container_width=True)
                        st.line_chart(df)
                    # x = dias, y = quantidade, cores = profissionais
            else:
                st.error('A data inicial deve ser anterior ou igual à data final.')