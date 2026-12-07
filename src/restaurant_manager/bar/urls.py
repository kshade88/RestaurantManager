from django.urls import path
from .views.resources import cocktail, beer, wine, spirit, liqueur, mixer, ingredient, garnish
from .views.dashboard import DashboardView
app_name = 'bar'

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),

    # == Resources ==

    # Spirits
    path('spirits/', spirit.SpiritListView.as_view(), name='spirit-list'),
    path('spirits/<int:pk>/', spirit.SpiritDetailView.as_view(), name='spirit-detail'),
    path('spirits/create/', spirit.SpiritCreateView.as_view(), name='spirit-create'),
    path('spirits/<int:pk>/update/', spirit.SpiritUpdateView.as_view(), name='spirit-update'),
    path('spirits/<int:pk>/delete/', spirit.SpiritDeleteView.as_view(), name='spirit-delete'),
    # Beers
    path('beers/', beer.BeerListView.as_view(), name='beer-list'),
    path('beers/<int:pk>/', beer.BeerDetailView.as_view(), name='beer-detail'),
    path('beers/create/', beer.BeerCreateView.as_view(), name='beer-create'),
    path('beers/<int:pk>/update/', beer.BeerUpdateView.as_view(), name='beer-update'),
    path('beers/<int:pk>/delete/', beer.BeerDeleteView.as_view(), name='beer-delete'),
    # Wines
    path('wines/', wine.WineListView.as_view(), name='wine-list'),
    path('wines/<int:pk>/', wine.WineDetailView.as_view(), name='wine-detail'),
    path('wines/create/', wine.WineCreateView.as_view(), name='wine-create'),
    path('wines/<int:pk>/update/', wine.WineUpdateView.as_view(), name='wine-update'),
    path('wines/<int:pk>/delete/', wine.WineDeleteView.as_view(), name='wine-delete'),
    # Liqueurs
    path('liqueurs/', liqueur.LiqueurListView.as_view(), name='liqueur-list'),
    path('liqueurs/<int:pk>/', liqueur.LiqueurDetailView.as_view(), name='liqueur-detail'),
    path('liqueurs/create/', liqueur.LiqueurCreateView.as_view(), name='liqueur-create'),
    path('liqueurs/<int:pk>/update/', liqueur.LiqueurUpdateView.as_view(), name='liqueur-update'),
    path('liqueurs/<int:pk>/delete/', liqueur.LiqueurDeleteView.as_view(), name='liqueur-delete'),
    # Mixers
    path('mixers/', mixer.MixerListView.as_view(), name='mixer-list'),
    path('mixers/<int:pk>/', mixer.MixerDetailView.as_view(), name='mixer-detail'),
    path('mixers/create/', mixer.MixerCreateView.as_view(), name='mixer-create'),
    path('mixers/<int:pk>/update/', mixer.MixerUpdateView.as_view(), name='mixer-update'),
    path('mixers/<int:pk>/delete/', mixer.MixerDeleteView.as_view(), name='mixer-delete'),
    # Ingredients
    path('ingredients/', ingredient.IngredientListView.as_view(), name='ingredient-list'),
    path('ingredients/<int:pk>/', ingredient.IngredientDetailView.as_view(), name='ingredient-detail'),
    path('ingredients/create/', ingredient.IngredientCreateView.as_view(), name='ingredient-create'),
    path('ingredients/<int:pk>/update/', ingredient.IngredientUpdateView.as_view(), name='ingredient-update'),
    path('ingredients/<int:pk>/delete/', ingredient.IngredientDeleteView.as_view(), name='ingredient-delete'),
    # Garnishes
    path('garnishes/', garnish.GarnishListView.as_view(), name='garnish-list'),
    path('garnishes/<int:pk>/', garnish.GarnishDetailView.as_view(), name='garnish-detail'),
    path('garnishes/create/', garnish.GarnishCreateView.as_view(), name='garnish-create'),
    path('garnishes/<int:pk>/update/', garnish.GarnishUpdateView.as_view(), name='garnish-update'),
    path('garnishes/<int:pk>/delete/', garnish.GarnishDeleteView.as_view(), name='garnish-delete'),
    # Cocktails
    path('cocktails/', cocktail.CocktailListView.as_view(), name='cocktail-list'),
    path('cocktails/<int:pk>/', cocktail.CocktailDetailView.as_view(), name='cocktail-detail'),
    path('cocktails/create/', cocktail.CocktailCreateView.as_view(), name='cocktail-create'),
    path('cocktails/<int:pk>/update/', cocktail.CocktailUpdateView.as_view(), name='cocktail-update'),
    path('cocktails/<int:pk>/delete/', cocktail.CocktailDeleteView.as_view(), name='cocktail-delete'),
    path('cocktails/<int:pk>/costing/', cocktail.CocktailCostingDetailView.as_view(), name='cocktail-costing-detail'),
]