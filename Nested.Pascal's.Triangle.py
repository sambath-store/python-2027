def print_pascals_triangle(rows: int) -> None:
    """Print Pascal's Triangle using nested loops."""
    print(f"\n--- Pascal's Triangle ({rows} rows) ---")

    for i in range(rows):
        # 1. ព្រីន space ខាងឆ្វេងឱ្យសមមាត្រ
        for _ in range(rows - i - 1):
            print("  ", end="")

        val = 1
        # 2. គណនាតម្លៃក្នុងជួរនីមួយៗ
        for j in range(i + 1):
            print(f"{val:<4}", end="")
            # រូបមន្ត Pascal's Triangle Coefficient:
            # val = val * (i - j) / (j + 1)
            val = val * (i - j) // (j + 1)

        print()


if __name__ == "__main__":
    print_pascals_triangle(rows=7)