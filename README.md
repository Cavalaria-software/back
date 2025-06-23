# Documentação do Backend do Sistema Cavalaria

## **1. Introdução**

Este documento apresenta a arquitetura e as diretrizes para a implantação e execução do módulo de *backend* do **Sistema Cavalaria**. Desenvolvido com foco em escalabilidade, segurança e manutenibilidade, o *backend* atua como o núcleo central de processamento de dados e lógica de negócios, fornecendo uma *Application Programming Interface* (API) RESTful para comunicação com o *frontend* e outros serviços.

## **2. Visão Geral do Sistema Cavalaria**

O **Sistema Cavalaria** é uma plataforma abrangente para a gestão de haras. Seu *backend* é responsável pela gestão de informações críticas, incluindo, mas não se limitando a:

*   **Gerenciamento de Dados:** Persistência e recuperação de entidades como animais, registros de saúde, planos de treinamento, eventos agendados e transações financeiras.
*   **Exposição de API RESTful:** Implementação de *endpoints* que permitem a manipulação de recursos através de operações HTTP padrão (GET, POST, PUT, DELETE).
*   **Autenticação e Autorização:** Controle de acesso baseado em perfis de usuário (Gestor, Veterinário, Treinador) utilizando *JSON Web Tokens* (JWT) para garantir a segurança e a integridade dos dados.
*   **Suporte Multiempresa:** Arquitetura projetada para segregar dados de múltiplas empresas, assegurando a privacidade e a independência operacional de cada entidade.
*   **Geração de Relatórios:** Capacidade de compilar e exportar dados em formatos estruturados, como relatórios PDF, para análise e documentação.

## **3. Tecnologias Empregadas**

A seleção das tecnologias foi pautada na robustez, desempenho e na vasta comunidade de suporte, características essenciais para o desenvolvimento de sistemas complexos:

*   **Linguagem de Programação:** Python 3.x
*   **Framework Web:** Django 5.2
*   **Framework para API:** Django REST Framework
*   **Sistema Gerenciador de Banco de Dados (SGBD):** MySQL
*   **Autenticação:** `djangorestframework-simplejwt`
*   **Documentação de API:** `drf-spectacular` (geração de especificações OpenAPI/Swagger UI)
*   **Geração de PDF:** `reportlab`
*   **Filtragem de Dados:** `django-filter`
*   **Driver MySQL para Python:** `PyMySQL`

## **4. Procedimentos para Implantação e Execução**

Para replicar o ambiente de desenvolvimento e executar o *backend* do **Sistema Cavalaria** localmente, siga as instruções detalhadas abaixo:

### **4.1. Pré-requisitos de Software**

Certifique-se de que os seguintes componentes estejam instalados em seu ambiente operacional:

*   **Python 3.x:** Disponível para download em [python.org](https://www.python.org/).
*   **MySQL Server:** Um servidor MySQL em execução é mandatório. Pode ser uma instância local (via XAMPP, MAMP, Docker) ou remota. É crucial ter acesso às credenciais de conexão (usuário, senha, *host*, porta).

### **4.2. Etapas de Configuração e Execução**

1.  **Clonagem do Repositório:**
    Inicie o processo clonando o repositório do projeto para o seu ambiente local. Utilize um terminal ou *prompt* de comando:

    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd <NOME_DA_PASTA_DO_REPOSITORIO>
    ```

2.  **Criação de Ambiente Virtual:**
    Recomenda-se fortemente a criação de um ambiente virtual para isolar as dependências do projeto, prevenindo conflitos com outras instalações Python no sistema.

    ```bash
    python -m venv venv
    ```

3.  **Ativação do Ambiente Virtual:**
    Após a criação, ative o ambiente virtual conforme o seu sistema operacional:

    *   **Microsoft Windows:**
        ```bash
        .\venv\Scripts\activate
        ```
    *   **macOS / Linux:**
        ```bash
        source venv/bin/activate
        ```

4.  **Instalação de Dependências:**
    Com o ambiente virtual ativo, instale todas as bibliotecas Python listadas no arquivo `requirements.txt`:

    ```bash
    pip install -r requirements.txt
    ```

5.  **Configuração do Banco de Dados:**
    Edite o arquivo `MultipleFiles/settings.py` (ou `config/settings.py`, dependendo da estrutura do projeto) e localize a seção `DATABASES`. Atualize os parâmetros de conexão para corresponderem às configurações do seu servidor MySQL:

    ```python
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': 'cavalaria',  # Nome do banco de dados a ser criado
            'USER': 'root',       # Usuário do MySQL
            'PASSWORD': 'Cavalaria@2025', # Senha do MySQL
            'HOST': 'localhost',  # Endereço do servidor MySQL
            'PORT': '3306',       # Porta do servidor MySQL
        }
    }
    ```
    **Nota:** Antes de prosseguir, crie um banco de dados vazio com o nome especificado em `NAME` (ex: `cavalaria`) no seu servidor MySQL.

6.  **Execução das Migrações do Banco de Dados:**
    Aplique as migrações do Django para criar as tabelas e a estrutura do banco de dados:

    ```bash
    python manage.py migrate
    ```

7.  **Criação de Superusuário:**
    Crie uma conta de superusuário para acesso ao painel administrativo do Django:

    ```bash
    python manage.py createsuperuser
    ```
    Forneça as informações solicitadas (email, nome, senha).

8.  **Inicialização do Servidor de Desenvolvimento:**
    Inicie o servidor de desenvolvimento do Django:

    ```bash
    python manage.py runserver
    ```
    O servidor estará acessível, por padrão, em `http://127.0.0.1:8000/`.

## **5. Acesso e Interação com o Backend**

*   **Painel Administrativo do Django:**
    Acesse `http://127.0.0.1:8000/admin/` e autentique-se com as credenciais do superusuário para gerenciar os dados do **Sistema Cavalaria** através de uma interface web.

*   **Documentação da API (Swagger UI):**
    A especificação OpenAPI da API pode ser explorada interativamente em `http://127.0.0.1:8000/api/docs/swagger/`. Esta interface permite visualizar todos os *endpoints*, seus métodos, parâmetros e modelos de dados, além de possibilitar a execução de requisições de teste.

*   **Endpoints da API:**
    Os *endpoints* da API são prefixados por `http://127.0.0.1:8000/api/`. Exemplos incluem:
    *   `http://127.0.0.1:8000/api/accounts/users/` (Gestão de usuários)
    *   `http://127.0.0.1:8000/api/cadastro/animais/` (Gestão de animais)

## **6. Estrutura Modular do Projeto**

O projeto adota uma estrutura modular, organizada em "apps" Django, cada um encapsulando funcionalidades específicas do **Sistema Cavalaria**:

*   `accounts/`: Módulo de gerenciamento de usuários, autenticação e perfis.
*   `empresas/`: Módulo para a funcionalidade multiempresa.
*   `cadastro/`: Módulo dedicado ao registro e gestão de animais.
*   `agenda/`: Módulo para o sistema de agendamento de eventos.
*   `saude/`: Módulo para o registro e consulta do histórico de saúde dos animais.
*   `catalogo/`: Módulo para a visualização consolidada de animais.
*   `financas/`: Módulo para o controle de transações financeiras e categorias.
*   `perfil_cavalo/`: Módulo para a exibição detalhada do perfil individual de um animal.
*   `relatorios/`: Módulo para a geração de documentos e relatórios.
*   `treino/`: Módulo para a gestão de planos e sessões de treinamento.
*   `config/`: Módulo de configurações globais do projeto Django (settings, URLs principais).

## **7. Considerações Finais**

Com o ´backend´ do Sistema Cavalaria configurado e em execução, o ambiente estará pronto para a integração com o frontend . É crucial lembrar que o frontend do Sistema Cavalaria reside em um repositório separado e deve ser clonado e executado independentemente para que a aplicação completa funcione. Em caso de dúvidas ou dificuldades durante o processo de implantação, rntrar em contato.

---
