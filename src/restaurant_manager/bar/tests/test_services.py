from decimal import Decimal

from django.test import TestCase
from products.models import Product
from inventory.models import StockItem, InventoryStock
from recipe.models import Recipe, RecipeItem
from bar.models import Cocktail
from bar.services import consume_cocktail, get_cocktail_ingredient_information, consumption_plan
from units.choices import VolumeUnit, CulinaryUnit

class BarConsumptionServicesTestCase(TestCase):
    def setUp(self):
        self.stock_item = StockItem.objects.create(
                                            product=Product.objects.create(product_name="Bourbon"),
                                            size="1",
                                            units=VolumeUnit.LITER,
                                            current_average_unit_cost=8
                                            )
        self.inventory_stock = InventoryStock.objects.create(
                                                    stock_item=self.stock_item, 
                                                    quantity=10)
        self.stock_item2 = StockItem.objects.create(product=Product.objects.create(
                                            product_name="Bitters"),
                                            size="375",
                                            units=VolumeUnit.MILLILITER,
                                            current_average_unit_cost=12
                                            )
        self.inventory_stock2 = InventoryStock.objects.create(
                                                    stock_item=self.stock_item2, 
                                                    quantity=5)
        
        self.recipe = Recipe.objects.create(recipe_name="Old Fashioned Recipe")
                                            
        self.recipe_item1 = RecipeItem.objects.create(
                                            product=self.stock_item.product,
                                            recipe=self.recipe,
                                            quantity=2,
                                            units=VolumeUnit.FLUID_OUNCE
        )
        self.recipe_item2 = RecipeItem.objects.create(
                                            product=self.stock_item2.product,
                                            recipe=self.recipe,
                                            quantity=1,
                                            units=CulinaryUnit.DASH
        )
        self.recipe_item3 = RecipeItem.objects.create(
                                            product=Product.objects.create(product_name="Simple Syrup"),
                                            recipe=self.recipe,
                                            quantity=1,
                                            units=VolumeUnit.FLUID_OUNCE
        )
        self.cocktail = Cocktail.objects.create(product=Product.objects.create(product_name="Old Fashioned"), recipe=self.recipe)

    def test_consumption_plan_includes_only_stock_items(self):
        info = get_cocktail_ingredient_information(self.cocktail)
        plan = consumption_plan(info)
        products = [item['product'] for item in plan]
        self.assertIn(self.stock_item.product, products)
        self.assertIn(self.stock_item2.product, products)
        self.assertNotIn(self.recipe_item3.product, products)
        self.assertEqual(len(products), 2)

    def test_consumption_plan_converts_quanities_correctly(self):
        info = get_cocktail_ingredient_information(self.cocktail)
        plan = consumption_plan(info)
        for item in plan:
            if item['product'] == self.stock_item.product:
                self.assertEqual(item['required_quantity'], Decimal('59.147'))
            if item['product'] == self.stock_item2.product:
                self.assertEqual(item['required_quantity'], Decimal('1'))

    def test_consume_cocktail_reduces_inventory(self):
        consume_cocktail(self.cocktail)
        self.inventory_stock.refresh_from_db()
        self.inventory_stock2.refresh_from_db()
        self.assertEqual(self.inventory_stock.quantity, Decimal('9.941'))
        self.assertEqual(self.inventory_stock2.quantity, Decimal('4.997'))

    def test_consume_cocktail_rolls_back_on_insufficient_inventory(self):
        self.inventory_stock2.quantity = Decimal('0')
        self.inventory_stock2.save()
        with self.assertRaises(ValueError):
            consume_cocktail(self.cocktail)
        self.inventory_stock.refresh_from_db()
        self.inventory_stock2.refresh_from_db()
        self.assertEqual(self.inventory_stock.quantity, Decimal('10'))
        self.assertEqual(self.inventory_stock2.quantity, Decimal('0'))