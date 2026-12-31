from building import AcademicBuilding, Library, Hostel
from usage import check_usage


buildings = [
    AcademicBuilding("Academic Block", "M101", 1000),
    Library("Central Library", "M102", 2000),
    Hostel("Boys Hostel", "M103", 3000)
]

new_readings = [1350, 2250, 3550]

for building, reading in zip(buildings, new_readings):

    building.add_reading(reading)

    water_used = building.get_building_usage()
    limit = building.get_usage_limit()

    status = check_usage(water_used, limit)

    print("\nBuilding:", building.building_name)
    print("Water Used:", water_used, "litres")
    print("Usage Limit:", limit, "litres")
    print("Status:", status)
    print("\nCurrent Meter Reading:")

for building in buildings:
    print(
        building.building_name,
        building.meter.current_reading
    )
    print("\nMeter Reading History:")

for building in buildings:
    print("\n", building.building_name)

    for record in building.meter.get_history():
        print(record["reading"], "-", record["time"])