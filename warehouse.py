from warehouse_management.supplier import Supplier


class Warehouse:
    def __init__(self, name: str):
        self.__name = name
        self.__products = dict()

    def deserialize(self, supplier: Supplier) -> None:
        products = supplier.serialize_file()
        format_file = supplier.get_format_file()

        match format_file:
            case "CSV": self.__csv_convert(products)
            case "XML": self.__xml_convert(products)
            case "JSON": self.__json_convert(products)

    def get_products_by_category(self, input_category: str) -> list[tuple[str, int]]:
        products = []

        for items in self.__products.values():
            product, amount = items
            product_category = product.get_category()

            if product_category == input_category:
                product_name = product.get_name()
                products.append((product_name, amount))

        return products

    def get_categories(self) -> set:
        categories = set()

        for _, items in self.__products.items():
            product, _ = items
            category = product.get_category()
            categories.add(category)

        return categories

    def get_name(self) -> str:
        return self.__name

    def __xml_convert(self, products: dict):
        print(f"Файл десериализован из формата - XML")
        self.__products = products

    def __csv_convert(self, products: dict):
        print(f"Файл десериализован из формата - CSV")
        self.__products = products

    def __json_convert(self, products: dict):
        print(f"Файл десериализован из формата - JSON")
        self.__products = products
