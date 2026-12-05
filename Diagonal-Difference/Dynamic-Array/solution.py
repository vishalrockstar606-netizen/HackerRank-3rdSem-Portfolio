def dynamicArray(n, queries):
    arr = [[] for i in range(n)]
    lastAnswer = 0
    result = []

    for query in queries:
        t = query[0]
        x = query[1]
        y = query[2]

        idx = (x ^ lastAnswer) % n

        if t == 1:
            arr[idx].append(y)

        elif t == 2:
            lastAnswer = arr[idx][y % len(arr[idx])]
            result.append(lastAnswer)

    return result
