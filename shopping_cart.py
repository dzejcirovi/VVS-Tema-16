class Product:
    def __init__(self, product_id):
        if not  product_id:
            raise ValueError("Proizvod mora imati id.")
        self.product_id=product_id