# Lap time
# Fuel consumed per lap
# Number of laps possible with full tank (hint: typical WEC car tank = ~75L)

def wec_calc():
    print("🏁 WEC Lap time Calculator 🏁")

    track_len = float(input("Enter the Track length in Km: "))
    avg_speed = float(input("Enter the average speed of the Track (Km/h): "))
    car_fuel_consumption = float(input("Enter the Car fuel comsumption (L/Km): "))
    tank_cap = 75


    lap_time_hr = track_len / avg_speed
    lap_time_min = lap_time_hr * 60
    min = int(lap_time_min)
    seconds = (lap_time_min - min) * 60 # lap_time_min * 3600


    fuel_lap = track_len * car_fuel_consumption

    laps_with_full_tank = tank_cap / fuel_lap

    print("\n Results")
    print(f"Lap time: {min} min {seconds:.3f}")
    print(f"Fuel consumed per lap: {fuel_lap:.2f}L")
    print(f"Laps with full tank: {laps_with_full_tank:.2f} laps")

wec_calc()