
import re

print("🔍 DEBUG DETALLAT DELS CONCEPTES")
print("="*60)

with open("conecptes_IA_Diagrama_Visual_Interactiu.html", 'r', encoding='utf-8') as f:
    html = f.read()

# Buscar contingut de cada categoria
categories = ['models', 'frameworks', 'tools', 'vision', 'nlp', 'maps', 'learning', 'datasets']

for cat in categories:
    print(f"\n📁 Buscant '{cat}':")
    
    # Buscar la llista d'aquesta categoria
    patron = f"['"]{cat}['"]\\s*:\\s*\\[(.*?)\\]"
    match = re.search(patron, html, re.DOTALL)
    
    if match:
        items_text = match.group(1)
        print(f"   ✅ Trobada llista ({len(items_text)} caràcters)")
        
        # Comptar objectes
        objects = re.findall(r'{.*?}', items_text, re.DOTALL)
        print(f"   📊 Objectes trobats: {len(objects)}")
        
        # Mostrar el primer objecte com a mostra
        if objects:
            print(f"   📄 Primer objecte:")
            print(f"   {objects[0][:100]}...")
    else:
        print(f"   ❌ No trobada")
