# ⚽ Projeto Futebol - wsBackend (Fábrica 26.1)

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-316192?style=for-the-badge&logo=postgresql)

Um sistema backend robusto desenvolvido para gerenciar buscas e históricos de dados de futebol. Construído com as tecnologias mais recentes do mercado, o projeto foca em performance, segurança e persistência de dados em um banco relacional.

## 🚀 Funcionalidades Principais

* **Busca de Dados Esportivos:** Integração e processamento de informações de times e partidas.
* **Histórico de Buscas:** Registro persistente das consultas realizadas, salvas diretamente no banco de dados.
* **Autenticação de Usuários:** Rotas protegidas (como `/historico/`) que exigem login administrativo.
* **Painel Administrativo:** Gerenciamento completo de models e usuários nativo do Django.

## 🛠️ Arquitetura e Tecnologias

* **Linguagem:** Python 3.11+
* **Framework Web:** Django 6.0.3
* **Banco de Dados:** PostgreSQL 15 (Driver: `psycopg2-binary`)
* **Requisições:** `requests` e `urllib3`

---

## ⚙️ Como rodar o projeto localmente

Siga os passos abaixo para executar o projeto na sua máquina:

### 1. Pré-requisitos
* Python 3.11 ou superior instalado.
* PostgreSQL (e pgAdmin) instalados rodando na porta padrão (`5432`).
* Um banco de dados criado no pgAdmin chamado `futebol_db`.

### 2. Instalação e Ambiente Virtual
Clone o repositório e entre na pasta:
```bash
git clone [https://github.com/lucaserod/wsBackend-Fabrica26.1.git](https://github.com/lucaserod/wsBackend-Fabrica26.1.git)
cd wsBackend-Fabrica26.1