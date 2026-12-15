# XMercury 3

## Sobre

### Concepção

O XMercury foi idealizado para ajudar mestres e jogadores de RPG de mesa a organizar campanhas e manter em um só lugar as informações usadas durante as sessões. Em campanhas longas, detalhes sobre personagens, habilidades, itens e acontecimentos podem acabar espalhados por anotações, documentos e diferentes plataformas. Essa fragmentação torna mais difícil encontrar informações rapidamente e acompanhar a evolução da história e dos personagens.

A ideia do projeto surgiu de uma ferramenta menor: um bot de Discord criado para realizar rolagens de dados. Com o tempo, o projeto ganhou novas necessidades de gerenciamento e passou por outras formas de organização, até chegar à proposta de uma plataforma web. O XMercury busca reunir recursos para consultar fichas e administrar informações de jogo, tendo como referência o sistema de RPG Skyfall.

A documentação inicial descreveu um conjunto amplo de funcionalidades, incluindo gerenciamento de campanhas e personagens, manutenção de elementos do jogo e automações para apoiar as sessões. Durante o desenvolvimento, percebemos que não conseguiríamos implementar tudo o que havia sido planejado dentro deste ano. Assim, ajustamos o escopo ao tempo disponível e priorizamos a construção da base da aplicação e das funcionalidades que conseguimos desenvolver, deixando claro que a versão atual representa uma parte do objetivo maior do projeto.

### Funcionalidades

\- Cadastro e listagem de personagens vinculados a uma conta de usuário.
\- Fichas de personagem com atributos, nível, pontos de vida e energia, perícias, habilidades, inventário, talentos, passivas e características defensivas, como resistências e imunidades.
\- Visualização dos recursos atuais do personagem, com indicadores para pontos de vida e energia.
\- Cadastro e listagem de campanhas para usuários autenticados.
\- Interface com imagens e elementos visuais próprios do universo XMercury.

### Como fizemos

Organizamos o projeto em aplicações Django, separando áreas como página inicial, personagens, fichas e campanhas. Os dados do jogo, incluindo personagens, perícias, habilidades, itens e campanhas, são definidos em modelos e relacionados pelo ORM do Django.

As páginas são renderizadas no servidor com templates HTML do Django. Formulários cuidam da entrada de dados, enquanto as views consultam o banco e montam as informações exibidas. O acesso ao cadastro e à listagem de personagens e campanhas exige autenticação. Os estilos, imagens e demais arquivos visuais ficam nos diretórios estáticos do projeto.

### O que utilizamos

\- **Python 3.14** e **Django 6.1** para a aplicação web.
\- **PostgreSQL** como banco de dados, acessado pelo driver `psycopg`.
\- **HTML e CSS** com templates e arquivos estáticos do Django para as páginas e a interface.
\- **Pillow** para suporte a imagens de personagens.
\- **django-markdownify** para exibição de conteúdo em Markdown.
\- **bcrypt** para trabalhar com a criptografia do banco da dados.
\- **Docker** para executar a aplicação e o banco em containers.

### Uso de I.A

Durante o desenvolvimento do projeto, usamos inteligência artificial como ferramenta de auxílio para entender o funcionamento do framework e, em pouquíssimos casos, ajuda centralizar algumas divs e estilizar algumas páginas. Entretanto, a grande maioria do código fonte foi escrito por nós.

### Como Executar

Estas instruções são para **Windows**: Você vai instalar o Python, o PostgreSQL e as bibliotecas Python usadas pelo projeto. Baixe o Python 3.14 na [página oficial para Windows](https://www.python.org/downloads/windows/). Durante a instalação, habilite a opção para adicionar o Python ao PATH. Depois, abra o PowerShell e confirme que o comando py está disponível com "py --version".

Baixe e instale o PostgreSQL pela [página oficial para Windows](https://www.postgresql.org/download/windows/). O instalador inclui o pgAdmin, que usaremos para criar o banco. Durante a instalação, anote a senha que você escolher para o usuário postgres e mantenha a porta padrão "5432".

Abra o PowerShell na pasta principal do projeto, a mesma que contém o arquivo "manage.py", e instale as bibliotecas diretamente no Python 3.14:

py -3.14 -m pip install --upgrade pip
py -3.14 -m pip install "Django>=6.1" "Pillow>=12.3.0" "psycopg[binary]>=3.3.5" django-markdownify bcrypt

Abra o pgAdmin, conecte-se ao servidor local com a senha escolhida na instalação e crie um banco chamado "**xmercury3**":

Edite o arquivo ".env" na pasta principal do projeto. Preencha com os dados do servidor local e substitua nossa senha pela senha definida na instalação do PostgreSQL:

POSTGRES_DB=xmercury3
POSTGRES_USER=postgres
POSTGRES_PASSWORD=sua_senha
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5432

Se você escolheu outra porta na instalação do PostgreSQL, use essa porta em "POSTGRES_PORT".

No PowerShell, ainda na pasta que contém "manage.py", prepare as tabelas e carregue os dados:

py -3.14 manage.py makemigrations
py -3.14 manage.py migrate
py -3.14 manage.py loaddata backup.json

Por fim, inicie o servidor:

py -3.14 manage.py runserver 127.0.0.1:2413

Abra [http://localhost:2413](http://localhost:2413/) no navegador. Para parar o servidor, volte ao PowerShell e pressione Ctrl+C.

### Curiosidades
A porta 2413 foi escolhida de propósito, pois X e M são as 24ª e 13ª letras do alfabeto, respectivamente.

![xmercury_site](assets/icons/xmercury_header.png)

