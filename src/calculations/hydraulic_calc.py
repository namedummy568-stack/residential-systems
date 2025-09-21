def calculate_flow_rate(diameter_inches, velocity_fps):
    """
    Calculates the water flow rate in gallons per minute (GPM).

    Args:
        diameter_inches (float): Pipe diameter in inches.
        velocity_fps (float): Water velocity in feet per second.

    Returns:
        float: Flow rate in gallons per minute (GPM).
    """
    radius_feet = (diameter_inches / 12) / 2
    area_sq_ft = 3.14159 * (radius_feet ** 2)
    flow_cfs = area_sq_ft * velocity_fps
    flow_gpm = flow_cfs * 448.831
    return flow_gpm

def calculate_pressure_drop(flow_gpm, length_feet, diameter_inches, roughness_coefficient=150):
    """
    Calculates the pressure drop in PSI using the Hazen-Williams equation.

    Args:
        flow_gpm (float): Flow rate in gallons per minute (GPM).
        length_feet (float): Pipe length in feet.
        diameter_inches (float): Pipe diameter in inches.
        roughness_coefficient (int): Hazen-Williams roughness coefficient (e.g., 150 for new plastic pipe).

    Returns:
        float: Pressure drop in PSI.
    """
    # Convert diameter to feet
    diameter_feet = diameter_inches / 12

    # Hazen-Williams formula for head loss (hf) in feet
    # hf = (0.002083 * L * (100 / C)^1.852 * Q^1.852) / D^4.8655
    # Where: L = length (feet), C = roughness coefficient, Q = flow (GPM), D = diameter (feet)
    head_loss_feet = (0.002083 * length_feet * (100 / roughness_coefficient)**1.852 * flow_gpm**1.852) / diameter_feet**4.8655

    # Convert head loss in feet to pressure drop in PSI (1 PSI = 2.307 feet of water)
    pressure_drop_psi = head_loss_feet / 2.307
    return pressure_drop_psi
