



# Rocketbot Telescope
  
Módulo para Rocketbot Telescope  

*Read this in other languages: [English](Manual_Telescope.md), [Português](Manual_Telescope.pr.md), [Español](Manual_Telescope.es.md)*
  
![banner](imgs/Banner_Telescope.jpg)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  



## Como usar este módulo

Para usar este módulo você deve:

1. Criar projeto
2. Gere o modelo
   1. Pegue um ponto de referência.
   2. Selecione os dados que deseja extrair.
   3. Salve o modelo.
   4. Carregue e processe um arquivo.
   5. Verifique os dados extraídos.
3. Salve o token gerado para o modelo
4. Crie um arquivo chamado telescope.ini contendo:
   [USER]
   user = aaaa@rocketbot.cl
   password = robot1111
   server = http://11.11.1.111/


## Descrição do comando

### Login Telescope
  
Comando para conectar a Telescope
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Adicionar a URL do servidor para se conectar|||
|Usuário|Adicionar um usuário para conceder|my_user@rocketbot.com|
|Usuário|Adicionar uma senha para se conectar|*******|
|URL do servidor|Adicionar a URL do servidor para se conectar| https://hubble.myrb.io|
|Caminho para o arquivo .ini|Selecione o arquivo .ini para conectar|C:/Users/User/Desktop/arquivo.ini|
|Atribuir resultado a variável|Nome da variável onde será atribuído o resultado da execução do comando.|result|
|Timeout opcional (segundos)|Tempo limite opcional para cada solicitacao em segundos. Vazio usa os valores padrao.|segundos|

### Carregar documento
  
Carregar documento para obter texto
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Selecione o arquivo|Selecione o documento para carregar para obter o texto|C:/Users/User/Desktop/documento.jpg|
|Token de Template|Token de Template no Telescope|RCKU2GKCUP4XB5VW|
|Atribuir a variável|Variável onde o texto obtido será armazenado|var|
|Timeout opcional (segundos)|Tempo limite opcional para cada solicitacao em segundos. Vazio usa os valores padrao.|segundos|

### Carregar documentos
  
Envie vários documentos para extrair o texto.
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Selecione a pasta|Selecione a pasta onde estão localizados os documentos a serem carregados|C:/Users/User/Desktop/pasta|
|Template ID|ID de Template no Telescope|RCKU2GKCUP4XB5VW|
|Atribuir à variável|Variável onde o conteúdo dos documentos será armazenado|var|
|Timeout opcional (segundos)|Tempo limite opcional para cada solicitacao em segundos. Vazio usa os valores padrao.|segundos|

### Consultar estado do resultado
  
Retorna o status de um resultado
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Token de resultado|Token de resultado de um processo de extração de texto|4YLXHLLD4IXM621P|
|Atribuir a variável|Variável onde o resultado da consulta será armazenado|var|
|Timeout opcional (segundos)|Tempo limite opcional para cada solicitacao em segundos. Vazio usa os valores padrao.|segundos|

### Obter resultado
  
Obter informação de um resultado
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Token de resultado|Token de resultado de um processo de extração de texto|RCKU2GKCUP4XB5VW|
|Atribuir resultado a variável|Variável onde o resultado será armazenado||
|Timeout opcional (segundos)|Tempo limite opcional para cada solicitacao em segundos. Vazio usa os valores padrao.|segundos|
