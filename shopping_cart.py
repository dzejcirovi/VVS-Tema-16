class Product:
    def __init__(self, product_id, cijena):
        if not  product_id:
            raise ValueError("Proizvod mora imati id.")
        if cijena<0:
            raise ValueError("Cijena ne moze biti negativna.")
        self.cijena=float(cijena)
        self.product_id=product_id