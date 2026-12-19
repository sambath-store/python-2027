def calculate_area(width: float, height: float) -> float | None:
    """Calculate the area of a rectangle, returning None if invalid."""
    if width < 0 or height < 0:
        print("Dimensions cannot be negative.")
        return None

    return width * height


area = calculate_area(23, -1)
if area is not None:
    print(f"Area = {area}")