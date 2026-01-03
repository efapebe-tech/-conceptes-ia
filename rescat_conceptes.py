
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
print("\n🔍 BUSCANT TOTS ELS POSSIBLES CONCEPTES...")

# Patrons generals
patrones = [
    r'titulo[\s:]+["'][^"']+["']',
    r'title[\s:]+["'][^"']+["']', 
    r'titol[\s:]+["'][^"']+["']',
    r'nom[\s:]+["'][^"']+["']',
    r'name[\s:]+["'][^"']+["']',
    r'["'][A-Z][^"']+["'][\s:]*[,}]',  # Text que comença amb majúscula
]

for i, patron in enumerate(patrones, 1):
    matches = re.findall(patron, contenido, re.IGNORECASE)
    if matches:
        print(f"\n📋 Patró {i} troba {len(matches)} coincidències:")
        for match in matches[:10]:  # Mostra només 10
            print(f"   • {match[:80]}...")

print("\n🎯 RESUM:")
print("-" * 40)

# Comptar paraules clau
claves = ['ChatGPT', 'Claude', 'Gemini', 'TensorFlow', 'PyTorch', 'GitHub', 'OpenCV', 'spaCy']
for clave in claves:
    count = contenido.count(clave)
    if count > 0:
        print(f"{clave}: {count} vegades")

print("\n💡 CONSELI: Si el HTML és massa complex,")
print("   millor treballa amb una versió simplificada.")
