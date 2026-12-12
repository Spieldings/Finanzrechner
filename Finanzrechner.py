while True:
    mgehalt= input("Monatliches Gehalt Brutto?   ")
    miete  = input("Wohnkosten monat?            ")
    fix    = input("Abos monat?                  ")
    essen  = input("essen woche?                 ")
    reisen = input("Mobilität jährlich           ")

    if (mgehalt + miete + fix + essen + reisen).isnumeric() and int(mgehalt)>0 :
        gehalt=int(mgehalt)*12

        if   int(gehalt)<=9999              : steuer = 0
        elif 10000<= int(gehalt) <=60000 : steuer = round(int(gehalt)*0.33)
        elif int(gehalt)>=60001             : steuer = round(int(gehalt)*0.42)

        savee   = int(gehalt)-int(miete)*12-int(fix)*12-int(essen)*52-int(reisen)-steuer
        print("Ersparnisse: " + str(savee))


        promit = round(int(miete)*12  /int(gehalt)*100)
        profix = round(int(fix)*12    /int(gehalt)*100)
        proess = round(int(essen)*52/int(gehalt)*100)
        prorei = round(int(reisen)  /int(gehalt)*100)
        proste = round(int(steuer)  /int(gehalt)*100)

        barmit = int((promit)/4) * "$"
        barfix = int((profix)/4) * "$"
        baress = int((proess)/4) * "$"
        barrei = int((prorei)/4) * "$"
        barste = int((proste)/4) * "$"

        print("Wohnkosten   | €"   + str(miete)    + (  "  | ") + str(promit)    +("%  | ") + barmit)
        print("Abos         | €"   + str(fix)      + (  "  | ") + str(profix)    +("%  | ") + barfix)
        print("Essen        | €"   + str(essen)    + (  "  | ") + str(proess)    +("%  | ") + baress)
        print("Mobilität       | €"   + str(reisen)    + (  "  | ") + str(prorei)    +("%  | ") + barrei)
        print("Steuern      | €"   + str(steuer)   + (  "  | ") + str(proste)    +("%  | ") + barste)
        break

    else :
        print("FUCK \n")
