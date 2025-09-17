# Sistema de Cadastro de Usuários com Flask

Um sistema completo de gerenciamento de usuários desenvolvido em Python com Flask, incluindo banco de dados SQLite e interface moderna com Bootstrap 5.

## 🚀 Funcionalidades

- **CRUD Completo**: Criar, Listar, Editar e Excluir usuários
- **Validação de Dados**: Campos obrigatórios e validação de email
- **Segurança**: Senhas criptografadas com hash
- **Interface Moderna**: Design responsivo com Bootstrap 5
- **Banco SQLite**: Armazenamento local de dados
- **Mensagens Flash**: Feedback visual para o usuário

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.7+
- **Framework**: Flask 2.3.3
- **Banco de Dados**: SQLite3
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Ícones**: Bootstrap Icons
- **Segurança**: Werkzeug (hash de senhas)

## 📋 Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

## 🔧 Instalação e Configuração

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/sistema-usuarios-flask.git
cd sistema-usuarios-flask
```

### 2. Crie um ambiente virtual (recomendado)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente (opcional)
```bash
# Copie o arquivo de exemplo
cp env.example .env

# Edite o arquivo .env com suas configurações
# Especialmente importante: altere a SECRET_KEY
```

### 5. Execute a aplicação
```bash
python app.py
```

### 6. Acesse no navegador
Abra seu navegador e acesse: `http://localhost:5000`

## 📁 Estrutura do Projeto

```
sistema-usuarios-flask/
├── app.py                 # Aplicação principal Flask
├── requirements.txt       # Dependências Python
├── README.md             # Este arquivo
├── LICENSE               # Licença MIT
├── .gitignore           # Arquivos ignorados pelo Git
├── env.example          # Exemplo de variáveis de ambiente
├── usuarios.db          # Banco de dados SQLite (criado automaticamente)
├── static/              # Arquivos estáticos
│   └── bootstrap/       # Bootstrap 5.3.7
│       └── bootstrap-5.3.7-dist/
│           ├── css/     # Arquivos CSS do Bootstrap
│           └── js/      # Arquivos JavaScript do Bootstrap
└── templates/           # Templates HTML
    ├── base.html        # Template base com Bootstrap
    ├── index.html       # Página inicial (lista de usuários)
    ├── cadastrar.html   # Formulário de cadastro
    ├── editar.html      # Formulário de edição
    └── visualizar.html  # Visualização de usuário
```

## 🗄️ Estrutura do Banco de Dados

A tabela `usuarios` é criada automaticamente com os seguintes campos:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | INTEGER | Chave primária, auto incremento |
| `nome` | TEXT | Nome completo do usuário |
| `email` | TEXT | Email único do usuário |
| `senha` | TEXT | Hash da senha (criptografada) |

## 🎯 Como Usar

### Página Inicial
- Visualize todos os usuários cadastrados
- Acesse estatísticas do sistema
- Navegue para outras funcionalidades

### Cadastrar Usuário
1. Clique em "Cadastrar Novo Usuário"
2. Preencha nome, email e senha
3. Confirme a senha
4. Clique em "Cadastrar Usuário"

### Editar Usuário
1. Na lista de usuários, clique no ícone de editar (lápis)
2. Modifique os campos desejados
3. A senha é opcional (deixe em branco para manter)
4. Clique em "Atualizar Usuário"

### Excluir Usuário
1. Na lista de usuários, clique no ícone de excluir (lixeira)
2. Confirme a exclusão na janela de confirmação

### Visualizar Usuário
1. Na lista de usuários, clique no ícone de visualizar (olho)
2. Veja todos os detalhes do usuário
3. Acesse ações rápidas (editar, excluir)

## 🔒 Segurança

- **Senhas**: Todas as senhas são criptografadas usando hash bcrypt
- **Validação**: Campos obrigatórios e validação de email
- **SQL Injection**: Protegido contra injeção SQL usando parâmetros
- **XSS**: Protegido contra ataques XSS com escape automático do Flask

## 🎨 Design e Interface

- **Bootstrap 5**: Framework CSS moderno e responsivo
- **Cores Suaves**: Paleta de cores agradável e profissional
- **Ícones**: Bootstrap Icons para melhor experiência visual
- **Responsivo**: Funciona perfeitamente em dispositivos móveis
- **Animações**: Transições suaves e efeitos hover

## 🚨 Tratamento de Erros

- **Validação de Formulários**: Mensagens claras para campos inválidos
- **Email Duplicado**: Verificação de email único
- **Senha Fraca**: Validação de força da senha
- **Flash Messages**: Feedback visual para todas as operações

## 🔧 Personalização

### Alterar Cores
Edite as variáveis CSS no arquivo `templates/base.html`:

```css
:root {
    --primary-color: #6c5ce7;      /* Cor principal */
    --secondary-color: #a29bfe;    /* Cor secundária */
    --success-color: #00b894;      /* Cor de sucesso */
    --danger-color: #e17055;       /* Cor de perigo */
    /* ... outras cores ... */
}
```

### Adicionar Novos Campos
1. Modifique a função `init_db()` em `app.py`
2. Atualize os templates HTML
3. Modifique as rotas de cadastro e edição

## 📱 Recursos Responsivos

- **Mobile First**: Design otimizado para dispositivos móveis
- **Grid System**: Layout adaptativo com Bootstrap
- **Touch Friendly**: Botões e elementos otimizados para toque
- **Breakpoints**: Adaptação automática para diferentes tamanhos de tela

## 🧪 Testando o Sistema

1. **Cadastre alguns usuários** para testar a funcionalidade
2. **Teste a edição** modificando nomes e emails
3. **Verifique a exclusão** com confirmação
4. **Teste a responsividade** redimensionando a janela do navegador

## 🐛 Solução de Problemas

### Erro: "No module named 'flask'"
```bash
pip install -r requirements.txt
```

### Erro: "Port already in use"
```bash
# Altere a porta no arquivo app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Banco de dados não criado
- Verifique se o Python tem permissão de escrita na pasta
- Execute `python app.py` novamente

## 📈 Próximos Passos

- [ ] Sistema de login e autenticação
- [ ] Upload de fotos de perfil
- [ ] Histórico de alterações
- [ ] Exportação de dados (CSV, PDF)
- [ ] API REST para integração
- [ ] Logs de auditoria
- [ ] Backup automático do banco

## 🚀 Deploy no GitHub

### Como fazer o deploy:

1. **Crie um repositório no GitHub**
   - Acesse [github.com](https://github.com) e crie um novo repositório
   - Nome sugerido: `sistema-usuarios-flask`

2. **Configure o repositório local**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Sistema de Usuários Flask"
   git branch -M main
   git remote add origin https://github.com/seu-usuario/sistema-usuarios-flask.git
   git push -u origin main
   ```

3. **Para futuras atualizações**
   ```bash
   git add .
   git commit -m "Descrição da mudança"
   git push origin main
   ```

### Badges para o README (opcional):
Adicione estes badges no topo do seu README:

```markdown
![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.7-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
```

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

Desenvolvido como projeto de exemplo para demonstração de funcionalidades Flask.

## 📞 Suporte

Se encontrar algum problema ou tiver dúvidas:

1. Verifique se seguiu todos os passos de instalação
2. Consulte a documentação do Flask
3. Abra uma issue no repositório

---

