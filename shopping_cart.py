APP_NAME="ShoppingCart"
APP_VERSION="1.0.0"
KATEGORIJE={"hrana","odjeca","tehnika","ostalo"}
MAX_KOLICINA=99
PODRZANE_VALUTE=("KM", "EUR")
MESSAGES = {
    "empty_cart": "Korpa je prazna. Dodajte proizvod prije plaćanja.",
    "invalid_coupon": "Kupon nije važeći.",
    "added": "Proizvod je dodat u korpu.",
    "removed": "Proizvod je uklonjen iz korpe.",
}


def message(key):
    return MESSAGES[key]
def validacija_kolicine(kolicina):
    if isinstance(kolicina,bool) or not isinstance(kolicina,int):
        raise ValueError("Kolicina mora biti cijeli broj.")
    if kolicina<=0:
        raise ValueError("Kolicina mora biti veca od nule.")
    if kolicina>MAX_KOLICINA:
        raise ValueError("Kolicina ne moze biti veca od 99.")
    return kolicina


class Product:
    def __init__(self, product_id, cijena, kolicina=1, kategorija="ostalo", naziv="", valuta="KM"):
        if not  product_id:
            raise ValueError("Proizvod mora imati id.")
        if cijena<0:
            raise ValueError("Cijena ne moze biti negativna.")
        if kategorija not in KATEGORIJE:
            raise ValueError("Nepoznata kategorija.")
        if valuta not in PODRZANE_VALUTE:
            raise ValueError("Napodrzana valuta.")
        self.kategorija= kategorija
        self.kolicina=validacija_kolicine(kolicina)
        self.cijena=float(cijena)
        self.product_id=product_id
        self.naziv= naziv or product_id
        self.valuta= valuta

    def ukupna_cijena(self):
        return self.kolicina*self.cijena

class ShoppingCart():
    def __init__(self, products=None):
        self.products=list(products or [])

    def ukupno(self):
        if self.je_li_prazna():
            return 0
        return sum(product.ukupna_cijena() for product in self.products)

    def add(self, product):
        self.products.append(product)
        return message("added")

    def remove(self, product_id):
        for index, product in enumerate(self.products):
            if product.product_id==product_id:
                self.products.pop(index)
                return message("removed")
            
        raise ValueError("Proizvod nije u korpi.")

    def je_li_prazna(self):
        return len(self.products)==0

    def opis(self):
        if self.je_li_prazna():
            return message("empty_cart")
        linije =[]

        for product in self.products:
            linije.append(
                f"{product.naziv} x{product.kolicina}= "
                f"{formatiranje_cijene(product.ukupna_cijena(),product.valuta)}"


            )
        linije.append(f"Ukupno: {formatiranje_cijene(self.ukupno())}")
        return "\n".join(linije)

    def racun(self):
        if self.je_li_prazna():
            return{
                "cijena": 0,
                "snizeno": 0,
                "postarina": 0,
                "pdv": 0,
                "ukupno": 0,
                "items": message("empty_cart")



            }
        cijena = self.ukupno()
        snizeno= popust(cijena)
        postarina=cijena_dostave(snizeno)
        za_platiti= snizeno+postarina
        pdv=taksa(za_platiti)
        finalna_cijena=round(za_platiti+pdv,2)
        return{
            "cijena": cijena,
            "snizeno": snizeno,
            "postarina": postarina,
            "pdv": pdv,
            "ukupno": finalna_cijena,
            "items": self.opis(),
        }
    
DISCOUNT_TRESHOLD=100
DISCOUNT_RATE=0.1
VELIKI_TRESHOLD=500
VELIKI_RATE=0.2

def popust(cijena):
    if cijena >= DISCOUNT_TRESHOLD:
        stopa = VELIKI_RATE if cijena >= VELIKI_TRESHOLD else DISCOUNT_RATE
        return round(cijena * (1 - stopa), 2)
    return cijena

FREE_SHIPPING_FROM=200
STANDARD_SHIPPING=10

def cijena_dostave(cijena):
    if cijena<=0 or cijena>=FREE_SHIPPING_FROM:
        return 0
    return STANDARD_SHIPPING

TAX_RATE=0.17

def taksa(cijena):
    return round(cijena*TAX_RATE,2)



def ukupni_trosak(cijena):
    poslije_popusta=popust(cijena)
    za_platiti= poslije_popusta+cijena_dostave(poslije_popusta)
    return round(za_platiti+taksa(za_platiti),2)


KUPONI={
"SAVE10":0.1,


}

def validacija_kupona(kod):
    if kod is None or not str(kod).strip():
        raise ValueError("Kupon nije validan.")
    normalizovano=str(kod).strip().upper()
    if normalizovano not in KUPONI:
        raise ValueError(message("invalid_coupon"))
    return normalizovano

def iskoristi_kupon(cijena, kod):
    normalizovano=validacija_kupona(kod)
    return cijena*(1-KUPONI[normalizovano])


def formatiranje_cijene(cijena, valuta="KM"):
    if valuta not in PODRZANE_VALUTE:
        raise ValueError("Nepodrzana valuta.")
    return f"{cijena:.2f} {valuta}"


class Narudzba:
    _brojac=1000

    def __init__(self, korpa):
        Narudzba._brojac+=1
        self.order_id=f"ORD-{Narudzba._brojac}"
        self.korpa=korpa
        self.sazetak = korpa.racun()

def potvrda_narudzbe(narudzba):
    if narudzba.korpa.je_li_prazna():
        return message("empty_cart")
    return(
        f"Narudžba {narudzba.order_id} je spremna. "
        f"Iznos: {formatiranje_cijene(narudzba.sazetak['ukupno'])}."
    )
        