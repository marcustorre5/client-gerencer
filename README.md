# 📇 Sistema de Cadastro e Gerenciamento de Clientes

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-4479A1?logo=mysql&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Tkinter-informational)
![Licença](https://img.shields.io/badge/Licen%C3%A7a-MIT-green)

Aplicação desktop para **cadastrar, consultar, editar e excluir clientes**, desenvolvida em **Python** com banco de dados **MySQL**. O projeto prioriza uma interface simples, validação dos dados, código organizado em camadas e fácil manutenção.

---

## 📑 Sumário

- [Funcionalidades](#-funcionalidades)
- [Tecnologias](#-tecnologias)
- [Estrutura do projeto](#-estrutura-do-projeto)
- [Arquitetura](#-arquitetura)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação e execução](#-instalação-e-execução)
- [Configuração](#-configuração)
- [Como usar](#-como-usar)
- [Regras de validação](#-regras-de-validação)
- [Modelo de dados](#-modelo-de-dados)
- [Boas práticas adotadas](#-boas-práticas-adotadas)
- [Solução de problemas](#-solução-de-problemas)
- [Melhorias futuras](#-melhorias-futuras)
- [Contribuição](#-contribuição)
- [Licença](#-licença)
- [Autor](#-autor)

---

## ✨ Funcionalidades

- **Cadastrar** clientes com nome, telefone, e-mail e endereço.
- **Consultar** a lista de clientes em uma tabela ordenada por nome.
- **Buscar** em tempo real por nome, e-mail ou telefone.
- **Editar** um cliente selecionando-o na tabela (o botão *Salvar* vira *Atualizar*).
- **Excluir** um cliente, com confirmação antes de apagar.
- **Validar** todos os campos antes de gravar no banco.
- **Padronizar** os dados: telefone no formato `(35) 99999-9999` e e-mail em minúsculas.
- **Impedir e-mails duplicados**, com mensagem amigável ao usuário.

## 🛠 Tecnologias

| Tecnologia | Uso |
|---|---|
| Python 3.10+ | Linguagem principal |
| MySQL 8.0+ | Banco de dados relacional |
| Tkinter / ttk | Interface gráfica (já incluída no Python) |
| mysql-connector-python | Conexão com o MySQL |
| python-dotenv | Leitura de configurações do arquivo `.env` |

## 📁 Estrutura do projeto

```
cadastro_clientes/
├── app.py            # Interface gráfica (Tkinter)
├── database.py       # Acesso ao banco: repositório de clientes
├── validators.py     # Validação e normalização dos dados
├── config.py         # Configurações lidas do .env
├── schema.sql        # Script de criação do banco e da tabela
├── requirements.txt  # Dependências Python
├── .env.example      # Modelo do arquivo de configuração
├── .gitignore
├── LICENSE
└── README.md
```

## 🏗 Arquitetura

O código é dividido em camadas com responsabilidades separadas:

```
┌──────────┐     ┌──────────────┐     ┌──────────────┐     ┌─────────┐
│  app.py  │ ──▶ │ validators.py │ ──▶ │ database.py  │ ──▶ │  MySQL  │
│ (tela)   │     │ (regras)     │     │ (repositório)│     │         │
└──────────┘     └──────────────┘     └──────────────┘     └─────────┘
```

- **`app.py`** cuida apenas da interface e chama as demais camadas.
- **`validators.py`** valida e normaliza os dados, sem depender de interface ou banco.
- **`database.py`** concentra todo o SQL em `ClienteRepository`.
- **`config.py`** isola as credenciais fora do código-fonte.

Essa separação permite, por exemplo, trocar o Tkinter por uma interface web (Flask, FastAPI) reaproveitando validação e banco sem alterações.

## ✅ Pré-requisitos

- [Python 3.10 ou superior](https://www.python.org/downloads/)
- [MySQL Server 8.0 ou superior](https://dev.mysql.com/downloads/mysql/) em execução
- `pip` para instalar as dependências
- No Linux, o Tkinter pode precisar ser instalado à parte:
  ```bash
  sudo apt install python3-tk
  ```

## 🚀 Instalação e execução

**1. Clone o repositório**

```bash
git clone https://github.com/seu-usuario/cadastro-clientes.git
cd cadastro-clientes
```

**2. (Recomendado) Crie um ambiente virtual**

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

**3. Instale as dependências**

```bash
pip install -r requirements.txt
```

**4. Crie o banco de dados e a tabela**

```bash
mysql -u root -p < schema.sql
```

**5. Configure as credenciais** (veja a seção [Configuração](#-configuração))

```bash
cp .env.example .env      # Windows: copy .env.example .env
```

**6. Execute a aplicação**

```bash
python app.py
```

## ⚙ Configuração

Edite o arquivo `.env` com os dados do seu MySQL:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=sua_senha
DB_NAME=cadastro_clientes
```

| Variável | Descrição | Padrão |
|---|---|---|
| `DB_HOST` | Servidor do MySQL | `localhost` |
| `DB_PORT` | Porta do MySQL | `3306` |
| `DB_USER` | Usuário do banco | `root` |
| `DB_PASSWORD` | Senha do usuário | *(vazio)* |
| `DB_NAME` | Nome do banco | `cadastro_clientes` |

> ⚠️ O arquivo `.env` contém senha e **não deve ser enviado ao GitHub**. Ele já está no `.gitignore`.

## 🖥 Como usar

1. **Cadastrar:** preencha os quatro campos e clique em **Salvar**.
2. **Consultar:** a tabela lista todos os clientes; use o campo **Buscar** para filtrar.
3. **Editar:** clique em um cliente na tabela, altere os dados e clique em **Atualizar**.
4. **Excluir:** selecione o cliente, clique em **Excluir** e confirme.
5. **Novo / Limpar:** limpa o formulário e volta ao modo de novo cadastro.

## 🔎 Regras de validação

| Campo | Regra |
|---|---|
| Nome | Entre 3 e 120 caracteres |
| Telefone | DDD + 8 ou 9 dígitos (aceita máscara; é salvo como `(35) 99999-9999`) |
| E-mail | Formato válido e único no banco; salvo em minúsculas |
| Endereço | Mínimo de 5 caracteres |

Quando há erros, todos são exibidos de uma vez em um aviso e nada é gravado.

## 🗄 Modelo de dados

Tabela `clientes`:

| Coluna | Tipo | Observações |
|---|---|---|
| `id` | `INT UNSIGNED` | Chave primária, auto incremento |
| `nome` | `VARCHAR(120)` | Obrigatório, indexado |
| `telefone` | `VARCHAR(15)` | Obrigatório |
| `email` | `VARCHAR(120)` | Obrigatório, **único** |
| `endereco` | `VARCHAR(255)` | Obrigatório |
| `criado_em` | `TIMESTAMP` | Preenchido automaticamente |
| `atualizado_em` | `TIMESTAMP` | Atualizado automaticamente a cada edição |

O banco usa `utf8mb4` e o engine `InnoDB`.

## 🧰 Boas práticas adotadas

- **Consultas parametrizadas** (`%s`) em todo o SQL, o que previne SQL Injection.
- **Transações** com `commit` e `rollback` automáticos e conexão sempre fechada.
- **Credenciais fora do código**, via variáveis de ambiente.
- **Separação em camadas** (interface, validação, persistência e configuração).
- **Tratamento de erros** com exceções próprias e mensagens claras ao usuário.
- **Type hints** e `dataclass` para representar o cliente.
- **Restrição de unicidade no banco**, além da validação na aplicação.

## 🩺 Solução de problemas

| Problema | Causa provável | Solução |
|---|---|---|
| `Access denied for user` | Usuário ou senha incorretos | Confira `DB_USER` e `DB_PASSWORD` no `.env` |
| `Can't connect to MySQL server` | MySQL parado ou host/porta errados | Inicie o serviço do MySQL e revise `DB_HOST` e `DB_PORT` |
| `Unknown database 'cadastro_clientes'` | `schema.sql` não foi executado | Rode `mysql -u root -p < schema.sql` |
| `ModuleNotFoundError: tkinter` | Tkinter não instalado (Linux) | `sudo apt install python3-tk` |
| `ModuleNotFoundError: mysql` | Dependências não instaladas | `pip install -r requirements.txt` |
| `Authentication plugin 'caching_sha2_password'...` | Versão antiga do conector | `pip install --upgrade mysql-connector-python` |

## 🗺 Melhorias futuras

- [ ] Paginação da lista de clientes
- [ ] Exportação para CSV/Excel
- [ ] Campos adicionais: CPF/CNPJ, CEP com preenchimento automático do endereço
- [ ] Testes automatizados (`pytest`) para validação e repositório
- [ ] Versão web com Flask ou FastAPI
- [ ] Empacotamento em executável (PyInstaller)

## 🤝 Contribuição

Contribuições são bem-vindas!

1. Faça um *fork* do projeto.
2. Crie uma branch: `git checkout -b feature/minha-melhoria`
3. Faça o commit: `git commit -m "feat: descrição da melhoria"`
4. Envie a branch: `git push origin feature/minha-melhoria`
5. Abra um *Pull Request*.

## 📄 Licença

Distribuído sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👤 Autor

**Marcus Torres**

Se o projeto foi útil, deixe uma ⭐ no repositório!
