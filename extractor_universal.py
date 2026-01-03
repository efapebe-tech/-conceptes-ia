# Desa això com: extractor_universal.py
import json
import re
import os
from datetime import datetime

print("🧠 EXTRACTOR UNIVERSAL - FUNCIONARÀ AMB QUALSEVOL ESTRUCTURA")
print("=" * 60)

# 1. PREGUNTAR NOM HTML
nom_html = "conecptes_IA_Diagrama_Visual_Interactiu.html"
print(f"📄 Processant: {nom_html}")

with open(nom_html, 'r', encoding='utf-8') as f:
    html = f.read()

# 2. MÈTODE SUPER SIMPLE: BUSCAR TOTS ELS CONCEPTES DIRECTAMENT
print("🔍 Buscant tots els conceptes d'IA...")

# Buscar tots els títols de conceptes (el més fàcil)
# Patrons possibles:
# titulo: 'ChatGPT (OpenAI)'
# "titulo": "ChatGPT (OpenAI)"
# titulo: "ChatGPT (OpenAI)"

títols = []

# Patró 1: titulo: '...'
matches1 = re.findall(r"titulo\s*:\s*'([^']*)'", html)
títols.extend(matches1)

# Patró 2: "titulo": "..."
matches2 = re.findall(r'"titulo"\s*:\s*"([^"]*)"', html)
títols.extend(matches2)

# Patró 3: titulo: "..."
matches3 = re.findall(r'titulo\s*:\s*"([^"]*)"', html)
títols.extend(matches3)

# Eliminar duplicats
títols = list(set(títols))

print(f"✅ Trobats {len(títols)} títols de conceptes")

if títols:
    print(f"\n📋 LLISTA DE CONCEPTES TROBATS:")
    for i, títol in enumerate(sorted(títols)):
        print(f"   {i+1:2d}. {títol}")
else:
    print("❌ No s'han trobat títols")
    exit()

# 3. INTENTAR TROBAR CATEGORIES
print("\n🔍 Buscant categories...")
categories = []

# Buscar categories al JavaScript
# Patrons per categories:
# 'models': { nombre: '🤖 Models d\'IA'
# "models": { "nombre": "🤖 Models d'IA"

patrons_cat = [
    r"'(\w+)'\s*:\s*{\s*nombre\s*:\s*'([^']*)'",
    r'"(\w+)"\s*:\s*{\s*"nombre"\s*:\s*"([^"]*)"',
    r"'(\w+)'\s*:\s*{\s*name\s*:\s*'([^']*)'",
    r'"(\w+)"\s*:\s*{\s*"name"\s*:\s*"([^"]*)"'
]

for patro in patrons_cat:
    matches = re.findall(patro, html, re.DOTALL)
    if matches:
        for cat_id, nom in matches:
            # Buscar color i icon si existeixen
            color_patro = rf"{cat_id}\s*:.*?color\s*:\s*['\"]([^'\"]+)['\"]"
            icon_patro = rf"{cat_id}\s*:.*?icon\s*:\s*['\"]([^'\"]+)['\"]"
            
            color_match = re.search(color_patro, html, re.DOTALL)
            icon_match = re.search(icon_patro, html, re.DOTALL)
            
            categories.append({
                'id': cat_id,
                'nombre': nom.replace("\\'", "'"),
                'color': color_match.group(1) if color_match else '#666666',
                'icon': icon_match.group(1) if icon_match else '📁'
            })
        break

if categories:
    print(f"✅ Trobades {len(categories)} categories:")
    for cat in categories:
        print(f"   • {cat['icon']} {cat['nombre']}")
else:
    print("⚠️  No s'han trobat categories estructurades")

# 4. GUARDAR RESULTATS SIMPLIFICATS
print("\n" + "="*60)
guardar = input("💾 Vols guardar els resultats? (sí/no): ").lower()

if guardar in ['sí', 'si', 's', 'yes', 'y']:
    # Crear estructura simplificada
    resultat = {
        "actualitzat": datetime.now().isoformat(),
        "total_conceptes": len(títols),
        "conceptes": [{"titulo": títol} for títol in sorted(títols)],
        "categories_trobades": len(categories),
        "categories": categories if categories else []
    }
    
    nom_json = "conceptes.json"
    with open(nom_json, 'w', encoding='utf-8') as f:
        json.dump(resultat, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Guardat com a '{nom_json}'")
    print(f"   - Conceptes: {len(títols)}")
    print(f"   - Categories: {len(categories)}")
    
    # 5. CREAR VERSIÓ CSV TAMBÉ (més fàcil de llegir)
    nom_csv = "conceptes.csv"
    with open(nom_csv, 'w', encoding='utf-8') as f:
        f.write("Número,Títol\n")
        for i, títol in enumerate(sorted(títols), 1):
            f.write(f'{i},"{títol}"\n')
    
    print(f"📊 També creat: '{nom_csv}' (Excel compatible)")
    
    # 6. INSTRUCCIONS PER GITHUB
    print("\n" + "="*60)
    github = input("🚀 Vols instruccions per pujar a GitHub? (sí/no): ").lower()
    
    if github in ['sí', 'si', 's', 'yes', 'y']:
        print("\n📋 PASOS SUPER SENZILLS:")
        print("1. Ves a github.com i crea un repositori anomenat 'conceptes-ia'")
        print("2. Desa aquests arxius manualment:")
        print(f"   - {nom_json} (dades estructurades)")
        print(f"   - {nom_csv} (taula senzilla)")
        print("\n   O des de terminal:")
        print(f"   git add {nom_json} {nom_csv}")
        print("   git commit -m 'Conceptes d'IA actualitzats'")
        print("   git push origin main")
else:
    print("👌 No s'han guardat dades")

# 7. CREAR SCRIPT DE RESCATE PER EMERGÈNCIES
with open('rescat_conceptes.py', 'w', encoding='utf-8') as f:
    f.write('''
import re
import sys

print("🆘 RESCAT DE CONCEPTES - TROBA TOT EL QUE HI HA")
print("=" * 60)

if len(sys.argv) > 1:
    archivo = sys.argv[1]
else:
    archivo = "conecptes_IA_Diagrama_Visual_Interactiu.html"

try:
    with open(archivo, 'r', encoding='utf-8') as f:
        contenido = f.read()
except:
    print(f"❌ No es pot llegir '{archivo}'")
    exit()

print(f"📊 Analitzant '{archivo}' ({len(contenido)} caràcters)")

# Buscar TOT el que sembli un concepte
print("\\n🔍 BUSCANT TOTS ELS POSSIBLES CONCEPTES...")

# Patrons generals
patrones = [
    r'titulo[\\s:]+["\'][^"\']+["\']',
    r'title[\\s:]+["\'][^"\']+["\']', 
    r'titol[\\s:]+["\'][^"\']+["\']',
    r'nom[\\s:]+["\'][^"\']+["\']',
    r'name[\\s:]+["\'][^"\']+["\']',
    r'["\'][A-Z][^"\']+["\'][\\s:]*[,}]',  # Text que comença amb majúscula
]

for i, patron in enumerate(patrones, 1):
    matches = re.findall(patron, contenido, re.IGNORECASE)
    if matches:
        print(f"\\n📋 Patró {i} troba {len(matches)} coincidències:")
        for match in matches[:10]:  # Mostra només 10
            print(f"   • {match[:80]}...")

print("\\n🎯 RESUM:")
print("-" * 40)

# Comptar paraules clau
claves = ['ChatGPT', 'Claude', 'Gemini', 'TensorFlow', 'PyTorch', 'GitHub', 'OpenCV', 'spaCy']
for clave in claves:
    count = contenido.count(clave)
    if count > 0:
        print(f"{clave}: {count} vegades")

print("\\n💡 CONSELI: Si el HTML és massa complex,")
print("   millor treballa amb una versió simplificada.")
''')

print("\n💡 Script de rescat creat: 'rescat_conceptes.py'")
print("   Executa: python rescat_conceptes.py teu_arxiu.html")

print("\n🎯 PROCÉS COMPLETAT!")