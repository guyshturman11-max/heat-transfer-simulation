class Body:

    def __init__(self, mass, heat_capacity, temperature):
        if mass <= 0:
            raise ValueError(f"Mass must be greater than 0 (got {mass})")

        if heat_capacity <= 0:
            raise ValueError(f"Heat capacity must be greater than 0 (got {heat_capacity})")

        if temperature < 0:
            raise ValueError(f"Temperature must be 0 or higher (got {temperature})")

        self.mass = float(mass)
        self.heat_capacity = float(heat_capacity)
        self.temperature = float(temperature)

    def add_heat(self, heat):
        delta_temperature = heat / (self.mass * self.heat_capacity)
        self.temperature = self.temperature + delta_temperature
        return self.temperature


if __name__ == "__main__":
    test_body = Body(100, 0.15, 200)

    temperature_after_adding = test_body.add_heat(20)
    print("After adding 20 J:", temperature_after_adding)
    print("Expected:         ", 200 + 20 / 15)

    temperature_after_removing = test_body.add_heat(-40)
    print("After adding -40 J:", temperature_after_removing)
    print("Expected:          ", 200 + 20 / 15 - 40 / 15)

    try:
        Body(0, 0.15, 20)
        print("Problem: a body with zero mass was created")
    except ValueError as e:
        print("Invalid mass was rejected:", e)
