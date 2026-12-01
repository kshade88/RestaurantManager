from recipe.models import Recipe, RecipeItem
from units.choices import RECIPE_UNITS
from bar.models import Spirit, Beer, Wine, Cocktail
from products.models import Product
from bar.services import get_cocktail_ingredient_information, consume_cocktail

def run():
    cocktail = Cocktail.objects.get(pk=17)  # Replace with the actual cocktail ID you want to check
    print(cocktail)
    ingredient_info = get_cocktail_ingredient_information(cocktail)
    print(f"Cocktail: {cocktail}")
    print(f"Recipe: {cocktail.recipe}")

    for item in cocktail.recipe.recipe_items.all():
        print(f"  RecipeItem: {item}")
        print(f"    Product: {item.product}")

        for sku in item.product.stock_items.all():
            print(f"      SKU: {sku}")
            print(f"      Stock: {sku.inventory_stock}")

    consume_cocktail(cocktail)

    print(f"Consumed cocktail: {cocktail}")

    ingredient_info = get_cocktail_ingredient_information(cocktail)
    print(f"Cocktail: {cocktail}")
    print(f"Recipe: {cocktail.recipe}")
    for item in cocktail.recipe.recipe_items.all():
        print(f"  RecipeItem: {item}")
        print(f"    Product: {item.product}")

        for sku in item.product.stock_items.all():
            print(f"      SKU: {sku}")
            print(f"      Stock: {sku.inventory_stock}")

