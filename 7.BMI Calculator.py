"""Lab 2: BMI Calculator and Currency Converter."""

# 1. Constant
USD_TO_KHR: float = 4100.0


# 2. BMI Calculation Function
def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Calculate BMI and return the result."""

    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")

    if height_m <= 0:
        raise ValueError("Height must be greater than zero.")

    bmi = weight_kg / (height_m ** 2)

    return round(bmi, 2)


# 3. USD to KHR Conversion Function
def convert_usd_to_khr(amount_usd: float) -> float:
    """Convert USD to KHR using a fixed teaching rate."""

    if amount_usd < 0:
        raise ValueError("Amount cannot be negative.")

    return amount_usd * USD_TO_KHR


# 4. Main Program
def main() -> None:
    """Run the BMI and currency calculator."""

    # Calculate BMI
    weight = 65.0
    height = 1.72

    bmi = calculate_bmi(weight, height)

    # Convert Currency
    tuition_usd = 250.0
    tuition_khr = convert_usd_to_khr(tuition_usd)

    # Display Results
    print("===== BMI Calculator =====")
    print(f"Weight: {weight} kg")
    print(f"Height: {height} m")
    print(f"BMI: {bmi}")

    print("\n===== Currency Converter =====")
    print(f"USD: ${tuition_usd:,.2f}")
    print(f"KHR: {tuition_khr:,.0f} Riel")


if __name__ == "__main__":
    main()