"""Formulae were adapted from the following paper:
Cavcar, M. (n.d.). The International Standard Atmosphere.
Available at:
http://fisicaatmo.at.fcen.uba.ar/practicas/ISAweb.pdf"""

import numpy as np

def classify_height(height: np.float32) -> str:
  if height < 0:
    raise ValueError("Height cannot be negative.")

  if height >= 11000:
    return "S"
  return "T"

def calculate_temperature(height: np.float32) -> np.float32:
  if classify_height(height) == "ST": return 216.65
  return 288.15 - 0.0065 * height

def calculate_pressure(height: np.float32) -> np.float32:
  p0 = 101300 # In Pa
  p11 = 22632 # In Pa
  T11 = 216.65 # In K
  T0 = 288.15 # In K
  h11 = 11000 # In m

  if classify_height(height) == "T":
    return p0 * (1 - 0.0065 * (height/T0))**5.2561
  if classify_height(height) == "S":
    return p11 * np.exp(-9.80665*(height - h11) / (287.05 * T11))

def calculate_density(height: np.float32) -> np.float32:
  # P = R * d * T
  # d = P / (RT)
  return calculate_pressure(height) / (287.05 * calculate_temperature(height))
