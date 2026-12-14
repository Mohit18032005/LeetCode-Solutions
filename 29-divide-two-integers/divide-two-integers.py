class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN, INT_MAX = -(2**31), 2**31 - 1
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        negative = (dividend < 0) ^ (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        quotient = 0

        while a >= b:
            shift = 0
            while a >= (b << (shift + 1)):
                shift += 1
            a -= b << shift
            quotient += 1 << shift

        quotient = -quotient if negative else quotient
        return max(INT_MIN, min(INT_MAX, quotient))