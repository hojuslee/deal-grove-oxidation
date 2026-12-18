import numpy as np

def calculate_tau(initial_thickness, A, B):
  """
  Calculate the initial time correction value, tau,
  using the initial oxide thickness and parameters.

  Parameters:
    initial_thickness: Initial Oxide Thickness
    A: Characteristic Oxide Thickness
    B: Parabolic Rate Constant

  Returns:
    Initial Time Correction (tau)
  """

  # Check Input Parameters
  
  # Non-Negative Initial Oxide Thickness
  if initial_thickness < 0:
    raise ValueError("Initial thickness cannot be negative.")

  # Positive A/B Values
  if A <= 0 or B <= 0:
    raise ValueError("A and B must be positive.")

  tau = (initial_thickness**2 + A * initial_thickness) / B

  return tau
  

def oxide_thickness(time, A, B, tau=0):
  """
  Calculate the thickness of silicon dioxide (SiO2) 
  using the Deal-Grove model of thermal oxidation.

  Parameters:
    time: Oxidation Time
    A: Characteristic Oxide Thickness
    B: Parabolic Rate Constant
    tau: Initial Oxidation Time Correction
    
  Returns: 
    Oxide Thickness
  """

  time = np.asarray(time, dtype=float) # converts the input time into the created array

  # Check Input Parameters: raises errors if the input values are invalid
  
  # Positive A/B Values
  if A <= 0 or B <= 0:
    raise ValueError("A and B must be positive.")
  
  # Non-Negative Time
  if np.any(time < 0):
    raise ValueError("Oxidation time cannot be negative.")
  
  # Non-Negative Post-Correction Time
  if np.any(time + tau < 0):
    raise ValueError("Time + tau cannot be negative.")
  
  # Deal-Grove Equation
  thickness = ( -A + np.sqrt(A**2 + 4 * B * (time + tau))) / 2
  
  return thickness

