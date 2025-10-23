from flask import Flask, render_template, request
from azure.cognitiveservices.vision.computervision import ComputerVisionClient
from azure.cognitiveservices.vision.computervision.models import VisualFeatureTypes
from msrest.authentication import CognitiveServicesCredentials
from PIL import Image
import io
import os
import requests

app = Flask(__name__)

# 🔐 Azure Vision Config
AZURE_ENDPOINT = os.environ.get("AZURE_ENDPOINT", "produto_analyzer")
AZURE_KEY = os.environ.get("AZURE_KEY", "Teste@2310/2025")
client = ComputerVisionClient(AZURE_ENDPOINT, CognitiveServicesCredentials(AZURE_KEY))

# 🔍 Função de análise
def analisar_imagem(image_stream):
    features = [VisualFeatureTypes.description, VisualFeatureTypes.tags, VisualFeatureTypes.objects]
    result = client.analyze_image_in_stream(image_stream, visual_features=features)
    legenda = result.description.captions[0].text if result.description.captions else ""
    tags = [tag.name for tag in result.tags]
    objetos = [obj.object_property for obj in result.objects]
    return legenda, tags, objetos

# 🛒 Produtos simulados
def produtos_sugeridos(tag):
    return [
        {
            "nome": "Relógio Xiaomi Smart Mi Band 8",
            "preco": "R$359,99",
            "loja": "Mercado Livre",
            "link": "https://www.mercadolivre.com.br/relogio-xiaomi-smart-mi-band-8-162-amoled-preto/p/MLB23407329"
        },
        {
            "nome": "Teclado e Mouse Sem Fio Dell KM3322W",
            "preco": "R$219,99",
            "loja": "Magazine Luiza",
            "link": "https://www.magazineluiza.com.br/teclado-e-mouse-sem-fio-dell-km3322w-usb-abnt2-preto-580-bbbb/p/ac960e1ahf/in/kitm/"
        },
        {
            "nome": "Monitor Gamer Samsung Essential S3 24\"",
            "preco": "R$833,32",
            "loja": "KaBuM!",
            "link": "https://www.kabum.com.br/produto/727531/monitor-gamer-samsung-essential-s3-24-fhd-100hz-5ms-ips-hdmi-e-vga-preto-ls24d300galmzd"
        }
    ]

# 🌐 Rota principal
@app.route("/", methods=["GET", "POST"])
def index():
    legenda = tags = objetos = produtos = None
    if request.method == "POST":
        imagem = request.files["imagem"]
        if imagem:
            image_stream = io.BytesIO(imagem.read())
            legenda, tags, objetos = analisar_imagem(image_stream)
            produtos = produtos_sugeridos(tags[0] if tags else "produto")
    return render_template("index.html", legenda=legenda, tags=tags, objetos=objetos, produtos=produtos)

if __name__ == "__main__":
    app.run(debug=True)

