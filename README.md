# Mancala Kalah

## 1.1 Descrição do projeto

**Autora:** Nicoly Mariano Muniz de Souza

Este projeto consiste no desenvolvimento de uma versão digital do jogo de tabuleiro Mancala Kalah, utilizando Python, o framework Flask e as linguagens HTML e CSS para a construção e estilização da interface.

O objetivo do jogo é conquistar a maior quantidade de sementes em seu depósito (Kalah) ao final da partida. A aplicação permite que dois jogadores participem da mesma partida, alternando suas jogadas por meio de uma interface acessada pelo navegador.

O programa recebe a casa selecionada pelo jogador, verifica se a jogada é válida e processa a distribuição das sementes conforme as regras do Mancala Kalah. Em seguida, apresenta o tabuleiro atualizado e as informações da partida na interface. Além disso, a aplicação apresenta informações sobre o desempenho dos jogadores, incluindo estatísticas de capturas e jogadas extras.

### Principais funcionalidades

- Tabuleiro interativo para dois jogadores.
- Sorteio aleatório do jogador inicial.
- Validação das jogadas.
- Distribuição de sementes entre as casas.
- Captura de sementes conforme as regras do jogo.
- Possibilidade de jogadas extras.
- Identificação do fim da partida e do vencedor.
- Contabilização das sementes nos depósitos.
- Histórico de movimentos.
- Contador de movimentos.
- Estatísticas de capturas e jogadas extras.
- Opção de reiniciar a partida.

## 1.2 Requisitos de instalação

Para executar o projeto, são necessários:

- Python 3.14.3.
- Git instalado para clonar o repositório.
- Navegador de internet para acessar a aplicação.
- Biblioteca Flask 3.1.3, instalada por meio do arquivo `requirements.txt`.

O projeto foi desenvolvido e testado no sistema operacional Windows 10 Pro (versão 22H2).

Não é necessário instalar ferramentas externas adicionais para executar o jogo.

### Organização dos arquivos

A estrutura do projeto está organizada da seguinte forma:

```text
Mancala-Kalah-CPE-26.2/
│
├── mancala.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

**Identificação dos arquivos:**

- `mancala.py`: arquivo principal, responsável pela lógica do jogo, pelas funções e pelas rotas Flask.
- `templates/index.html`: contém a estrutura da interface do jogo.
- `static/style.css`: responsável pela estilização visual da aplicação.
- `requirements.txt`: contém as dependências necessárias para executar o projeto.
- `.gitignore`: define os arquivos e pastas que não devem ser enviados ao repositório.

## 1.3 Clonagem do repositório

Para obter o projeto, abra um terminal e execute os seguintes comandos:

```bash
git clone https://github.com/nicolymms/Mancala-Kalah-CPE-26.2.git
cd Mancala-Kalah-CPE-26.2
```

## 1.4 Instalação das dependências

**No Windows, utilizando o CMD (Prompt de Comando):**

Para criar um ambiente virtual na pasta do projeto:

```cmd
py -m venv .venv
```

Para ativar o ambiente virtual:

```cmd
.venv\Scripts\activate.bat
```

Com o ambiente virtual ativado, instale as dependências:

```cmd
python -m pip install -r requirements.txt
```

Se for no macOS/Linux, para gerar o ambiente virtual na pasta do projeto:

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Com o ambiente virtual ativado, instale as dependências:

```bash
python -m pip install -r requirements.txt
```

As bibliotecas e suas versões estão especificadas no arquivo `requirements.txt`.

## 1.5 Execução e uso

Com o ambiente virtual ativado, execute o arquivo principal do projeto:

```bash
python mancala.py
```

Após iniciar o servidor Flask, abra o navegador e acesse o seguinte endereço:

http://127.0.0.1:5000/

### Exemplo de uso

Com o acesso à aplicação, o usuário visualiza o tabuleiro inicial do Mancala Kalah, com quatro sementes em cada uma das doze casas e os dois depósitos (Kalah) vazios.

O jogador que inicia a partida é escolhido aleatoriamente pelo programa.

Durante a partida, o jogador da vez seleciona uma casa válida do seu lado do tabuleiro. O sistema recebe a escolha por meio do formulário, verifica sua validade e distribui as sementes pelas casas seguintes, respeitando as regras do jogo.

Dependendo do resultado da jogada, pode ocorrer uma captura de sementes ou uma jogada extra.

A cada movimento, o tabuleiro, o histórico e as estatísticas da partida são atualizados na interface.

Quando uma das fileiras fica vazia, a partida é encerrada, as sementes restantes são contabilizadas nos depósitos e o sistema apresenta o resultado final, indicando o vencedor ou o empate.

O usuário também pode reiniciar a partida, iniciando um novo jogo com o sorteio de um novo jogador inicial.

## 1.6 Arquivos e configurações

Não são necessários arquivos de dados externos, planilhas, chaves de API ou configurações adicionais para executar o jogo.

As dependências externas estão listadas no arquivo `requirements.txt`.

O módulo `random`, utilizado para realizar o sorteio do jogador inicial, pertence à biblioteca padrão do Python e não precisa ser instalado separadamente.

## 2. Teste de execução

**Ambiente utilizado no teste:**

- Sistema operacional: Windows 10 Pro (versão 22H2).
- Versão do Python: 3.14.3.
- Dependências: instaladas por meio do arquivo `requirements.txt`.

**Procedimento realizado:**

O repositório foi clonado em uma nova pasta, permitindo testar uma cópia obtida diretamente do GitHub. Em seguida, foi criado um novo ambiente virtual e instaladas as dependências especificadas no arquivo `requirements.txt`.

A aplicação foi iniciada pelo comando `python mancala.py` e acessada pelo navegador por meio do endereço `http://127.0.0.1:5000/`.

**Resultado do teste:**

A instalação das dependências e a inicialização da aplicação ocorreram corretamente. A página inicial e os arquivos de estilização foram carregados com sucesso. Também foram verificadas as principais funcionalidades do jogo, incluindo distribuição e captura de sementes, jogadas extras, histórico de movimentos, estatísticas e reinício da partida.

Todos os testes foram realizados com sucesso.
