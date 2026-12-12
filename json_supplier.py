from supplier import Supplier


class JsonSupplier(Supplier):
    def __init__(self, name: str):
        super().__init__(name)
        self.__name = name

    def serialize(self) -> dict:
        print("Список продуктов преобразован в формат JSON")
        return self.__products
