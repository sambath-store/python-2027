def print_diamond(n: int) -> None:
    """Print a symmetrical diamond pattern of stars."""
    print(f"\n--- Diamond Pattern (n={n}) ---")

    # ផ្នែកខាងលើ (Upper part - including middle row)
    for i in range(1, n + 1):
        for _ in range(n - i):
            print(" ", end="")
        for _ in range(2 * i - 1):
            print("*", end="")
        print()

    # ផ្នែកខាងក្រោម (Lower part)
    for i in range(n - 1, 0, -1):
        for _ in range(n - i):
            print(" ", end="")
        for _ in range(2 * i - 1):
            print("*", end="")
        print()


def print_hollow_diamond(n: int) -> None:
    """Print a hollow diamond pattern (ផ្កាយតែស៊ុមខាងក្រៅ)."""
    print(f"\n--- Hollow Diamond Pattern (n={n}) ---")

    # ផ្នែកខាងលើ
    for i in range(1, n + 1):
        for _ in range(n - i):
            print(" ", end="")
        for j in range(1, 2 * i):
            if j == 1 or j == 2 * i - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()

    # ផ្នែកខាងក្រោម
    for i in range(n - 1, 0, -1):
        for _ in range(n - i):
            print(" ", end="")
        for j in range(1, 2 * i):
            if j == 1 or j == 2 * i - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()


def main() -> None:
    print_diamond(n=6)
    print_hollow_diamond(n=6)


if __name__ == "__main__":
    main()