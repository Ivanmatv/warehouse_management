from supplier import Supplier


class CsvSupplier(Supplier):
    def __init__(self, name: str, format_file: str):
        super().__init__(name, format_file)
        self.__name = name
        self.__format_file = format_file
        self.__products = dict()

    def serialize(self) -> dict:
        print("Список продуктов преобразован в формат CSV")
        return self.__products
