class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 2:
            return 0
        isPrime = [True] * n

        p = 2
        while p*p<n:
            for i in range(p*p, n, p):
                isPrime[i] = False
            p += 1
        return isPrime.count(True)-2
                

        