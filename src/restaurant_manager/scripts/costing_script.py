from bar.services import calculate_cocktail_cost, cocktail_cost_plan, get_cocktail_ingredient_information
from bar.models import Cocktail
from pprint import pprint
def run():
    cocktail = Cocktail.objects.get(pk=17)
    cost_plan = cocktail_cost_plan(cocktail)
    cocktail_info = get_cocktail_ingredient_information(cocktail)
    print(f"Cost plan for cocktail {cocktail.product}:")
    pprint(cost_plan)
    cocktail_cost = calculate_cocktail_cost(cocktail)
    print(f"Total cost for cocktail {cocktail.product}: {cocktail_cost}")