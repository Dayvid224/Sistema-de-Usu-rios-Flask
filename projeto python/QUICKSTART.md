# 🚀 Quick Start - Sistema de Usuários Flask

## ⚡ Instalação Rápida

### Opção 1: Script Automático (Recomendado)
```bash
python setup.py
```

### Opção 2: Manual
```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/sistema-usuarios-flask.git
cd sistema-usuarios-flask

# 2. Crie ambiente virtual
python -m venv venv

# 3. Ative o ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Instale dependências
pip install -r requirements.txt

# 5. Configure variáveis (opcional)
cp env.example .env

# 6. Execute a aplicação
python app.py
```

## 🌐 Acesse
Abra seu navegador em: `http://localhost:5000`

## 📱 Funcionalidades
- ✅ Cadastrar usuários
- ✅ Listar usuários
- ✅ Editar usuários
- ✅ Excluir usuários
- ✅ Interface responsiva
- ✅ Validação de dados

## 🔧 Configuração
Edite o arquivo `.env` para personalizar:
- `SECRET_KEY`: Chave secreta da aplicação
- `HOST`: Host do servidor (padrão: 0.0.0.0)
- `PORT`: Porta do servidor (padrão: 5000)
- `DATABASE_URL`: Caminho do banco de dados

## 🆘 Problemas?
1. Verifique se o Python 3.7+ está instalado
2. Certifique-se de que o ambiente virtual está ativado
3. Execute `pip install -r requirements.txt`
4. Verifique se a porta 5000 está livre

## 📚 Documentação Completa
Veja o arquivo `README.md` para documentação detalhada.
