def matchingStrings(stringList, queries):
    result = []

    for query in queries:
        count = stringList.count(query)
        result.append(count)

    return result
