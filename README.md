# Asset Analytics API Wrapper 🚀

Este projeto demonstra a modernização de uma ferramenta de linha de comando (CLI) legada, transformando-a em uma API RESTful robusta e escalável utilizando **FastAPI**. 

O foco principal foi criar uma camada de abstração que permite a geração de relatórios de manutenção em formatos JSON e CSV, facilitando a integração com dashboards e sistemas externos, mantendo a compatibilidade com processos de infraestrutura conteinerizada (Docker).

## 🛠️ Tecnologias Utilizadas

* **Python 3.12**: Core do desenvolvimento.
* **FastAPI**: Framework moderno para construção de APIs de alta performance.
* **Gunicorn/Uvicorn**: Servidores de produção para garantir concorrência e estabilidade.
* **Docker & Docker Compose**: Conteinerização completa da aplicação e orquestração.
* **Pandas**: Processamento e manipulação de dados para exportação em CSV.
* **Pydantic/Enums**: Validação rigorosa de dados e parâmetros de entrada.

## 🏗️ Arquitetura do Projeto

O projeto utiliza uma estrutura desacoplada para garantir a manutenibilidade:

* `main.py`: Ponto de entrada da API, gerenciamento de rotas e tarefas em segundo plano (Background Tasks).
* `src/bridge/service.py`: Camada de serviço que atua como ponte para a lógica de negócio, utilizando mocks para simular processamentos pesados de relatórios.
* `data/outputs/`: Gerenciamento inteligente de arquivos temporários com limpeza automática pós-download.

## 🚀 Como Rodar o Projeto

### Pré-requisitos
* Docker e Docker Compose instalados.

### Passo a Passo
1.  **Clone o repositório**:
    ```bash
    git clone [https://github.com/seu-usuario/nome-do-repo.git](https://github.com/seu-usuario/nome-do-repo.git)
    cd nome-do-repo
    ```

2.  **Configure as variáveis de ambiente**:
    Copie o arquivo de exemplo e ajuste se necessário (o modo Mock aceita qualquer valor):
    ```bash
    cp .env.example .env
    ```

3.  **Suba a aplicação com Docker Compose**:
    ```bash
    docker-compose up --build
    ```

4.  **Acesse a Documentação Interativa**:
    A API estará disponível em `http://localhost:8000/docs`, onde você poderá testar os endpoints diretamente pelo navegador.

## 📈 Endpoints Principais

### `POST /generate-report`
Gera relatórios analíticos baseados em filtros temporais e de cliente.
* **Parâmetros**: `start`, `end`, `client_id`, `company_keyword`, `output_format` (json/csv).
* **Destaque**: Implementação de `BackgroundTasks` para limpeza automática de arquivos no servidor após o envio da resposta ao cliente, otimizando o uso de armazenamento.

## 🛡️ Boas Práticas Implementadas

* **Segurança**: Separação de segredos via variáveis de ambiente (.env).
* **DevOps**: Dockerfile otimizado com multi-stage builds e .dockerignore.
* **Código Limpo**: Tipagem estática com Python Type Hints e tratamento de exceções com tracebacks detalhados para logs.
* **Mocking**: Abstração de dependências externas para garantir que o ambiente de desenvolvimento seja independente de serviços proprietários.

---
Desenvolvido por [Seu Nome] - Focado em soluções escaláveis de Engenharia de Dados.