# MatchSpot — MVP de rede de relacionamento por check-in em locais parceiros

Este repositório contém um MVP completo em duas camadas:

- **Backend API (FastAPI + SQLModel + SQLite)**.
- **Frontend web (HTML/CSS/JS) com visual moderno, clean e responsivo**, alinhado à identidade visual da logomarca SEEN, para validar o fluxo de ponta a ponta.

## Backend — o que já está implementado

- Cadastro de usuário com perfil de dating (bio, fotos, sexualidade, preferências).
- Cadastro de estabelecimentos parceiros com localização e raio de validação.
- Geração de QR Code dinâmico (token com expiração).
- Check-in validando:
  - token QR válido e não expirado;
  - usuário dentro do raio do estabelecimento (Haversine);
  - apenas um check-in ativo por usuário/local.
- Descoberta de perfis limitada ao local do check-in ativo.
- Sistema de swipe (like/pass) e criação automática de match mútuo.
- Painel parceiro: envio de até **3 mensagens promocionais** por match/local.

## Arquitetura escolhida

- **Backend:** FastAPI + SQLModel
- **Banco:** SQLite (simples para MVP)
- **Frontend:** HTML + CSS + JavaScript modular
- **Documentação API:** Swagger em `/docs`

> Para produção: migrar para PostgreSQL, autenticação JWT robusta, filas para notificações e monitoramento.

## Estrutura

```text
app/
  main.py          # Rotas FastAPI
  database.py      # Engine e sessão
  models.py        # Modelos de domínio (SQLModel)
  schemas.py       # Contratos de request/response
  services.py      # Regras de negócio centrais
frontend/
  index.html       # Template principal SEEN
  styles.css       # Design system ligado à logomarca
  app.js           # Integração com API
requirements.txt
```

## Como executar

### 1) Backend

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Acesse a API:
- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

### 2) Frontend

Em outro terminal:

```bash
python -m http.server 5500
```

Depois abra:
- `http://127.0.0.1:5500/frontend/`

No topo da tela você pode configurar a URL da API (padrão `http://127.0.0.1:8000`).

## Fluxo recomendado para validação manual

1. Criar usuários (`POST /users`) pelo frontend.
2. Criar estabelecimento parceiro (`POST /venues`).
3. Gerar QR (`POST /venues/{venue_id}/qr-tokens`).
4. Fazer check-in (`POST /checkins/scan`) com lat/lng próximos ao local.
5. Listar descoberta local (`GET /venues/{venue_id}/discover?user_id=X`).
6. Enviar swipes (`POST /swipes`) até gerar match.
7. Parceiro enviar promoção (`POST /partner/messages`) até 3 mensagens.

## Próximos passos de produto

- Verificação anti-fraude (mock GPS, device fingerprint).
- Consentimento LGPD por finalidade (matching, marketing, analytics).
- Moderação de conteúdo e bloqueio/denúncia.
- Notificação push de match e promoções.
- Dashboard de conversão (check-in → match → resgate).
