# Silicon Thermal Oxidation Parameters

import numpy as np

# Units
#  A: micrometer
#  B: micrometer ^2 / min

# B0: micrometer ^2 / min
# EB: eV
# C0: micrometer / min
# EBA: eV

# Boltzmann Constant in eV/K
kB = 8.617333262e-5

# Dry Oxidation Constants
B0_DRY = 12.87
EB_DRY = 1.23
C0_DRY = 1.04e+5
EBA_DRY = 2.0

# Wet Oxidation Constants
B0_WET = 7.0
EB_WET = 0.78
C0_WET = 2.95e+6
EBA_WET = 2.05


# temperature is in K.
def calculate_oxidation_parameters(temperature, oxidation_type="dry"):
  """
  Calculate temperature-dependent Deal-Grove parameters.

  Parameters:
    temperature: Oxidation Temperature (K)
    oxidation_type: Oxidation Environment ("dry" or "wet")

    Returns:
      A: Characteristic Oxide Thickness (micrometer)
      B: Parabolic Rate Constant (micrometer ^2 / min)
  """

  # Invalid Temperature
  if temperature <= 0:
    raise ValueError("Temperature must be positive.")

  # Dry Oxidation Parameter Calculation
  if oxidation_type == "dry":
    B0, EB, C0, EBA = B0_DRY, EB_DRY, C0_DRY, EBA_DRY

  # Wet Oxidation Parameter Calculation
  elif oxidation_type == "wet":
    B0, EB, C0, EBA = B0_WET, EB_WET, C0_WET, EBA_WET

  # Invalid Oxidation Type
  else:
    raise ValueError("Oxidation type must be dry or wet.")

  # B Calculation
  B = B0 * np.exp(-EB / (kB * temperature))

  # B/A Calculation
  B_over_A = C0 * np.exp(-EBA / (kB * temperature))

  A = B / B_over_A

  return A, B
