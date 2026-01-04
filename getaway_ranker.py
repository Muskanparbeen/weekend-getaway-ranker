import pandas as pd

# Load dataset
data = pd.read_csv("travel_data.csv")

def rank_weekend_destinations(source_city):
    # Filter destinations from source city
    city_data = data[data["source_city"].str.lower() == source_city.lower()]

    if city_data.empty:
        print("No data found for this city")
        return

    # Normalization
    city_data["distance_score"] = 1 / city_data["distance_km"]
    city_data["rating_score"] = city_data["rating"] / 5
    city_data["popularity_score"] = city_data["popularity"] / 100

    # Final ranking score
    city_data["final_score"] = (
        0.4 * city_data["distance_score"] +
        0.3 * city_data["rating_score"] +
        0.3 * city_data["popularity_score"]
    )

    ranked = city_data.sort_values("final_score", ascending=False)

    print(f"\nTop Weekend Destinations from {source_city}:\n")
    print(ranked[["place", "distance_km", "rating", "popularity"]].head(5))

# Sample runs
rank_weekend_destinations("Delhi")
rank_weekend_destinations("Mumbai")
rank_weekend_destinations("Bangalore")
