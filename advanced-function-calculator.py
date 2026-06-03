"""
Advanced Function Calculator
A comprehensive calculator with math, string, and list operations.
Author: Mahdi Mohammadi
"""

import math
import random
from typing import Union, List, Any, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import json
from pathlib import Path
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('calculator.log'),
        logging.StreamHandler()
    ]
)

# ============= DATA CLASSES =============

@dataclass
class CalculationResult:
    """Store calculation results with metadata."""
    operation: str
    input_values: Any
    result: Any
    timestamp: datetime = datetime.now()
    
    def to_dict(self) -> dict:
        return {
            'operation': self.operation,
            'input_values': self.input_values,
            'result': str(self.result),
            'timestamp': self.timestamp.isoformat()
        }

class OperationCategory(Enum):
    """Enum for operation categories."""
    MATH = "Math"
    STRING = "String"
    LIST = "List"
    STATISTICS = "Statistics"

# ============= MATH FUNCTIONS =============

class MathOperations:
    """Collection of mathematical operations."""
    
    @staticmethod
    def add(a: float, b: float) -> float:
        """Return the sum of a and b."""
        return a + b
    
    @staticmethod
    def subtract(a: float, b: float) -> float:
        """Return a minus b."""
        return a - b
    
    @staticmethod
    def multiply(a: float, b: float) -> float:
        """Return the product of a and b."""
        return a * b
    
    @staticmethod
    def divide(a: float, b: float) -> Union[float, str]:
        """
        Return a divided by b.
        Returns error message if b is 0.
        """
        if b == 0:
            return "Error: Cannot divide by zero!"
        return a / b
    
    @staticmethod
    def power(base: float, exponent: float) -> float:
        """Return base raised to exponent power."""
        return base ** exponent
    
    @staticmethod
    def modulus(a: float, b: float) -> float:
        """Return remainder of a divided by b."""
        return a % b
    
    @staticmethod
    def factorial(n: int) -> Union[int, str]:
        """
        Calculate factorial of n (n!).
        Uses iterative approach for better performance.
        """
        if n < 0:
            return "Error: Factorial not defined for negative numbers"
        if not isinstance(n, int):
            return "Error: Factorial only defined for integers"
        
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    @staticmethod
    def is_prime(n: int) -> bool:
        """
        Check if a number is prime using optimized algorithm.
        Time complexity: O(√n)
        """
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True
    
    @staticmethod
    def fibonacci(n: int) -> List[int]:
        """
        Generate Fibonacci sequence up to n terms.
        Uses iterative approach for O(n) time complexity.
        """
        if n <= 0:
            return []
        if n == 1:
            return [0]
        
        sequence = [0, 1]
        for i in range(2, n):
            sequence.append(sequence[-1] + sequence[-2])
        return sequence
    
    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Calculate Greatest Common Divisor using Euclidean algorithm."""
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a
    
    @staticmethod
    def lcm(a: int, b: int) -> int:
        """Calculate Least Common Multiple."""
        if a == 0 or b == 0:
            return 0
        return abs(a * b) // MathOperations.gcd(a, b)

class StatisticsOperations:
    """Statistical calculations."""
    
    @staticmethod
    def mean(numbers: List[float]) -> Union[float, str]:
        """Calculate the arithmetic mean."""
        if not numbers:
            return "Error: Empty list"
        return sum(numbers) / len(numbers)
    
    @staticmethod
    def median(numbers: List[float]) -> Union[float, str]:
        """Calculate the median value."""
        if not numbers:
            return "Error: Empty list"
        
        sorted_numbers = sorted(numbers)
        n = len(sorted_numbers)
        middle = n // 2
        
        if n % 2 == 0:
            return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2
        return sorted_numbers[middle]
    
    @staticmethod
    def mode(numbers: List[float]) -> Union[List[float], str]:
        """Calculate the mode(s) of a dataset."""
        if not numbers:
            return "Error: Empty list"
        
        from collections import Counter
        freq = Counter(numbers)
        max_freq = max(freq.values())
        
        if max_freq == 1:
            return "No mode (all values unique)"
        
        return [num for num, count in freq.items() if count == max_freq]
    
    @staticmethod
    def standard_deviation(numbers: List[float]) -> Union[float, str]:
        """Calculate sample standard deviation."""
        if len(numbers) < 2:
            return "Error: Need at least 2 numbers"
        
        avg = StatisticsOperations.mean(numbers)
        if isinstance(avg, str):
            return avg
        
        variance = sum((x - avg) ** 2 for x in numbers) / (len(numbers) - 1)
        return math.sqrt(variance)
    
    @staticmethod
    def variance(numbers: List[float]) -> Union[float, str]:
        """Calculate sample variance."""
        if len(numbers) < 2:
            return "Error: Need at least 2 numbers"
        
        avg = StatisticsOperations.mean(numbers)
        if isinstance(avg, str):
            return avg
        
        return sum((x - avg) ** 2 for x in numbers) / (len(numbers) - 1)

# ============= STRING FUNCTIONS =============

class StringOperations:
    """Collection of string manipulation operations."""
    
    @staticmethod
    def reverse_string(text: str) -> str:
        """Return the reversed version of a string."""
        return text[::-1]
    
    @staticmethod
    def is_palindrome(text: str) -> bool:
        """
        Check if a string is a palindrome.
        Ignores spaces, punctuation, and case.
        """
        import re
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', text.lower())
        return cleaned == cleaned[::-1]
    
    @staticmethod
    def count_vowels(text: str) -> int:
        """Count the number of vowels (a,e,i,o,u) in a string."""
        vowels = set('aeiouAEIOU')
        return sum(1 for char in text if char in vowels)
    
    @staticmethod
    def count_consonants(text: str) -> int:
        """Count the number of consonants in a string."""
        vowels = set('aeiouAEIOU')
        return sum(1 for char in text if char.isalpha() and char not in vowels)
    
    @staticmethod
    def word_count(text: str) -> int:
        """Count the number of words in a string."""
        if not text or not text.strip():
            return 0
        return len(text.split())
    
    @staticmethod
    def capitalize_words(text: str) -> str:
        """Capitalize the first letter of each word."""
        return ' '.join(word.capitalize() for word in text.split())
    
    @staticmethod
    def remove_duplicates(text: str) -> str:
        """Remove duplicate characters while preserving order."""
        seen = set()
        return ''.join(char for char in text if char not in seen and not seen.add(char))
    
    @staticmethod
    def count_characters(text: str) -> dict:
        """Return a dictionary with character counts."""
        from collections import Counter
        return dict(Counter(text))
    
    @staticmethod
    def to_snake_case(text: str) -> str:
        """Convert string to snake_case."""
        import re
        text = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', text)
        return text.lower().replace(' ', '_').replace('-', '_')
    
    @staticmethod
    def to_camel_case(text: str) -> str:
        """Convert string to camelCase."""
        words = text.replace('_', ' ').replace('-', ' ').split()
        if not words:
            return ''
        return words[0].lower() + ''.join(word.capitalize() for word in words[1:])

# ============= LIST FUNCTIONS =============

class ListOperations:
    """Collection of list manipulation operations."""
    
    @staticmethod
    def find_max(numbers: List[Union[int, float]]) -> Union[float, str]:
        """Find the maximum value in a list."""
        if not numbers:
            return "Error: Empty list"
        return max(numbers)
    
    @staticmethod
    def find_min(numbers: List[Union[int, float]]) -> Union[float, str]:
        """Find the minimum value in a list."""
        if not numbers:
            return "Error: Empty list"
        return min(numbers)
    
    @staticmethod
    def remove_duplicates(items: List[Any]) -> List[Any]:
        """Remove duplicates from a list while preserving order."""
        seen = set()
        return [item for item in items if item not in seen and not seen.add(item)]
    
    @staticmethod
    def rotate_list(lst: List[Any], positions: int) -> List[Any]:
        """Rotate a list by specified number of positions."""
        if not lst:
            return []
        positions = positions % len(lst)
        return lst[-positions:] + lst[:-positions]
    
    @staticmethod
    def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
        """Split a list into chunks of specified size."""
        if chunk_size <= 0:
            return []
        return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]
    
    @staticmethod
    def flatten(nested_list: List[Any]) -> List[Any]:
        """Flatten a nested list (one level deep)."""
        result = []
        for item in nested_list:
            if isinstance(item, list):
                result.extend(item)
            else:
                result.append(item)
        return result
    
    @staticmethod
    def unique_intersection(list1: List[Any], list2: List[Any]) -> List[Any]:
        """Return unique intersection of two lists."""
        return list(set(list1) & set(list2))

# ============= HISTORY MANAGER =============

class HistoryManager:
    """Manage calculation history with save/load functionality."""
    
    def __init__(self, history_file: str = "calculation_history.json"):
        self.history_file = Path(history_file)
        self.history: List[CalculationResult] = []
        self.load_history()
    
    def add_entry(self, result: CalculationResult):
        """Add an entry to history."""
        self.history.append(result)
        self.save_history()
    
    def save_history(self):
        """Save history to JSON file."""
        try:
            with open(self.history_file, 'w') as f:
                json.dump([entry.to_dict() for entry in self.history], f, indent=2)
        except Exception as e:
            logging.error(f"Failed to save history: {e}")
    
    def load_history(self):
        """Load history from JSON file."""
        if self.history_file.exists():
            try:
                with open(self.history_file, 'r') as f:
                    data = json.load(f)
                    # Convert back to CalculationResult objects
                    # (Simplified - you might want full reconstruction)
                    logging.info(f"Loaded {len(data)} history entries")
            except Exception as e:
                logging.error(f"Failed to load history: {e}")
    
    def show_history(self, limit: int = 10):
        """Display recent history."""
        if not self.history:
            print("\nNo calculation history yet.")
            return
        
        print("\n" + "=" * 60)
        print("RECENT CALCULATIONS")
        print("=" * 60)
        for entry in self.history[-limit:]:
            print(f"{entry.timestamp.strftime('%H:%M:%S')} - {entry.operation}: {entry.result}")
        print("=" * 60)

# ============= INPUT VALIDATION =============

class InputValidator:
    """Handle user input validation."""
    
    @staticmethod
    def get_number(prompt: str, allow_negative: bool = True) -> float:
        """Safely get a number from user input."""
        while True:
            try:
                value = float(input(prompt))
                if not allow_negative and value < 0:
                    print("Please enter a non-negative number.")
                    continue
                return value
            except ValueError:
                print("Invalid input! Please enter a number.")
    
    @staticmethod
    def get_integer(prompt: str, allow_negative: bool = False) -> int:
        """Safely get an integer from user input."""
        while True:
            try:
                value = int(input(prompt))
                if not allow_negative and value < 0:
                    print("Please enter a non-negative integer.")
                    continue
                return value
            except ValueError:
                print("Invalid input! Please enter an integer.")
    
    @staticmethod
    def get_string(prompt: str, allow_empty: bool = False) -> str:
        """Safely get a string from user input."""
        while True:
            value = input(prompt).strip()
            if not allow_empty and not value:
                print("Input cannot be empty. Please try again.")
                continue
            return value
    
    @staticmethod
    def get_list_from_input(prompt: str) -> List[str]:
        """Get a list of items from comma-separated input."""
        value = InputValidator.get_string(prompt, allow_empty=False)
        return [item.strip() for item in value.split(',')]

# ============= CALCULATOR INTERFACE =============

class CalculatorUI:
    """Main calculator user interface."""
    
    def __init__(self):
        self.math_ops = MathOperations()
        self.stats_ops = StatisticsOperations()
        self.string_ops = StringOperations()
        self.list_ops = ListOperations()
        self.history = HistoryManager()
        self.validator = InputValidator()
    
    def show_menu(self):
        """Display the calculator menu."""
        print("\n" + "=" * 60)
        print("           ADVANCED FUNCTION CALCULATOR")
        print("=" * 60)
        print("📐 MATH FUNCTIONS:")
        print("  1. Addition           2. Subtraction")
        print("  3. Multiplication     4. Division")
        print("  5. Power              6. Modulus")
        print("  7. Factorial          8. Prime Checker")
        print("  9. Fibonacci         10. GCD/LCM")
        print("\n📊 STATISTICS:")
        print(" 11. Mean/Median       12. Mode")
        print(" 13. Standard Deviation")
        print("\n📝 STRING FUNCTIONS:")
        print(" 14. Reverse String    15. Palindrome Checker")
        print(" 16. Count Vowels/Consonants")
        print(" 17. Word Count        18. Capitalize Words")
        print(" 19. Snake/Camel Case")
        print("\n📋 LIST FUNCTIONS:")
        print(" 20. Find Max/Min      21. Remove Duplicates")
        print(" 22. Rotate List       23. Chunk List")
        print(" 24. List Intersection")
        print("\n📜 OTHER:")
        print(" 25. View History")
        print(" 26. Clear History")
        print(" 27. Exit")
        print("=" * 60)
    
    def run(self):
        """Main calculator loop."""
        print("\n" + "=" * 60)
        print("   WELCOME TO THE ADVANCED FUNCTION CALCULATOR")
        print("   Version 2.0 - Professional Edition")
        print("=" * 60)
        
        while True:
            self.show_menu()
            choice = self.validator.get_integer("\nEnter your choice (1-27): ", allow_negative=False)
            
            if choice == 1:
                self._addition()
            elif choice == 2:
                self._subtraction()
            elif choice == 3:
                self._multiplication()
            elif choice == 4:
                self._division()
            elif choice == 5:
                self._power()
            elif choice == 6:
                self._modulus()
            elif choice == 7:
                self._factorial()
            elif choice == 8:
                self._prime_checker()
            elif choice == 9:
                self._fibonacci()
            elif choice == 10:
                self._gcd_lcm()
            elif choice == 11:
                self._mean_median()
            elif choice == 12:
                self._mode()
            elif choice == 13:
                self._standard_deviation()
            elif choice == 14:
                self._reverse_string()
            elif choice == 15:
                self._palindrome()
            elif choice == 16:
                self._count_vowels_consonants()
            elif choice == 17:
                self._word_count()
            elif choice == 18:
                self._capitalize_words()
            elif choice == 19:
                self._case_conversion()
            elif choice == 20:
                self._find_max_min()
            elif choice == 21:
                self._remove_duplicates_list()
            elif choice == 22:
                self._rotate_list()
            elif choice == 23:
                self._chunk_list()
            elif choice == 24:
                self._list_intersection()
            elif choice == 25:
                self.history.show_history()
            elif choice == 26:
                self._clear_history()
            elif choice == 27:
                self._exit_program()
                break
            
            input("\nPress Enter to continue...")
    
    # Individual operation methods
    def _addition(self):
        print("\n--- ADDITION ---")
        a = self.validator.get_number("Enter first number: ")
        b = self.validator.get_number("Enter second number: ")
        result = self.math_ops.add(a, b)
        print(f"{a} + {b} = {result}")
        self.history.add_entry(CalculationResult("Addition", (a, b), result))
    
    def _subtraction(self):
        print("\n--- SUBTRACTION ---")
        a = self.validator.get_number("Enter first number: ")
        b = self.validator.get_number("Enter second number: ")
        result = self.math_ops.subtract(a, b)
        print(f"{a} - {b} = {result}")
        self.history.add_entry(CalculationResult("Subtraction", (a, b), result))
    
    def _multiplication(self):
        print("\n--- MULTIPLICATION ---")
        a = self.validator.get_number("Enter first number: ")
        b = self.validator.get_number("Enter second number: ")
        result = self.math_ops.multiply(a, b)
        print(f"{a} × {b} = {result}")
        self.history.add_entry(CalculationResult("Multiplication", (a, b), result))
    
    def _division(self):
        print("\n--- DIVISION ---")
        a = self.validator.get_number("Enter numerator: ")
        b = self.validator.get_number("Enter denominator: ")
        result = self.math_ops.divide(a, b)
        print(f"{a} ÷ {b} = {result}")
        self.history.add_entry(CalculationResult("Division", (a, b), result))
    
    def _power(self):
        print("\n--- POWER ---")
        base = self.validator.get_number("Enter base: ")
        exp = self.validator.get_number("Enter exponent: ")
        result = self.math_ops.power(base, exp)
        print(f"{base}^{exp} = {result}")
        self.history.add_entry(CalculationResult("Power", (base, exp), result))
    
    def _modulus(self):
        print("\n--- MODULUS ---")
        a = self.validator.get_number("Enter first number: ")
        b = self.validator.get_number("Enter second number: ")
        result = self.math_ops.modulus(a, b)
        print(f"{a} % {b} = {result}")
        self.history.add_entry(CalculationResult("Modulus", (a, b), result))
    
    def _factorial(self):
        print("\n--- FACTORIAL ---")
        n = self.validator.get_integer("Enter a non-negative integer: ", allow_negative=False)
        result = self.math_ops.factorial(n)
        print(f"{n}! = {result}")
        self.history.add_entry(CalculationResult("Factorial", n, result))
    
    def _prime_checker(self):
        print("\n--- PRIME CHECKER ---")
        n = self.validator.get_integer("Enter a number: ")
        result = self.math_ops.is_prime(n)
        print(f"{n} is {'PRIME' if result else 'NOT prime'}!")
        self.history.add_entry(CalculationResult("Prime Check", n, result))
    
    def _fibonacci(self):
        print("\n--- FIBONACCI SEQUENCE ---")
        n = self.validator.get_integer("Enter number of terms: ", allow_negative=False)
        result = self.math_ops.fibonacci(n)
        print(f"First {n} Fibonacci numbers: {result}")
        self.history.add_entry(CalculationResult("Fibonacci", n, result))
    
    def _gcd_lcm(self):
        print("\n--- GCD/LCM CALCULATOR ---")
        a = self.validator.get_integer("Enter first number: ")
        b = self.validator.get_integer("Enter second number: ")
        gcd_result = self.math_ops.gcd(a, b)
        lcm_result = self.math_ops.lcm(a, b)
        print(f"GCD({a}, {b}) = {gcd_result}")
        print(f"LCM({a}, {b}) = {lcm_result}")
        self.history.add_entry(CalculationResult("GCD/LCM", (a, b), f"GCD: {gcd_result}, LCM: {lcm_result}"))
    
    def _mean_median(self):
        print("\n--- MEAN/MEDIAN ---")
        numbers = self._get_number_list()
        if numbers:
            mean_val = self.stats_ops.mean(numbers)
            median_val = self.stats_ops.median(numbers)
            print(f"Numbers: {numbers}")
            print(f"Mean: {mean_val}")
            print(f"Median: {median_val}")
            self.history.add_entry(CalculationResult("Mean/Median", numbers, f"Mean: {mean_val}, Median: {median_val}"))
    
    def _mode(self):
        print("\n--- MODE ---")
        numbers = self._get_number_list()
        if numbers:
            mode_val = self.stats_ops.mode(numbers)
            print(f"Numbers: {numbers}")
            print(f"Mode: {mode_val}")
            self.history.add_entry(CalculationResult("Mode", numbers, mode_val))
    
    def _standard_deviation(self):
        print("\n--- STANDARD DEVIATION ---")
        numbers = self._get_number_list(min_count=2)
        if numbers:
            std_dev = self.stats_ops.standard_deviation(numbers)
            variance = self.stats_ops.variance(numbers)
            print(f"Numbers: {numbers}")
            print(f"Variance: {variance}")
            print(f"Standard Deviation: {std_dev}")
            self.history.add_entry(CalculationResult("Standard Deviation", numbers, std_dev))
    
    def _reverse_string(self):
        print("\n--- REVERSE STRING ---")
        text = self.validator.get_string("Enter a string: ")
        result = self.string_ops.reverse_string(text)
        print(f"Original: {text}")
        print(f"Reversed: {result}")
        self.history.add_entry(CalculationResult("Reverse String", text, result))
    
    def _palindrome(self):
        print("\n--- PALINDROME CHECKER ---")
        text = self.validator.get_string("Enter a string: ")
        result = self.string_ops.is_palindrome(text)
        print(f"'{text}' IS{' ' if result else ' NOT '}a palindrome!")
        self.history.add_entry(CalculationResult("Palindrome Check", text, result))
    
    def _count_vowels_consonants(self):
        print("\n--- VOWEL/CONSONANT COUNTER ---")
        text = self.validator.get_string("Enter a string: ")
        vowels = self.string_ops.count_vowels(text)
        consonants = self.string_ops.count_consonants(text)
        print(f"Vowels: {vowels}")
        print(f"Consonants: {consonants}")
        print(f"Total letters: {vowels + consonants}")
        self.history.add_entry(CalculationResult("Vowel/Consonant Count", text, f"V:{vowels}, C:{consonants}"))
    
    def _word_count(self):
        print("\n--- WORD COUNTER ---")
        text = self.validator.get_string("Enter a sentence: ")
        result = self.string_ops.word_count(text)
        print(f"Word count: {result}")
        self.history.add_entry(CalculationResult("Word Count", text, result))
    
    def _capitalize_words(self):
        print("\n--- CAPITALIZE WORDS ---")
        text = self.validator.get_string("Enter a sentence: ")
        result = self.string_ops.capitalize_words(text)
        print(f"Capitalized: {result}")
        self.history.add_entry(CalculationResult("Capitalize Words", text, result))
    
    def _case_conversion(self):
        print("\n--- CASE CONVERSION ---")
        text = self.validator.get_string("Enter text: ")
        snake = self.string_ops.to_snake_case(text)
        camel = self.string_ops.to_camel_case(text)
        print(f"Original: {text}")
        print(f"Snake case: {snake}")
        print(f"Camel case: {camel}")
        self.history.add_entry(CalculationResult("Case Conversion", text, f"Snake: {snake}, Camel: {camel}"))
    
    def _find_max_min(self):
        print("\n--- FIND MAX/MIN ---")
        numbers = self._get_number_list()
        if numbers:
            max_val = self.list_ops.find_max(numbers)
            min_val = self.list_ops.find_min(numbers)
            print(f"Numbers: {numbers}")
            print(f"Maximum: {max_val}")
            print(f"Minimum: {min_val}")
            self.history.add_entry(CalculationResult("Max/Min", numbers, f"Max: {max_val}, Min: {min_val}"))
    
    def _remove_duplicates_list(self):
        print("\n--- REMOVE DUPLICATES ---")
        items = self.validator.get_list_from_input("Enter items separated by commas: ")
        result = self.list_ops.remove_duplicates(items)
        print(f"Original ({len(items)} items): {items}")
        print(f"Without duplicates ({len(result)} items): {result}")
        self.history.add_entry(CalculationResult("Remove Duplicates", items, result))
    
    def _rotate_list(self):
        print("\n--- ROTATE LIST ---")
        items = self.validator.get_list_from_input("Enter items separated by commas: ")
        positions = self.validator.get_integer("Enter positions to rotate: ")
        result = self.list_ops.rotate_list(items, positions)
        print(f"Original: {items}")
        print(f"Rotated by {positions}: {result}")
        self.history.add_entry(CalculationResult("Rotate List", (items, positions), result))
    
    def _chunk_list(self):
        print("\n--- CHUNK LIST ---")
        items = self.validator.get_list_from_input("Enter items separated by commas: ")
        chunk_size = self.validator.get_integer("Enter chunk size: ", allow_negative=False)
        if chunk_size > 0:
            result = self.list_ops.chunk_list(items, chunk_size)
            print(f"Original ({len(items)} items): {items}")
            print(f"Chunks of size {chunk_size}: {result}")
            self.history.add_entry(CalculationResult("Chunk List", (items, chunk_size), result))
    
    def _list_intersection(self):
        print("\n--- LIST INTERSECTION ---")
        print("First list:")
        list1 = self.validator.get_list_from_input("Enter items separated by commas: ")
        print("Second list:")
        list2 = self.validator.get_list_from_input("Enter items separated by commas: ")
        result = self.list_ops.unique_intersection(list1, list2)
        print(f"List 1: {list1}")
        print(f"List 2: {list2}")
        print(f"Unique intersection: {result}")
        self.history.add_entry(CalculationResult("List Intersection", (list1, list2), result))
    
    def _get_number_list(self, min_count: int = 1) -> Optional[List[float]]:
        """Get a list of numbers from user input."""
        numbers = []
        print("Enter numbers one by one. Enter 'done' when finished.")
        while True:
            user_input = input("Number (or 'done'): ")
            if user_input.lower() == 'done':
                break
            try:
                numbers.append(float(user_input))
            except ValueError:
                print("Please enter a valid number or 'done'")
        
        if len(numbers) < min_count:
            print(f"Error: Need at least {min_count} number(s)")
            return None
        return numbers
    
    def _clear_history(self):
        """Clear calculation history."""
        confirm = input("Are you sure you want to clear history? (y/n): ")
        if confirm.lower() == 'y':
            self.history.history.clear()
            self.history.save_history()
            print("History cleared!")
    
    def _exit_program(self):
        """Exit the program gracefully."""
        print("\n" + "=" * 60)
        print("👋 Thank you for using the Advanced Function Calculator!")
        print(f"📊 Total calculations performed: {len(self.history.history)}")
        print("📁 History saved to 'calculation_history.json'")
        print("=" * 60)

# Run the calculator
if __name__ == "__main__":
    try:
        app = CalculatorUI()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print(f"An unexpected error occurred: {e}")