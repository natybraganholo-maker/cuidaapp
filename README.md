# 🩺 CuidaApp

Plataforma web para gestão de cuidados de idosos — construída com Flask e SQLite.

## O problema

Cuidadores informais no Brasil não têm nenhuma ferramenta integrada. Checklist em papel, medicações anotadas no celular, diário de saúde inexistente. O CuidaApp une tudo em uma interface web acessível de qualquer dispositivo.

## Funcionalidades

- Cadastro e login com senha criptografada (hash bcrypt)
- Checklist diário com progresso visual
- Cadastro de remédios com horários
- Diário de saúde (humor, apetite, mobilidade, sono, dor)
- Dashboard com gráfico de humor semanal
- Banco de dados SQLite local

## Como rodar localmente

```bash
git clone https://github.com/natybraganholo-maker/cuidaapp.git
cd cuidaapp
pip install -r requirements.txt
python app.py
```

Acesse: **http://localhost:5000**

## Estrutura do projeto

```
cuidaapp/
├── app.py              # Factory da aplicação Flask
├── banco.py            # SQLite — init, queries helpers
├── requirements.txt    # Dependências
├── rotas/
│   ├── auth.py         # Login, cadastro, logout
│   ├── dashboard.py    # Página principal
│   ├── checklist.py    # Checklist diário
│   ├── remedios.py     # CRUD de remédios
│   └── diario.py       # Diário de saúde
├── templates/
│   ├── base.html       # Layout base com navbar
│   ├── login.html
│   ├── cadastro.html
│   ├── dashboard.html
│   ├── checklist.html
│   ├── remedios.html
│   └── diario.html
└── static/
    ├── css/style.css
    └── js/app.js
```

## Conceitos praticados

| Conceito | Onde aparece |
|---|---|
| Flask app factory | `app.py` |
| Blueprints | `rotas/*.py` |
| Rotas GET e POST | Todos os blueprints |
| Templates Jinja2 | `templates/*.html` |
| SQLite com Python | `banco.py` |
| Hashing de senha | `rotas/auth.py` |
| Sessões Flask | Login/logout |
| Flash messages | Feedback ao usuário |
| Decoradores | `@login_obrigatorio` |
| SQL (SELECT, INSERT, UPDATE) | `banco.py` e rotas |

## Série de projetos

| # | Projeto | Conceito central |
|---|---|---|
| 1 | CuidaCheck | Lógica básica, arquivos |
| 2 | MedLembrete | JSON, loops, tempo real |
| 3 | DiárioDoIdoso | pandas, CSV, análise |
| 4 | CuidaScore | Funções puras, pytest |
| **5** | **CuidaApp** | **Flask, SQLite, web** |
