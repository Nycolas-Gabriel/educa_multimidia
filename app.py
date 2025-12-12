from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
import random
import os
import sqlite3

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui_123456'

DB_NAME = "database.db"


def create_database():
    """Cria o banco e a tabela users se não existir."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def get_user(username):
    """Retorna usuário pelo username."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def insert_user(username, email, password):
    """Insere novo usuário."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
        (username, email, generate_password_hash(password))
    )
    conn.commit()
    conn.close()
    conn.close()


# Base de 15 perguntas sobre Áudio Digital
# ...existing code...
questions_bank = [
    {
        'id': 1,
        'question': 'O que caracteriza um sistema multimídia?',
        'options': [
            'Uso exclusivo de texto e imagens',
            'Integração de diferentes tipos de mídia (texto, áudio, imagem, vídeo, animação)',
            'Apenas reprodução de áudio',
            'Um tipo de hardware específico'
        ],
        'correct': 1
    },
    {
        'id': 2,
        'question': 'Qual é o objetivo básico da animação?',
        'options': [
            'Armazenar grandes volumes de dados',
            'Criar a ilusão de movimento através de imagens ou objetos ao longo do tempo',
            'Compressão de áudio',
            'Renderizar modelos 3D de forma estática'
        ],
        'correct': 1
    },
    {
        'id': 3,
        'question': 'Qual das alternativas é uma característica da animação bidimensional?',
        'options': [
            'Permite visualizar objetos de todos os ângulos em 3D',
            'Cenas são construídas por objetos gráficos simples ou compostos que se transformam quadro a quadro',
            'Requer modelagem com vértices e polígonos',
            'Necessita de processamento gráfico intensivo como padrão'
        ],
        'correct': 1
    },
    {
        'id': 4,
        'question': 'Quais são tipos comuns de animação por computador mencionados?',
        'options': [
            'Animação sonora, animação textual, animação vetorial',
            'Animação convencional assistida por computador, animação 2D, animação 3D',
            'Som, vídeo, imagem',
            'Raster, vetor, híbrido'
        ],
        'correct': 1
    },
    {
        'id': 5,
        'question': 'O que é a construção de animação quadro a quadro (frame-by-frame)?',
        'options': [
            'Interpolação automática entre modelos 3D',
            'Cada quadro é desenhado ou definido individualmente para formar a sequência animada',
            'Uso exclusivo de curvas cúbicas para trajetórias',
            'Render em tempo real de cenas complexas'
        ],
        'correct': 1
    },
    {
        'id': 6,
        'question': 'O que são morfos (morphing) em animação bidimensional?',
        'options': [
            'Interpolação entre vértices de malhas 3D',
            'Técnica de codificação de áudio',
            'Interpolações bidimensionais que transformam setores da imagem de origem nos setores do destino',
            'Método de compressão de imagens'
        ],
        'correct': 2
    },
    {
        'id': 7,
        'question': 'Na animação tridimensional, qual etapa NÃO faz parte do ciclo clássico?',
        'options': [
            'Modelagem',
            'Elaboração (renderização das imagens)',
            'Coreografia',
            'Transdução sonora'
        ],
        'correct': 3
    },
    {
        'id': 8,
        'question': 'Para que serve a coreografia em animação 3D?',
        'options': [
            'Construir texturas e materiais',
            'Interpolar trajetórias entre quadros-chave para obter movimentos suaves',
            'Converter arquivos MIDI para MP3',
            'Compactar sequências de imagens'
        ],
        'correct': 1
    },
    {
        'id': 9,
        'question': 'Qual técnica de interpolação é frequentemente usada para suavizar trajetórias em 3D?',
        'options': [
            'Interpolação linear simples',
            'Curvas cúbicas (splines)',
            'Transformada de Fourier',
            'Compressão Run-Length'
        ],
        'correct': 1
    },
    {
        'id': 10,
        'question': 'O que se entende por hierarquia de movimentos numa personagem animada?',
        'options': [
            'Lista de arquivos de áudio utilizados na cena',
            'Organização de partes do corpo onde movimentos de partes superiores influenciam as inferiores (ex: cintura → torso → braço → mão)',
            'Sequência de frames a serem renderizados',
            'Conjunto de texturas aplicadas ao modelo'
        ],
        'correct': 1
    },
    {
        'id': 11,
        'question': 'O que são metamorfoses em animação 3D?',
        'options': [
            'Técnica de animação em 2D apenas',
            'Interpolação entre os vértices de objetos diferentes, transformando um objeto em outro',
            'Um tipo de compressão de vídeo',
            'Processo de captura de movimento por sensores'
        ],
        'correct': 1
    },
    {
        'id': 12,
        'question': 'Quais são algumas aplicações típicas da animação tridimensional?',
        'options': [
            'Somente jogos educativos',
            'Publicidade, entretenimento (filmes e jogos), visualização técnica, simulações e imagens médicas',
            'Apenas maquetes virtuais e renderizações arquitetônicas',
            'Exclusivamente para GIFs e ícones animados'
        ],
        'correct': 1
    },
    {
        'id': 13,
        'question': 'Por que a animação tridimensional requer geralmente mais processamento do que 2D?',
        'options': [
            'Porque 3D usa menos polígonos',
            'Devido à necessidade de modelagem, iluminação, sombras, texturização e renderização de cenas em todos os ângulos',
            'Porque 3D não pode usar interpolação',
            'Porque 3D não permite uso de quadros-chave'
        ],
        'correct': 1
    },
    {
        'id': 14,
        'question': 'O que significa animação em tempo real e onde é mais utilizada?',
        'options': [
            'Renderizar sequências offline para cinema',
            'Animação limitada pela velocidade de processamento, usada em interfaces multimídia, simuladores e realidade virtual',
            'Conversão de vídeos para imagens estáticas',
            'Processamento exclusivo de áudio interativo'
        ],
        'correct': 1
    },
    {
        'id': 15,
        'question': 'Quais etapas básicas compõem o ciclo de produção da animação 3D?',
        'options': [
            'Gravação, mixagem, masterização',
            'Modelagem, elaboração (render), coreografia (animação) e pós-produção',
            'Captura de áudio, edição de som, exportação MIDI',
            'Digitalização, quantização, codificação'
        ],
        'correct': 1
    }
]
# ...existing code...

def get_user_by_username(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT id, username, email, password FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()

    conn.close()

    if row:
        return {
            "id": row[0],
            "username": row[1],
            "email": row[2],
            "password": row[3]  # hash
        }
    return None

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('home'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = get_user_by_username(username)

        if user and check_password_hash(user["password"], password):
            session['username'] = username
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error='Usuário ou senha incorretos!')
    
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if get_user(username):
            return render_template('register.html', error='Usuário já existe!')

        insert_user(username, email, password)

        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/home')
@login_required
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('home.html', username=session['username'])


@app.route('/logout')
@login_required
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))


@app.route('/quiz')
@login_required
def quiz():
    if 'username' not in session:
        return redirect(url_for('login'))

    selected_questions = random.sample(questions_bank, 5)
    session['quiz_questions'] = selected_questions
    session['current_question'] = 0
    session['user_answers'] = []

    return render_template(
        'quiz.html',
        question=selected_questions[0],
        question_num=1,
        total=5
    )


@app.route('/quiz/answer', methods=['POST'])
@login_required
def quiz_answer():
    if 'username' not in session:
        return redirect(url_for('login'))

    answer = int(request.form.get('answer'))
    session['user_answers'].append(answer)
    session['current_question'] += 1

    questions = session.get('quiz_questions')
    current = session.get('current_question')

    if current < 5:
        return render_template(
            'quiz.html',
            question=questions[current],
            question_num=current + 1,
            total=5
        )
    else:
        correct_count = sum(
            1 for i, q in enumerate(questions)
            if q['correct'] == session['user_answers'][i]
        )

        score = (correct_count / 5) * 100

        return render_template(
            'results.html',
            score=score,
            correct=correct_count,
            total=5,
            questions=questions,
            answers=session['user_answers']
        )
# Adicione esta rota após a rota @app.route('/home')

@app.route('/media/<media_type>')
@login_required
def media_detail(media_type):
    """Página de detalhes para cada tipo de mídia."""
    if 'username' not in session:
        return redirect(url_for('login'))
    
    media_titles = {
        'raster': 'Imagem Matricial (Raster)',
        'vector': 'Imagem Vetorial (Vector)',
        'audio': 'Áudio Digitalizado',
        'midi': 'MIDI (Musical Instrument Digital Interface)',
        'video': 'Vídeo Digital',
        'gif': 'Animação (GIF)'
    }
    
    if media_type not in media_titles:
        return redirect(url_for('home'))
    
    return render_template(
        'media_detail.html',
        media_type=media_type,
        title=media_titles[media_type],
        username=session['username']
    )


if __name__ == '__main__':
    create_database()
    app.run(host='0.0.0.0', port=5000)