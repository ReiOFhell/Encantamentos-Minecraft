import json
import os

ARQUIVO_ESTADO = "encantamentos.json"

ENCANTAMENTOS = [

    # Ferramentas
    {"nome": "Eficiência V (Efficiency V)", "categoria": "Ferramentas", "uso": ["Picareta", "Pá", "Machado", "Enxada", "Tesoura"]},
    {"nome": "Inquebrável III (Unbreaking III)", "categoria": "Ferramentas", "uso": ["Picareta", "Pá", "Machado", "Enxada", "Tesoura", "Pincel", "Espada", "Arco", "Besta", "Tridente", "Maça", "Capacete", "Peitoral", "Calças", "Botas", "Elytra", "Escudo", "Vara de Pescar", "Pederneira"]},
    {"nome": "Remendo (Mending)", "categoria": "Ferramentas", "uso": ["Picareta", "Pá", "Machado", "Enxada", "Tesoura", "Pincel", "Espada", "Arco", "Besta", "Tridente", "Maça", "Capacete", "Peitoral", "Calças", "Botas", "Elytra", "Escudo", "Vara de Pescar", "Pederneira"]},
    {"nome": "Fortuna III (Fortune III)", "categoria": "Ferramentas", "uso": ["Picareta", "Pá", "Machado", "Enxada"]},
    {"nome": "Toque Suave (Silk Touch)", "categoria": "Ferramentas", "uso": ["Picareta", "Pá", "Machado", "Enxada"]}, 

    # Armas
    {"nome": "Afiação V (Sharpness V)", "categoria": "Armas", "uso": ["Espada", "Machado"]},
    {"nome": "Julgamento V (Smite V)", "categoria": "Armas", "uso": ["Espada", "Machado"]},
    {"nome": "Ruína dos Artrópodes V (Bane of Arthropods V)", "categoria": "Armas", "uso": ["Espada", "Machado"]},
    {"nome": "Aspecto Flamejante II (Fire Aspect II)", "categoria": "Armas", "uso": ["Espada"]},
    {"nome": "Repulsão II (Knockback II)", "categoria": "Armas", "uso": ["Espada"]},
    {"nome": "Pilhagem III (Looting III)", "categoria": "Armas", "uso": ["Espada"]},
    {"nome": "Alcance da Lâmina III (Sweeping Edge III)", "categoria": "Armas", "uso": ["Espada"]},
    {"nome": "Força V (Power V)", "categoria": "Arco/Besta", "uso": ["Arco"]},
    {"nome": "Impacto II (Punch II)", "categoria": "Arco/Besta", "uso": ["Arco"]},
    {"nome": "Chama (Flame)", "categoria": "Arco/Besta", "uso": ["Arco"]},
    {"nome": "Infinidade (Infinity)", "categoria": "Arco/Besta", "uso": ["Arco"]},
    {"nome": "Carga Rápida V (Quick Charge V)", "categoria": "Arco/Besta", "uso": ["Besta"]},
    {"nome": "Perfuração IV (Piercing IV)", "categoria": "Arco/Besta", "uso": ["Besta"]},
    {"nome": "Disparo Múltiplo (Multishot)", "categoria": "Arco/Besta", "uso": ["Besta"]},
    {"nome": "Empalamento V (Impaling V)", "categoria": "Tridente", "uso": ["Tridente"]},
    {"nome": "Lealdade III (Loyalty III)", "categoria": "Tridente", "uso": ["Tridente"]},
    {"nome": "Correnteza III (Riptide III)", "categoria": "Tridente", "uso": ["Tridente"]},
    {"nome": "Condutividade (Channeling)", "categoria": "Tridente", "uso": ["Tridente"]},
    {"nome": "Densidade V (Density V)", "categoria": "Maça", "uso": ["Maça"]},
    {"nome": "Brecha IV (Breach IV)", "categoria": "Maça", "uso": ["Maça"]},
    {"nome": "Lufada de Vento III (Wind Burst III)", "categoria": "Maça", "uso": ["Maça"]},

    # Armaduras
    {"nome": "Proteção IV (Protection IV)", "categoria": "Armaduras", "uso": ["Capacete", "Peitoral", "Calças", "Botas"]},
    {"nome": "Espinhos III (Thorns III)", "categoria": "Armaduras", "uso": ["Peitoral"]},
    {"nome": "Respiração III (Respiration III)", "categoria": "Capacete", "uso": ["Capacete"]},
    {"nome": "Afinidade Aquática (Aqua Affinity)", "categoria": "Capacete", "uso": ["Capacete"]},
    {"nome": "Peso-Pena IV (Feather Falling IV)", "categoria": "Botas", "uso": ["Botas"]},
    {"nome": "Velocidade das Almas III (Soul Speed III)", "categoria": "Botas", "uso": ["Botas"]},
    {"nome": "Andarilho das Profundezas III (Depth Strider III)", "categoria": "Botas", "uso": ["Botas"]},
    {"nome": "Passos Gelados II (Frost Walker II)", "categoria": "Botas", "uso": ["Botas"]},
    {"nome": "Agilidade Aquática III (Swift Sneak III)", "categoria": "Calças", "uso": ["Calças"]},
    
    # Elytra específica
    {"nome": "Inquebrável III (Unbreaking III)", "categoria": "Elytra", "uso": ["Elytra"]},
    {"nome": "Remendo (Mending)", "categoria": "Elytra", "uso": ["Elytra"]},

    {"nome": "Maldição da Ligação Inseparável (Curse of Binding)", "categoria": "Maldições", "uso": ["Capacete", "Peitoral", "Calças", "Botas", "Elytra"]},
    {"nome": "Maldição do Desaparecimento (Curse of Vanishing)", "categoria": "Maldições", "uso": ["Qualquer item"]},

    # Varas de Pescar e Outros
    {"nome": "Sorte do Mar III (Luck of the Sea III)", "categoria": "Vara de Pescar", "uso": ["Vara de Pescar"]},
    {"nome": "Isca III (Lure III)", "categoria": "Vara de Pescar", "uso": ["Vara de Pescar"]},
    {"nome": "Inquebrável III (Unbreaking III)", "categoria": "Vara de Pescar", "uso": ["Vara de Pescar"]},
    {"nome": "Remendo (Mending)", "categoria": "Vara de Pescar", "uso": ["Vara de Pescar"]},
    {"nome": "Inquebrável III (Unbreaking III)", "categoria": "Pederneira", "uso": ["Pederneira"]},
    {"nome": "Remendo (Mending)", "categoria": "Pederneira", "uso": ["Pederneira"]},
]

def carregar_estado():
    if os.path.exists(ARQUIVO_ESTADO):
        with open(ARQUIVO_ESTADO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def salvar_estado(estado):
    with open(ARQUIVO_ESTADO, "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=4, ensure_ascii=False)