from usage import calculate_usage
from datetime import datetime
from collections import deque
from storage import save_reading


class WaterMeter:

    def __init__(self, meter_id, initial_reading):
        if initial_reading < 0:
            raise ValueError("Reading cannot be negative.")

        self.meter_id = meter_id
        self.__previous_reading = initial_reading
        self.__current_reading = initial_reading

        self.__history = deque(maxlen=10)
        self.__history.append({
            "reading": initial_reading,
            "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })

    def record_reading(self, new_reading):

        if new_reading < self.__current_reading:
            raise ValueError("Reading cannot decrease.")

        self.__previous_reading = self.__current_reading
        self.__current_reading = new_reading

        self.__history.append({
            "reading": new_reading,
            "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })
        save_reading(self.meter_id, new_reading)

    def get_usage(self):
        return calculate_usage(
            self.__previous_reading,
            self.__current_reading
        )

    @property
    def current_reading(self):
        return self.__current_reading

    def get_history(self):
        return list(self.__history)