from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self) -> "Light":
        order = {
            Light.RED: Light.GREEN,
            Light.GREEN: Light.AMBER,
            Light.AMBER: Light.RED,
        }
        return order[self]

    @property
    def seconds(self) -> int:
        durations = {
            Light.RED: 30,    # Replace with the value from the prompt
            Light.GREEN: 25,
            Light.AMBER: 5,   # Replace with the value from the prompt
        }
        return durations[self]


light = Light.RED
for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()