# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l, r = 1, n

        while l <= r:
            my_guess = (l + r) // 2
            correct = guess(my_guess)
            if correct == 0:
                return my_guess
            elif correct < 0:
                r = my_guess - 1
            else:
                l = my_guess + 1
        
        return -1