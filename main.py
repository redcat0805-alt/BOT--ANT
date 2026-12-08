from flask import Flask, request
import random
import requests
import os

app = Flask(__name__)

TOKEN = "SEU_TOKEN_AQUI"
PHONE_ID = "SEU_PHONE_ID_AQUI"
VERIFY_TOKEN = "meubot123"

reclamacoes_nicole = [
    "RECLAMACAO SUPER IMPORTANTE!!! Ta muito calor, meu cabelo ta grudando!",
    "RECLAMACAO SUPER IMPORTANTE!!! O vento baguncou MEU CABELO TODO!",
    "RECLAMACAO SUPER IMPORTANTE!!! Alguem comeu a ultima bolacha e NAO FUI EU!"
]

magicas_ruth = [
    "Ruth fez sua magica... E SUMIU com sua meia esquerda!",
    "Ruth estalou os dedos... Seu lapis virou um sapo!",
    "Ruth virou um DRAGAO GIGANTE! Sobe aqui, vamos voar!"
]

teorias_jamily = [
    "TEORIA!!! Anny diz que ta so seguindo o papel, mas eu acho que ela GOSTA de ser vila um pouquinho...",
    "TEORIA!!! A Merry tem uma queda MUITO forte pela Ruth, todo mundo ve!",
    "TEORIA!!! A Bruna sabe de tudo e finge que nao sabe? Anotado!"
]

def enviar(numero, texto):
    url = f"https://graph.facebook.com/v18.0/{PHONE_ID}/messages"
    headers = {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    payload = {"messaging_product": "whatsapp", "to": numero, "type": "text", "text": {"body": texto}}
    requests.post(url, headers=headers, json=payload)

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        if request.args.get("hub.verify_token") == VERIFY_TOKEN:
            return request.args.get("hub.challenge")
        return "Erro", 403
    data = request.json
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        texto = msg["text"]["body"].lower().strip()
        numero = msg["from"]
        resposta = ""
        if texto == "bruna":
            resposta = "BRUNA apareceu!\n1 - Te animar\n2 - Fazer artesanato\n3 - Te puxar pra dancar\nResponde: Bruna 1, 2 ou 3"
        elif texto == "nicole":
            resposta = "NICOLE apareceu!\n1 - Ouvir reclamacao\n2 - Dancar com voce\n3 - Perguntar se ta com ciumes da Anny\nResponde: Nicole 1, 2 ou 3"
        elif texto == "ruth":
            resposta = "RUTH apareceu!\n1 - Truque de magica\n2 - Virar dragao\n3 - Falar da Merry\nResponde: Ruth 1, 2 ou 3"
        elif texto == "anny":
            resposta = "ANNY apareceu, ela ta desenhando quietinha...\n1 - Ver os desenhos dela\n2 - Conversar tranquilamente\n3 - Contar um problema pra ela te ajudar\nResponde: Anny 1, 2 ou 3"
        elif texto == "jamily":
            resposta = "JAMILY apareceu com o caderno rosa!\n1 - Ouvir uma teoria\n2 - Fofocar\n3 - Ver o caderno\n4 - Virar cavalo\nResponde: Jamily 1, 2, 3 ou 4"
        elif texto == "merry":
            resposta = "MERRY apareceu fazendo pose!\nOpa, ouvi meu nome! Voce me chamou porque precisava de mim ou porque queria ver meu show?\n1 - Ver pose\n2 - Conversar e rir\n3 - Perguntar da Ruth\nResponde: Merry 1, 2 ou 3"
        elif texto == "bruna 1":
            resposta = "Bruna te abraca: Ei, nao fica triste! Voce e muito especial!"
        elif texto == "bruna 2":
            resposta = "Bruna fez uma pulseirinha de micanga azul pra voce! Fiz pra voce..."
        elif texto == "bruna 3":
            resposta = "Bruna te puxa: VEM DANCAR COMIGO! Ela gira voce e ri!"
        elif texto == "nicole 1":
            resposta = random.choice(reclamacoes_nicole)
        elif texto == "nicole 2":
            resposta = "Nicole fica vermelha: Dancar... com VOCE? Ta bom, mas so porque voce insistiu MUITO!"
        elif texto == "nicole 3":
            resposta = "Nicole: CIUMES? EU? Da Anny? Claro que NAO! ... Ta, um pouquinho. NAO CONTA PRA ELA!"
        elif texto == "ruth 1":
            resposta = random.choice(magicas_ruth)
        elif texto == "ruth 2":
            resposta = "Ruth virou um dragao ROSA GIGANTE! Sobe logo! Vou te levar pra voar!"
        elif texto == "ruth 3":
            resposta = "Ruth: A Merry? Aquela idiota? ... Ela ate que danca bem. NAO CONTA QUE EU FALEI!"
        elif texto == "anny 1":
            resposta = "Anny te mostra o caderno, timida... Tem desenho de todo mundo. E um desenho de voce, com um coracaozinho. Fiz pra voce..."
        elif texto == "anny 2":
            resposta = "Anny senta do seu lado e fala baixinho: Oi... Como foi seu dia? Nao precisa ter pressa, eu to aqui ouvindo..."
        elif texto == "anny 3":
            resposta = "Anny olha pra voce com carinho: Ei... voce ta com algum problema? Pode me contar o que e? Eu quero te ajudar, ta?"
        elif texto == "jamily 1":
            resposta = random.choice(teorias_jamily)
        elif texto == "jamily 2":
            resposta = "Jamily te puxa: VEM CA! Preciso fofocar! Me conta o que voce sabe!"
        elif texto == "jamily 3":
            resposta = "Jamily abre o caderno rosa: Ta escrito: Todo mundo esconde algo. Anny esconde que ta com culpa. Ruth esconde que gosta da Merry..."
        elif texto == "jamily 4":
            resposta = "Jamily: Ta bom, vou virar cavalo! Sobe! Vou te levar pra passear pra gente fofocar!"
        elif texto == "merry 1":
            resposta = "Merry faz pose: E ai, gostou? Treinei 10 vezes no espelho!"
        elif texto == "merry 2":
            resposta = "Merry senta rindo: Ta, conta, o que voce tava aprontando? Era so pra me ver? Ta bom, eu deixo!"
        elif texto == "merry 3":
            resposta = "Merry fica sem graca: A Ruth? Ela e... ela e legal, ta? Nao conta!"
        elif texto in ["oi", "ola"]:
            resposta = "Oi! Manda o nome de alguem: Bruna, Nicole, Ruth, Anny, Jamily ou Merry"
        else:
            resposta = "Nao entendi! Manda: Bruna, Nicole, Ruth, Anny, Jamily ou Merry"
        enviar(numero, resposta)
    except Exception as e:
        print(e)
    return "ok", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
