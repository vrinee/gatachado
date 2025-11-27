from flask import Flask, request, redirect, render_template, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', upload=True)

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        f = request.files['imagem'] 
        f.save('static/uploaded_image.png')  # Salva a imagem enviada
        # alguma lógica da IA aqui, avaliar e tals dai continuar, ou não
        return render_template('index.html', upload=False, resultado=f'<ul><li>AEEEEEEEEE</li></ul>' ) #mudar resultado para o retorno da IA
    return 
