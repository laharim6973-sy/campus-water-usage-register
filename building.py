from meter import WaterMeter


class Building:

    default_usage_limit = 300

    def __init__(self, building_name, meter_id, initial_reading):
        self.building_name = building_name
        self.meter = WaterMeter(meter_id, initial_reading)

    def add_reading(self, new_reading):
        self.meter.record_reading(new_reading)

    def get_building_usage(self):
        return self.meter.get_usage()

    def get_usage_limit(self):
        return Building.default_usage_limit

    @classmethod
    def set_default_limit(cls, limit):
        cls.default_usage_limit = limit


class AcademicBuilding(Building):

    def get_usage_limit(self):
        return 300


class Library(Building):

    def get_usage_limit(self):
        return 200


class Hostel(Building):

    def get_usage_limit(self):
        return 500