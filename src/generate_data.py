import random

def generate_trip(trip_id):
    """Simulate telemetry for a single EV trip."""
    distance_km = round(random.uniform(5, 150), 1)
    avg_speed_kmh = round(random.uniform(20, 100), 1)
    temperature_c = round(random.uniform(5, 40), 1)
    elevation_gain_m = round(random.uniform(0, 500), 1)
    driving_style = random.choice(["eco", "normal", "aggressive"])

    battery_used_pct = calculate_battery_usage(
        distance_km, avg_speed_kmh, temperature_c, elevation_gain_m, driving_style
    )

    return {
        "trip_id": trip_id,
        "distance_km": distance_km,
        "avg_speed_kmh": avg_speed_kmh,
        "temperature_c": temperature_c,
        "elevation_gain_m": elevation_gain_m,
        "driving_style": driving_style,
        "battery_used_pct": battery_used_pct,
    }


def calculate_battery_usage(distance_km, avg_speed_kmh, temperature_c, elevation_gain_m, driving_style):
    """Estimate % battery used for a trip, based on physics-inspired factors."""

    # Base consumption: roughly 0.2% battery per km at ideal conditions
    base_usage = distance_km * 0.2

    # Speed penalty: drag increases non-linearly above ~70 km/h
    if avg_speed_kmh > 70:
        speed_penalty = (avg_speed_kmh - 70) * 0.05
    else:
        speed_penalty = 0

    # Temperature penalty: cold and very hot both hurt efficiency
    if temperature_c < 15:
        temp_penalty = (15 - temperature_c) * 0.1
    elif temperature_c > 35:
        temp_penalty = (temperature_c - 35) * 0.08
    else:
        temp_penalty = 0

    # Elevation penalty: climbing costs energy
    elevation_penalty = elevation_gain_m * 0.01

    # Driving style multiplier
    style_multiplier = {
        "eco": 0.85,
        "normal": 1.0,
        "aggressive": 1.25,
    }[driving_style]

    total = (base_usage + speed_penalty + temp_penalty + elevation_penalty) * style_multiplier

    # Add small random noise to simulate real-world variability
    noise = random.uniform(-1, 1)
    total += noise

    # Battery usage can't be negative or exceed 100%
    total = max(0, min(total, 100))

    return round(total, 2)


import csv

def generate_dataset(num_trips, output_path):
    """Generate multiple trips and save them to a CSV file."""
    trips = [generate_trip(i) for i in range(1, num_trips + 1)]

    # Get column names from the first trip's dictionary keys
    fieldnames = trips[0].keys()

    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(trips)

    print(f"Generated {num_trips} trips → saved to {output_path}")


if __name__ == "__main__":
    generate_dataset(num_trips=500, output_path="data/trips.csv")