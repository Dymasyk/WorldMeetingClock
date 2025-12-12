from datetime import datetime, timedelta

class TimeController:
    def __init__(self):
        self.cities_db = {
            "Kyiv": 2,      # UTC+2
            "London": 0,    # UTC+0
            "New York": -5, # UTC-5
            "Tokyo": 9      # UTC+9
        }

    def get_time_for_city(self, city_name, slider_offset_hours):
        base_offset = self.cities_db.get(city_name, 0)
        utc_now = datetime.utcnow()
        total_offset = base_offset + slider_offset_hours
        city_time = utc_now + timedelta(hours=total_offset)
        return city_time.strftime("%H:%M")

    def is_working_hour(self, time_str):
        hour = int(time_str.split(":")[0])
        return 9 <= hour < 18