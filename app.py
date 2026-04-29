import streamlit as st
from database.aluno_repository import AlunoRepository
from model.aluno import Aluno
import pandas as pd
from datetime import datetime


# Configuração da página
st.set_page_config(
    page_title="Controle de Alunos",
    page_icon="👨‍🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo personalizado
st.markdown("""
<style>
    .main {
        padding-top: 1rem;
    }
    .stTabs [role="tablist"] button [role="tab"] {
        font-weight: bold;
        font-size: 1.1rem;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .error-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
    }
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
</style>
""", unsafe_allow_html=True)

# Inicializa repositório
repository = AlunoRepository()

# Função para validar email
def validar_email(email: str) -> bool:
    """Validação básica de email"""
    return '@' in email and '.' in email


def validar_telefone(telefone: str) -> bool:
    """Validação de telefone"""
    return len(telefone.replace('(', '').replace(')', '').replace('-', '').replace(' ', '')) >= 10


def validar_cep(cep: str) -> bool:
    """Validação de CEP"""
    return len(cep.replace('-', '')) == 8


# Título principal
st.markdown("# 👨‍🎓 Controle de Alunos")
st.markdown("---")

# Criação das abas
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📝 Adicionar Aluno", "👁️ Consultar", "✏️ Editar", "🗑️ Deletar", "📊 Dashboard"]
)

# ============ ABA 1: ADICIONAR ALUNO ============
with tab1:
    st.subheader("Adicionar Novo Aluno")
    
    col1, col2 = st.columns(2)
    
    with col1:
        nome = st.text_input("Nome Completo *", placeholder="João da Silva")
        email = st.text_input("Email *", placeholder="joao@email.com")
        matricula = st.text_input("Matrícula *", placeholder="2024001")
        telefone = st.text_input("Telefone *", placeholder="(11) 99999-8888")
    
    with col2:
        data_nascimento = st.text_input("Data de Nascimento (DD/MM/AAAA) *", placeholder="15/05/2005")
        endereco = st.text_input("Endereço *", placeholder="Rua das Flores, 123")
        cidade = st.text_input("Cidade *", placeholder="São Paulo")
        estado = st.selectbox("Estado *", ["", "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", 
                                           "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", 
                                           "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"])
    
    col3, col4 = st.columns(2)
    
    with col3:
        cep = st.text_input("CEP (formato: XXXXX-XXX) *", placeholder="01234-567")
        curso = st.selectbox("Curso *", ["", "Engenharia de Software", "Análise de Sistemas", 
                                         "Administração", "Contabilidade", "Marketing", "Outro"])
    
    with col4:
        st.write("")
        st.write("")
        submitted = st.button("✅ Adicionar Aluno", use_container_width=True, key="add_aluno")
    
    if submitted:
        # Validações
        erros = []
        
        if not nome or not email or not matricula or not telefone or not data_nascimento:
            erros.append("❌ Todos os campos marcados com * são obrigatórios")
        
        if email and not validar_email(email):
            erros.append("❌ Email inválido")
        
        if telefone and not validar_telefone(telefone):
            erros.append("❌ Telefone deve ter pelo menos 10 dígitos")
        
        if cep and not validar_cep(cep):
            erros.append("❌ CEP deve ter 8 dígitos (formato: XXXXX-XXX)")
        
        if not estado or estado == "":
            erros.append("❌ Selecione um estado")
        
        if not curso or curso == "":
            erros.append("❌ Selecione um curso")
        
        if erros:
            for erro in erros:
                st.error(erro)
        else:
            try:
                novo_aluno = Aluno(
                    nome=nome,
                    email=email,
                    matricula=matricula,
                    data_nascimento=data_nascimento,
                    telefone=telefone,
                    endereco=endereco,
                    cidade=cidade,
                    estado=estado,
                    cep=cep,
                    curso=curso
                )
                
                repository.adicionar(novo_aluno)
                st.success(f"✅ Aluno '{nome}' adicionado com sucesso!")
                st.balloons()
                
            except ValueError as e:
                st.error(f"❌ Erro: {str(e)}")
            except Exception as e:
                st.error(f"❌ Erro inesperado: {str(e)}")


# ============ ABA 2: CONSULTAR ALUNOS ============
with tab2:
    st.subheader("Consultar Alunos")
    
    tipo_consulta = st.radio(
        "Tipo de Consulta",
        ["Todos os Alunos", "Por Nome", "Por Matrícula", "Por Curso"],
        horizontal=True
    )
    
    alunos = []
    
    if tipo_consulta == "Todos os Alunos":
        alunos = repository.consultar_todos()
    
    elif tipo_consulta == "Por Nome":
        nome_busca = st.text_input("Digite o nome do aluno (ou parte dele)")
        if nome_busca:
            alunos = repository.consultar_por_nome(nome_busca)
    
    elif tipo_consulta == "Por Matrícula":
        matricula_busca = st.text_input("Digite a matrícula")
        if matricula_busca:
            aluno = repository.consultar_por_matricula(matricula_busca)
            alunos = [aluno] if aluno else []
    
    elif tipo_consulta == "Por Curso":
        cursos_unicos = set()
        for aluno in repository.consultar_todos():
            cursos_unicos.add(aluno.curso)
        
        curso_selecionado = st.selectbox("Selecione o curso", [""] + sorted(list(cursos_unicos)))
        if curso_selecionado:
            alunos = repository.consultar_por_curso(curso_selecionado)
    
    # Exibição dos resultados
    if alunos:
        st.info(f"📌 Total de alunos encontrados: {len(alunos)}")
        
        # Criação de DataFrame para exibição
        dados_alunos = []
        for aluno in alunos:
            dados_alunos.append({
                "ID": aluno.id[:8] + "...",
                "Nome": aluno.nome,
                "Matrícula": aluno.matricula,
                "Email": aluno.email,
                "Curso": aluno.curso,
                "Cidade": aluno.cidade,
                "Data Inscrição": aluno.data_inscricao
            })
        
        df = pd.DataFrame(dados_alunos)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Opção de visualizar detalhes
        st.markdown("**Detalhes Completos:**")
        
        aluno_selecionado = st.selectbox(
            "Selecione um aluno para ver detalhes",
            options=alunos,
            format_func=lambda x: f"{x.nome} - {x.matricula}"
        )
        
        if aluno_selecionado:
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Nome:** {aluno_selecionado.nome}")
                st.write(f"**Email:** {aluno_selecionado.email}")
                st.write(f"**Matrícula:** {aluno_selecionado.matricula}")
                st.write(f"**Data de Nascimento:** {aluno_selecionado.data_nascimento}")
                st.write(f"**Telefone:** {aluno_selecionado.telefone}")
            
            with col2:
                st.write(f"**Endereço:** {aluno_selecionado.endereco}")
                st.write(f"**Cidade:** {aluno_selecionado.cidade}")
                st.write(f"**Estado:** {aluno_selecionado.estado}")
                st.write(f"**CEP:** {aluno_selecionado.cep}")
                st.write(f"**Curso:** {aluno_selecionado.curso}")
            
            st.write(f"**Data de Inscrição:** {aluno_selecionado.data_inscricao}")
            st.write(f"**ID:** {aluno_selecionado.id}")
    else:
        st.warning("⚠️ Nenhum aluno encontrado.")


# ============ ABA 3: EDITAR ALUNO ============
with tab3:
    st.subheader("Editar Aluno")
    
    alunos = repository.consultar_todos()
    
    if alunos:
        aluno_selecionado = st.selectbox(
            "Selecione o aluno a editar",
            options=alunos,
            format_func=lambda x: f"{x.nome} - {x.matricula}",
            key="edit_select"
        )
        
        if aluno_selecionado:
            st.info(f"Editando: **{aluno_selecionado.nome}**")
            
            col1, col2 = st.columns(2)
            
            with col1:
                nome_edit = st.text_input("Nome Completo", value=aluno_selecionado.nome)
                email_edit = st.text_input("Email", value=aluno_selecionado.email)
                matricula_edit = st.text_input("Matrícula", value=aluno_selecionado.matricula, disabled=True)
                telefone_edit = st.text_input("Telefone", value=aluno_selecionado.telefone)
            
            with col2:
                data_nasc_edit = st.text_input("Data de Nascimento", value=aluno_selecionado.data_nascimento)
                endereco_edit = st.text_input("Endereço", value=aluno_selecionado.endereco)
                cidade_edit = st.text_input("Cidade", value=aluno_selecionado.cidade)
                estado_edit = st.selectbox(
                    "Estado",
                    ["AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", 
                     "PA", "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"],
                    index=["AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG",
                           "PA", "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"].index(aluno_selecionado.estado)
                )
            
            col3, col4 = st.columns(2)
            
            with col3:
                cep_edit = st.text_input("CEP", value=aluno_selecionado.cep)
                curso_edit = st.selectbox(
                    "Curso",
                    ["Engenharia de Software", "Análise de Sistemas", "Administração", "Contabilidade", "Marketing", "Outro"],
                    index=["Engenharia de Software", "Análise de Sistemas", "Administração", "Contabilidade", "Marketing", "Outro"].index(aluno_selecionado.curso) if aluno_selecionado.curso in ["Engenharia de Software", "Análise de Sistemas", "Administração", "Contabilidade", "Marketing", "Outro"] else 5
                )
            
            with col4:
                st.write("")
                st.write("")
                btn_salvar = st.button("💾 Salvar Alterações", use_container_width=True, key="save_aluno")
            
            if btn_salvar:
                erros = []
                
                if not validar_email(email_edit):
                    erros.append("❌ Email inválido")
                if not validar_telefone(telefone_edit):
                    erros.append("❌ Telefone inválido")
                if not validar_cep(cep_edit):
                    erros.append("❌ CEP inválido")
                
                if erros:
                    for erro in erros:
                        st.error(erro)
                else:
                    aluno_atualizado = Aluno(
                        nome=nome_edit,
                        email=email_edit,
                        matricula=matricula_edit,
                        data_nascimento=data_nasc_edit,
                        telefone=telefone_edit,
                        endereco=endereco_edit,
                        cidade=cidade_edit,
                        estado=estado_edit,
                        cep=cep_edit,
                        curso=curso_edit,
                        id=aluno_selecionado.id,
                        data_inscricao=aluno_selecionado.data_inscricao
                    )
                    
                    repository.editar(aluno_selecionado.id, aluno_atualizado)
                    st.success(f"✅ Aluno '{nome_edit}' atualizado com sucesso!")
    else:
        st.warning("⚠️ Nenhum aluno cadastrado para editar.")


# ============ ABA 4: DELETAR ALUNO ============
with tab4:
    st.subheader("Deletar Aluno")
    
    alunos = repository.consultar_todos()
    
    if alunos:
        aluno_deletar = st.selectbox(
            "Selecione o aluno a deletar",
            options=alunos,
            format_func=lambda x: f"{x.nome} - {x.matricula}",
            key="delete_select"
        )
        
        st.warning(f"⚠️ Você está prestes a deletar: **{aluno_deletar.nome}** (Matrícula: {aluno_deletar.matricula})")
        st.error("Esta ação é irreversível!")
        
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            confirmar = st.checkbox("Confirmo a exclusão", key="confirm_delete")
        
        with col2:
            if confirmar:
                if st.button("🗑️ Deletar Aluno", key="delete_btn", type="secondary"):
                    if repository.deletar(aluno_deletar.id):
                        st.success(f"✅ Aluno '{aluno_deletar.nome}' foi deletado com sucesso!")
                        st.rerun()
                    else:
                        st.error("❌ Erro ao deletar aluno.")
    else:
        st.warning("⚠️ Nenhum aluno cadastrado para deletar.")


# ============ ABA 5: DASHBOARD ============
with tab5:
    st.subheader("Dashboard Estatístico")
    
    todos_alunos = repository.consultar_todos()
    total_alunos = len(todos_alunos)
    
    if total_alunos > 0:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="👥 Total de Alunos",
                value=total_alunos,
                delta=None
            )
        
        with col2:
            cursos_unicos = len(set(a.curso for a in todos_alunos))
            st.metric(
                label="📚 Total de Cursos",
                value=cursos_unicos
            )
        
        with col3:
            cidades_unicas = len(set(a.cidade for a in todos_alunos))
            st.metric(
                label="🏙️ Total de Cidades",
                value=cidades_unicas
            )
        
        with col4:
            estados_unicos = len(set(a.estado for a in todos_alunos))
            st.metric(
                label="🗺️ Total de Estados",
                value=estados_unicos
            )
        
        st.markdown("---")
        
        # Gráfico de alunos por curso
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Alunos por Curso")
            cursos = {}
            for aluno in todos_alunos:
                cursos[aluno.curso] = cursos.get(aluno.curso, 0) + 1
            
            df_cursos = pd.DataFrame(list(cursos.items()), columns=["Curso", "Quantidade"])
            st.bar_chart(df_cursos.set_index("Curso"))
        
        with col2:
            st.subheader("🏙️ Alunos por Cidade")
            cidades = {}
            for aluno in todos_alunos:
                cidades[aluno.cidade] = cidades.get(aluno.cidade, 0) + 1
            
            df_cidades = pd.DataFrame(list(cidades.items()), columns=["Cidade", "Quantidade"])
            df_cidades = df_cidades.sort_values("Quantidade", ascending=False).head(10)
            st.bar_chart(df_cidades.set_index("Cidade"))
        
        st.markdown("---")
        
        # Tabela de alunos
        st.subheader("📋 Lista Completa de Alunos")
        
        dados_tabela = []
        for aluno in todos_alunos:
            dados_tabela.append({
                "Nome": aluno.nome,
                "Matrícula": aluno.matricula,
                "Email": aluno.email,
                "Telefone": aluno.telefone,
                "Cidade": aluno.cidade,
                "Estado": aluno.estado,
                "Curso": aluno.curso,
                "Data Inscrição": aluno.data_inscricao
            })
        
        df_tabela = pd.DataFrame(dados_tabela)
        st.dataframe(df_tabela, use_container_width=True, hide_index=True)
        
    else:
        st.info("📭 Nenhum aluno cadastrado ainda. Comece adicionando um novo aluno!")


# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #888;'>
    <small>Sistema de Controle de Alunos © 2026 | Desenvolvido com Streamlit</small>
    </div>
    """,
    unsafe_allow_html=True
)
