import streamlit as st
import pandas as pd
import time
from service import Service

class VisualizarNotasUI:
    def main():
        st.header('Visualizar Notas')
        if len(Service.profissional_listar()) == 0: st.write('Nenhum profissional cadastrado')
        elif len(Service.atendimento_listar()) == 0: st.write('Nenhum atendimento cadastrado')
        elif len(Service.horario_listar()) == 0: st.write('Nenhum horário cadastrado')
        elif len(Service.servico_listar()) == 0: st.write('Nenhum serviço cadastrado')
        elif len(Service.atendimentoitem_listar()) == 0: st.write('Nenhum item de atendimento cadastrado')
        else:
            dados = Service.profissionais_notas()
            df = pd.DataFrame(dados).fillna(0)
            df.index.name = 'Nota'
            st.dataframe(df, use_container_width=True)
            st.line_chart(df)