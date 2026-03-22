"""This problem is designed to teach beginners about gradient descent. 
The function to be optimised is f(x)=x^2 and this is the second approach
whic looks to find a stationary point of the function which, in this case, is 
the function's minimum. """

class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        for _ in range(iterations):
            df_dx = 2*init
            init = init - learning_rate* df_dx
        return round(init, 5)
    
def main():
    solution = Solution()
    print(solution.get_minimizer(3, 0.2, 5))
  

if __name__ == '__main__':
    main()