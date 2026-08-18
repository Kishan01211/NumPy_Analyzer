import numpy as np


class DataAnalytics:

    # Constructor
    def __init__(self, array=None):
        self.array = None if array is None else np.array(array)

    # Static Method
    @staticmethod
    def display_title(title):
        print("\n" + title)
        print("=" * len(title))

    # Class Method
    @classmethod
    def from_list(cls, values):
        return cls(np.array(values))

    # Private Method
    def _check_array(self):
        if self.array is None:
            raise ValueError("No array has been created yet.")

    # Set Array
    def set_array(self, array):
        self.array = np.array(array)

    # Get Array
    def get_array(self):
        self._check_array()
        return self.array

    # =========================================================
    # ARRAY MANAGEMENT
    # =========================================================

    # Indexing
    def index_array(self, indices):
        self._check_array()
        return self.array[indices]

    # Slicing
    def slice_array(
        self,
        row_start=None,
        row_end=None,
        col_start=None,
        col_end=None,
        depth_start=None,
        depth_end=None
    ):

        self._check_array()

        # 1D Array
        if self.array.ndim == 1:
            return self.array[row_start:row_end]

        # 2D Array
        if self.array.ndim == 2:
            return self.array[
                row_start:row_end,
                col_start:col_end
            ]

        # 3D Array
        return self.array[
            depth_start:depth_end,
            row_start:row_end,
            col_start:col_end
        ]

    # =========================================================
    # MATHEMATICAL OPERATIONS
    # =========================================================

    # Private validation method
    def _check_same_shape(self, other):

        self._check_array()

        if self.array.shape != other.shape:
            raise ValueError(
                f"Arrays must have the same shape. "
                f"Current: {self.array.shape}, "
                f"Other: {other.shape}"
            )

    # Addition
    def add(self, other):
        self._check_same_shape(other)
        return self.array + other

    # Subtraction
    def subtract(self, other):
        self._check_same_shape(other)
        return self.array - other

    # Multiplication
    def multiply(self, other):
        self._check_same_shape(other)
        return self.array * other

    # Division
    def divide(self, other):

        self._check_same_shape(other)

        if np.any(other == 0):
            raise ValueError("Division by zero is not allowed.")

        return self.array / other

    # Dot Product
    def dot_product(self, other):

        self._check_array()

        return np.dot(
            self.array,
            other
        )

    # Matrix Multiplication
    def matrix_multiply(self, other):

        self._check_array()

        if (
            self.array.ndim != 2
            or other.ndim != 2
        ):
            raise ValueError(
                "Matrix multiplication requires 2D arrays."
            )

        if self.array.shape[1] != other.shape[0]:
            raise ValueError(
                "Matrix dimensions are not compatible."
            )

        return np.matmul(
            self.array,
            other
        )

    # =========================================================
    # COMBINE / SPLIT
    # =========================================================

    # Vertical Stack
    def combine_vertical(self, other):

        self._check_array()

        return np.vstack(
            (
                self.array,
                other
            )
        )

    # Horizontal Stack
    def combine_horizontal(self, other):

        self._check_array()

        return np.hstack(
            (
                self.array,
                other
            )
        )

    # Concatenate
    def concatenate(self, other, axis=0):

        self._check_array()

        return np.concatenate(
            (
                self.array,
                other
            ),
            axis=axis
        )

    # Split
    def split_array(self, sections, axis=0):

        self._check_array()

        return np.array_split(
            self.array,
            sections,
            axis=axis
        )

    # =========================================================
    # SEARCH, SORT AND FILTER
    # =========================================================

    # Search
    def search_value(self, value):

        self._check_array()

        return np.where(
            self.array == value
        )

    # Sort
    def sort_array(
        self,
        descending=False,
        axis=-1
    ):

        self._check_array()

        sorted_array = np.sort(
            self.array,
            axis=axis
        )

        if descending:
            sorted_array = np.flip(
                sorted_array,
                axis=axis
            )

        return sorted_array

    # Filter
    def filter_values(self, condition):

        self._check_array()

        operators = {
            ">": np.greater,
            "<": np.less,
            ">=": np.greater_equal,
            "<=": np.less_equal,
            "==": np.equal,
            "!=": np.not_equal
        }

        condition = condition.strip()

        for operator in [
            ">=",
            "<=",
            "==",
            "!=",
            ">",
            "<"
        ]:

            if condition.startswith(operator):

                value_text = condition[
                    len(operator):
                ].strip()

                value = float(value_text)

                result = operators[
                    operator
                ](
                    self.array,
                    value
                )

                return self.array[result]

        raise ValueError(
            "Invalid condition. Use >, <, >=, <=, == or !=."
        )

    # =========================================================
    # AGGREGATING FUNCTIONS
    # =========================================================

    # Sum
    def sum(self):
        self._check_array()
        return np.sum(self.array)

    # Mean
    def mean(self):
        self._check_array()
        return np.mean(self.array)

    # Median
    def median(self):
        self._check_array()
        return np.median(self.array)

    # Standard Deviation
    def standard_deviation(self):
        self._check_array()
        return np.std(self.array)

    # Variance
    def variance(self):
        self._check_array()
        return np.var(self.array)

    # =========================================================
    # STATISTICAL FUNCTIONS
    # =========================================================

    # Minimum
    def minimum(self):
        self._check_array()
        return np.min(self.array)

    # Maximum
    def maximum(self):
        self._check_array()
        return np.max(self.array)

    # Percentile
    def percentile(self, value):

        self._check_array()

        return np.percentile(
            self.array,
            value
        )

    # Correlation
    def correlation(self, other):

        self._check_array()

        other = np.array(other)

        x = self.array.flatten()
        y = other.flatten()

        if x.size != y.size:
            raise ValueError(
                "Both arrays must contain the same number of elements."
            )

        return np.corrcoef(
            x,
            y
        )[0, 1]