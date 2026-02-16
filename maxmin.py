def min_max(list):
    list.sort()
    min_max = [list[0], list[-1]]
    return min_max


print(min_max([2, 4, 1, 0, 2, -1]))
print(min_max([20, 50, 12, 6, 14, 8]))
print(min_max([100, -100]))
