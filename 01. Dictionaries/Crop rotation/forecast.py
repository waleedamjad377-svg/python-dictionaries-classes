"""Forecasts farm yield, revenue, and plantings based on historical data."""

def get_yield_by_crop(hectares_by_crop, kgs_per_hectare):
    """Returns a dictionary of crop to yield in kg based on crop hectarage."""
    crop_yield = {}
    for crop, hectares in hectares_by_crop.items():
        crop_yield[crop] = hectares * kgs_per_hectare.get(crop, 0)

    return crop_yield

def sum_crop_revenue(kgs_by_crop, price_per_kg):
    """Sums the revenue across all crops based on average price per kg."""
    revenue = 0
    price = 0
    total = 0
    for crop, kgs in kgs_by_crop.items():
        price = price_per_kg.get(crop, 0)
        revenue = price * kgs
        total += revenue
    
    
    return total

def rotate_crops(hectares_by_crop, rotation):
    """Returns a planting that replaces each crop with its rotation mapping."""
    newplanting = {}
    for crop, hectares in hectares_by_crop.items():
        nextcrop = rotation.get(crop, crop)
        newplanting[nextcrop] = hectares
    return newplanting
