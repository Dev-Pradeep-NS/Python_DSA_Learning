import math


class Patterns:
    """
    Collection of pattern printing problems
    """

    def printSomething(self, n: int) -> None:
        for i in range(n):
            print("Hello, world!")

    def printSquare(self, n: int) -> None:
        """
        Problem: Print Square Pattern
        Input: n (integer)
        Output: Print n x n square of asterisks
        Time Complexity: O(n²)
        """
        for _ in range(n):
            row = ""
            for _ in range(n):
                row += "* "
            print(row)

    def printRightTriangle(self, n: int) -> None:
        """
        Problem: Print Right Triangle Pattern
        Input: n (integer)
        Output: Print right triangle of asterisks
        Time Complexity: O(n²)
        """
        for i in range(n):
            row = ""
            for _ in range(i + 1):
                row += "* "
            print(row)

    def printNumberTriangle(self, n: int) -> None:
        """
        Problem: Print Number Triangle Pattern
        Input: n (integer)
        Output: Print triangle with increasing numbers
        Time Complexity: O(n²)
        """
        for i in range(1, n + 1):
            row = ""
            for j in range(i):
                row += str(j + 1)
            print(row)

    def printSameNumberTriangle(self, n: int) -> None:
        """
        Problem: Print Same Number Triangle Pattern
        Input: n (integer)
        Output: Print triangle with same row numbers
        Time Complexity: O(n²)
        """
        for i in range(1, n + 1):
            row = ""
            for j in range(i):
                row += str(i)
            print(row)

    def printInvertedRightTriangle(self, n: int) -> None:
        """
        Problem: Print Inverted Right Triangle Pattern
        Input: n (integer)
        Output: Print inverted right triangle of asterisks
        Time Complexity: O(n²)
        """
        for i in range(n):
            row = ""
            for j in range(n, i, -1):
                row += "* "
            print(row)

    def printInvertedNumberTriangle(self, n: int) -> None:
        """
        Problem: Print Inverted Number Triangle Pattern
        Input: n (integer)
        Output: Print inverted triangle with decreasing numbers
        Time Complexity: O(n²)
        """
        for i in range(1, n + 1):
            row = ""
            for j in range(1, n - i + 2):
                row += str(j)
            print(row)

    def printPyramid(self, n: int) -> None:
        """
        Problem: Print Pyramid Pattern
        Input: n (integer)
        Output: Print pyramid of asterisks
        Time Complexity: O(n²)
        """
        for i in range(n):
            row = ""
            for j in range(0, n - i - 1, 1):
                row += " "
            for j in range(0, 2 * i + 1, 1):
                row += "*"
            for j in range(0, n - i - 1, 1):
                row += " "
            print(row)

    def printInvertedPyramid(self, n: int) -> None:
        """
        Problem: Print Inverted Pyramid Pattern
        Input: n (integer)
        Output: Print inverted pyramid of asterisks
        Time Complexity: O(n²)
        """
        for i in range(n):
            row = ""
            for j in range(0, i):
                row += " "
            for j in range(0, 2 * n - (2 * i + 1)):
                row += "*"
            for j in range(0, i):
                row += " "
            print(row)

    def printDiamond(self, n: int) -> None:
        """
        Problem: Print Diamond Pattern
        Input: n (integer)
        Output: Print diamond pattern (pyramid + inverted pyramid)
        Time Complexity: O(n²)
        """
        # Print upper pyramid
        for i in range(n):
            row = ""
            for j in range(0, n - i - 1, 1):
                row += " "
            for j in range(0, 2 * i + 1, 1):
                row += "*"
            for j in range(0, n - i - 1, 1):
                row += " "
            print(row)

        # Print lower inverted pyramid
        for i in range(n):
            row = ""
            for j in range(0, i):
                row += " "
            for j in range(0, 2 * n - (2 * i + 1)):
                row += "*"
            for j in range(0, i):
                row += " "
            print(row)

    def printButterfly(self, n: int) -> None:
        """
        Problem: Print Butterfly Pattern
        Input: n (integer)
        Output: Print butterfly pattern
        Time Complexity: O(n)
        """
        for i in range(2 * n):
            row = ""
            stars = i
            if i > n:
                stars = 2 * n - i
            for j in range(stars):
                row += "*"
            print(row)

    def printBinaryTriangle(self, n: int) -> None:
        """
        Problem: Print Binary Number Triangle Pattern
        Input: n (integer)
        Output: Print triangle with alternating 0s and 1s
        Time Complexity: O(n²)
        """
        start = 1
        for i in range(n):
            row = ""
            if i % 2 == 0:
                start = 1
            else:
                start = 0
            for j in range(i + 1):
                row += str(start)
                start = 1 - start
            print(row)


class BasicMath:
    """Basic Mathematical Operations"""

    def count(self, n: int) -> None:
        """
        Problem: Count digits in a number
        Input: n (integer)
        Output: Number of digits
        Time Complexity: O(log n)
        """
        count = 0
        while n > 0:
            count += 1
            n = n // 10
        print(count)

    def reverseNum(self, n: int) -> None:
        """
        Problem: Reverse a number
        Input: n (integer)
        Output: Reversed number
        Time Complexity: O(log n)
        """
        if n == 0:
            print(0)
            return
        reverse = 0
        while n > 0:
            ld = n % 10
            reverse = reverse * 10 + ld
            n = n // 10
        print(reverse)

    def palindrome(self, n: int) -> None:
        """
        Problem: Check if number is palindrome
        Input: n (integer)
        Output: True/False
        Time Complexity: O(log n)
        """
        number = n
        reverse = 0
        while n > 0:
            ld = n % 10
            reverse = reverse * 10 + ld
            n = n // 10
        if number == reverse:
            print(True)
        else:
            print(False)

    def armstrong(self, n: int) -> None:
        """
        Problem: Check if number is Armstrong number
        Input: n (integer)
        Output: True/False
        Time Complexity: O(log n × log n)
        """
        sum_of_powers = 0
        number = n
        length = len(str(number))
        while n > 0:
            ld = n % 10
            sum_of_powers = sum_of_powers + (ld**length)
            n = n // 10
        if number == sum_of_powers:
            print(True)
        else:
            print(False)

    def printalldivisions(self, n: int) -> None:
        """
        Problem: Print all divisors of a number
        Input: n (integer)
        Output: All divisors
        Time Complexity: O(n)
        """
        numbers = []
        for i in range(1, n + 1):
            if n % i == 0:
                numbers.append(i)
        for i in numbers:
            print(i, end=" ")

    def printalldivisionstype2(self, n: int) -> None:
        """
        Problem: Print all divisors efficiently
        Input: n (integer)
        Output: All divisors (sorted)
        Time Complexity: O(√n + d log d) where d is number of divisors
        """
        numbers = []
        squareroot = int(math.sqrt(n))
        for i in range(1, squareroot + 1):
            if n % i == 0:
                numbers.append(i)
                if n / i != i:
                    numbers.append(int(n / i))
        for j in sorted(numbers):
            print(j, end=" ")

    def primeNumber(self, n: int) -> None:
        """
        Problem: Check if number is prime
        Input: n (integer)
        Output: True/False
        Time Complexity: O(√n)
        """
        count = 0
        if n == 1:
            print(True)
            return
        for i in range(1, int(math.sqrt(n)) + 1):
            if n % i == 0:
                count += 1
                if n / i != i:
                    count += 1
        if count == 2:
            print(True)
        else:
            print(False)

    def gcd(self, n1: int, n2: int) -> None:
        """
        Problem: Find GCD of two numbers (brute force)
        Input: n1, n2 (integers)
        Output: GCD value
        Time Complexity: O(min(n1, n2))
        """
        gcd = 1
        for i in range(min(n1, n2), 1, -1):
            if n1 % i == 0 and n2 % i == 0:
                gcd = i
                break
        print(gcd)

    def EuclideanAlgo(self, a: int, b: int) -> None:
        """
        Problem: Find GCD using Euclidean algorithm
        Input: a, b (integers)
        Output: GCD value
        Time Complexity: O(log(min(a, b)))
        """
        while a > 0 and b > 0:
            if a > b:
                a = a % b
            else:
                b = b % a
        if a == 0:
            print(b)
        else:
            print(a)


class Recursion:
    "Recursion Problems"

    def printNamentimes(self, i: int, n: int, name: str) -> None:
        """
        Problem: Print name n times using recursion
        Input: i (start index), n (count), name (string to print)
        Output: Prints name n times
        Time Complexity: O(n)
        Space Complexity: O(n) due to recursion stack
        """
        if i > n:
            return
        print(name)
        self.printNamentimes(i + 1, n, name)

    def linearly(self, i: int, n: int) -> None:
        """
        Problem: Print numbers from i to n linearly
        Input: i (start), n (end)
        Output: Prints numbers from i to n
        Time Complexity: O(n)
        Space Complexity: O(n) due to recursion stack
        """
        if i > n:
            return
        print(i)
        self.linearly(i + 1, n)

    def reverseLinear(self, i: int, n: int) -> None:
        """
        Problem: Print numbers from n to i in reverse order
        Input: i (end), n (start)
        Output: Prints numbers from n to i
        Time Complexity: O(n)
        Space Complexity: O(n) due to recursion stack
        """
        if i > n:
            return
        print(n)
        self.reverseLinear(i, n - 1)

    def linearBackTrack(self, i: int, n: int) -> None:
        """
        Problem: Print numbers using backtracking (ascending order)
        Input: i (start), n (current number)
        Output: Prints numbers from i to original n
        Time Complexity: O(n)
        Space Complexity: O(n) due to recursion stack
        """
        if i > n:
            return
        self.linearBackTrack(i, n - 1)
        print(n)

    def reverseLinearBackTrack(self, i: int, n: int) -> None:
        """
        Problem: Print numbers using backtracking (descending order)
        Input: i (current number), n (end)
        Output: Prints numbers from n to i in reverse
        Time Complexity: O(n)
        Space Complexity: O(n) due to recursion stack
        """
        if i > n:
            return
        self.reverseLinearBackTrack(i + 1, n)
        print(i)

    def sumofNnumbers(self, i: int, n: int) -> int:
        """
        Problem: Calculate sum of numbers from i to n
        Input: i (start), n (end)
        Output: Sum of numbers from i to n
        Time Complexity: O(n)
        Space Complexity: O(n) due to recursion stack
        """
        if n < i:
            return 0
        return n + self.sumofNnumbers(i, n - 1)

    def factorial(self, n: int) -> int:
        """
        Problem: Calculate factorial of n
        Input: n (positive integer)
        Output: n! (factorial of n)
        Time Complexity: O(n)
        Space Complexity: O(n) due to recursion stack
        """
        if n == 1:
            return 1
        return n * self.factorial(n - 1)

    def reverseArray(self, i: int, arr: list, n: int) -> None:
        """
        Problem: Reverse an array using recursion
        Input: i (current index), arr (array to reverse), n (array length)
        Output: Array is reversed in-place
        Time Complexity: O(n/2) = O(n)
        Space Complexity: O(n/2) = O(n) due to recursion stack
        """
        if i >= n / 2:
            return
        arr[i], arr[n - i - 1] = arr[n - i - 1], arr[i]
        self.reverseArray(i + 1, arr, n)

    def reverseString(self, i: int, s: str, n: int) -> bool:
        """
        Problem: Check if string is palindrome using recursion
        Input: i (current index), s (string), n (string length)
        Output: True if palindrome, False otherwise
        Time Complexity: O(n/2) = O(n)
        Space Complexity: O(n/2) = O(n) due to recursion stack
        """
        if i >= n / 2:
            return True
        if s[i] != s[n - i - 1]:
            return False
        else:
            return self.reverseString(i + 1, s, n)

    def fibonacci(self, n: int) -> int:
        """
        Problem: Generate Fibonacci sequence up to n (Dynamic Programming approach)
        Input: n (number of terms)
        Output: Prints Fibonacci sequence from 0 to F(n)
        Time Complexity: O(n)
        Space Complexity: O(n) for array storage
        """
        if n <= 1:
            return n

        fib = [0] * (n + 1)
        fib[1] = 1

        for i in range(2, n + 1):
            fib[i] = fib[i - 1] + fib[i - 2]

        for num in fib:
            print(num, end=" ")

    def fibonacciNumber(self, n: int) -> int:
        """
        Problem: Calculate nth Fibonacci number (Recursive approach)
        Input: n (position in Fibonacci sequence)
        Output: nth Fibonacci number
        Time Complexity: O(2^n) - exponential due to overlapping subproblems
        Space Complexity: O(n) due to recursion stack depth
        """
        if n <= 1:
            return n
        last = self.fibonacciNumber(n - 1)
        slast = self.fibonacciNumber(n - 2)

        return last + slast


class Hashing:
    "Hashing problems"

    def countTheNumber(self, arr: list, n: int) -> int:
        hash = {i: 0 for i in range(13)}  # precomputation
        for i in arr:
            hash[i] += 1
        return hash[n]

    def characterHashing(self, string: str, s: str) -> int:
        hash = {i: 0 for i in range(256)}
        for i in string:
            hash[ord(i)] += 1
        return hash[ord(s)]

    def lowercaseCharacterHashing(self, string: str, s: str) -> int:
        hash = {i: 0 for i in range(25)}
        for i in string:
            hash[ord(i) - ord("a")] += 1
        return hash[ord(s) - ord("a")]

    def frequencyElement(self, arr: list) -> None:
        hash = {}
        for i in arr:
            hash[i] = hash.get(i, 0) + 1
        max_freq = max(hash.values())
        min_freq = min(hash.values())
        max_freq_element = [k for k, v in hash.items() if v == max_freq]
        min_freq_element = [k for k, v in hash.items() if v == min_freq]
        print(min_freq_element, max_freq_element)


class Sorting:
    "Sorting algorithm"

    def selectionSort(self, arr: list, n: int) -> list:
        for i in range(n):
            min: int = i
            for j in range(i + 1, n):
                if arr[j] < arr[min]:
                    min = j

            temp: int = arr[min]
            arr[min] = arr[i]
            arr[i] = temp

        return arr

    def bubbleSorting(self, arr: list, n: int) -> list:
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                swapped = False
        return arr

    def insertionSort(self, arr: list, n: int) -> list:
        for i in range(1, n):
            key = arr[i]
            j = i - 1
            # Shift elements of arr[0..i-1] that are greater than key
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            # Insert the key in its correct position
            arr[j + 1] = key
        return arr


if __name__ == "__main__":
    # print("=== Pattern Examples ===")
    # patterns = Patterns()

    # print("Square Pattern (n=3):")
    # patterns.printSquare(3)
    # print()

    # print("Right Triangle (n=4):")
    # patterns.printRightTriangle(4)
    # print()

    # print("Number Triangle (n=3):")
    # patterns.printNumberTriangle(3)
    # print()

    # print("Same Number Triangle (n=3):")
    # patterns.printSameNumberTriangle(3)
    # print()

    # print("Inverted Right Triangle (n=3):")
    # patterns.printInvertedRightTriangle(3)
    # print()

    # print("Inverted Number Triangle (n=4):")
    # patterns.printInvertedNumberTriangle(4)
    # print()

    # print("Pyramid (n=3):")
    # patterns.printPyramid(3)
    # print()

    # print("Inverted Pyramid (n=3):")
    # patterns.printInvertedPyramid(3)
    # print()

    # print("Diamond (n=3):")
    # patterns.printDiamond(3)
    # print()

    # print("Butterfly (n=3):")
    # patterns.printButterfly(3)
    # print()

    # print("Binary Triangle (n=4):")
    # patterns.printBinaryTriangle(4)
    # print()

    # print("=== Basic Math Examples ===")
    # math_ops = BasicMath()

    # print("Count digits in 12345:")
    # math_ops.count(12345)

    # print("Reverse 12345:")
    # math_ops.reverseNum(12345)

    # print("Is 121 palindrome?")
    # math_ops.palindrome(121)

    # print("Is 153 Armstrong number?")
    # math_ops.armstrong(153)

    # print("All divisors of 12 (brute force):")
    # math_ops.printalldivisions(12)
    # print()

    # print("All divisors of 12 (optimized):")
    # math_ops.printalldivisionstype2(12)
    # print()

    # print("Is 17 prime?")
    # math_ops.primeNumber(17)

    # print("GCD of 48 and 18 (brute force):")
    # math_ops.gcd(48, 18)

    # print("GCD of 48 and 18 (Euclidean):")
    # math_ops.EuclideanAlgo(48, 18)
    # print()

    # print("=== Recursion Examples ===")
    # recursion = Recursion()

    # print("Print 'Hello' 3 times:")
    # recursion.printNamentimes(1, 3, "Hello")
    # print()

    # print("Print linearly from 1 to 5:")
    # recursion.linearly(1, 5)
    # print()

    # print("Print reverse from 5 to 1:")
    # recursion.reverseLinear(1, 5)
    # print()

    # print("Linear backtrack from 1 to 3:")
    # recursion.linearBackTrack(1, 3)
    # print()

    # print("Reverse linear backtrack from 1 to 3:")
    # recursion.reverseLinearBackTrack(1, 3)
    # print()

    # print("Sum of numbers from 1 to 5:")
    # result = recursion.sumofNnumbers(1, 5)
    # print(f"Sum = {result}")

    # print("Factorial of 5:")
    # result = recursion.factorial(5)
    # print(f"5! = {result}")

    # print("Reverse array [1,2,3,4,5]:")
    # arr = [1, 2, 3, 4, 5]
    # recursion.reverseArray(0, arr, 5)
    # print("Reversed array:", arr)

    # print("Is 'MADAM' palindrome?")
    # s = "MADAM"
    # result = recursion.reverseString(0, s, len(s))
    # print(f"'{s}' is palindrome: {result}")

    # print("Fibonacci sequence up to 5th term:")
    # recursion.fibonacci(5)
    # print()

    # print("5th Fibonacci number (recursive):")
    # result = recursion.fibonacciNumber(5)
    # print(f"F(5) = {result}")

    hashing = Hashing()
    # res = hashing.lowercaseCharacterHashing("abcbda", "a")
    # print(res)
    # hashing.frequencyElement([10, 5, 10, 15, 10, 5])

    sorting = Sorting()
    res = sorting.insertionSort([13, 46, 24, 52, 20, 9], 6)
    print(res)
