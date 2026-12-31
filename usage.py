def calculate_usage(previous_reading, current_reading):
    if current_reading < previous_reading:
        raise ValueError("Current reading cannot be less than previous reading.")

    water_used = current_reading - previous_reading
    return water_used


def check_usage(water_used, usage_limit):
    if water_used > usage_limit:
        return "High Usage"
    else:
        return "Normal Usage"