import random

# Common words categories
animals = [
    ("dog", "perro"), ("cat", "gato"), ("bird", "pájaro"), ("fish", "pez"),
    ("elephant", "elefante"), ("lion", "león"), ("tiger", "tigre"), ("bear", "oso"),
    ("horse", "caballo"), ("sheep", "oveja"), ("cow", "vaca"), ("pig", "cerdo"),
    ("chicken", "pollo"), ("duck", "pato"), ("rabbit", "conejo"), ("mouse", "ratón"),
    ("snake", "serpiente"), ("frog", "rana"), ("spider", "araña"), ("ant", "hormiga"),
    ("bee", "abeja"), ("butterfly", "mariposa"), ("whale", "ballena"), ("dolphin", "delfín"),
    ("shark", "tiburón"), ("octopus", "pulpo")
]

colors = [
    ("red", "rojo"), ("blue", "azul"), ("green", "verde"), ("yellow", "amarillo"),
    ("orange", "naranja"), ("purple", "morado"), ("black", "negro"), ("white", "blanco"),
    ("gray", "gris"), ("brown", "marrón"), ("pink", "rosa")
]

fruits = [
    ("apple", "manzana"), ("banana", "plátano"), ("orange", "naranja"), ("grape", "uva"),
    ("strawberry", "fresa"), ("pineapple", "piña"), ("watermelon", "sandía"), ("cherry", "cereza"),
    ("pear", "pera"), ("peach", "durazno"), ("lemon", "limón"), ("lime", "lima"), ("mango", "mango")
]

family = [
    ("mother", "madre"), ("father", "padre"), ("brother", "hermano"), ("sister", "hermana"),
    ("son", "hijo"), ("daughter", "hija"), ("grandfather", "abuelo"), ("grandmother", "abuela"),
    ("uncle", "tío"), ("aunt", "tía"), ("cousin", "primo")
]

days = [
    ("monday", "lunes"), ("tuesday", "martes"), ("wednesday", "miércoles"),
    ("thursday", "jueves"), ("friday", "viernes"), ("saturday", "sábado"), ("sunday", "domingo")
]

months = [
    ("january", "enero"), ("february", "febrero"), ("march", "marzo"), ("april", "abril"),
    ("may", "mayo"), ("june", "junio"), ("july", "julio"), ("august", "agosto"),
    ("september", "septiembre"), ("october", "octubre"), ("november", "noviembre"), ("december", "diciembre")
]

def num_to_words_en(n):
    units = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    
    if n == 1000: return "one-thousand"
    res = ""
    if n >= 100:
        res += units[n // 100] + "-hundred"
        n %= 100
        if n > 0: res += "-"
    if n >= 10 and n < 20:
        res += teens[n - 10]
        n = 0
    elif n >= 20:
        res += tens[n // 10]
        n %= 10
        if n > 0: res += "-"
    if n > 0:
        res += units[n]
    return res

def num_to_words_es(n):
    units = ["", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve"]
    teens = ["diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve"]
    tens = ["", "", "veinte", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa"]
    centenas = ["", "ciento", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos", "setecientos", "ochocientos", "novecientos"]
    
    if n == 1000: return "mil"
    if n == 100: return "cien"
    res = ""
    if n >= 100:
        res += centenas[n // 100]
        n %= 100
        if n > 0: res += "-"
    if n >= 10 and n < 20:
        res += teens[n - 10]
        n = 0
    elif n >= 20:
        if n == 20: res += "veinte"; n = 0
        elif n < 30: res += "veinti" + units[n-20]; n = 0
        else:
            res += tens[n // 10]
            n %= 10
            if n > 0: res += "-y-"
    if n > 0:
        res += units[n]
    return res

number_pairs = [(num_to_words_en(i), num_to_words_es(i)) for i in range(1, 1001)]

all_pairs = animals + colors + fruits + family + days + months + number_pairs

def generate_files():
    en_lines = []
    es_lines = []
    
    for en_word, es_word in all_pairs:
        # Each real pair gets a UNIQUE random vector
        v = [round(random.random(), 4) for _ in range(3)]
        
        vector_str = ",".join(map(str, v))
        en_lines.append(f"{en_word},{vector_str}")
        es_lines.append(f"{es_word},{vector_str}")
    
    remaining = 3000 - len(all_pairs)
    for i in range(remaining):
        v = [round(random.random(), 4) for _ in range(3)]
        vector_str = ",".join(map(str, v))
        en_lines.append(f"filler_en_{i},{vector_str}")
        es_lines.append(f"filler_es_{i},{vector_str}")
        
    with open("en.txt", "w") as f:
        f.write("\n".join(en_lines) + "\n")
    with open("es.txt", "w") as f:
        f.write("\n".join(es_lines) + "\n")

if __name__ == "__main__":
    print(f"Generating {len(all_pairs)} real pairs and filling up to 3000 words...")
    generate_files()
    print("Done.")
