def fun(a, size):
    if size == 1:
        print(tuple(a))
        return
    for i in range(size):
        fun(a, size - 1)
        if size % 2 == 1:
            a[0], a[size-1] = a[size-1], a[0]
        else:
            a[i], a[size-1] = a[size-1], a[i]


s = {1, 2, 3}
a = list(s)
#fun(a, len(a))



def permute(arr):
    if len(arr) == 0:
        return []
    if len(arr) == 1:
        return [arr]
    res = []
    for i in range(len(arr)):
        elem = arr[i]
        rem = arr[:i] + arr[i+1:]
        for p in permute(rem):
            res.append([elem] + p)
    return res

s = {1, 2, 3}
for p in permute(list(s)):
    print(tuple(p))


