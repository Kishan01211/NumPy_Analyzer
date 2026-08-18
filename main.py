import numpy as np
from data_analytics import DataAnalytics


# =========================================================
# INPUT FUNCTIONS
# =========================================================

def get_numbers(count, data_type=float):

    while True:

        try:

            values = input(
                f"Enter {count} elements for the array separated by space: "
            ).split()

            if len(values) != count:

                print(
                    f"Please enter exactly {count} elements."
                )

                continue

            if data_type is int:

                return [
                    int(x)
                    for x in values
                ]

            return [
                float(x)
                for x in values
            ]

        except ValueError:

            print("Please enter valid numeric values.")


# =========================================================
# ARRAY CREATION
# =========================================================

def create_array():

    print("\nSelect the type of array to create:")
    print("1. 1D Array")
    print("2. 2D Array")
    print("3. 3D Array")

    while True:

        try:

            choice = int(
                input("Enter your choice: ")
            )

            # 1D
            if choice == 1:

                n = int(
                    input(
                        "Enter the number of elements: "
                    )
                )

                values = get_numbers(
                    n,
                    int
                )

                return DataAnalytics.from_list(
                    values
                )

            # 2D
            if choice == 2:

                rows = int(
                    input(
                        "Enter the number of rows: "
                    )
                )

                cols = int(
                    input(
                        "Enter the number of columns: "
                    )
                )

                values = get_numbers(
                    rows * cols,
                    int
                )

                array = np.array(
                    values
                ).reshape(
                    rows,
                    cols
                )

                return DataAnalytics(
                    array
                )

            # 3D
            if choice == 3:

                depth = int(
                    input(
                        "Enter the number of layers: "
                    )
                )

                rows = int(
                    input(
                        "Enter the number of rows: "
                    )
                )

                cols = int(
                    input(
                        "Enter the number of columns: "
                    )
                )

                values = get_numbers(
                    depth * rows * cols,
                    int
                )

                array = np.array(
                    values
                ).reshape(
                    depth,
                    rows,
                    cols
                )

                return DataAnalytics(
                    array
                )

            print(
                "Invalid choice. Please try again."
            )

        except ValueError:

            print(
                "Please enter a valid number."
            )


# =========================================================
# RANGE PARSER
# =========================================================

def parse_range(text):

    parts = text.strip().split(":")

    if len(parts) != 2:

        raise ValueError(
            "Range must be in start:end format."
        )

    start = int(parts[0])
    end = int(parts[1])

    return start, end


# =========================================================
# INDEXING AND SLICING
# =========================================================

def indexing_slicing_menu(analytics):

    while True:

        print("\nChoose an operation:")
        print("1. Indexing")
        print("2. Slicing")
        print("3. Go Back")

        try:

            choice = int(
                input("Enter your choice: ")
            )

            # Indexing
            if choice == 1:

                arr = analytics.get_array()

                # 1D
                if arr.ndim == 1:

                    index = int(
                        input(
                            "Enter the index: "
                        )
                    )

                    print("\nIndexed Value:")

                    print(
                        analytics.index_array(
                            index
                        )
                    )

                # 2D
                elif arr.ndim == 2:

                    row = int(
                        input(
                            "Enter the row index: "
                        )
                    )

                    col = int(
                        input(
                            "Enter the column index: "
                        )
                    )

                    print("\nIndexed Value:")

                    print(
                        analytics.index_array(
                            (row, col)
                        )
                    )

                # 3D
                else:

                    layer = int(
                        input(
                            "Enter the layer index: "
                        )
                    )

                    row = int(
                        input(
                            "Enter the row index: "
                        )
                    )

                    col = int(
                        input(
                            "Enter the column index: "
                        )
                    )

                    print("\nIndexed Value:")

                    print(
                        analytics.index_array(
                            (layer, row, col)
                        )
                    )

            # Slicing
            elif choice == 2:

                arr = analytics.get_array()

                # 1D
                if arr.ndim == 1:

                    range_text = input(
                        "Enter the index range (start:end): "
                    )

                    start, end = parse_range(
                        range_text
                    )

                    result = analytics.slice_array(
                        start,
                        end
                    )

                # 2D
                elif arr.ndim == 2:

                    row_range = input(
                        "Enter the row range (start:end): "
                    )

                    col_range = input(
                        "Enter the column range (start:end): "
                    )

                    r_start, r_end = parse_range(
                        row_range
                    )

                    c_start, c_end = parse_range(
                        col_range
                    )

                    result = analytics.slice_array(
                        r_start,
                        r_end,
                        c_start,
                        c_end
                    )

                # 3D
                else:

                    depth_range = input(
                        "Enter the layer range (start:end): "
                    )

                    row_range = input(
                        "Enter the row range (start:end): "
                    )

                    col_range = input(
                        "Enter the column range (start:end): "
                    )

                    d_start, d_end = parse_range(
                        depth_range
                    )

                    r_start, r_end = parse_range(
                        row_range
                    )

                    c_start, c_end = parse_range(
                        col_range
                    )

                    result = analytics.slice_array(
                        r_start,
                        r_end,
                        c_start,
                        c_end,
                        d_start,
                        d_end
                    )

                print("\nSliced Array:")
                print(result)

            # Back
            elif choice == 3:

                return

            else:

                print(
                    "Invalid choice."
                )

        except (
            ValueError,
            IndexError
        ):

            print(
                "Invalid input."
            )


# =========================================================
# SAME SHAPE ARRAY
# =========================================================

def get_same_shape_array(shape):

    count = int(
        np.prod(shape)
    )

    while True:

        try:

            values = input(
                f"Enter the same-size array elements "
                f"({count} elements separated by space): "
            ).split()

            if len(values) != count:

                print(
                    f"Please enter exactly {count} elements."
                )

                continue

            return np.array(
                [
                    int(float(x))
                    for x in values
                ]
            ).reshape(shape)

        except ValueError:

            print(
                "Please enter valid numeric values."
            )


# =========================================================
# MATHEMATICAL OPERATIONS
# =========================================================

def mathematical_operations(analytics):

    while True:

        print("\nChoose a mathematical operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product")
        print("6. Matrix Multiplication")
        print("7. Go Back")

        try:

            choice = int(
                input("Enter your choice: ")
            )

            # Basic operations
            if choice in [
                1,
                2,
                3,
                4
            ]:

                arr = analytics.get_array()

                other = get_same_shape_array(
                    arr.shape
                )

                print("\nOriginal Array:")
                print(arr)

                print("\nSecond Array:")
                print(other)

                if choice == 1:

                    result = analytics.add(
                        other
                    )

                    name = "Addition"

                elif choice == 2:

                    result = analytics.subtract(
                        other
                    )

                    name = "Subtraction"

                elif choice == 3:

                    result = analytics.multiply(
                        other
                    )

                    name = "Multiplication"

                else:

                    result = analytics.divide(
                        other
                    )

                    name = "Division"

                print(
                    f"\nResult of {name}:"
                )

                print(result)

            # Dot product
            elif choice == 5:

                other = get_same_shape_array(
                    analytics.get_array().shape
                )

                print("\nOriginal Array:")
                print(
                    analytics.get_array()
                )

                print("\nSecond Array:")
                print(other)

                print("\nDot Product:")

                print(
                    analytics.dot_product(
                        other
                    )
                )

            # Matrix multiplication
            elif choice == 6:

                arr = analytics.get_array()

                if arr.ndim != 2:

                    print(
                        "Matrix multiplication requires "
                        "the current array to be 2D."
                    )

                    continue

                rows = arr.shape[1]

                cols = int(
                    input(
                        f"Enter the number of columns for "
                        f"the second matrix "
                        f"(rows must be {rows}): "
                    )
                )

                if cols <= 0:

                    print(
                        "Columns must be greater than zero."
                    )

                    continue

                other = np.array(
                    get_numbers(
                        rows * cols,
                        float
                    )
                ).reshape(
                    rows,
                    cols
                )

                print("\nOriginal Matrix:")
                print(arr)

                print("\nSecond Matrix:")
                print(other)

                print(
                    "\nResult of Matrix Multiplication:"
                )

                print(
                    analytics.matrix_multiply(
                        other
                    )
                )

            elif choice == 7:

                return

            else:

                print(
                    "Invalid choice."
                )

        except (
            ValueError,
            IndexError
        ) as error:

            print(
                f"Error: {error}"
            )


# =========================================================
# COMBINE / SPLIT
# =========================================================

def combine_split_menu(analytics):

    while True:

        print("\nChoose an option:")
        print("1. Combine Arrays")
        print("2. Split Array")
        print("3. Go Back")

        try:

            choice = int(
                input("Enter your choice: ")
            )

            # Combine
            if choice == 1:

                arr = analytics.get_array()

                values = input(
                    f"\nEnter the elements of another array "
                    f"to combine ({arr.size} elements separated by space): "
                ).split()

                if len(values) != arr.size:

                    print(
                        f"Please enter exactly {arr.size} elements."
                    )

                    continue

                other = np.array(
                    [
                        int(float(x))
                        for x in values
                    ]
                ).reshape(
                    arr.shape
                )

                print("\nOriginal Array:")
                print(arr)

                print("\nSecond Array:")
                print(other)

                result = analytics.combine_vertical(
                    other
                )

                print(
                    "\nCombined Array (Vertical Stack):"
                )

                print(result)

            # Split
            elif choice == 2:

                arr = analytics.get_array()

                sections = int(
                    input(
                        "Enter the number of parts to split into: "
                    )
                )

                axis = int(
                    input(
                        "Enter the axis (0=row, 1=column): "
                    )
                )

                if axis not in range(
                    arr.ndim
                ):

                    raise ValueError(
                        "Invalid axis."
                    )

                parts = analytics.split_array(
                    sections,
                    axis
                )

                print("\nOriginal Array:")
                print(arr)

                print("\nSplit Arrays:")

                for i, part in enumerate(
                    parts,
                    1
                ):

                    print(
                        f"Part {i}:"
                    )

                    print(part)

            elif choice == 3:

                return

            else:

                print(
                    "Invalid choice."
                )

        except ValueError as error:

            print(
                f"Error: {error}"
            )


# =========================================================
# SEARCH SORT FILTER
# =========================================================

def search_sort_filter_menu(analytics):

    while True:

        print("\nChoose an option:")
        print("1. Search a value")
        print("2. Sort the array")
        print("3. Filter values")
        print("4. Go Back")

        try:

            choice = int(
                input("Enter your choice: ")
            )

            # Search
            if choice == 1:

                value = float(
                    input(
                        "Enter the value to search: "
                    )
                )

                print("\nOriginal Array:")
                print(
                    analytics.get_array()
                )

                locations = analytics.search_value(
                    value
                )

                if len(locations[0]) == 0:

                    print(
                        f"\nValue {value:g} was not found."
                    )

                else:

                    print(
                        f"\nValue {value:g} found at:"
                    )

                    print(locations)

            # Sort
            elif choice == 2:

                print("\nOriginal Array:")
                print(
                    analytics.get_array()
                )

                order = input(
                    "\nEnter sorting order "
                    "(A for ascending / D for descending): "
                ).strip().upper()

                if order == "A":

                    result = analytics.sort_array(
                        descending=False
                    )

                elif order == "D":

                    result = analytics.sort_array(
                        descending=True
                    )

                else:

                    print(
                        "Invalid sorting order."
                    )

                    continue

                print("\nSorted Array:")
                print(result)

                if analytics.get_array().ndim == 2:

                    print(
                        "(Sorting applied row-wise.)"
                    )

            # Filter
            elif choice == 3:

                condition = input(
                    "Enter the filter condition "
                    "(example: > 25): "
                )

                print("\nOriginal Array:")
                print(
                    analytics.get_array()
                )

                result = analytics.filter_values(
                    condition
                )

                print("\nFiltered Values:")
                print(result)

            elif choice == 4:

                return

            else:

                print(
                    "Invalid choice."
                )

        except ValueError as error:

            print(
                f"Error: {error}"
            )


# =========================================================
# AGGREGATES AND STATISTICS
# =========================================================

def aggregates_statistics_menu(analytics):

    while True:

        print(
            "\nChoose an aggregate/statistical operation:"
        )

        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum")
        print("7. Maximum")
        print("8. Percentile")
        print("9. Correlation Coefficient")
        print("10. Go Back")

        try:

            choice = int(
                input("Enter your choice: ")
            )

            print("\nOriginal Array:")
            print(
                analytics.get_array()
            )

            if choice == 1:

                print(
                    "\nSum of Array:",
                    analytics.sum()
                )

            elif choice == 2:

                print(
                    "\nMean of Array:",
                    analytics.mean()
                )

            elif choice == 3:

                print(
                    "\nMedian of Array:",
                    analytics.median()
                )

            elif choice == 4:

                print(
                    "\nStandard Deviation of Array:",
                    analytics.standard_deviation()
                )

            elif choice == 5:

                print(
                    "\nVariance of Array:",
                    analytics.variance()
                )

            elif choice == 6:

                print(
                    "\nMinimum of Array:",
                    analytics.minimum()
                )

            elif choice == 7:

                print(
                    "\nMaximum of Array:",
                    analytics.maximum()
                )

            elif choice == 8:

                value = float(
                    input(
                        "Enter percentile (0-100): "
                    )
                )

                if not 0 <= value <= 100:

                    print(
                        "Percentile must be between 0 and 100."
                    )

                    continue

                print(
                    f"\n{value:g}th Percentile:",
                    analytics.percentile(
                        value
                    )
                )

            elif choice == 9:

                arr = analytics.get_array()

                values = get_numbers(
                    arr.size,
                    float
                )

                other = np.array(
                    values
                ).reshape(
                    arr.shape
                )

                print("\nOriginal Array:")
                print(arr)

                print("\nSecond Array:")
                print(other)

                print(
                    "\nCorrelation Coefficient:"
                )

                print(
                    analytics.correlation(
                        other
                    )
                )

            elif choice == 10:

                return

            else:

                print(
                    "Invalid choice."
                )

        except ValueError as error:

            print(
                f"Error: {error}"
            )


# =========================================================
# MAIN MENU
# =========================================================

def main():

    analytics = None

    print(
        "Welcome to the NumPy Analyzer!"
    )

    print(
        "================================"
    )

    while True:

        print("\nChoose an option:")

        print(
            "1. Create a NumPy Array"
        )

        print(
            "2. Perform Mathematical Operations"
        )

        print(
            "3. Combine or Split Arrays"
        )

        print(
            "4. Search, Sort, or Filter Arrays"
        )

        print(
            "5. Compute Aggregates and Statistics"
        )

        print(
            "6. Exit"
        )

        try:

            choice = int(
                input("Enter your choice: ")
            )

            # Create
            if choice == 1:

                analytics = create_array()

                print(
                    "\nArray created successfully:"
                )

                print(
                    analytics.get_array()
                )

                indexing_slicing_menu(
                    analytics
                )

            # Other operations
            elif choice in [
                2,
                3,
                4,
                5
            ]:

                if analytics is None:

                    print(
                        "\nPlease create a NumPy array first."
                    )

                    continue

                if choice == 2:

                    mathematical_operations(
                        analytics
                    )

                elif choice == 3:

                    combine_split_menu(
                        analytics
                    )

                elif choice == 4:

                    search_sort_filter_menu(
                        analytics
                    )

                elif choice == 5:

                    aggregates_statistics_menu(
                        analytics
                    )

            # Exit
            elif choice == 6:

                print(
                    "\nThank you for using the NumPy Analyzer! Goodbye!"
                )

                break

            else:

                print(
                    "Invalid choice. Please select 1-6."
                )

        except ValueError:

            print(
                "Please enter a valid number."
            )


if __name__ == "__main__":
    main()