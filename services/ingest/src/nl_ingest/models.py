from datetime import datetime
from typing import Self

from pydantic import BaseModel, model_validator


class HourlyWeather(BaseModel):
    time: list[datetime]
    temperature_2m: list[float | None]

    @model_validator(mode="after")
    def check_lengths(self) -> Self:
        if len(self.time) != len(self.temperature_2m):
            raise ValueError("time and temperature_2m must have the same length")
        return self


class WeatherResponse(BaseModel):
    latitude: float
    longitude: float
    hourly: HourlyWeather
