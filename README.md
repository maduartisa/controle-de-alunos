# 👨‍🎓 Controle de Alunos - Sistema de CRUD

Um sistema completo de CRUD para gerenciamento de alunos com interface web moderna desenvolvida em **Streamlit** e armazenamento em **JSON**.

## 📋 Características

- ✅ **Adicionar Alunos** - Cadastro com validação de dados
- 👁️ **Consultar Alunos** - Múltiplas formas de busca (nome, matrícula, curso, todos)
- ✏️ **Editar Alunos** - Atualizar informações cadastrais
- 🗑️ **Deletar Alunos** - Remover alunos com confirmação
- 📊 **Dashboard** - Estatísticas e gráficos analíticos
- 💾 **Persistência em JSON** - Armazenamento seguro dos dados

## 🏗️ Arquitetura do Projeto

```
controle-de-alunos/
├── model/
│   ├── __init__.py
│   └── aluno.py              # Modelo da classe Aluno
├── database/
│   ├── __init__.py
│   └── aluno_repository.py   # Repositório para operações CRUD
├── data/
│   └── alunos.json           # Arquivo de armazenamento de dados
├── app.py                    # Interface Streamlit
├── requirements.txt          # Dependências do projeto
└── README.md                 # Este arquivo
```

## 📦 Atributos do Aluno

Cada aluno possui os seguintes atributos:

- **ID** - Identificador único (UUID)
- **Nome** - Nome completo do aluno
- **Email** - Endereço de email (validado)
- **Matrícula** - Número de matrícula (único)
- **Data de Nascimento** - Data no formato DD/MM/AAAA
- **Telefone** - Número de contato (validado)
- **Endereço** - Endereço completo
- **Cidade** - Cidade de residência
- **Estado** - UF de residência
- **CEP** - Código de endereçamento postal (validado)
- **Curso** - Curso em que está matriculado
- **Data de Inscrição** - Data e hora do cadastro (automática)

## 🚀 Como Usar

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Executar a Aplicação

```bash
streamlit run app.py
```

A aplicação será aberta automaticamente no navegador padrão (geralmente em `http://localhost:8501`)

### 3. Navegação

A interface possui 5 abas principais:

#### 📝 **Adicionar Aluno**
- Preencha todos os campos obrigatórios (marcados com *)
- Sistema valida:
  - Formato de email
  - Número de telefone (mínimo 10 dígitos)
  - Formato de CEP (XXXXX-XXX)
  - Unicidade de matrícula
- Clique em "Adicionar Aluno" para salvar

#### 👁️ **Consultar Alunos**
Escolha o tipo de consulta:
- **Todos os Alunos** - Lista completa
- **Por Nome** - Busca parcial no nome
- **Por Matrícula** - Busca exata
- **Por Curso** - Filtra por curso selecionado

Visualize detalhes completos ao selecionar um aluno da lista.

#### ✏️ **Editar Aluno**
- Selecione o aluno a editar
- Modifique os campos desejados
- A matrícula não pode ser alterada
- Clique em "Salvar Alterações"

#### 🗑️ **Deletar Aluno**
- Selecione o aluno a deletar
- Confirme a exclusão (ação irreversível)
- Clique em "Deletar Aluno"

#### 📊 **Dashboard**
Visualize:
- Total de alunos cadastrados
- Total de cursos
- Total de cidades
- Total de estados
- Gráfico de alunos por curso
- Gráfico de alunos por cidade (top 10)
- Lista completa de alunos

## 📁 Estrutura de Dados (JSON)

Os dados são armazenados em `data/alunos.json` no formato:

```json
[
  {
    "id": "abc123...",
    "nome": "João da Silva",
    "email": "joao@email.com",
    "matricula": "2024001",
    "data_nascimento": "15/05/2005",
    "telefone": "(11) 99999-8888",
    "endereco": "Rua das Flores, 123",
    "cidade": "São Paulo",
    "estado": "SP",
    "cep": "01234-567",
    "curso": "Engenharia de Software",
    "data_inscricao": "28/04/2026 10:30:45"
  }
]
```

## 🔧 Classes Principais

### `Aluno` (model/aluno.py)
Modelo de dados que representa um aluno com:
- Validação de campos obrigatórios
- Conversão para/de dicionário
- Geração automática de UUID e data de inscrição

### `AlunoRepository` (database/aluno_repository.py)
Repositório para operações CRUD:
- `adicionar(aluno)` - Adiciona novo aluno
- `consultar_todos()` - Retorna todos os alunos
- `consultar_por_id(id)` - Busca por ID
- `consultar_por_matricula(matricula)` - Busca por matrícula
- `consultar_por_nome(nome)` - Busca parcial por nome
- `consultar_por_curso(curso)` - Filtra por curso
- `editar(id, aluno)` - Atualiza informações
- `deletar(id)` - Remove aluno
- `total_alunos()` - Retorna quantidade total

## 🎨 Interface Moderna

- Layout responsivo e intuitivo
- 5 abas de funcionalidades bem organizadas
- Cards informativos com métricas
- Gráficos interativos com Pandas/Matplotlib
- Validação em tempo real
- Feedback visual (sucesso, erro, aviso)
- Emoji para melhor UX

## ✅ Validações Implementadas

- Email válido (contém @ e .)
- Telefone com mínimo 10 dígitos
- CEP no formato correto (XXXXX-XXX)
- Matrícula única no sistema
- Campos obrigatórios preenchidos
- Estados brasileiros predefinidos

## 💡 Exemplos de Uso

### Adicionar um novo aluno
1. Vá para a aba "Adicionar Aluno"
2. Preencha todos os campos
3. Clique em "Adicionar Aluno"
4. Veja a confirmação com animação de balões

### Buscar alunos por curso
1. Vá para a aba "Consultar"
2. Selecione "Por Curso"
3. Escolha o curso desejado
4. Visualize a lista e detalhes

### Editar informações de um aluno
1. Vá para a aba "Editar"
2. Selecione o aluno
3. Modifique os campos necessários
4. Clique em "Salvar Alterações"

## 🐛 Suporte e Troubleshooting

Se encontrar problemas:

1. **Erro de importação** - Certifique-se de instalar as dependências: `pip install -r requirements.txt`
2. **Arquivo JSON corrompido** - Delete `data/alunos.json` e o sistema criará um novo
3. **Porta 8501 em uso** - Use: `streamlit run app.py --server.port 8502`

## 📝 Licença

Projeto educacional - 2026

## 👨‍💻 Desenvolvimento

Desenvolvido com:
- **Python 3.8+**
- **Streamlit** - Interface web
- **Pandas** - Manipulação de dados
- **JSON** - Persistência de dados

---

**Versão 1.0** | Última atualização: 28/04/2026
