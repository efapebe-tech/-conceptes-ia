# Desa això com a: debug_ia.py
import re

nom_html = "conecptes_IA_Diagrama_Visual_Interactiu.html"

print(f"🔍 Analitzant {nom_html}...")
print("="*60)

with open(nom_html, 'r', encoding='utf-8') as f:
    html = f.read()

# Buscar on està "sistemaIA"
print("1. Cercant 'sistemaIA'...")
pos = html.find('const sistemaIA')
if pos != -1:
    print(f"   ✅ Trobat a la posició: {pos}")
    # Mostrar 500 caràcters des d'allà
    mostra = html[pos:pos+500]
    print(f"   Mostra: {mostra[:200]}...")
else:
    print("   ❌ No trobat")

# Buscar "categorias"
print("\n2. Cercant 'categorias'...")
pos = html.find('categorias')
if pos != -1:
    print(f"   ✅ Trobat a la posició: {pos}")
    mostra = html[pos-50:pos+200]
    print(f"   Mostra: ...{mostra}...")
else:
    print("   ❌ No trobat")

# Buscar "contenido"
print("\n3. Cercant 'contenido'...")
pos = html.find('contenido')
if pos != -1:
    print(f"   ✅ Trobat a la posició: {pos}")
    mostra = html[pos-50:pos+200]
    print(f"   Mostra: ...{mostra}...")
else:
    print("   ❌ No trobat")

print("\n" + "="*60)
print("📋 Resum: Necessito veure aquesta sortida per ajustar el script!")