import crops
import farms
import forecast

planting = farms.iowa

year = int(input("Of how many years you want the records? "))

# Forecast farm revenue for the next 6 years based on crop distribution.
for year in range(1, year+1):
    for crop, hectares in planting.items():
        print(f"{hectares} hectares of {crop}")

    crop_kgs = forecast.get_yield_by_crop(planting, crops.kgs_per_hectare)
    total_revenue = forecast.sum_crop_revenue(crop_kgs, crops.price_per_kg)
    print(f"YEAR {year} REVENUE: ${total_revenue}\n")

    # Change the crops planted in each field to promote soil health.
    planting = forecast.rotate_crops(planting, crops.rotation)
