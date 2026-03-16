"""Z-Algorithm — linear-time string matching."""
def z_function(s):
    n = len(s)
    z = [0] * n
    z[0] = n
    l, r = 0, 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z

def search(text, pattern):
    concat = pattern + "$" + text
    z = z_function(concat)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(concat)) if z[i] == m]

if __name__ == "__main__":
    s = "aabxaabxcaabxaabxay"
    z = z_function(s)
    print(f"String: {s}")
    print(f"Z-array: {z}")
    text = "AABAACAADAABAABA"
    pattern = "AABA"
    positions = search(text, pattern)
    print(f"Search \'{pattern}\' in \'{text}\': {positions}")
    assert positions == [0, 9, 12], f"Wrong: {positions}"
    print("All tests passed!")
