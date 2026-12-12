from supplier import Supplier


class CsvSupplier(Supplier):
    def __init__(self, name:str):
        super().__init__(name)
        self.__name = name

    def serialize(self) -> dict:
        print("Список продуктов преобразован в формат CSV")
        return self.__products
