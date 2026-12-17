from warehouse import Warehouse
from csv_supplier import CsvSupplier
from supplier import Supplier
from xml_supplier import XmlSupplier
from json_supplier import JsonSupplier
from product_data import products, milk_category, cookie_category

xml_supplier = XmlSupplier(name="Иван", format_file="XML")
csv_supplier = CsvSupplier(name="Игорь", format_file="CSV")
json_supplier = JsonSupplier(name="Федя", format_file="JSON")

warehouse_13 = Warehouse("Склад-13")


class WarehouseManagement:
    def add_products_to_supplier(
            self, supplier: Supplier, products: list
    ) -> None:
        for product  in products:
            output_product, amount, barcode = product
            supplier.add_product(output_product, barcode, amount,)

    def show_product_in_warehouse(
            self,
            warehouse: Warehouse,
            category: str
    ) -> None:
        warehouse_products = warehouse.get_products_by_category(category)

        print(f"На складе храниться товар категории - {category}:")
        for items in warehouse_products:
            product, quantity = items
            print(f"Продукт: {product} - {quantity} шт.")

    def show_categories_in_warehouse(self, warehouse: Warehouse):
        warehouse_categories = warehouse.get_categories()
        formatted_warehouse_categories = ", ".join(warehouse_categories)
        print(
            f"На складе хранятся категории:"
            f" {formatted_warehouse_categories}"
        )


manager = WarehouseManagement()
manager.add_products_to_supplier(csv_supplier, products)
manager.add_products_to_supplier(xml_supplier, products)
manager.add_products_to_supplier(json_supplier, products)

warehouse_13.deserialize(xml_supplier)

manager.show_categories_in_warehouse(warehouse_13)
manager.show_product_in_warehouse(warehouse_13, cookie_category)