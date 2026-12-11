class Product:
    def __init__(
            self,
            name: str,
            category: str,
            storage_temperature: float = None,
            storage_humidity: float = None
    ):
        self.__name = name
        self.__category = category
        self.__storage_temperature = storage_temperature
        self.__storage_humidity = storage_humidity

    def get_name(self) -> str:
        return self.__name

    def get_category(self) -> str:
        return self.__category

    def get_storage_temperature(self) -> float:
        return self.__storage_temperature

    def get_storage_humidity(self) -> float:
        return self.__storage_humidity
