import modules #Hämtar vår verktyglåda

#Funktion
def main():
    running = True

    #Sats (While-loop)
    #Kör så länge runnung är True.
    while running:
        print("\n==========================")
        print("     A&I Filmspel & Register     ")
        print("==========================")

        print("1. Läs in från CSV (Återställ)")
        print("2. Visa alla filmer")
        print("3. Lägg till film")
        print("4. Ta bort film")
        print("5. Spara ändringar till CSV")
        print("6 Avsulta")
        print("----------------------------")

        print("7. Få ett slumpmässigt filmförslag (genre)")
        print("8. Gissa filmen utifrån handling")

        #Sats(Try/except)
        try:
            val = int(input("Välj ett alternativ (1-8):"))
        except ValueError:
            print("Du måste skriva en siffra.")
            continue #Sats (Hoppa över rester, börja om loopen)

        #Sats(if/elif/else)
        #Kontrollerar vad användaren valde och anropar rätt funtion från modules.
        if val ==1:
            modules.csv_till_json()
        elif val == 2:
            modules.visa_alla_filmer()
        elif val == 3:
            modules.lagg_till_film()
        elif val == 4:
            modules.ta_bort_film()
        elif val == 5:
            modules.json_till_csv()
        elif val == 6:
            print("Avslutar programmet. Adjö!")
            running = False #Brytet while-loopen
        elif val == 7:
            modules.slumpa_film_genre()
        elif val == 8:
            modules.gissa_film()
        else:
            print("ogiltigt val, Försök igen")
#Sats (Startpunkt)
if __name__ == "__main__":
    main()
