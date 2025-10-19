# filtros.py

def filtrar_encantamentos(encantamentos, filtros):
    """
    encantamentos: dict com itens -> lista de encantamentos
    filtros: dict com tipos de filtro, ex: {"principal": True, "escolha": True, "maldição": True}
    Retorna um dict filtrado
    """
    resultado = {}
    for item, lista in encantamentos.items():
        filtrados = [
            enc for enc in lista
            if filtros.get(enc.get("tipo", "principal"), True)  # se não tiver tipo, assume principal
        ]
        if filtrados:
            resultado[item] = filtrados
    return resultado