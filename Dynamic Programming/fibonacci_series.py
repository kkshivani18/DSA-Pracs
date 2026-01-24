import time

# Method 1: Memoization (Top-Down Dynamic Programming)
def fibonacci_memoization(n, memo=None):
    """
    Calculate nth Fibonacci number using memoization (recursive approach).
    Time Complexity: O(n)
    Space Complexity: O(n) for recursion stack + memo dictionary
    """
    if memo is None:
        memo = {}
    
    # Base cases
    if n <= 1:
        return n
    
    # Check if already computed
    if n in memo:
        return memo[n]
    
    # Recursive calculation with memoization
    memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    return memo[n]


# Method 2: Tabulation (Bottom-Up Dynamic Programming)
def fibonacci_tabulation(n):
    """
    Calculate nth Fibonacci number using tabulation (iterative approach).
    Time Complexity: O(n)
    Space Complexity: O(n) for the table
    """
    # Base cases
    if n <= 1:
        return n
    
    # Create table to store results
    table = [0] * (n + 1)
    table[0] = 0
    table[1] = 1
    
    # Fill table bottom-up
    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]
    
    return table[n]


# Method 3: Space-Optimized Tabulation (Bonus)
def fibonacci_optimized(n):
    """
    Calculate nth Fibonacci number with optimized space.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    
    for i in range(2, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr
    
    return prev1


# Testing and comparison
def compare_methods(n):
    """Compare all three methods and their execution times."""
    print(f"\n{'='*60}")
    print(f"Calculating Fibonacci({n})")
    print(f"{'='*60}\n")
    
    # Memoization
    start = time.time()
    result_memo = fibonacci_memoization(n)
    time_memo = time.time() - start
    print(f"Memoization (Top-Down):")
    print(f"  Result: {result_memo}")
    print(f"  Time: {time_memo:.6f} seconds\n")
    
    # Tabulation
    start = time.time()
    result_tab = fibonacci_tabulation(n)
    time_tab = time.time() - start
    print(f"Tabulation (Bottom-Up):")
    print(f"  Result: {result_tab}")
    print(f"  Time: {time_tab:.6f} seconds\n")
    
    # Optimized
    start = time.time()
    result_opt = fibonacci_optimized(n)
    time_opt = time.time() - start
    print(f"Space-Optimized:")
    print(f"  Result: {result_opt}")
    print(f"  Time: {time_opt:.6f} seconds\n")


# Generate Fibonacci series up to n terms
def generate_fibonacci_series(n, method="tabulation"):
    """Generate first n Fibonacci numbers."""
    print(f"\nFirst {n} Fibonacci numbers using {method}:")
    series = []
    
    for i in range(n):
        if method == "memoization":
            series.append(fibonacci_memoization(i))
        elif method == "tabulation":
            series.append(fibonacci_tabulation(i))
        else:
            series.append(fibonacci_optimized(i))
    
    print(series)
    return series


if __name__ == "__main__":
    # Calculate specific Fibonacci number
    compare_methods(30)
    
    # Generate Fibonacci series
    generate_fibonacci_series(15, "memoization")
    generate_fibonacci_series(15, "tabulation")
    
    # Test with larger number
    print("\n" + "="*60)
    print("Testing with larger numbers:")
    print("="*60)
    compare_methods(100)