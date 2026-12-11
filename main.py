import os


def main():
    names = os.listdir("/input")
    inp = names[0]
    with open("/input/" + inp, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        total = 0
    else:
        keys = sorted(
            [(w << 34) | (u << 17) | v for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
        )
        # Union-find with negative sizes: parent[root] = -size, parent[x] = root.
        # One list instead of parent+size; halving guarded so a negative size
        # is never written as a parent index (see profile3.py).
        parent = [-1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            u = (k >> 17) & 131071
            v = k & 131071
            w = k >> 34
            ru = u
            while parent[ru] >= 0:
                p = parent[ru]
                gp = parent[p]
                if gp >= 0:
                    parent[ru] = gp
                    ru = gp
                else:
                    ru = p
            rv = v
            while parent[rv] >= 0:
                p = parent[rv]
                gp = parent[p]
                if gp >= 0:
                    parent[rv] = gp
                    rv = gp
                else:
                    rv = p
            if ru != rv:
                if parent[ru] > parent[rv]:
                    ru, rv = rv, ru
                parent[ru] += parent[rv]
                parent[rv] = ru
                total += w
                taken += 1
                if taken == need:
                    break
        if taken < need:
            total = -1
    out = inp[:-3] + ".out"
    with open("/output/" + out, "w") as f:
        f.write(str(total) + "\n")


main()
