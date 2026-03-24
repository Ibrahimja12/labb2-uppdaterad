import json #Modul för att hantera .json-filer
import csv  #Modul för att hantera .csv-filer
import random #modul för att slumpa

#Variabler (Konstanter)
#Spara filnamnen i variabler så vi slipper skriva dem flera gånger.
CSV_FIL = "movies_labb2.csv"
JSON_FIL = "movies.json"

# här har vi filhantering
#Funktion (definition)
def csv_till_json():
    """Läser in CSV och sparar som JSON (Återställning)."""
    print(f"\n--- Läser från {CSV_FIL} till {JSON_FIL}---")
    #Lista (skapande av en tom lista)
    filmer = []
    #Sats (Try/Except - felhantering)
    try:
        #Sats (with open)
        #Öppnar filen och stänger den automatiskt när man är klar.
        with open (CSV_FIL, "r", encoding="utf-8-sig") as f:
            #Metod (från csv-modulen)
            #DictReader läser varje rad i csv-filen som ett Dictionary.
            reader = csv.DictReader(f, delimiter=",", skipinitialspace=True)
            #Sats (for-loop)
            for rad in reader:
                #Metod (.append)
                #Lägger till raden i vår lista.
                filmer.append(rad)
        #Sats (with open -skrivläge "w")
        with open(JSON_FIL, "w", encoding="utf-8") as f:
            #Metod (Från json-modulen)
            #Sparar listan 'filmer' till filen som json-data
            json.dump(filmer, f, indent=4, ensure_ascii=False)

        print("Klart! Filmerna är inlästa.")
    except FileNotFoundError:
        print("Fel: Kunde inte hitta CSV-filen.")

def visa_alla_filmer():
    """Visar alla filmer från JSON-filen."""
    print("\n--- Alla Filmer ---")
    filmer = _lasa_json() #Anrop

    #Sats (if-sats)
    #Kollar om listan är tom(False).
    if not filmer:
        print("Inga filmer hittade. kör val 1 först!")
        return #Avbryter funktionen här.

    #Sats (for-loop)
    for film in filmer:
        #Dictionart-anrop
        #Film['titel'] hämtar värdet för nyckeln "titel".
        print(f"{film['titel']} ({film['genre']})")
#Funktion
def lagg_till_film():
    """Lägger till ny film i JSON."""
    print("\n--- Lägg till film ---")
    filmer = _lasa_json()

    #Inbyggd funktion (input) + Metod (.strip)
    titel = input("Titel: ").strip()
    genre = input("Genre: ").strip()
    beskrivning = input ("Beskrvining: ").strip()

    #Dictionary
    #Skapar ett nytt "kort" med filmens data.
    ny_film = {"titel": titel, "genre" : genre, "beskrivning": beskrivning}

    #Metod (.append)
    #Lägger till det nya kortet i listan
    filmer.append(ny_film)

    #Anrop av funktion (Hjälpfunktion)
    #Sparar ner den uppdaterade lista till filen.
    _spara_json(filmer)
    print("Filmer sparat!")
#Funtionn
def ta_bort_film():
    """Tar bort film från JSON."""
    print("\n--- Ta bort film ---")
    filmer = _lasa_json()

    #Metod (.lower)
    #Gör input till små bokstäver för enklare jämförelse.
    titel_att_ta_bort = input("Titel att ta bort: ").lower()

    ny_lista = []
    #Variabel (Bool)
    hittad = False

    #EN for loop
    for film in filmer:
        #Sats: om filmens titel inte är den vi ska ta bort så spara den i ny_lista.
        if film ['titel'].lower() != titel_att_ta_bort:
            ny_lista.append(film)
        else:
            hittad = True #Vi hittade filmen som ska bort (så vi sparar den inte.)

    if hittad:
        _spara_json(ny_lista) #spara den nya listan (utan den borttagna filmen.)
        print("Filmen borttagen.")
    else:
        print("Filmen Hittades inte.")

def json_till_csv():
    """Sparar JSON tillbaka till CSV."""
    print(f"\n--- Sparar till {CSV_FIL}---")
    #Anrop av funktion (hjälpfunktion)
    #HÄMTAR FILMER FRÅN JSON-FILEN.
    filmer = _lasa_json()

    try:
        with open(CSV_FIL, "w", newline="", encoding="utf-8-sig") as f:
            #Metod (från csv-modulen)
            #Skapar en skrivare och bestämmer vilka rubriker (fieldnames) som ska finnas.
            writer = csv.DictWriter(f, fieldnames=["titel", "genre", "beskrivning"], delimiter=',')

            #Metod
            #Skriver ut alla rader med data från listan 'filmer'.
            writer.writeheader()

            #Metod
            #Skriver ut rubrikraden.
            writer.writerows(filmer)
        print("CSV-filen uppdaterad!")
    except Exception as e:
        print(f"Fel vid sparning: {e}")


def slumpa_film_genre():
    print("\n--- Slumpa Filmer Efter Genre ---")
    filmer = _lasa_json()

    if not filmer:
        print("ingen data laddad. Kör val 1 först.")
        return



    print("Exempel på genrer: Comedy, Combat, Sci-Fi, Action, Horror")
    vald_genre = input("Vilken genre vill du se?").strip(). lower()

    genre_lista = []
    for film in filmer:
        #en if sats med 'in' som dellar den valda genren finns inuti filmens genre-text.
        if vald_genre in film["genre"].lower():
            genre_lista.append(film)


    if len(genre_lista) > 0:
        #Metod (random.choice)
        slumpad_film = random.choice(genre_lista)
        print(f"Dagens filmtips inom{vald_genre}: {slumpad_film['titel']}")
    else:
        print(f"Hittade inga filmer inom genren '{vald_genre}'.")

def gissa_film():
    print("\n---Gissa Filmen ---")
    filmer = _lasa_json()

    if not filmer:
        print("ingen data laddad. Kör val 1 först.")
        return

    hemlig_film= random.choice(filmer)

    print("Ledtråd (handling):")
    print(f'"{hemlig_film["beskrivning"]}"')

    gissning = input("Vilken film är det? ").strip()

    if gissning.lower() == hemlig_film["titel"].lower():
        print("Rätt! Bra jobbat!")
    else:
        print(f"Tyvärr fel. Rätt svar var: {hemlig_film['titel']}")

def _lasa_json():
    try:
        with open(JSON_FIL, "r", encoding="utf-8") as f:
            #Metod (json.load)
            #Läser filen och om den till en python-lista
            return json.load(f)
    except:

        return [] #Returnerar en tom lista om filen inte finns eller är trasig.

def _spara_json(data):
    with open(JSON_FIL, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

