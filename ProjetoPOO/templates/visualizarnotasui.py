import streamlit as st
import pandas as pd
import time
from service import Service

class VisualizarNotasUI:
    def main():
        st.header('Visualizar Notas')
        if len(Service.profissional_listar()) == 0: st.write('Nenhum profissional cadastrado')
        if len(Service.atendimento_listar()) == 0: st.write('Nenhum atendimento cadastrado')
        if len(Service.horario_listar()) == 0: st.write('Nenhum horário cadastrado')
        if len(Service.servico_listar()) == 0: st.write('Nenhum serviço cadastrado')
        if len(Service.atendimentoitem_listar()) == 0: st.write('Nenhum item de atendimento cadastrado')
        dados = Service.profissionais_notas()
        df = pd.DataFrame(dados).fillna(0)
        df.index.name = 'Profissional'
        st.dataframe(df, use_container_width=True)
        st.line_chart(df)