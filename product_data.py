from product import Product


milk_category = "Молоко"
cookie_category = "Печенье"
paper_category = "Бумага"
bread_category = "Хлеб"
wood_category = "Дерево"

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
    name="Овсянное печенье",
    category=cookie_category,
    storage_temperature=10,
    storage_humidity=5
)

amount_domic_v_derevne = 10
amount_milka = 20
amount_bumaga = 5
amount_borodinsky = 15
amount_doska = 7
amount_ovsaynoe_pechene = 10

barcode_domic_v_derevne = 123
barcode_milka = 657
barcode_bumaga = 888
barcode_borodinsky = 410
barcode_doska = 101
barcode_ovsaynoe_pechene = 100

products = [
    (domic_v_derevne, amount_domic_v_derevne, barcode_domic_v_derevne),
    (milka, amount_milka, barcode_milka),
    (bumaga, amount_bumaga, barcode_bumaga),
    (borodinsky, amount_borodinsky, barcode_borodinsky),
    (doska, amount_doska, barcode_doska),
    (ovsaynoe_pechene, amount_ovsaynoe_pechene, barcode_ovsaynoe_pechene)
]
