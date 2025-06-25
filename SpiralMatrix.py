def traverseFromBottomToTop(matrix, result, upperLimit, lowerLimit, leftmostLimit, rightmostLimit):
    if leftmostLimit <= rightmostLimit:
        for row in range(lowerLimit, upperLimit - 1, -1):
            result.append(matrix[row][leftmostLimit])
        leftmostLimit += 1
    return leftmostLimit

def traverseFromRightToLeft(matrix, result, upperLimit, lowerLimit, leftmostLimit, rightmostLimit):
    if upperLimit <= lowerLimit:
        for col in range(rightmostLimit, leftmostLimit - 1, -1):
            result.append(matrix[lowerLimit][col])
        lowerLimit -= 1
    return lowerLimit

def traverseFromTopToBottom(matrix, result, upperLimit, lowerLimit, rightmostLimit):
    for row in range(upperLimit, lowerLimit + 1):
        result.append(matrix[row][rightmostLimit])
    rightmostLimit -= 1
    return rightmostLimit

def traverseFromLeftToRight(matrix, result, upperLimit, leftmostLimit, rightmostLimit):
    for col in range(leftmostLimit, rightmostLimit + 1):
        result.append(matrix[upperLimit][col])
    upperLimit += 1
    return upperLimit

def spiralOrder(matrix):
    result = []

    if not matrix:
        return result
    
    upperLimit = 0
    lowerLimit = len(matrix) - 1
    leftmostLimit = 0 
    rightmostLimit = len(matrix[0]) - 1

    while upperLimit <= lowerLimit and leftmostLimit <= rightmostLimit:
        upperLimit = traverseFromLeftToRight(matrix, result, upperLimit, leftmostLimit, rightmostLimit)
        rightmostLimit = traverseFromTopToBottom(matrix, result, upperLimit, lowerLimit, rightmostLimit)
        lowerLimit = traverseFromRightToLeft(matrix, result, upperLimit, lowerLimit, leftmostLimit, rightmostLimit)
        leftmostLimit = traverseFromBottomToTop(matrix, result, upperLimit, lowerLimit, leftmostLimit, rightmostLimit)
    return result

if __name__ == "__main__":
    #TESTSUITE
    #TestCase1
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    
    result = spiralOrder(matrix)
    print(f"Input matrix: {matrix}")
    print(f"Spiral order: {result}")

    #TestCase2
    matrix = [
        [1, 2, 3, 4],
        [5, 6 ,7 ,8],
        [9, 10, 11, 12]
    ]
    
    result = spiralOrder(matrix)
    print(f"Input matrix: {matrix}")
    print(f"Spiral order: {result}")
