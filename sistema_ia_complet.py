# Desa això com: sistema_ia_complet.py
import json
import re
import os
import subprocess
import sys
from datetime import datetime

# Colors per a la terminal
class Colors:
    VERD = '\033[92m'
    GROC = '\033[93m'
    BLAU = '\033[94m'
    VERMELL = '\033[91m'
    FI = '\033[0m'

def imprimir_titol(titol):
    """Imprimeix un títol amb format"""
    print(f"\n{Colors.BLAU}{'='*60}{Colors.FI}")
    print(f"{Colors.GROC}{titol}{Colors.FI}")
    print(f"{Colors.BLAU}{'='*60}{Colors.FI}")

def llegir_html():
    """Pregunta a l'usuari el nom del fitxer HTML"""
    imprimir_titol("📄 SELECCIÓ DE FITXER HTML")
    
    # Llistar tots els fitxers HTML a la carpeta actual
    fitxers_html = [f for f in os.listdir('.') if f.endswith('.html')]
    
    if fitxers_html:
        print("Fitxers HTML trobats:")
        for i, fitxer in enumerate(fitxers_html, 1):
            print(f"  {i}. {fitxer}")
        
        try:
            seleccio = input(f"\nSelecciona un número (1-{len(fitxers_html)}) o escriu el nom complet: ").strip()
            
            if seleccio.isdigit():
                index = int(seleccio) - 1
                if 0 <= index < len(fitxers_html):
                    return fitxers_html[index]
            elif seleccio:
                if os.path.exists(seleccio):
                    return seleccio
        except:
            pass
    
    # Si no hi ha selecció vàlida, demanar manualment
    nom_html = input("\nEscriu el nom del fitxer HTML: ").strip()
    if not nom_html:
        nom_html = "conecptes_IA_Diagrama_Visual_Interactiu.html"
    
    return nom_html

def extreure_conceptes(nom_html):
    """Funció principal per extreure conceptes del HTML"""
    imprimir_titol("🔍 EXTRACCIÓ DE CONCEPTES")
    
    if not os.path.exists(nom_html):
        print(f"{Colors.VERMELL}❌ ERROR: No es troba el fitxer '{nom_html}'{Colors.FI}")
        return None, None
    
    print(f"Llegint {nom_html}...")
    
    with open(nom_html, 'r', encoding='utf-8') as f:
        html = f.read()
    
    print("Analitzant contingut...")
    
    # Buscar tots els títols de conceptes
    titols = []
    
    # Diferents patrons per trobar títols
    patrons_titols = [
        r"titulo\s*:\s*'([^']*)'",
        r'"titulo"\s*:\s*"([^"]*)"',
        r'titulo\s*:\s*"([^"]*)"',
        r"title\s*:\s*'([^']*)'",
        r'"title"\s*:\s*"([^"]*)"',
    ]
    
    for patro in patrons_titols:
        matches = re.findall(patro, html)
        titols.extend(matches)
    
    # Eliminar duplicats i ordenar
    titols = list(set(titols))
    titols.sort()
    
    if not titols:
        print(f"{Colors.VERMELL}❌ No s'han trobat conceptes{Colors.FI}")
        return None, None
    
    print(f"{Colors.VERD}✅ S'han trobat {len(titols)} conceptes{Colors.FI}")
    
    # Buscar categories
    categories = []
    
    # Patrons per categories
    patrons_categories = [
        r"'(\w+)'\s*:\s*{\s*nombre\s*:\s*'([^']*)'",
        r'"(\w+)"\s*:\s*{\s*"nombre"\s*:\s*"([^"]*)"',
    ]
    
    for patro in patrons_categories:
        matches = re.findall(patro, html, re.DOTALL)
        if matches:
            for cat_id, nom in matches:
                # Buscar color i icona si existeixen
                color_patro = rf"{cat_id}\s*:.*?color\s*:\s*['\"]([^'\"]+)['\"]"
                icona_patro = rf"{cat_id}\s*:.*?icon\s*:\s*['\"]([^'\"]+)['\"]"
                
                color_match = re.search(color_patro, html, re.DOTALL)
                icona_match = re.search(icona_patro, html, re.DOTALL)
                
                categories.append({
                    'id': cat_id,
                    'nom': nom.replace("\\'", "'"),
                    'color': color_match.group(1) if color_match else '#666666',
                    'icona': icona_match.group(1) if icona_match else '📁'
                })
            break
    
    return titols, categories

def guardar_resultats(titols, categories):
    """Guarda els resultats en format JSON i CSV"""
    imprimir_titol("💾 DESANT RESULTATS")
    
    if not titols:
        print(f"{Colors.VERMELL}❌ No hi ha dades per guardar{Colors.FI}")
        return False
    
    # Crear estructura per JSON
    resultat = {
        "actualitzat": datetime.now().isoformat(),
        "total_conceptes": len(titols),
        "conceptes": [{"titol": titol, "id": i+1} for i, titol in enumerate(titols)],
        "categories_trobades": len(categories),
        "categories": categories
    }
    
    # Guardar JSON
    nom_json = "conceptes.json"
    try:
        with open(nom_json, 'w', encoding='utf-8') as f:
            json.dump(resultat, f, indent=2, ensure_ascii=False)
        print(f"{Colors.VERD}✅ Guardat com a '{nom_json}'{Colors.FI}")
    except Exception as e:
        print(f"{Colors.VERMELL}❌ Error guardant JSON: {e}{Colors.FI}")
        return False
    
    # Guardar CSV (més simple per Excel)
    nom_csv = "conceptes.csv"
    try:
        with open(nom_csv, 'w', encoding='utf-8') as f:
            f.write("Número,Títol\n")
            for i, titol in enumerate(titols, 1):
                # Escapar les cometes dobles per CSV
                titol_net = titol.replace('"', '""')
                f.write(f'{i},"{titol_net}"\n')
        print(f"{Colors.VERD}✅ Guardat com a '{nom_csv}' (compatible amb Excel){Colors.FI}")
    except Exception as e:
        print(f"{Colors.VERMELL}❌ Error guardant CSV: {e}{Colors.FI}")
        return False
    
    return True

def mostrar_estadistiques():
    """Mostra estadístiques dels fitxers existents"""
    imprimir_titol("📊 ESTADÍSTIQUES")
    
    # Comprovar si existeixen els fitxers
    if os.path.exists("conceptes.json"):
        try:
            with open("conceptes.json", 'r', encoding='utf-8') as f:
                dades = json.load(f)
            
            print(f"📁 Fitxer: conceptes.json")
            print(f"📅 Actualitzat: {dades.get('actualitzat', 'Desconegut')}")
            print(f"🧠 Conceptes totals: {dades.get('total_conceptes', 0)}")
            print(f"🏷️ Categories: {dades.get('categories_trobades', 0)}")
            
            # Mostrar algunes categories si n'hi ha
            categories = dades.get('categories', [])
            if categories:
                print(f"\n📋 Categories trobades:")
                for cat in categories[:5]:  # Mostra màxim 5
                    print(f"  • {cat.get('icona', '📁')} {cat.get('nom', 'Desconegut')}")
                if len(categories) > 5:
                    print(f"  ... i {len(categories) - 5} més")
        except Exception as e:
            print(f"{Colors.VERMELL}❌ Error llegint conceptes.json: {e}{Colors.FI}")
    else:
        print("ℹ️  No s'ha trobat 'conceptes.json'")
    
    if os.path.exists("conceptes.csv"):
        try:
            with open("conceptes.csv", 'r', encoding='utf-8') as f:
                linies = f.readlines()
            print(f"\n📊 CSV: {len(linies)-1} conceptes (excloent capçalera)")
        except:
            print(f"\n📊 CSV: Existeix però no es pot llegir")
    else:
        print("ℹ️  No s'ha trobat 'conceptes.csv'")

def recomanar_eines():
    """Sistema de recomanació basat en els conceptes"""
    imprimir_titol("🎯 RECOMANADOR D'EINES")
    
    if not os.path.exists("conceptes.json"):
        print("ℹ️  Primer has d'extreure els conceptes (Opció 1)")
        return
    
    try:
        with open("conceptes.json", 'r', encoding='utf-8') as f:
            dades = json.load(f)
    except:
        print(f"{Colors.VERMELL}❌ Error llegint conceptes.json{Colors.FI}")
        return
    
    conceptes = [c.get('titol', '') for c in dades.get('conceptes', [])]
    
    print("Quin tipus de projecte vols fer?")
    print("1. 🤖 Chatbot o assistent virtual")
    print("2. 📊 Anàlisi de dades o prediccions")
    print("3. 🖼️ Processament d'imatges o vídeo")
    print("4. 🌐 Aplicació web amb IA")
    print("5. 📚 Aprendre IA des de zero")
    
    opcio = input("\nSelecciona una opció (1-5): ").strip()
    
    recomanacions = []
    
    if opcio == '1':  # Chatbot
        print(f"\n{Colors.VERD}Per a un chatbot, et recomano:{Colors.FI}")
        recomanacions = [
            "ChatGPT (OpenAI) - Per a converses generals",
            "Claude (Anthropic) - Per a empreses",
            "spaCy - Per a processament de llenguatge",
            "Hugging Face - Per a models preentrenats"
        ]
    elif opcio == '2':  # Anàlisi de dades
        print(f"\n{Colors.VERD}Per a anàlisi de dades, et recomano:{Colors.FI}")
        recomanacions = [
            "TensorFlow - Per a models complexos",
            "PyTorch - Per a recerca",
            "Kaggle - Per a datasets i competicions",
            "Google Colab - Per a còdode amb GPU gratuït"
        ]
    elif opcio == '3':  # Processament d'imatges
        print(f"\n{Colors.VERD}Per a processament d'imatges, et recomano:{Colors.FI}")
        recomanacions = [
            "OpenCV - Llibreria clàssica de visió",
            "YOLO - Per a detecció d'objectes",
            "TensorFlow - Per a models d'imatges",
            "Google Colab - Per a còdode amb GPU"
        ]
    elif opcio == '4':  # Aplicació web
        print(f"\n{Colors.VERD}Per a una aplicació web, et recomano:{Colors.FI}")
        recomanacions = [
            "GitHub - Per a control de versions",
            "Google Colab - Per a prototipat",
            "Hugging Face - Per a APIs de models",
            "ClickUp - Per a gestió de projectes"
        ]
    elif opcio == '5':  # Aprendre
        print(f"\n{Colors.VERD}Per a aprendre IA, et recomano:{Colors.FI}")
        recomanacions = [
            "Google Colab - Per practicar amb còdode",
            "Kaggle - Per a competicions i tutorials",
            "Perplexity - Per a cercar informació",
            "GitHub - Per a veure projectes d'altres"
        ]
    else:
        print(f"{Colors.VERMELL}❌ Opció no vàlida{Colors.FI}")
        return
    
    for i, recomanacio in enumerate(recomanacions, 1):
        print(f"  {i}. {recomanacio}")
    
    # Mostrar conceptes relacionats del fitxer
    print(f"\n{Colors.GROC}📚 Dels teus conceptes, tens aquests relacionats:{Colors.FI}")
    paraules_clau = {
        '1': ['Chat', 'Claude', 'Gemini', 'spaCy', 'Hugging'],
        '2': ['Tensor', 'PyTorch', 'Kaggle', 'Colab'],
        '3': ['OpenCV', 'YOLO', 'Vision', 'imatge'],
        '4': ['GitHub', 'Colab', 'Hugging', 'ClickUp'],
        '5': ['Colab', 'Kaggle', 'Perplexity', 'GitHub']
    }
    
    if opcio in paraules_clau:
        claus = paraules_clau[opcio]
        relacionats = []
        for concepte in conceptes:
            if any(clau.lower() in concepte.lower() for clau in claus):
                relacionats.append(concepte)
        
        if relacionats:
            for concepte in relacionats[:5]:  # Mostra màxim 5
                print(f"  • {concepte}")
        else:
            print("  (Cap concepte específic trobat)")

def configurar_github():
    """Configura i puja els fitxers a GitHub"""
    imprimir_titol("🚀 CONFIGURACIÓ DE GITHUB")
    
    # Comprovar si Git està instal·lat
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
    except:
        print(f"{Colors.VERMELL}❌ Git no està instal·lat{Colors.FI}")
        print("Descarrega Git des de: https://git-scm.com/")
        return False
    
    # Comprovar si hi ha arxius per pujar
    arxius = ["conceptes.json", "conceptes.csv"]
    arxius_existents = [f for f in arxius if os.path.exists(f)]
    
    if not arxius_existents:
        print("ℹ️  No hi ha arxius per pujar. Executa primer l'Opció 1 i 2.")
        return False
    
    print("Arxius preparats per pujar:")
    for arxiu in arxius_existents:
        print(f"  • {arxiu}")
    
    print(f"\n{Colors.GROC}📋 PASOS PER GITHUB:{Colors.FI}")
    print("1. Ves a https://github.com")
    print("2. Fes click a '+' → 'New repository'")
    print("3. Posa nom: 'conceptes-ia' (o el que vulguis)")
    print("4. No marquis 'Initialize with README'")
    print("5. Fes click a 'Create repository'")
    print("6. Copia la URL que et surt (https://github.com/...)")
    
    url = input(f"\n🔗 Enganxa aquí la URL del teu repositori: ").strip()
    
    if not url:
        print("Operació cancel·lada")
        return False
    
    try:
        # Inicialitzar repositori local
        if not os.path.exists(".git"):
            subprocess.run(["git", "init"], check=True)
            print("✅ Repositori Git inicialitzat")
        
        # Afegir arxius
        for arxiu in arxius_existents:
            subprocess.run(["git", "add", arxiu], check=True)
        
        # Fer commit
        subprocess.run(["git", "commit", "-m", "Actualització conceptes d'IA"], check=True)
        
        # Configurar remote
        subprocess.run(["git", "remote", "add", "origin", url], check=True)
        
        # Fer push
        print("Pujant a GitHub...")
        subprocess.run(["git", "push", "-u", "origin", "main"], check=True)
        
        print(f"{Colors.VERD}✅ Arxius pujats correctament a GitHub!{Colors.FI}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"{Colors.VERMELL}❌ Error en l'operació de Git: {e}{Colors.FI}")
        return False
    except Exception as e:
        print(f"{Colors.VERMELL}❌ Error: {e}{Colors.FI}")
        return False

def menu_principal():
    """Mostra el menú principal i gestiona les opcions"""
    titols = None
    categories = None
    
    while True:
        imprimir_titol("🧠 SISTEMA MODULAR D'INTEL·LIGÈNCIA ARTIFICIAL")
        
        print("Opcions disponibles:")
        print(f"{Colors.VERD}1. 🔍 Extreure conceptes del HTML{Colors.FI}")
        print(f"{Colors.VERD}2. 💾 Guardar resultats (JSON + CSV){Colors.FI}")
        print(f"{Colors.VERD}3. 🚀 Configurar i pujar a GitHub{Colors.FI}")
        print(f"{Colors.VERD}4. 📊 Veure estadístiques{Colors.FI}")
        print(f"{Colors.VERD}5. 🎯 Recomanador d'eines{Colors.FI}")
        print(f"{Colors.VERMELL}6. 🚪 Sortir{Colors.FI}")
        
        opcio = input(f"\n{Colors.GROC}Selecciona una opció (1-6): {Colors.FI}").strip()
        
        if opcio == '1':
            nom_html = llegir_html()
            titols, categories = extreure_conceptes(nom_html)
            
            if titols:
                # Demanar si es volen guardar immediatament
                guardar_ara = input("Vols guardar els resultats ara? (sí/no): ").lower()
                if guardar_ara in ['sí', 'si', 's']:
                    guardar_resultats(titols, categories)
        
        elif opcio == '2':
            # Si ja tenim dades carregades, les guardem
            if titols is not None and categories is not None:
                guardar_resultats(titols, categories)
            else:
                # Si no, demanar de llegir un HTML
                print("Primer cal extreure els conceptes.")
                continuar = input("Vols extreure ara? (sí/no): ").lower()
                if continuar in ['sí', 'si', 's']:
                    nom_html = llegir_html()
                    titols, categories = extreure_conceptes(nom_html)
                    if titols:
                        guardar_resultats(titols, categories)
        
        elif opcio == '3':
            configurar_github()
        
        elif opcio == '4':
            mostrar_estadistiques()
        
        elif opcio == '5':
            recomanar_eines()
        
        elif opcio == '6':
            print(f"\n{Colors.VERD}👋 Fins aviat!{Colors.FI}")
            break
        
        else:
            print(f"{Colors.VERMELL}❌ Opció no vàlida{Colors.FI}")
        
        # Pausa abans de tornar al menú
        input(f"\n{Colors.GROC}Prem Enter per continuar...{Colors.FI}")

def main():
    """Funció principal"""
    # Comprovar que tenim Python 3
    if sys.version_info < (3, 6):
        print("❌ Es necessita Python 3.6 o superior")
        return
    
    # Mostrar informació del sistema
    imprimir_titol("🧠 SISTEMA D'IA - VERSIÓ CATALÀ")
    print("Aquest sistema et permetrà:")
    print("• Extreure conceptes d'IA del teu HTML")
    print("• Organitzar-los i guardar-los")
    print("• Pujar-los a GitHub per tenir còpia")
    print("• Obtenir recomanacions basades en el teu projecte")
    
    # Executar menú principal
    menu_principal()

if __name__ == "__main__":
    main()