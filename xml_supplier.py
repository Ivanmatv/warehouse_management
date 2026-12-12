from supplier import Supplier


class XmlSupplier(Supplier):
    def __init__(self, name: str):
        super().__init__(name)
        self.__name = name

    def serialize(self) -> dict:
        print(f"Список продуктов преобразован в формат XML")
        return self.__products

