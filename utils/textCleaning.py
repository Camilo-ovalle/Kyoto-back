import re
#Limpieza del texto base

def limpiar_texto(texto):
    # Eliminar encabezados tipo "LEY 769 DE 2002", "Página X"
    texto = re.sub(r"LEY\s+769\s+DE\s+2002", "", texto, flags=re.IGNORECASE)
    texto = re.sub(r"Página\s+\d+", "", texto, flags=re.IGNORECASE)

    # Espacios dobles y saltos innecesarios
    texto = re.sub(r"\n{2,}", "\n", texto)
    texto = re.sub(r" {2,}", " ", texto)
    return texto.strip()