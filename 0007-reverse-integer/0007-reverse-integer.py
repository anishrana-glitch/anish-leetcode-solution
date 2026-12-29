class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1 
        INT_MIN = -2**31    
        
        sign = -1 if x < 0 else 1
        number = abs(x)
        answer = 0
        
        while number > 0:
            digit = number % 10
            number //= 10
            
            if answer > INT_MAX // 10 or (answer == INT_MAX // 10 and digit > 7):
                return 0
                
            answer = answer * 10 + digit
            
        return sign * answer
