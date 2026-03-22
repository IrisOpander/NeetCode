"""This problem is designed to teach beginners about gradient descent. 
The function to be optimised is f(x)=x^2 and this is the initial approach.
This approach looks to the function to judge in what direction x should be heading towards
by taking into account whether we are looking for a minimum or maximum."""

class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        signs = [1, -1]
        for i in range(iterations):
            for sign in signs: 
                if fx(init) < fx(init+learning_rate*sign) and fx(init) < fx(init+learning_rate*sign*-1):
                    return round(float(init),2)
                elif fx(init) > fx(init+learning_rate*sign):
                    if init < 0:
                        sign = -1*sign
                    init = init*(1+2*learning_rate*sign)
        return round(init, 5)

def fx(x):
    return x**2

def main():
    call = Solution()
    print(call.get_minimizer(10, 0.01, 0))

if __name__ == '__main__':
    main()