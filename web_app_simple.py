from flask import Flask, render_template_string, request
import json
import os

app = Flask(__name__)

# Pàgina principal
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>🧠 Consultor d'IA</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 0 auto; padding: 20px; }
        .categoria { background: #f0f0f0; padding: 15px; margin: 10px 0; border-radius: 5px; }
        .concepte { background: white; padding: 10px; margin: 5px 0; border-left: 4px solid #007bff; }
    </style>
</head>
<body>
    <h1>🧠 Consultor de Conceptes d'IA</h1>
    
    <form method="POST">
        <p><strong>Nom del fitxer JSON:</strong></p>
        <input type="text" name="json_file" value="conceptes.json" style="width: 300px; padding: 8px;">
        <button type="submit">🔍 Carregar</button>
    </form>
    
    <hr>
    
    {% if dades %}
    <h2>📊 Conceptes Carregats</h2>
    <p><strong>Actualitzat:</strong> {{ dades.actualitzat }}</p>
    
    {% for cat_id, cat_info in dades.categorias.items() %}
    <div class="categoria">
        <h3>{{ cat_info.icon }} {{ cat_info.nombre }}</h3>
        
        {% for concepte in dades.contenido.get(cat_id, []) %}
        <div class="concepte">
            <strong>{{ concepte.titulo }}</strong>
            {% if concepte.etiqueta %}<small style="color: #666;">[{{ concepte.etiqueta }}]</small>{% endif %}
            <p>{{ concepte.descripcion }}</p>
            {% if concepte.enlace %}<a href="{{ concepte.enlace }}" target="_blank">🔗 Enllaç</a>{% endif %}
        </div>
        {% endfor %}
    </div>
    {% endfor %}
    {% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    dades = None
    
    if request.method == 'POST':
        json_file = request.form['json_file']
        if os.path.exists(json_file):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    dades = json.load(f)
            except:
                dades = {"error": "No es pot llegir el fitxer"}
        else:
            dades = {"error": f"Fitxer '{json_file}' no trobat"}
    
    return render_template_string(HTML_TEMPLATE, dades=dades)

if __name__ == '__main__':
    print("🌐 App web iniciant-se...")
    print("   Obre el navegador i ves a: http://localhost:5000")
    app.run(debug=True, port=5000)