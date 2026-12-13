from models.cliente import Cliente         # entidade
from dao_sql.clientedao import ClienteDAO   # persistência
from models.servico import Servico
from dao_sql.servicodao import ServicoDAO
from models.horario import Horario
from dao_sql.horariodao import HorarioDAO
from models.profissional import Profissional
from dao_sql.profissionaldao import ProfissionalDAO
from models.atendimento import Atendimento
from dao_sql.atendimentodao import AtendimentoDAO
from models.atendimentoitem import AtendimentoItem
from dao_sql.atendimentoitemdao import AtendimentoItemDAO
from datetime import datetime, timedelta

class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha, foto):
        for c in Service.cliente_listar():
            if c.get_email() == email: raise ValueError("Email já cadastrado.")
        for p in Service.profissional_listar():
            if p.get_email() == email: raise ValueError("Email já cadastrado.")
        obj = Cliente(0, nome, email, fone, senha, foto)
        ClienteDAO().inserir(obj)
    @staticmethod
    def cliente_listar():
        r = ClienteDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha, foto):
        for c in Service.cliente_listar():
            if c.get_id() != id and c.get_email() == email: raise ValueError("Email já cadastrado.")
        for p in Service.profissional_listar():
            if p.get_email() == email: raise ValueError("Email já cadastrado.")
        obj = Cliente(id, nome, email, fone, senha, foto)
        ClienteDAO().atualizar(obj)
    @staticmethod
    def cliente_excluir(id):
        for h in Service._horario_listar_todos():
            if h.get_id_cliente() == id: raise ValueError("Cliente tem horário agendado, impossível excluir.")
        ClienteDAO().excluir(id)
    @staticmethod
    def cliente_visualizar_servicos(id_cliente):
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_cliente() == id_cliente: h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h
    
    @staticmethod
    def servico_inserir(descricao, valor):
        for i in Service.servico_listar():
            if descricao == i.get_descricao(): raise ValueError("Serviço já cadastrado")
        obj = Servico(None, descricao, valor)
        ServicoDAO().inserir(obj)
    @staticmethod
    def servico_listar():
        r = ServicoDAO().listar()
        r.sort(key = lambda obj : obj.get_descricao())
        return r
    @staticmethod
    def servico_listar_id(id):
        return ServicoDAO().listar_id(id)
    @staticmethod
    def servico_atualizar(id, descricao, valor):
        for i in Service.servico_listar():
            if i.get_id() != id and descricao == i.get_descricao(): raise ValueError("Serviço já cadastrado")
        obj = Servico(id, descricao, valor)
        ServicoDAO().atualizar(obj)
    @staticmethod
    def servico_excluir(id):
        for obj in Service._horario_listar_todos():
            if obj.get_id_servico() == id: raise ValueError("Serviço já agendado: não é possível mais excluir.")
        ServicoDAO().excluir(id)

    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        for h in Service._horario_listar_todos():
            if h.get_data() == data and h.get_id_profissional() == id_profissional: raise ValueError("Horário já cadastrado para esse profissional.")
        obj = Horario(0, data)
        obj.set_confirmado(confirmado)
        obj.set_disponivel(True)
        obj.set_id_cliente(id_cliente)
        obj.set_id_servico(id_servico)
        obj.set_id_profissional(id_profissional)
        HorarioDAO().inserir(obj)
    @staticmethod
    def _horario_listar_todos():
        r = HorarioDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def horario_listar():
        r = HorarioDAO().listar()
        b = []
        for i in r:
            if i.get_disponivel() == True: b.append(i)
        b.sort(key = lambda obj : obj.get_data())
        return b
    @staticmethod
    def horario_listar_id(id):
        return HorarioDAO().listar_id(id)
    @staticmethod
    def horario_atualizar(id, data, confirmado, id_cliente, id_servico, id_profissional):
        for h in Service._horario_listar_todos():
            if h.get_id() != id and h.get_data() == data and h.get_id_profissional() == id_profissional: raise ValueError("Horário já cadastrado para esse profissional.")
        existente = Service.horario_listar_id(id)
        disponivel = existente.get_disponivel() if existente is not None else True
        obj = Horario(id, data)
        obj.set_confirmado(confirmado)
        obj.set_disponivel(disponivel)
        obj.set_id_cliente(id_cliente)
        obj.set_id_servico(id_servico)
        obj.set_id_profissional(id_profissional)
        HorarioDAO().atualizar(obj)
    @staticmethod
    def horario_excluir(id):
        h = Service.horario_listar_id(id)
        if h is None: raise ValueError("Horário não encontrado.")
        if h.get_id_cliente() != None: raise ValueError("Um cliente já agendou esse horário. Impossível excluí-lo")
        HorarioDAO().excluir(id)
    @staticmethod
    def horario_indisponibiliziar(id):
        obj = Service.horario_listar_id(id)
        if obj is None: raise ValueError("Horário não encontrado.")
        obj.set_disponivel(False)
        HorarioDAO().atualizar(obj)

    @staticmethod
    def horario_listar_disponiveis(id_profissional):
        r = []
        agora = datetime.now()
        for h in Service.horario_listar():
            if h.get_data() >= agora and h.get_confirmado() == False and h.get_id_cliente() == None and h.get_id_profissional() == id_profissional: r.append(h)
        r.sort(key = lambda h : h.get_data())
        return r

    @staticmethod
    def abrir_agenda(data, horario_inicial, horario_final, intervalo, id_profissional):
        if int(intervalo) <= 0: raise ValueError("O intervalo deve ser maior que zero.")
        h_inicio, m_inicio = map(int, horario_inicial.split(":"))
        h_final, m_final = map(int, horario_final.split(":"))
        inicial = timedelta(hours=h_inicio, minutes=m_inicio)
        final = timedelta(hours=h_final, minutes=m_final)
        inter = timedelta(minutes=int(intervalo))
        data = datetime.strptime(data, "%d/%m/%Y")
        while inicial < final:
            data_datetime = data + inicial
            Service.horario_inserir(data_datetime, False, None, None, id_profissional)
            inicial += inter



    @staticmethod
    def profissional_inserir(nome, email, especialidade, senha, foto):
        for c in Service.cliente_listar():
            if c.get_email() == email: raise ValueError("Email já cadastrado.")
        for p in Service.profissional_listar():
            if p.get_email() == email: raise ValueError("Email já cadastrado.")
        obj = Profissional(0, nome, email, especialidade, senha, foto)
        ProfissionalDAO().inserir(obj)
    @staticmethod
    def profissional_listar():
        r = ProfissionalDAO().listar()
        r.sort(key = lambda obj : (obj.get_especialidade() or "") + obj.get_nome())
        return r
    @staticmethod
    def profissional_listar_id(id):
        return ProfissionalDAO().listar_id(id)
    @staticmethod
    def profissional_atualizar(id, nome, email, especialidade, senha, foto):
        for c in Service.cliente_listar():
            if c.get_email() == email: raise ValueError("Email já cadastrado.")
        for p in Service.profissional_listar():
            if p.get_id() != id and p.get_email() == email: raise ValueError("Email já cadastrado.")
        obj = Profissional(id, nome, email, especialidade, senha, foto)
        ProfissionalDAO().atualizar(obj)
    @staticmethod
    def profissional_excluir(id):
        for h in Service._horario_listar_todos():
            if h.get_id_profissional() == id: raise ValueError("Profissional tem horário agendado. Impossível excluir.")
        ProfissionalDAO().excluir(id)
    
    @staticmethod
    def profissional_visualizar_agenda(id_profissional):
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_profissional() == id_profissional: h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h
    
    @staticmethod
    def profissional_confirmar_servico(horario, cliente):
        Service.horario_atualizar(horario.get_id(),horario.get_data(), True, cliente.get_id(), horario.get_id_servico(), horario.get_id_profissional())

    @staticmethod
    def profissionais_notas():
        dic = {}
        for p in Service.profissional_listar():
            dic[f'{p.get_nome()}'] = {}
            for a in Service.atendimento_listar():
                if a.get_nota() != None: 
                    horario = Service.horario_listar_id(a.get_id_horario())
                    if horario is not None and horario.get_id_profissional() == p.get_id():
                        if a.get_nota() not in dic[p.get_nome()]: dic[f'{p.get_nome()}'][a.get_nota()] = 0
                        dic[f'{p.get_nome()}'][a.get_nota()] += 1
        return dic

    @staticmethod
    def atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario):
        data_horario = data
        obj = Atendimento(0, data_horario, queixa_principal, historico_saude, avaliacao, prescricao)
        obj.set_id_horario(id_horario)
        obj.set_total(0)
        obj.set_pago(False)
        obj.set_nota(None)
        AtendimentoDAO().inserir(obj)
        return obj
    @staticmethod
    def atendimento_listar():
        r = AtendimentoDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def atendimento_listar_id(id):
        return AtendimentoDAO().listar_id(id)
    @staticmethod
    def atendimento_atualizar(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago, nota):
        obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao)
        obj.set_id_horario(id_horario)
        obj.set_total(total)
        obj.set_pago(pago)
        obj.set_nota(nota)
        AtendimentoDAO().atualizar(obj)
    @staticmethod
    def atendimento_excluir(id):
        AtendimentoDAO().excluir(id)
    @staticmethod
    def atendimento_valor(id_atendimento):
        a = Service.atendimento_listar_id(id_atendimento)
        if a is None: return
        valor = 0
        for i in Service.atendimentoitem_listar():
            if i.get_id_atendimento() == id_atendimento:
                valor += (i.get_valor() or 0) * i.get_qtd()
        a.set_total(valor)
        Service.atendimento_atualizar(a.get_id(),a.get_data(),a.get_queixa_principal(),a.get_historico_saude(),a.get_avaliacao(),a.get_prescricao(),a.get_id_horario(),a.get_total(),a.get_pago(),a.get_nota())


    @staticmethod
    def pagar_atendimento(atendimento):
        a = Service.atendimento_listar_id(atendimento.get_id())
        if a is None: raise ValueError("Atendimento não encontrado.")
        a.set_pago(True)
        Service.atendimento_atualizar(a.get_id(),a.get_data(),a.get_queixa_principal(),a.get_historico_saude(),a.get_avaliacao(),a.get_prescricao(),a.get_id_horario(),a.get_total(),a.get_pago(),a.get_nota())

    @staticmethod
    def total_atendimentos(dt_inicial, dt_final):
        list_atendimentoitem = Service.atendimentoitem_listar()
        servicos = Service.servico_listar()
        dic = {}
        for a in list_atendimentoitem:
            atendimento = Service.atendimento_listar_id(a.get_id_atendimento())
            if atendimento is None: continue
            horario = Service.horario_listar_id(atendimento.get_id_horario())
            if horario is None: continue
            if dt_inicial <= horario.get_data().date() <= dt_final:
                profissional = Service.profissional_listar_id(horario.get_id_profissional())
                if profissional is None: continue
                for s in servicos:
                    if s.get_id() == a.get_id_servico():
                        if s.get_descricao() not in dic: dic[f'{s.get_descricao()}'] = {}
                        if profissional.get_nome() not in dic[f'{s.get_descricao()}']:
                            dic[f'{s.get_descricao()}'][f'{profissional.get_nome()}'] = 0
                        dic[f'{s.get_descricao()}'][f'{profissional.get_nome()}'] += a.get_qtd()
        return dic

    @staticmethod
    def total_meus_atendimentos(dt_inicial, dt_final, id_profissional):
        list_atendimentoitem = Service.atendimentoitem_listar()
        servicos = Service.servico_listar()
        dic = {}
        for a in list_atendimentoitem:
            atendimento = Service.atendimento_listar_id(a.get_id_atendimento())
            if atendimento is None: continue
            horario = Service.horario_listar_id(atendimento.get_id_horario())
            if horario is None: continue
            if dt_inicial <= horario.get_data().date() <= dt_final:
                profissional = Service.profissional_listar_id(horario.get_id_profissional())
                if profissional is not None and profissional.get_id() == id_profissional:
                    for s in servicos:
                        if s.get_id() == a.get_id_servico(): 
                            if s.get_descricao() not in dic: dic[f'{s.get_descricao()}'] = 0
                            dic[f'{s.get_descricao()}']+= a.get_qtd()
        return dic

    @staticmethod
    def atendimentos_feitos(id_cliente):
        list_atendimento = Service.atendimento_listar()
        atendimentos_feitos = []
        for a in list_atendimento:
            horario = Service.horario_listar_id(a.get_id_horario())
            if horario is not None and horario.get_id_cliente() == id_cliente and a.get_pago() == True and a.get_nota() == None:
                atendimentos_feitos.append(a)
        return atendimentos_feitos



    @staticmethod
    def atendimentoitem_inserir(qtd, valor, id_atendimento, id_servico):
        obj = AtendimentoItem(0, qtd, valor)
        obj.set_id_atendimento(id_atendimento)
        obj.set_id_servico(id_servico)
        AtendimentoItemDAO().inserir(obj)
    @staticmethod
    def atendimentoitem_listar():
        r = AtendimentoItemDAO().listar()
        r.sort(key = lambda obj : obj.get_id_atendimento() or 0)
        return r
    @staticmethod
    def atendimentoitem_listar_id(id):
        return AtendimentoItemDAO().listar_id(id)
    @staticmethod
    def atendimentoitem_atualizar(id, qtd, valor, id_atendimento, id_servico):
        obj = AtendimentoItem(id, qtd, valor)
        obj.set_id_atendimento(id_atendimento)
        obj.set_id_servico(id_servico)
        AtendimentoItemDAO().atualizar(obj)
    @staticmethod
    def atendimentoitem_excluir(id):
        AtendimentoItemDAO().excluir(id)

    @staticmethod
    def admin_visualizar_horarios_semanais():
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_cliente() != None:
                if obj.get_data() >= datetime.now() and obj.get_data().date() <= datetime.now().date() + timedelta(days=6): h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h


    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": return
        Service.cliente_inserir("admin", "admin", "fone", "1234", None)

    @staticmethod
    def alterar_senha(senha):
        for c in Service.cliente_listar():
            if c.get_email() == "admin":
                Service.cliente_atualizar(c.get_id(), "admin", "admin", c.get_fone(), senha, c.get_foto())
                return
        raise ValueError("Usuário admin não encontrado.")

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha: return {"id": c.get_id(), "nome": c.get_nome()}
        return None
    
    @staticmethod
    def profissional_autenticar(email, senha):
        for p in Service.profissional_listar():
            if p.get_email() == email and p.get_senha() == senha: return {"id": p.get_id(), "nome": p.get_nome()}
        return None