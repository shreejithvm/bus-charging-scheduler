from dataclasses import dataclass

@dataclass
class Bus:
    bus_id: str
    operator: str
    direction: str
    departure_time: str