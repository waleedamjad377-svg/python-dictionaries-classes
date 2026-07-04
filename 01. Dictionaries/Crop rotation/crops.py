"""Historical trends for crop yields, sale prices, and rotation sequences."""

# Elbon rye is grown as a cover crop and isn't harvested.
kgs_per_hectare = {
    "soybeans": 3100,
    "corn": 11500,
    "oats": 3100,
    "alfalfa hay": 9700,
    "brasetto rye": 4400,
    "cotton": 1800,
    "peanuts": 4700,
    "winter wheat": 5000,
    "wheat": 2600,
    "peas": 2900,
    "potatoes": 50000,
    "sorghum": 6200,
    "barley": 5000
}

# Alfalfa hay is used to feed livestock and isn't sold.
price_per_kg = {
    "soybeans": 0.54,
    "corn": 0.29,
    "oats": 0.20,
    "brasetto rye": 0.26,
    "cotton": 2.06,
    "peanuts": 0.55,
    "winter wheat": 0.33,
    "wheat": 0.37,
    "peas": 0.25,
    "potatoes": 0.22,
    "sorghum": 0.25,
    "barley": 0.24
}

# Alfalfa hay stays in the ground for several years without rotating.
rotation = {
    "corn": "soybeans",
    "soybeans": "oats",
    "oats": "elbon rye",
    "elbon rye": "corn",
    "cotton": "peanuts",
    "peanuts": "sorghum",
    "sorghum": "winter wheat",
    "winter wheat": "cotton",
    "wheat": "peas",
    "peas": "potatoes",
    "potatoes": "brasetto rye",
    "brasetto rye": "barley",
    "barley": "wheat"
}
