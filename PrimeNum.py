def first_n_primes(n):
    """
    Returns a list of the first n prime numbers.
    """
    if n <= 0:
        return []

    primes = []
    num = 2  # Start checking from the first prime number

    while len(primes) < n:
        is_prime = True
        # Check divisibility up to sqrt(num)
        for p in primes:
            if p * p > num:
                break
            if num % p == 0:
                is_prime = False
                break

        if is_prime:
            primes.append(num)

        num += 1

    return primes


# Example usage:
n = 10
print(f"First {n} prime numbers: {first_n_primes(n)}")
