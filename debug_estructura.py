# Desa això com: debug_estructura.py
import re

nom_html = "conecptes_IA_Diagrama_Visual_Interactiu.html"
with open(nom_html, 'r', encoding='utf-8') as f:
    html = f.read()

# Buscar l'objecte sistemaIA
inici = html.find("const sistemaIA = {")
if inici == -1:
    print("No trobat 'const sistemaIA = {'")
else:
    # Trobar el final de l'objecte comptant claudàtors
    pos = inici + len("const sistemaIA = {")
    nivell = 1
    while nivell > 0 and pos < len(html):
        if html[pos] == '{':
            nivell += 1
        elif html[pos] == '}':
            nivell -= 1
        pos += 1
    objecte = html[inici:pos]
    print("Objecte sistemaIA trobat:")
    print(objecte[:2000])  # Mostrem les primeres 2000 lletres

    # Ara busquem les parts dins de l'objecte
    # Intentem trobar 'categorias'
    cat_inici = objecte.find("categorias:")
    if cat_inici == -1:
        cat_inici = objecte.find("categorias :")
    if cat_inici != -1:
        # Busquem des d'aquí fins al final de l'objecte o fins a 'contenido:'
        cat_fi = objecte.find("contenido:", cat_inici)
        if cat_fi == -1:
            cat_fi = objecte.find("},", cat_inici) + 1
        cat_text = objecte[cat_inici:cat_fi]
        print("\n--- Text de categorias ---")
        print(cat_text)

    # Intentem trobar 'contenido'
    cont_inici = objecte.find("contenido:")
    if cont_inici == -1:
        cont_inici = objecte.find("contenido :")
    if cont_inici != -1:
        # Ara hem de trobar el final del contingut, que és una clau i pot contenir claus dins
        # Comptem claudàtors des d'aquí
        pos_cont = cont_inici + len("contenido:")
        nivell = 0
        # Busquem el primer '{' després de 'contenido:'
        while pos_cont < len(objecte) and objecte[pos_cont] != '{':
            pos_cont += 1
        if objecte[pos_cont] == '{':
            nivell = 1
            pos_cont += 1
            while nivell > 0 and pos_cont < len(objecte):
                if objecte[pos_cont] == '{':
                    nivell += 1
                elif objecte[pos_cont] == '}':
                    nivell -= 1
                pos_cont += 1
        cont_text = objecte[cont_inici:pos_cont]
        print("\n--- Text de contenido ---")
        print(cont_text[:2000])  # Mostrem una part