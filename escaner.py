import subprocess
import json
from datetime import datetime

def escanear(objetivo):
    print(f"\n🔍 Escaneando {objetivo}...")
    
    resultado = subprocess.run(
        ["nmap", "-sV", "--open", objetivo],
        capture_output=True,
        text=True
    )
    
    output = resultado.stdout
    puertos = []
    
    for linea in output.split("\n"):
        if "/tcp" in linea and "open" in linea:
            partes = linea.split()
            puertos.append({
                "puerto": partes[0],
                "estado": partes[1],
                "servicio": partes[2],
                "version": " ".join(partes[3:]) if len(partes) > 3 else "desconocida"
            })
    
    reporte = {
        "objetivo": objetivo,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "puertos_abiertos": len(puertos),
        "servicios": puertos
    }
    
    # Guardar reporte
    archivo = f"reporte_{objetivo.replace('.','_')}.json"
    with open(archivo, "w") as f:
        json.dump(reporte, f, indent=2, ensure_ascii=False)
    
    print(f"✅ {len(puertos)} puertos abiertos encontrados")
    print(f"📄 Reporte guardado en {archivo}")
    print(json.dumps(reporte, indent=2, ensure_ascii=False))
    
    return reporte

escanear("localhost")