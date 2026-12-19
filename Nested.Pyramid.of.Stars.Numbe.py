def print_full_pyramid(rows: int) -> None:
    """Print a centered full pyramid of stars with spaces."""
    print(f"\n--- Full Pyramid ({rows} rows) ---")
    for i in range(1, rows + 1):
        # 1. loop សម្រាប់ព្រីន space នៅខាងឆ្វេង ដើម្បីឱ្យវាចំកណ្តាល
        for _ in range(rows - i):
            print(" ", end="")

        # 2. loop សម្រាប់ព្រីនផ្កាយ និង space ចន្លោះផ្កាយ
        for _ in range(i):
            print("* ", end="")

        print()  # ចុះបន្ទាត់ថ្មី


def print_number_pyramid(rows: int) -> None:
    """Print a palindrome number pyramid (e.g., 1 -> 1 2 1 -> 1 2 3 2 1)."""
    print(f"\n--- Palindrome Number Pyramid ({rows} rows) ---")
    for i in range(1, rows + 1):
        # 1. ព្រីន space ខាងឆ្វេង
        for _ in range(rows - i):
            print("   ", end="")  # 3 spaces

        # 2. រាប់ឡើងពី 1 ដល់ i
        for j in range(1, i + 1):
            print(f"{j:2d} ", end="")

        # 3. រាប់ចុះពី i-1 មក 1
        for j in range(i - 1, 0, -1):
            print(f"{j:2d} ", end="")

        print()


def main() -> None:
    print_full_pyramid(rows=7)
    print_number_pyramid(rows=5)


if __name__ == "__main__":
    main()