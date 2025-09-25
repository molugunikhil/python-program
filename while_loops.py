while num <= 500:
    # A number is prime if it is greater than 1 and has no divisors other than 1 and itself
    if num > 1:
        is_prime = True
        i = 2
        while i * i <= num:
            if num % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            print(num, end=' ')
    num += 100                                                  