# Desa això com a: sync_ia_ajustat.py
import json
import re
import os
from datetime import datetime

print("🧠 SCRIPT SINCRONITZACIÓ IA - VERSIÓ AJUSTADA")
print("=" * 50)

# 1. PREGUNTAR EL NOM
html_nom = input("📄 Nom del fitxer HTML: ").strip()
if not html_nom:
    html_nom = "conecptes_IA_Diagrama_Visual_Interactiu.html"

if not os.path.exists(html_nom):
    print(f"❌ ERROR: No trobo '{html_nom}'")
    exit()

# 2. LLEGIR I ANALITZAR
print(f"🔍 Analitzant {html_nom}...")
with open(html_nom, 'r', encoding='utf-8') as f:
    html = f.read()

# MÈTODE 1: Buscar objecte JavaScript
print("\n🔄 Mètode 1: Buscant objecte JavaScript...")

# Patrons possibles
patrons = [
    r'const sistemaIA\s*=\s*({[\s\S]*?});',
    r'var sistemaIA\s*=\s*({[\s\S]*?});',
    r'let sistemaIA\s*=\s*({[\s\S]*?});',
    r'sistemaIA\s*=\s*({[\s\S]*?});',
    r'JSON\.parse\(\'(.*?)\'\)',  # Per localStorage
]

dades_trobades = None

for i, patro in enumerate(patrons):
    match = re.search(patro, html, re.DOTALL)
    if match:
        print(f"   ✅ Trobat amb patró {i+1}")
        dades_text = match.group(1)
        
        try:
            # Si és un JSON string (cas localStorage)
            if patro.startswith('JSON'):
                dades_text = dades_text.replace("\\'", "'")
                dades = json.loads(dades_text)
            else:
                # Si és objecte JavaScript
                # Netejar per convertir a JSON
                dades_text = dades_text.replace("'", '"')
                dades_text = re.sub(r'([{,]\s*)(\w+)(\s*:)', r'\1"\2"\3', dades_text)
                dades = json.loads(dades_text)
            
            dades_trobades = dades
            break
        except Exception as e:
            print(f"   ⚠️  Error parsejant patró {i+1}: {e}")
            continue

# MÈTODE 2: Buscar directament categories i contingut
if not dades_trobades:
    print("🔄 Mètode 2: Buscant directament...")
    
    # Buscar categories
    cat_match = re.search(r'"categorias"\s*:\s*({[\s\S]*?})', html)
    cont_match = re.search(r'"contenido"\s*:\s*({[\s\S]*?})', html)
    
    if cat_match and cont_match:
        print("   ✅ Trobats directament")
        try:
            cat_text = cat_match.group(1).replace("'", '"')
            cont_text = cont_match.group(1).replace("'", '"')
            
            # Arreglar claus
            cat_text = re.sub(r'([{,]\s*)(\w+)(\s*:)', r'\1"\2"\3', cat_text)
            cont_text = re.sub(r'([{,]\s*)(\w+)(\s*:)', r'\1"\2"\3', cont_text)
            
            dades_trobades = {
                "categorias": json.loads(cat_text),
                "contenido": json.loads(cont_text)
            }
        except Exception as e:
            print(f"   ❌ Error: {e}")

# 3. PROCESSAR RESULTATS
if not dades_trobades:
    print("\n❌ No s'han pogut extreure dades.")
    print("\n🔧 Possibles solucions:")
    print("   1. Obre el teu HTML i busca 'const sistemaIA'")
    print("   2. Mira si les dades estan en format diferent")
    print("   3. Executa debug_ia.py per veure l'estructura")
    exit()

categories = dades_trobades.get("categorias", {})
contingut = dades_trobades.get("contenido", {})

# 4. MOSTRAR RESULTATS
total_categories = len(categories)
total_conceptes = sum(len(v) for v in contingut.values())

print(f"\n{'='*60}")
print(f"📊 RESULTATS: {total_conceptes} conceptes en {total_categories} categories")
print('='*60)

if total_categories > 0:
    for cat_id, cat_info in categories.items():
        if isinstance(cat_info, dict):
            icon = cat_info.get('icon', '📁')
            nom = cat_info.get('nombre', cat_id)
        else:
            icon = '📁'
            nom = cat_id
        
        conceptes = contingut.get(cat_id, [])
        print(f"\n{icon} {nom} ({len(conceptes)}):")
        
        for concepte in conceptes[:5]:  # Mostra 5 màxim
            if isinstance(concepte, dict):
                print(f"   • {concepte.get('titulo', 'Sense títol')}")
            else:
                print(f"   • {concepte}")
        
        if len(conceptes) > 5:
            print(f"   ... i {len(conceptes) - 5} més")
else:
    print("⚠️  Categories no trobades o buides")

# 5. GUARDAR
print("\n" + "="*60)
guardar = input("💾 Vols guardar en JSON? (sí/no): ").lower()

if guardar in ['sí', 'si', 's']:
    nom_json = "conceptes.json"
    
    resultat = {
        "actualitzat": datetime.now().isoformat(),
        "font_html": html_nom,
        "categorias": categories,
        "contenido": contingut,
        "estadistiques": {
            "total_categories": total_categories,
            "total_conceptes": total_conceptes
        }
    }
    
    with open(nom_json, 'w', encoding='utf-8') as f:
        json.dump(resultat, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Guardat com a '{nom_json}'")
    
    # GitHub
    github = input("🚀 Vols instruccions per GitHub? (sí/no): ").lower()
    if github in ['sí', 'si', 's']:
        print("\n📋 Per pujar a GitHub:")
        print(f"   1. git add {nom_json}")
        print(f"   2. git commit -m 'Actualització conceptes IA'")
        print(f"   3. git push origin main")
else:
    print("👌 No guardat")

print("\n🎯 Fi!")