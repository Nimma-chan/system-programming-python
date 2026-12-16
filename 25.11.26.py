#--------1
def search_insert(list_num, target_value):
    for i, num in enumerate(list_num):
        if num >= target_value:
            return i
    return len(list_num)

print(search_insert([1, 3, 5, 6], 5))
print(search_insert([1, 3, 5, 6], 2))
print(search_insert([1, 3, 5, 6], 7))

#--------2
def remove_duplicates(list_num):
    unique = []
    for num in list_num:
        if num not in unique:
            unique.append(num)
    return len(unique), unique + [None] * (len(list_num) - len(unique))

print(remove_duplicates([1, 1, 2]))
print(remove_duplicates([0, 0, 1, 1, 2, 2, 3]))

#--------3
def search_range(list_num, target_value):
    try:
        return [list_num.index(target_value),
                len(list_num) - 1 - list_num[::-1].index(target_value)]
    except ValueError:
        return [-1, -1]

print(search_range([5, 7, 7, 8, 8, 8, 8, 10], 8))
print(search_range([5, 7, 7, 8, 8, 8, 8, 10], 3))

#--------4
def three_sum(listNums, targetValue):
    listNums.sort()
    res = set()
    for i in range(len(listNums) - 2):
        if i > 0 and listNums[i] == listNums[i - 1]:
            continue
        seen = set()
        for j in range(i + 1, len(listNums)):
            c = targetValue - listNums[i] - listNums[j]
            if c in seen:
                res.add((listNums[i], c, listNums[j]))
            seen.add(listNums[j])
    return [list(t) for t in res]

print(three_sum([-1, 0, 1, 2, -1, -4], 0))
print(three_sum([0, 1, 1], 0))
print(three_sum([0, 0, 0], 0))

#--------5
def coin_change(coins, amount):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] <= amount else -1

print(coin_change([1, 2, 5], 11))
print(coin_change([2], 3))
print(coin_change([1, 2, 5, 10], 0))

#--------6
def longest_common_prefix(strs):
    if not strs:
        return ""
    prefix = strs[0].lower()
    for s in strs:
        s = s.lower()
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

print(f'"{longest_common_prefix(["flight", "fLat", "FLOW", "flexible"])}"')
print(f'"{longest_common_prefix(["hexlet", "Pycharm", "programming", "python", "SOFTWARE"])}"')

#--------7
def group_anagrams(strs):
    groups = {}
    for s in strs:
        key = "".join(sorted(s.lower()))
        groups.setdefault(key, []).append(s)
    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(group_anagrams(["a"]))