class Solution:
    def isPalindrome(self, n):
        if n < 0 or (n % 10 == 0 and n != 0):
            return False

        rev = 0

        while n > rev:
            rev = rev * 10 + n % 10
            n //= 10

        return n == rev or n == rev // 10