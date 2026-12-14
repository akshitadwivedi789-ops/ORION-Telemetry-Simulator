
from dataclasses import dataclass


@dataclass
class Telemetry:
    mission: str
    timestamp: int
    altitude: float
    velocity: float
    acceleration: float
    temperature: float
    pressure: float
    fuel: float
    battery: float
    stage: str



def parse_packet(packet):
    result = packet.split(",")
    result[1] = int(result[1])

    for i in range (2, 9):
        result[i] = float(result[i])
        result[i] = round(result[i], 2)

    return Telemetry(*result)




