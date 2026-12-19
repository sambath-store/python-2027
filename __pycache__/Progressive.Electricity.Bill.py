def calculate_electricity_bill(kwh: float) -> float:
    """Calculate electricity bill using progressive rates."""

    if kwh < 0:
        raise ValueError("ចំនួន kWh មិនអាចអវិជ្ជមានបានទេ។")

    if kwh <= 50:
        return kwh * 610

    elif kwh <= 200:
        return (50 * 610) + ((kwh - 50) * 720)

    else:
        return (
            (50 * 610)
            + (150 * 720)
            + ((kwh - 200) * 750)
        )


def main() -> None:
    try:
        usage = float(input("បញ្ចូលចំនួន kWh: "))

        bill = calculate_electricity_bill(usage)

        print(f"ទឹកប្រាក់ត្រូវបង់: {bill:,.0f} រៀល")

    except ValueError as error:
        print(f"កំហុស: {error}")


if __name__ == "__main__":
    main()