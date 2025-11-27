# 🍽️ Ver-o-Prato API

API desenvolvida em **FastAPI** para gerenciamento de pratos e usuários.

---

## 📋 Pré-requisitos

- Python 3.8+
- Git
- pip (gerenciador de pacotes Python)

---

## 🚀 Como começar

### 1. Acessar o repositório

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/veroprato-api.git

# Entre na pasta do projeto
cd veroprato-api

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual (Linux/Mac)
source venv/bin/activate

# Ativar ambiente virtual (Windows)
venv\Scripts\activate

# Instalar todas as dependências do projeto
pip install -r requirements.txt

# Rodar com Uvicorn (desenvolvimento)
uvicorn Main:app --reload

# Ou rodar com FastAPI CLI
fastapi dev main.py

👉 A API estará disponível em: http://localhost:8000

# 📚 Documentação da API
Swagger UI → http://localhost:8000/docs

Redoc → http://localhost:8000/redoc

#💻 Comandos úteis para desenvolvimento
#Git - Boas práticas de commit

# Ver status das alterações
git status

# Adicionar todos os arquivos modificados
git add .

# Fazer commit seguindo Conventional Commits
git commit -m "feat: adiciona autenticação JWT"

# Ou commit com descrição detalhada
git commit -m "feat(usuarios): implementa CRUD de usuários

- Adiciona model User
- Cria endpoints GET, POST, PUT, DELETE
- Implementa validação com Pydantic"

# Fazer push para o repositório
git push origin main

#Tipos de commit (Conventional Commits)
git commit -m "feat: nova funcionalidade"
git commit -m "fix: correção de bug"
git commit -m "docs: documentação"
git commit -m "style: formatação de código"
git commit -m "refactor: refatoração"
git commit -m "test: testes"
git commit -m "chore: tarefas de configuração"

#Gerenciamento de branches
# Criar nova branch
git checkout -b feat/nova-funcionalidade

# Listar branches
git branch

# Mudar de branch
git checkout main

# Atualizar branch local
git pull origin main


#🛠️ Comandos para rodar a API
#Desenvolvimento com auto-reload

uvicorn Main:app --reload --host 0.0.0.0 --port 8000
#Produção
uvicorn Main:app --host 0.0.0.0 --port 8000

#Com FastAPI CLI
fastapi dev Main.py
#Verificar se está funcionando
curl http://localhost:8000/

#📦 Estrutura do projeto
veroprato-api/
├── Main.py                 # Aplicação principal
├── requirements.txt        # Dependências do projeto
├── app/
│   ├── Routes/             # Rotas da API
│   ├── Schemas/            # Modelos Pydantic
│   └── Controllers/        # Lógica de negócio
└── Data/
    └── database.py         # Configuração do banco

# 🔧 Dependências principais
As principais dependências listadas no requirements.txt são:

fastapi → Framework da API

uvicorn → Servidor ASGI

sqlalchemy → ORM para banco de dados

pydantic → Validação de dados

python-jose → Autenticação JWT

passlib → Hash de senhas

bcrypt → Criptografia

#❌ Solução de problemas
#Erro de dependências

# Se houver erro de versão, force a reinstalação
pip install -r requirements.txt --force-reinstall

# Ou atualize o pip primeiro
pip install --upgrade pip

#Erro de porta ocupada
# Use outra porta
uvicorn Main:app --reload --port 8001

# Ou encontre e mate o processo usando a porta
lsof -ti:8000 | xargs kill

#📝 Exemplo de uso
# 1. Clone o repositório
git clone https://github.com/seu-usuario/veroprato-api.git
cd veroprato-api

# 2. Configure o ambiente
python -m venv venv
source venv/bin/activate

# 3. Instale dependências
pip install -r requirements.txt

# 4. Execute a API
uvicorn Main:app --reload

# 5. Acesse a documentação
# http://localhost:8000/docs

# 🤝 Contribuindo

# Faça fork do projeto

# Crie uma branch para sua feature
git checkout -b feat/nova-feature

#Commit suas changes
git commit -m 'feat: nova feature'

#Push para a branch
git push origin feat/nova-feature

#Abra um Pull Reques

Quer que eu adicione também **badges de status** (Python, FastAPI, GitHub Actions) no topo do README para deixar com cara de projeto profissional?
```
