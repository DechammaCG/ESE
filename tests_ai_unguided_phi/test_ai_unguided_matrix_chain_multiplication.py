
# Relevant Instructions: Given a list of pairs in the form (i, j) where each pair indicates an array is from A to B and their product. We have been tasked with creating two functions that can solve this problem for us but we are facing issues because there exists no ``matrix_chain_multiply()`` function implemented here:

# Inputs  
dimensions = [('A', 'B'), ('B','C'), ('D', 40), (1,2)] # A matrix of size m*n with the first number as index and second element in each tuple represents the dimension. I want to calculate multiplication cost for all possible ways a robot can drive across this sequence using multiplications or rotations but we only care about one specific case when there's no rotation (i.0,j), which is why it should be O(n^3). 

# In order not to overload memory with large input values of n I will use memoization in this code and save the results into a table for further comparison:

Example matrix chain multiplication problem - Given an array A = [[1,2],[2,4],[-1,-1]] , write python function find_the best way to multiply any two elements inside it (in terms of time complexity. This is not important here as I want the code working for this specific case but should work on similar matrices without changing much from previous questions.

Input:    
matrix = [[4,5],[2,3], [7,8]]  

