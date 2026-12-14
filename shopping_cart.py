class Product:
    def __init__(self, product_id, cijena, kolicina=1):
        if not  product_id:
            raise ValueError("Proizvod mora imati id.")
        if cijena<0:
            raise ValueError("Cijena ne moze biti negativna.")
        self.kolicina=kolicina
        self.cijena=float(cijena)
        self.product_id=product_id


        def ukupna_cijena(self):
            return self.kolicina*self.cijena

class ShoppingCart():
    def __init__(self, products=None):
        self.products=products

    def ukupno(self):
        return sum(product.ukupna_cijena() for product in self.products)

    def add(self, product):
        self.products.append(product)