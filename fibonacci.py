def fibonacci(n):
    """
    Generate the nth Fibonacci number.
    
    Args:
        n (int): The position in the Fibonacci sequence (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative numbers")
    if n <= 1:
        return n
    
    # Using iterative approach for efficiency
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b


def generate_fibonacci_sequence(n):
    """
    Generate a list of Fibonacci numbers up to the nth number.
    
    Args:
        n (int): Number of Fibonacci numbers to generate
        
    Returns:
        list: List of Fibonacci numbers
    """
    if n <= 0:
        return []
    
    sequence = [0]
    if n == 1:
        return sequence
    
    sequence.append(1)
    
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])
    
    return sequence


# Example usage
if __name__ == "__main__":
    print("Fibonacci Sequence Generator")
    print("=" * 40)
    
    # Test individual Fibonacci numbers
    test_positions = [0, 1, 2, 5, 10, 15]
    
    print("\nIndividual Fibonacci numbers:")
    for pos in test_positions:
        try:
            result = fibonacci(pos)
            print(f"fibonacci({pos}) = {result}")
        except (ValueError, TypeError) as e:
            print(f"Error with input {pos}: {e}")
    
    # Test sequence generation
    print("\nFibonacci sequences:")
    for length in [5, 10, 15]:
        sequence = generate_fibonacci_sequence(length)
        print(f"First {length} numbers: {sequence}")
    
    print("=" * 40)
    print("You can also test with your own number:")
    
    # Interactive test (uncomment to use)
    # try:
    #     user_input = int(input("Enter a non-negative integer: "))
    #     print(f"fibonacci({user_input}) = {fibonacci(user_input)}")
    # except ValueError as e:
    #     print(f"Error: {e}")
    # except Exception as e:
    #     print(f"An unexpected error occurred: {e}")