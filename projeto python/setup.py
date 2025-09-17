#!/usr/bin/env python3
"""
Script de configuração inicial do projeto
"""
import os
import sys
import subprocess

def run_command(command, description):
    """Executa um comando e mostra o resultado"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Sucesso!")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Erro!")
        print(f"Erro: {e.stderr}")
        return False

def main():
    """Função principal do setup"""
    print("🚀 Configurando o Sistema de Usuários Flask...")
    
    # Verifica se o Python está instalado
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ é necessário!")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detectado!")
    
    # Cria ambiente virtual
    if not os.path.exists('venv'):
        if not run_command('python -m venv venv', 'Criando ambiente virtual'):
            sys.exit(1)
    else:
        print("✅ Ambiente virtual já existe!")
    
    # Ativa ambiente virtual e instala dependências
    if os.name == 'nt':  # Windows
        activate_cmd = 'venv\\Scripts\\activate'
        pip_cmd = 'venv\\Scripts\\pip'
    else:  # Linux/Mac
        activate_cmd = 'source venv/bin/activate'
        pip_cmd = 'venv/bin/pip'
    
    # Instala dependências
    if not run_command(f'{pip_cmd} install -r requirements.txt', 'Instalando dependências'):
        sys.exit(1)
    
    # Cria arquivo .env se não existir
    if not os.path.exists('.env'):
        if os.path.exists('env.example'):
            run_command('copy env.example .env' if os.name == 'nt' else 'cp env.example .env', 'Criando arquivo .env')
        else:
            print("⚠️  Arquivo env.example não encontrado!")
    else:
        print("✅ Arquivo .env já existe!")
    
    print("\n🎉 Configuração concluída com sucesso!")
    print("\n📋 Próximos passos:")
    print("1. Ative o ambiente virtual:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Execute a aplicação:")
    print("   python app.py")
    print("3. Acesse: http://localhost:5000")
    print("\n💡 Dica: Edite o arquivo .env para personalizar as configurações!")

if __name__ == '__main__':
    main()
