"""
Rotate a square matrix in place

Given a square matrix, rotate the original matrix 90 degrees clockwise... in place! This means that you are not allowed
to build a rotated matrix and return it. Modify the original matrix using a temporary variable to swap elements and
return it. You are allowed to use a couple scalar variables if needed.

Solutions similar to the following are correct, but not allowed for this kata:

def rotate_not_in_place(matrix):
  return [[row[i] for row in reversed(matrix)] for i in range(len(matrix))]
Esentially any method that involves generating a new matrix isn't allowed.

To sum up, given a square matrix of any size as an input:

  [[1, 2, 3],
  [4, 5, 6],
  [7, 8, 9]]
Modify the original matrix rotating it in place 90 degrees clockwise and return it:

  [[7, 4, 1],
  [8, 5, 2],
  [9, 6, 3]]
This problem is very googleable so I suggest trying it out without looking for help.
"""


# in-plасе
def rotate_in_place(matrix):
    n = len(matrix)

    for i in range(n // 2):
        for j in range(i, n - 1 - i):
            temp = matrix[i][j]
            matrix[i][j] = matrix[n - 1 - j][i]
            matrix[n - 1 - j][i] = matrix[n - 1 - i][n - 1 - j]
            matrix[n - 1 - i][n - 1 - j] = matrix[j][n - 1 - i]
            matrix[j][n - 1 - i] = temp

    return matrix


# Not in-plасе
def rotate_in_place_v2(matrix):
    for r, row in enumerate(zip(*matrix)):
        matrix[r] = list(reversed(row))
    return matrix


matrix0 = []
matrix1 = [[1]]
matrix2 = [[1, 2],
           [3, 4]]
matrix3 = [[1, 2, 3],
           [4, 5, 6],
           [7, 8, 9]]

rmatrix0 = []
rmatrix1 = [[1]]
rmatrix2 = [[3, 1],
            [4, 2]]
rmatrix3 = [[7, 4, 1],
            [8, 5, 2],
            [9, 6, 3]]

assert rotate_in_place(matrix0) == rmatrix0
assert rotate_in_place(matrix1) == rmatrix1
assert rotate_in_place(matrix2) == rmatrix2
assert rotate_in_place(matrix3) == rmatrix3

matrix0 = []
matrix1 = [[1]]
matrix2 = [[1, 2],
           [3, 4]]
matrix3 = [[1, 2, 3],
           [4, 5, 6],
           [7, 8, 9]]

assert rotate_in_place_v2(matrix0) == rmatrix0
assert rotate_in_place_v2(matrix1) == rmatrix1
assert rotate_in_place_v2(matrix2) == rmatrix2
assert rotate_in_place_v2(matrix3) == rmatrix3
