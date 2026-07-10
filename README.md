# Meu Diário

Aplicação desktop de diário pessoal desenvolvida em Python, utilizando Tkinter para a interface gráfica e SQLite3 para armazenamento e gerenciamento dos dados.

Este projeto foi desenvolvido como um exercício prático para aplicar conhecimentos em banco de dados SQLite3, incluindo criação de tabelas, inserção, consulta e manipulação de registros.

A interface gráfica (front-end) foi gerada com auxílio de inteligência artificial, sendo utilizada como ferramenta de apoio durante o desenvolvimento. O foco principal do projeto foi a implementação da lógica da aplicação e a integração com o banco de dados.

## Funcionalidades

* Criar registros de diário.
* Armazenar data, humor, título e conteúdo.
* Listar registros existentes.
* Pesquisar registros por título.
* Pesquisar registros por ID.
* Visualizar registros salvos.

## Tecnologias

* Python 3
* Tkinter
* SQLite3

## Estrutura do projeto

```text
q-diario/
│
├── menu.py
├── banco_de_dados.py
├── dados_diario.db
└── README.md
```

## Descrição dos arquivos

### menu.py

Arquivo principal da aplicação.

Responsável por:

* inicialização da interface;
* gerenciamento das telas;
* interação com o usuário;
* comunicação com as funções do banco de dados.

### banco_de_dados.py

Módulo responsável pelo gerenciamento do SQLite3.

Responsável por:

* conexão com o banco;
* criação da tabela;
* inserção de registros;
* consultas de dados.

### dados_diario.db

Banco de dados SQLite gerado automaticamente pela aplicação.

## Execução

Requisitos:

* Python 3 instalado.

Executar:

```bash
python menu.py
```

## Banco de dados

A aplicação utiliza a tabela `paginas` com os seguintes campos:

| Campo    | Tipo    | Descrição           |
| -------- | ------- | ------------------- |
| id       | INTEGER | Identificador único |
| data     | STRING  | Data do registro    |
| titulo   | STRING  | Título da página    |
| humor    | STRING  | Humor informado     |
| conteudo | STRING  | Conteúdo do diário  |

## Objetivo do projeto

O objetivo principal foi praticar conceitos de SQLite3 aplicados a uma aplicação real, trabalhando com persistência de dados e integração entre banco de dados e uma interface gráfica.

A interface foi desenvolvida com suporte de inteligência artificial para auxiliar na criação do front-end, enquanto a estrutura e funcionamento do banco de dados foram utilizados como foco de estudo.

## Melhorias futuras

* Edição de registros.
* Exclusão de registros.
* Sistema de autenticação.
* Melhorias na interface.
* Pesquisa avançada.
* Exportação de dados.

## Autor

Projeto desenvolvido para estudo e aprimoramento de conhecimentos em Python e SQLite3.
