import os
from _heapq import heappop, heappush, heapify


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    p = 1
    out = []
    append_out = out.append
    INF = 1 << 62
    for _ in range(t):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        if s >= n:
            # Every node is a hub (hubs are distinct): all distances are 0.
            p += 3 * m
            append_out(f"{n} 0")
            continue
        if m == 0:
            append_out(f"{s} 0")
            continue
        adj = [[] for _ in range(n)]
        end = p + 3 * m
        seg = nums[p:end]
        p = end
        # Packed edge: target in the high bits, weight (< 2**20) low.
        adj_local = adj
        for u, v, w in zip(seg[0::3], seg[1::3], seg[2::3]):
            if u != v:
                adj_local[u].append((v << 20) | w)
        dist = [INF] * n
        # Packed heap entry: distance in the high bits, node (< 8192) low,
        # so plain integer comparison orders by distance first.
        if s == 1:
            dist[hubs[0]] = 0
            heap = [hubs[0]]
        else:
            heap = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    heap.append(h)
            heapify(heap)
        pop = heappop
        push = heappush
        count = 0
        total = 0
        while heap:
            key = pop(heap)
            d = key >> 13
            u = key & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for e in adj[u]:
                nd = d + (e & 1048575)
                v = e >> 20
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_out(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if not names:
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(names):
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(result)


main()
