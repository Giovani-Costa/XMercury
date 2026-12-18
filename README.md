# XMercury3
## 1.0.0
### Cadastro e Autenticação de Usuários
Sistema de contas com registro de novos usuários informando nome de usuário, nome e senha, além de login e logout com controle de sessão e armazenamento de senhas utilizando `bcrypt`. O cabeçalho exibe o usuário autenticado e todas as áreas de personagens e campanhas exigem login ativo.

### Página Inicial e Painel de Navegação
Tela inicial em `/home/` (com redirecionamento automático a partir da rota raiz) reunindo atalhos para Minhas Campanhas, Nova Campanha, Buscar Campanha, Novo Personagem, Meus Personagens e acesso ao painel administrativo para superusuários. A página também renderiza dinamicamente este Update Log em HTML.

### Listagem, Edição e Exclusão de Personagens
Exibição dos personagens cadastrados em formato de cards visuais com imagem ou apelido e acesso direto à ficha. O usuário proprietário pode editar as informações narrativas ou excluir seus próprios personagens diretamente pela listagem.

### Criação Guiada de Personagens em 7 Etapas
Formulário progressivo em sete etapas com barra de progresso para cadastrar novos personagens: informações narrativas (nome, apelido, legado, classe, trilha, herança e melancolia), pontos e recursos (catarse, PE, HP, tipo de HP entre pontos ou cargas de vida, redução de dano, bônus de proficiência, pontos de sombra, limite de volume e saldo), proteção e bônus dos seis atributos (Força, Destreza, Constituição, Inteligência, Sabedoria e Carisma), upload de imagem e token, seleção de passivas, seleção de talentos e definição de resistências, vulnerabilidades e imunidades.

### Ficha de Personagem
Visualização completa da ficha com acesso restrito ao usuário proprietário ou superusuário, reunindo painel de identidade, imagem do personagem, proteção e bônus dos seis atributos, saldo (`T$`), bônus de proficiência, redução de dano, pontos de catarse, melancolia, passivas e talentos com suporte a formatação em Markdown.

### Indicadores Visuais de Vida, Ênfase e Sombra
Velocímetros gráficos em SVG na ficha do personagem para representar a proporção atual e total de Pontos de Vida (HP) e Pontos de Ênfase (PE), acompanhados de marcadores visuais preenchidos e vazios para os Pontos de Sombra.

### Perícias com Cálculo Automático e Tooltips
Listagem das perícias do sistema na ficha com indicador visual de treinamento, cálculo automático do maior bônus entre os atributos associados à perícia e tooltip com descrição formatada em Markdown.

### Inventário e Controle de Volume
Tabela de inventário na ficha apresentando cada item com volume, preço (`T$`), quantidade e descrição em tooltip com Markdown, além do acompanhamento do volume atual em relação ao limite de carga do personagem, atualizado automaticamente ao adicionar novos itens.

### Habilidades (Skills) e Modificadores
Exibição das habilidades vinculadas ao personagem com ícone correspondente ao tipo de execução (Ação, Ação Bônus, Ação Livre, Reação, Modificador ou Ultimate), custo, descritores, alcance, alvo, duração, gatilho, carga, ataque, acerto, efeito, erro, especial e modificadores associados.

### Criação, Listagem, Edição e Exclusão de Campanhas
Gerenciamento das campanhas das quais o usuário participa, permitindo criar novas campanhas com nome e descrição e atribuindo automaticamente o criador como mestre. Mestres também podem editar os dados e excluir suas campanhas pela listagem.

### Busca e Entrada em Campanhas
Pesquisa de campanhas por nome ou descrição, indicando se o usuário já participa de cada resultado ou oferecendo a opção de ingressar escolhendo um de seus personagens que ainda não esteja vinculado à campanha.

### Visualização da Campanha e Painel da Party
Página dedicada da campanha exibindo nome, descrição, banner (quando cadastrado) e a tabela da *party* com os tokens dos personagens participantes (com link direto para a ficha dos personagens do usuário logado), barras visuais de HP e PE atual/total, nível, redução de dano e saldo.

### Administração do Sistema de Jogo
Painel administrativo do Django integrado ao banco PostgreSQL para cadastro e manutenção de descritores, condições, modificadores, perícias, passivas, talentos, itens, habilidades (*skills*), personagens, inventários, perícias e habilidades por personagem, campanhas e vínculos de participação.
