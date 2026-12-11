from product import Product


class Supplier:
    def __init__(self, name: str):
        self.__name = name
        self.__products: dict = dict()

    def add_product(
            self,
            product: Product,
            barcode: int,
            amount: int,
    ) -> None:
        self.__products[barcode] = [product, amount]

    def serialize(self) -> dict:
        print(f"Список продуктов преобразован в формат")
        return self.__products

    def __str__(self):
        return self.__name