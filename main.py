def sensible_heat_duty(mass_flow_kg_s, cp_kj_kg_k, inlet_temp_c, outlet_temp_c):
    """Return sensible heat duty in kW.

    Assumes constant heat capacity and no phase change.
    Since 1 kJ/s = 1 kW, the numerical result is directly in kW.
    """
    if mass_flow_kg_s < 0:
        raise ValueError("Mass flow rate cannot be negative.")
    if cp_kj_kg_k < 0:
        raise ValueError("Specific heat capacity cannot be negative.")

    return mass_flow_kg_s * cp_kj_kg_k * (outlet_temp_c - inlet_temp_c)


def main():
    print("ChemLearn | Sensible Heat Duty Calculator")
    print("-----------------------------------------")
    try:
        mass_flow = float(input("Mass flow rate (kg/s): "))
        cp = float(input("Specific heat capacity (kJ/kg K): "))
        inlet = float(input("Inlet temperature (°C): "))
        outlet = float(input("Outlet temperature (°C): "))
        duty = sensible_heat_duty(mass_flow, cp, inlet, outlet)
        print(f"Heat duty: {duty:.3f} kW")
        print("Positive = heat added; negative = heat removed.")
    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
