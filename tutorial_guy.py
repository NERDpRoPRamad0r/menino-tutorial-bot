import discord
from discord.ext import commands, tasks
from discord.ui import View, Button, Select
intents = discord.Intents.default()
intents.message_content = True
tutorial_guy = commands.Bot(command_prefix='/', intents=intents)

texto_branco3 = "`/hunt`"
texto_branco4 = "`/adventure`"
texto_branco5 = "`/shop`"
texto_branco6 = "`/epic shop list`"
texto_branco7 = "`/open`"
texto_branco8 = "`/buy`"
texto_branco9 = "`/epic shop buy`"
texto_branco10 = "`/open [caixa]`"
texto_branco11 = "`/buy [item]`"
texto_branco12 = "`/heal`"
texto_branco13 = "`/dungeon`"
texto_branco14 = "`/fish`"
texto_branco15 = "`/craft`"
texto_branco16 = "`/sell`"
texto_branco17 = "`/sell [item]`"
texto_branco18_5 = "`/recipes`"
texto_branco18 = "`/recipes [basic, advanced, tryhard, items, cook]`"
texto_branco19 = "`/profile`"
texto_branco20 = "`/inventory`"
texto_branco21 = "`/life`"
texto_branco22 = "`/coins`"
texto_branco23 = "`/achivements`"
texto_branco24 = "`/achivements dungeons`"
texto_branco25 = "`/achivements events`"
texto_branco26 = "`/achivements misc`"
texto_branco27 = "`/achivements multiplayer`"
texto_branco28 = "`/achivements working`"
texto_branco29 = "`/achivements summary`"
texto_branco30 = "`/ajuda [lugar ou bot[exemplo: templo das pedras]]`"
texto_branco31 = "`/artifacts`"
texto_branco32 = "`/bank`"
texto_branco33 = "`/cook`"
texto_branco34 = "`/cook [item]`"
texto_branco35 = "`/ajuda`"

texto_branco = "`/ir ao templo`"
texto_branco2 = "`/entrar no templo`"
templo = "`senha`"
templo1 = "`uma senha`"
templo2 = "quero uma senha`"
templo3 = "`me dá uma senha`"
templo4 = "`pedro a pedra cara ou coroa`"
templo5 = "`pedro a pedra gire a moeda`"
templo6 = "`olá`"
templo7 = "`tchau`"
templo8 = "`/ir no corredor do meio`"
templo9 = "`/voltar para a sala principal`"

comando_poluiçao = "`/ir_na_arena_de_lixo`"
comando_poluiçao1 = "`/aceitar_na_arena_de_lixo`"
comando_poluiçao2 = "`/reciclar`"
comando_poluiçao3 = "`/economizar_agua`"
comando_poluiçao4 = "`/economizar_energia`"
comando_poluiçao5 = "`/nao_usar_carro`"
matar_golems = "/matar_golems``"

@tasks.loop(seconds=5) 
async def aviso_ajuda():
    ID_DO_CANAL = 1480626455070249077

    canal = tutorial_guy.get_channel(ID_DO_CANAL)
    
    if canal is None:
        try:
            canal = await tutorial_guy.fetch_channel(ID_DO_CANAL)
        except Exception as e:
            print(f"Erro ao encontrar o canal: {e}")
            return
    
    if canal:
        await canal.send(f"Olá gente! Se caso você precisa de ajuda, digite {texto_branco35} para saber os comandos daquele termo!")
p1 = (
    f'--- Comando {texto_branco3} e {texto_branco4} ---\n'
    f'tem um comando chamado {texto_branco3}, que você vai caçar monstros de RPG que vivem nas selvas de Nerdtopia e até as vezes na propria Nerdtopia! Para ganhar XP e moedas! E porque tem criaturas em Nertopia? porque os nerds governadores nao os expulsa? Já que pode ter acidentes por causa desses Monstros, e a resposta é simples! porque nerds amam caçar monstros de RPG! E você é um nerd, certo? Até eu sou um Nerd. Já o comando {texto_branco4} é tipo o /hunt, mas só um pouco mais arriscado e dá um pouco a mais de moeda e XP, conserteza é muito pouco! Eu não to suando! COM CERTEZA NÃO! há, e cuidado, se você perder a luta, você vai perder um nivel! :)\n\n'
    
)

p1_5 = (
    f'--- Comando {texto_branco5}, {texto_branco6}, {texto_branco7}, {texto_branco8} e {texto_branco9} ---\n'
    f'na loja (que é acessivel com {texto_branco5}) possui um montão de itens de, claro, RPG!! Como que os nerds gostam! esses itens incluem espadas e armaduras, ate caixas que quando compradas, você pode abri-las com o comando {texto_branco10}. E continuando com o {texto_branco5}, possui varios itens, que você pode compra-las com moedas digitando {texto_branco11}, já o comando {texto_branco6} você vai para a loja épica! se pode comprar essas coisas digitando {texto_branco9}!\n\n'
    f'--- Comando {texto_branco12} e comando {texto_branco13} ---\n'
    f'se caso você comprar a chave da dungeon e digitar {texto_branco13}, você vai ir pra dungeon e abri-la! Mais claro que você precisa de um amigo nerd para conseguir entrar, há, e antes que você vai lá, na dungeon, digita {texto_branco12}, se caso você tiver uma poçao de vida. Assim você recupera muita a vida! ;)'
)

p2 = (
    f'--- Comando {texto_branco14}, comando {texto_branco15}, comando {texto_branco16} e o commando {texto_branco18_5} ---\n'
    f'meio que quando você usa o comando {texto_branco14} meio que surgi, peixes na sua mão? Não sei como surgi, MAS SURGI! É um comando exelente se caso você quiser peixes, podem surgir peixes normais, peixes dourados e etc! Já o comando {texto_branco15} faz você craftar armaduras ou espadas! Claro que você presisa substituir sua espada antiga para usar a nova espada. Pra vender digite {texto_branco17} e para saber os itens que dá para craftar, no caso as receitas, digite {texto_branco18}, e se caso você quiser ver uma lista de receitas especifica\n\n'
    f'--- Comando {texto_branco19}, comando {texto_branco20}, comando {texto_branco21} e comando {texto_branco22} ---\n'
    f'o comando {texto_branco19} monstra tudo de você, ou quase tudo, mas mostra bastante! como a quantidade de vida, moedas, moedas épicas e ataque que você tem, os seus equipamentos(sua espada, sua armadura e seu cavalo) e seu rank mundial, mas se você só quer ver um desses negocios(não sei por que), você pode digitar {texto_branco22}, só para ver só suas moedas(nao sei pra que) e {texto_branco21}, para só ve sua vida(repito, eu não sei pra que), há, e você presisa ser doador do bot original para usar esses os comandos {texto_branco21} e {texto_branco22}(NÃO SEI PRA QUE VOCÊ PRESISA SER DOADOOOOOOOOOR!!!!!). Já se você digitar {texto_branco20}, vai aparecer os itens que você coletou, exemplo: wooden logs, EPIC logs, normie fishs, life potions, etc :>\n\n'
    
)

p2_5 = (
    f'--- os comandos {texto_branco23} ---\n'
    f'os comandos {texto_branco23}, sao comandos que você ve suas conquistas daquele topico, esses são: {texto_branco24}, que você vê só conquistas que você consegue nas dungeons, {texto_branco25}, que você vê só conquistas que você consegue nos eventos, {texto_branco26}, que você vê só conquistas gerais que você provalvelmente vai ganhar no dia a dia, {texto_branco27}, que você vê só conquistas que você só consegue com alguém(meio que as conquistas das dungeons você presisa de alguém para ganhar-los mas tudo bem), {texto_branco28}, que você só vê conquistas de trabalho, ou seja você presisa TRABALHAR PARA GANHAR KKKKKK(entenderam? trabalhar, conquistas trabalho....... presiso parar de fazer piada), e se caso você quer ver todas as conquistas que você conquistou, digite {texto_branco29}, assim você vê: as conquistas de progresso, as conquistas da dungeon, conquistas de trabalho, conquistas de multiplayer, conquistas dos eventos e conquistas de misc :0\n\n'
)


p3 = (
    f'--- comandos {texto_branco31}, {texto_branco32} e {texto_branco33} ---\n'
    f'lembra que eu tinha falado sobre o banco e as receitas, eu vou falar denovo sobre elas, no caso pra ver sua conta do banco, digite {texto_branco32}, e para cozinhar as comidas das receitas, digite {texto_branco34}, agora vamos falar de um assunto que importa, no caso, você pode conseguir artefatos, para ver quais artefatos estao disponiveis, digite {texto_branco31} :-)\n\n'
    f'claro que existem muito mais comandoque eu acabei nao citando, pois provalvemnte seria muito spoiler, entao se caso precisar de ajuda para algum outro comando que eu nao citei, É SÓ CLICAR NA PASTA QUE ESTÁ EM BAIXO E ESCOLHER A CATEGORIA! Mas não recomendo sê tentar buscar uma categoria que nao é a basico, sendo novato e não sabendo do que tem naquela categoria, pois pode ser SPOILER, há e outra coisa, se caso tiver um {texto_branco35}  que eu não respondi, significa que eu não sei como vou dar uma resposta então...SE VIRA\n\n'
)

templo_das_pedras = (
    f'--- Comando {texto_branco} e comando {texto_branco2} ---\n'
    f'o commando {texto_branco} faz você ir até o templo das pedras, um templo misterioso totalmente feito de pedras! E o comando {texto_branco2} faz você entrar nesse templo! será que existe uma pedra falante chamada Pedro? KKKK É ZUEIRA, perai, É zueira?\n\n'
)


templo_das_pedras1 = (
    f'comando {templo}, {templo1}, {templo2} e {templo3}'
    f'esses comandos fazem exatamente a mesma coisa, mas escritas de forma diferentes, PORQUE? Pergunta pro criador desse server, pois eu nao faço a minima ideia do porque ele fez assim. Mas resumindo: você pede para o PEDRO a pedra uma senha.........e ele o PEDRO a pedra gera uma senha.........E uma senha bem aleatoria......CLARO!!!!!'
    f'comando {templo4}, comando {templo5}, comando {templo6} e comando {templo7}'
    f'os comandos {templo4} e {templo5} sao a mesma coisa, você pede pro PEDRO a pedra girar uma moeda, e ele gira! como ele gira se ele nem tem mãos? não sei.... já o comando {templo6}, você dá um olá pra ele e o comando {templo7} você dá um tchau pra ele!'
)

templo_das_pedras2 = (
    f'comando {templo8} e comando {templo9}'
    f'o comando {templo8} faz você ir no corredor do meio do templo... JURA?! E esse corredor muito importante do templo, com uma tumba de pedra misteriosa. E sê caso você quiser voltar? É só digitar {templo9} e você volta para a sala principal... JURA?! esses são todos os comandos do templo entao falou'
)

revelação = (
    "oxe, porque tá continuando?"
)

templo_das_pedras3 = (
    "já acabou, não continua"
)
revelação2 = (
    "para! É serio! Estou ficando irritado!"
)


templo_das_pedras4 = (
    "PARAAAAAA"
)
aviso = (
    '🚫 AVISO:' \
    ' nunca repita sempre a mesma fala todo santa hora pro PEDRO a pedra,' \
    ' não nos responsabilizamos por suas perdas'
)

poluiçao = (
    f'comando {comando_poluiçao} e comando {comando_poluiçao1}'
    f'o comando {comando_poluiçao} serve para você ir na arena de lixo(lembrando que esse comando só funciona quando a o robo está ligado)! E o comando {comando_poluiçao1} serve para aceitar a luta contra o robô que voce irá encontrar indo na arena de lixo, a oerigem daquele robõ é desconhecida, mas existem supocições.... Quais supocições? Não sei, não pesquisei kkkkk não sei porque estou rindo kkkkkk'
    f'comando {comando_poluiçao2}, comando {comando_poluiçao3}, comando {comando_poluiçao4} e comando {comando_poluiçao5}'
    f'todos esses comando que foram citados lá em cima fazem a mesma coisa: diminuir a poluição e a vida do robô, a unica coisa diferente entre esses comandos é o quando de vida e poluição eles tiram, tanto que o comando {comando_poluiçao3} é o que menos faz efeito e o comando {comando_poluiçao5} é o que mais faz efeito.'
    f'comando {matar_golems}'
    f'antes de ir para a arena de lixo e lutar contra o robô-da-poluição-3000, ESTEJA AVISADO! Lá posssui varias maquinas que pegam o ácido do subsolo e fazem golems ácidos repetivamente! Então pral utar contra eles, usa o comando {matar_golems} pra matar um deles, se não matar os golems, eles vão aumentar a poluição, e sê a poluição aumentar muito, você perde, e você não quert perder, certo? Então usa esse comando(o {matar_golems}) pra matar um deles'
)

class MenuCategorias(Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Guia Básico", description="Comandos iniciais", emoji="🏠", value="basico"),
            discord.SelectOption(label="Guia do Templo", description="Segredos do templo", emoji="🗿", value="templo"),
            discord.SelectOption(label="Guia da Arena", description="guia pra enfrentar o ROBÔ-DA-POLUIÇÃO", emoji="🤢", value="arena_lixo") # Vírgula corrigida aqui
        ]
        super().__init__(placeholder="Escolha uma área para ver detalhes...", options=options)

    async def callback(self, interaction: discord.Interaction):
        if self.values[0] == "basico":
            self.view.paginas_atuais = self.view.paginas_basico
            self.view.titulo_base = "❓ AJUDA - BÁSICO"
            self.view.cor = discord.Color.blue()
        elif self.values[0] == "templo":
            self.view.paginas_atuais = self.view.paginas_templo
            self.view.titulo_base = "🗿 AJUDA - TEMPLO"
            self.view.cor = discord.Color.dark_gray()
        elif self.values[0] == "arena_lixo":
            self.view.paginas_atuais = self.view.paginas_lixo
            self.view.titulo_base = "🤢 AJUDA - ARENA DE LIXO"
            self.view.cor = discord.Color.green()
        
        self.view.pagina_atual = 0 # Reseta a página ao trocar de categoria
        embed = discord.Embed(
            title=f"{self.view.titulo_base} (1/{len(self.view.paginas_atuais)})",
            description=self.view.paginas_atuais[0],
            color=self.view.cor
        )
        await interaction.response.edit_message(embed=embed, view=self.view)

# --- Classe da View (Botões + Menu) ---
class AjudaView(View):
    def __init__(self, paginas_basico, paginas_templo, paginas_lixo): # Adicionado paginas_lixo aqui
        super().__init__(timeout=60)
        self.paginas_basico = paginas_basico
        self.paginas_templo = paginas_templo
        self.paginas_lixo = paginas_lixo
        self.paginas_atuais = paginas_basico
        self.pagina_atual = 0
        self.titulo_base = "❓ AJUDA - BÁSICO"
        self.cor = discord.Color.blue()
        self.add_item(MenuCategorias())

    @discord.ui.button(label='◀--', style=discord.ButtonStyle.blurple)
    async def anterior(self, interaction: discord.Interaction, button: Button):
        if self.pagina_atual > 0:
            self.pagina_atual -= 1
            embed = discord.Embed(
                title=f"{self.titulo_base} ({self.pagina_atual+1}/{len(self.paginas_atuais)})",
                description=self.paginas_atuais[self.pagina_atual],
                color=self.cor
            )
            await interaction.response.edit_message(embed=embed, view=self)
        else:
            await interaction.response.send_message("Você já está no início!", ephemeral=True)

    @discord.ui.button(label='--▶', style=discord.ButtonStyle.blurple)
    async def proximo(self, interaction: discord.Interaction, button: Button):
        if self.pagina_atual < len(self.paginas_atuais) - 1:
            self.pagina_atual += 1
            embed = discord.Embed(
                title=f"{self.titulo_base} ({self.pagina_atual+1}/{len(self.paginas_atuais)})",
                description=self.paginas_atuais[self.pagina_atual],
                color=self.cor
            )
            await interaction.response.edit_message(embed=embed, view=self)
        else:
            await interaction.response.send_message("Você já está no fim!", ephemeral=True)

# --- Comando /ajuda Único ---
@tutorial_guy.command()
async def ajuda(ctx, *, categoria: str = None):
    paginas_basico = [p1, p1_5, p2, p2_5, p3]
    paginas_templo = [templo_das_pedras, templo_das_pedras1, templo_das_pedras2, revelação, templo_das_pedras3, revelação2, templo_das_pedras4, aviso]
    paginas_lixo = [poluiçao]

    # Criando a view primeiro para poder modificar as propriedades
    view = AjudaView(paginas_basico, paginas_templo, paginas_lixo)

    if categoria:
        cat = categoria.lower()
        if cat == "templo das pedras":
            view.paginas_atuais = paginas_templo
            view.titulo_base = "🗿 AJUDA - TEMPLO"
            view.cor = discord.Color.dark_gray()
        elif cat == "arena de lixo":
            view.paginas_atuais = paginas_lixo
            view.titulo_base = "🤢 AJUDA - ARENA DE LIXO"
            view.cor = discord.Color.green()

    embed = discord.Embed(
        title=f"{view.titulo_base} (1/{len(view.paginas_atuais)})",
        description=view.paginas_atuais[0],
        color=view.cor
    )
    await ctx.send(embed=embed, view=view)

@tutorial_guy.event
async def on_ready():
    print(f'Tutorial Guy online como {tutorial_guy.user}')
    

tutorial_guy.run('')
