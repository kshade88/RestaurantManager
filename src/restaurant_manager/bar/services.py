from inventory.models import StockItem, InventoryStock, OrderItem
from products.models import Product
from django.db import transaction, connection
from django.test.utils import CaptureQueriesContext
from recipe.models import Recipe, RecipeItem
from units.choices import RECIPE_UNITS, CulinaryUnit
from .models import Spirit, Beer, Wine, Cocktail
from inventory.services import consume_product_inventory, calculate_product_unit_cost
from units.conversions import convert_volume, convert_to_base_unit, convert_dash_to_volume
from django.db.models import Prefetch


def get_cocktail_ingredient_information(cocktail):
    ingredient_info = (
        Cocktail.objects
        .select_related("recipe")
        .prefetch_related(
            Prefetch(
                "recipe__ingredients",
                queryset=RecipeItem.objects
                .select_related("product")
                .prefetch_related(
                    Prefetch(
                        "product__stock_items",
                        queryset=StockItem.objects.select_related(
                            "inventory_stock"
                        ),
                    )
                ),
        )
    )
    .get(pk=cocktail.pk))
    return ingredient_info

def consumption_plan(cocktail_info):
    plan = []
    for item in cocktail_info.recipe.recipe_items.all():
        if not item.product.stock_items.exists():
            continue
        product = item.product

        if item.units == CulinaryUnit.DASH:
            quantity = convert_dash_to_volume(item.quantity)
        else:
            quantity = convert_to_base_unit(item.quantity, item.units)
        plan.append({
            "product": product,
            "required_quantity": quantity,
        })
    return plan

@transaction.atomic
def consume_cocktail(cocktail):
    info = get_cocktail_ingredient_information(cocktail)
    plan = consumption_plan(info)
    for item in plan:
        consume_product_inventory(item["product"], item["required_quantity"])

def cocktail_cost_plan(cocktail_info):
    plan = []
    for item in cocktail_info.recipe.recipe_items.all():
        if not item.product.stock_items.exists():
            continue
        product = item.product.product_name

        if item.units == CulinaryUnit.DASH:
            required_quantity = convert_dash_to_volume(item.quantity)
        else:
            required_quantity = convert_to_base_unit(item.quantity, item.units)

        
        product_cost_per_base_unit = calculate_product_unit_cost(item.product)
        ingredient_cost = product_cost_per_base_unit * required_quantity
        plan.append({
                "recipe_required_quantity": item.quantity,
                "product": product,
                "required_quantity": required_quantity,
                "product_cost_per_base_unit": product_cost_per_base_unit,
                "ingredient_cost": ingredient_cost
            })
    return plan
    

def calculate_cocktail_cost(cocktail):
    info = get_cocktail_ingredient_information(cocktail)
    cost_plan = cocktail_cost_plan(info)
    total_cost = sum(item["ingredient_cost"] for item in cost_plan if item["ingredient_cost"] is not None)
    return total_cost
    


