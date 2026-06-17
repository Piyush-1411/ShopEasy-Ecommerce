
from store.models import Product

# Delete existing products
Product.objects.all().delete()

products = [

# Electronics
{
    "name": "iPhone 15",
    "price": 79999,
    "category": "electronics",
    "description": "Apple smartphone with A16 chip and dual camera system.",
    "stock": 10,
    "image": "product_images/Iphone15.png"
},
{
    "name": "Samsung Galaxy S25",
    "price": 74999,
    "category": "electronics",
    "description": "Premium Samsung flagship smartphone.",
    "stock": 8,
    "image": "product_images/s25.png"
},
{
    "name": "OnePlus 13",
    "price": 69999,
    "category": "electronics",
    "description": "High-performance Android smartphone.",
    "stock": 12,
    "image": "product_images/oneplus13.png"
},
{
    "name": "Sony WH-1000XM5",
    "price": 29999,
    "category": "electronics",
    "description": "Industry-leading noise cancelling headphones.",
    "stock": 15,
    "image": "product_images/sony_wh1000xm5.png"
},
{
    "name": "Apple AirPods Pro 2",
    "price": 24999,
    "category": "electronics",
    "description": "Premium wireless earbuds.",
    "stock": 20,
    "image": "product_images/airpods_pro2.png"
},
{
    "name": "Apple Watch Series 10",
    "price": 49999,
    "category": "electronics",
    "description": "Advanced smartwatch with fitness tracking.",
    "stock": 7,
    "image": "product_images/apple_watch_10.png"
},

# Books
{
    "name": "Atomic Habits",
    "price": 499,
    "category": "books",
    "description": "Build better habits and break bad ones.",
    "stock": 50,
    "image": "product_images/atomic_habits.png"
},
{
    "name": "The Psychology of Money",
    "price": 450,
    "category": "books",
    "description": "Timeless lessons on wealth and happiness.",
    "stock": 40,
    "image": "product_images/psychology_of_money.png"
},
{
    "name": "Rich Dad Poor Dad",
    "price": 399,
    "category": "books",
    "description": "Personal finance classic.",
    "stock": 35,
    "image": "product_images/rich_dad_poor_dad.png"
},

# Clothes
{
    "name": "Nike Air Max",
    "price": 8999,
    "category": "clothes",
    "description": "Comfortable running shoes.",
    "stock": 20,
    "image": "product_images/nike_air_max.png"
},
{
    "name": "Adidas Running Shoes",
    "price": 7499,
    "category": "clothes",
    "description": "Lightweight running shoes.",
    "stock": 18,
    "image": "product_images/adidas_running_shoes.png"
},

# Groceries
{
    "name": "Tata Salt",
    "price": 30,
    "category": "groceries",
    "description": "Iodized table salt.",
    "stock": 100,
    "image": "product_images/tata_salt.png"
},
{
    "name": "Aashirvaad Atta",
    "price": 450,
    "category": "groceries",
    "description": "Whole wheat flour.",
    "stock": 60,
    "image": "product_images/aashirvaad_atta.png"
},
{
    "name": "Fortune Sunflower Oil",
    "price": 180,
    "category": "groceries",
    "description": "Healthy cooking oil.",
    "stock": 80,
    "image": "product_images/fortune_oil.png"
},

# Beauty
{
    "name": "Minimalist Vitamin C Serum",
    "price": 699,
    "category": "beauty",
    "description": "Brightening facial serum.",
    "stock": 25,
    "image": "product_images/minimalist_serum.png"
},
{
    "name": "Cetaphil Face Wash",
    "price": 399,
    "category": "beauty",
    "description": "Gentle daily cleanser.",
    "stock": 30,
    "image": "product_images/cetaphil_face_wash.png"
},
{
    "name": "Mamaearth Shampoo",
    "price": 349,
    "category": "beauty",
    "description": "Natural onion shampoo.",
    "stock": 25,
    "image": "product_images/mamaearth_shampoo.png"
},
]

for product in products:
    Product.objects.create(**product)

print("Products added successfully!")

