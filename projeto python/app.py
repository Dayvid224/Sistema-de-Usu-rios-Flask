from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
from config import config

# Inicialização da aplicação Flask
app = Flask(__name__)

# Carrega configuração baseada no ambiente
config_name = os.environ.get('FLASK_ENV', 'development')
app.config.from_object(config[config_name])

# Configuração do banco de dados
DATABASE = app.config['DATABASE_URL']

def init_db():
    """Inicializa o banco de dados e cria a tabela de usuários"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Criação da tabela usuarios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Cria uma conexão com o banco de dados"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Permite acessar colunas por nome
    return conn

@app.route('/')
def index():
    """Página inicial - Lista todos os usuários"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Busca todos os usuários ordenados por nome
    cursor.execute('SELECT id, nome, email FROM usuarios ORDER BY nome')
    usuarios = cursor.fetchall()
    
    conn.close()
    return render_template('index.html', usuarios=usuarios)

@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():
    """Página para cadastro de novo usuário"""
    if request.method == 'POST':
        nome = request.form['nome'].strip()
        email = request.form['email'].strip()
        senha = request.form['senha']
        
        # Validação dos campos obrigatórios
        if not nome or not email or not senha:
            flash('Todos os campos são obrigatórios!', 'danger')
            return render_template('cadastrar.html')
        
        # Validação básica de email
        if '@' not in email or '.' not in email:
            flash('Por favor, insira um email válido!', 'danger')
            return render_template('cadastrar.html')
        
        # Validação de senha
        if len(senha) < 6:
            flash('A senha deve ter pelo menos 6 caracteres!', 'danger')
            return render_template('cadastrar.html')
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Verifica se o email já existe
            cursor.execute('SELECT id FROM usuarios WHERE email = ?', (email,))
            if cursor.fetchone():
                flash('Este email já está cadastrado!', 'danger')
                conn.close()
                return render_template('cadastrar.html')
            
            # Hash da senha para segurança
            senha_hash = generate_password_hash(senha)
            
            # Insere o novo usuário
            cursor.execute('INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)',
                         (nome, email, senha_hash))
            
            conn.commit()
            conn.close()
            
            flash('Usuário cadastrado com sucesso!', 'success')
            return redirect(url_for('index'))
            
        except Exception as e:
            flash(f'Erro ao cadastrar usuário: {str(e)}', 'danger')
            conn.close()
            return render_template('cadastrar.html')
    
    return render_template('cadastrar.html')

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    """Página para edição de usuário existente"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if request.method == 'POST':
        nome = request.form['nome'].strip()
        email = request.form['email'].strip()
        senha = request.form['senha']
        
        # Validação dos campos obrigatórios
        if not nome or not email:
            flash('Nome e email são obrigatórios!', 'danger')
            conn.close()
            return render_template('editar.html', usuario={'id': id, 'nome': nome, 'email': email})
        
        # Validação básica de email
        if '@' not in email or '.' not in email:
            flash('Por favor, insira um email válido!', 'danger')
            conn.close()
            return render_template('editar.html', usuario={'id': id, 'nome': nome, 'email': email})
        
        try:
            # Verifica se o email já existe para outro usuário
            cursor.execute('SELECT id FROM usuarios WHERE email = ? AND id != ?', (email, id))
            if cursor.fetchone():
                flash('Este email já está sendo usado por outro usuário!', 'danger')
                conn.close()
                return render_template('editar.html', usuario={'id': id, 'nome': nome, 'email': email})
            
            # Se uma nova senha foi fornecida, valida e atualiza
            if senha:
                if len(senha) < 6:
                    flash('A senha deve ter pelo menos 6 caracteres!', 'danger')
                    conn.close()
                    return render_template('editar.html', usuario={'id': id, 'nome': nome, 'email': email})
                
                senha_hash = generate_password_hash(senha)
                cursor.execute('UPDATE usuarios SET nome = ?, email = ?, senha = ? WHERE id = ?',
                             (nome, email, senha_hash, id))
            else:
                # Atualiza apenas nome e email se não houver nova senha
                cursor.execute('UPDATE usuarios SET nome = ?, email = ? WHERE id = ?',
                             (nome, email, id))
            
            conn.commit()
            conn.close()
            
            flash('Usuário atualizado com sucesso!', 'success')
            return redirect(url_for('index'))
            
        except Exception as e:
            flash(f'Erro ao atualizar usuário: {str(e)}', 'danger')
            conn.close()
            return render_template('editar.html', usuario={'id': id, 'nome': nome, 'email': email})
    
    # Busca o usuário para edição
    cursor.execute('SELECT id, nome, email FROM usuarios WHERE id = ?', (id,))
    usuario = cursor.fetchone()
    
    if not usuario:
        flash('Usuário não encontrado!', 'danger')
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('editar.html', usuario=usuario)

@app.route('/excluir/<int:id>')
def excluir(id):
    """Exclui um usuário"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Verifica se o usuário existe
        cursor.execute('SELECT id FROM usuarios WHERE id = ?', (id,))
        if not cursor.fetchone():
            flash('Usuário não encontrado!', 'danger')
            conn.close()
            return redirect(url_for('index'))
        
        # Exclui o usuário
        cursor.execute('DELETE FROM usuarios WHERE id = ?', (id,))
        conn.commit()
        conn.close()
        
        flash('Usuário excluído com sucesso!', 'success')
        
    except Exception as e:
        flash(f'Erro ao excluir usuário: {str(e)}', 'danger')
    
    return redirect(url_for('index'))

@app.route('/visualizar/<int:id>')
def visualizar(id):
    """Visualiza detalhes de um usuário (sem mostrar a senha)"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, nome, email FROM usuarios WHERE id = ?', (id,))
    usuario = cursor.fetchone()
    
    if not usuario:
        flash('Usuário não encontrado!', 'danger')
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('visualizar.html', usuario=usuario)

if __name__ == '__main__':
    # Inicializa o banco de dados antes de executar a aplicação
    init_db()
    print("Banco de dados inicializado com sucesso!")
    
    # Configurações do servidor
    host = app.config['HOST']
    port = app.config['PORT']
    debug = app.config['FLASK_DEBUG']
    
    print(f"Acesse: http://{host}:{port}")
    
    # Executa a aplicação
    app.run(debug=debug, host=host, port=port) 