from supplier import Supplier


class XmlSupplier(Supplier):
    def __init__(self, name: str, format_file: str):
        super().__init__(name, format_file)
        self.__name = name
        self.__format_file = format_file
        self.__products = dict()

    def serialize_file(self) -> dict:
        print(f"Список продуктов преобразован в формат XML")
        return self.__products
