from product import Product


milk_category = "Milk"
cookie_category = "Cookie"
paper_category = "Paper"
bread_category = "Bread"
wood_category = "Wood"

domic_v_derevne = Product(
    name="Домик в деревне",
    category=milk_category,
    storage_temperature=5
)
milka = Product(
    name="Milka",
    category=cookie_category,
    storage_temperature=10,
    storage_humidity=5
)
bumaga = Product(
    name="Бумага",
    category=paper_category,
    storage_humidity=5
)
borodinsky = Product(
    name="Бородинский",
    category=bread_category,
    storage_humidity=10
)
doska = Product(
    name="Брус",
    category=wood_category,
    storage_temperature=10,
    storage_humidity=5
)
ovsaynoe_pechene = Product(
    name="Овсянное",
    category=cookie_category,
    storage_temperature=10,
    storage_humidity=5
)

supplier_products = [
    (domic_v_derevne, 10),
    (milka, 20),
    (bumaga, 5),
    (borodinsky, 15),
    (doska, 7),
    (ovsaynoe_pechene, 10)
]
