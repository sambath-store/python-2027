def calculate_area(width: float, height: float) -> float:
    """
    Calculate the area of a rectangle.

    Args:
        width: Rectangle width.
        height: Rectangle height.

    Returns:
        The calculated area.

    Raises:
        ValueError: If width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative.")

    return width * height


area = calculate_area(23, -1)
print(f"Area = {area}")