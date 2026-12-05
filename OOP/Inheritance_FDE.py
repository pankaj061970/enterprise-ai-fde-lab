
#Parent class: Every delivery van has basic trip info
class DeliveryVan:
    def __init__(self, van_id, start_km, end_km):
        self.van_id = van_id
        self.start_km = start_km
        self.end_km = end_km

    def distance_traveled(self):
        return self.end_km - self.start_km


class MedicalVan(DeliveryVan):
    def __init__(self, van_id, start_km, end_km, end_temperature):
        super().__init__(van_id, start_km, end_km)
        self.end_temperature = end_temperature

    def is_vaccine_safe(self):
        return self.end_temperature <= 8  # Vaccines are safe if temperature is 8°C or below


Van1 = MedicalVan("Sameer_01", 1000, 1500, 5)
print("Distance traveled by van:", Van1.distance_traveled(), "km")
if Van1.is_vaccine_safe():
    print("Vaccines are safe for delivery.")



Van2 = MedicalVan("Sameer_02", 100, 150, 10)
print("Distance traveled by van:", Van2.distance_traveled(), "km")
if Van2.is_vaccine_safe():
    print("Vaccines are safe for delivery.")
else:
    print("Vaccines are NOT safe for delivery....Please call the supplier to check the vaccines and take necessary action.")