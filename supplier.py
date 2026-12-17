from product import Product


class Supplier:
    def __init__(self, name: str, format_file: str):
        self.__name = name
        self.__format_file = format_file
        self.__products = dict()

    def add_product(
            self,
            product: Product,
            barcode: int,
            amount: int,
    ) -> None:
        self.__products[barcode] = [product, amount]

    def serialize_file(self) -> dict:
        print(f"Список продуктов преобразован в формат")
        return self.__products

    def get_format_file(self) -> str:
        return self.__format_file

    def __str__(self):
        return self.__name