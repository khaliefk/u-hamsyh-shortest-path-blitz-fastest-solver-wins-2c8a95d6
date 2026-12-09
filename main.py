import os
from heapq import heappush, heappop

INF = 1 << 62
DIAL_MAX = 64
TOUCHED_THRESHOLD = 1000000


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    ans = ['-1'] * q
    if m == 0:
        i = 3
        for qi in range(q):
            if nums[i] == nums[i + 1]:
                ans[qi] = '0'
            i += 2
    else:
        shift = max(1, (n - 1).bit_length())
        mask = (1 << shift) - 1
        adj = [[] for _ in range(n)]
        end = 3 + 3 * m
        ws = nums[5:end:3]
        wmax = max(ws)
        nm = nums
        for u, v, w in zip(nums[3:end:3], nums[4:end:3], ws):
            if u != v:
                adj[u].append((w << shift) | v)
        bysrc = {}
        get = bysrc.get
        i = end
        for qi in range(q):
            s = nm[i]
            t = nm[i + 1]
            i += 2
            if s == t:
                ans[qi] = '0'
            else:
                lst = get(s)
                if lst is None:
                    bysrc[s] = [(t, qi)]
                else:
                    lst.append((t, qi))
        istarget = bytearray(n)
        touched_mode = n * len(bysrc) > TOUCHED_THRESHOLD
        push = heappush
        pop = heappop

        def fill(dist, lst, targets):
            if len(lst) > len(targets) * 2:
                cache = {}
                for t in targets:
                    d = dist[t]
                    if d != INF:
                        cache[t] = str(d)
                cget = cache.get
                for t, qi in lst:
                    sv = cget(t)
                    if sv is not None:
                        ans[qi] = sv
            else:
                for t, qi in lst:
                    d = dist[t]
                    if d != INF:
                        ans[qi] = str(d)

        if wmax <= DIAL_MAX:
            size = wmax + 1
            buckets = [[] for _ in range(size)]
            if touched_mode:
                dist = [INF] * n
            for s, lst in bysrc.items():
                if not adj[s]:
                    continue
                targets = []
                for t, qi in lst:
                    if not istarget[t]:
                        istarget[t] = 1
                        targets.append(t)
                remaining = len(targets)
                if touched_mode:
                    touched = [s]
                    dist[s] = 0
                else:
                    dist = [INF] * n
                    dist[s] = 0
                buckets[0].append(s)
                used = [0]
                active = []
                inb = 1
                cur = 0
                bi = 0
                while inb > 0 and remaining > 0:
                    b = buckets[bi]
                    if not b:
                        jumped = False
                        while active:
                            nd0 = pop(active)
                            if nd0 >= cur:
                                cur = nd0
                                bi = nd0 % size
                                jumped = True
                                break
                        if not jumped:
                            break
                        continue
                    while b:
                        v = b.pop()
                        inb -= 1
                        if dist[v] != cur:
                            continue
                        if istarget[v]:
                            istarget[v] = 0
                            remaining -= 1
                            if remaining == 0:
                                break
                        for e in adj[v]:
                            to = e & mask
                            w = e >> shift
                            nd = cur + w
                            if nd < dist[to]:
                                if touched_mode and dist[to] == INF:
                                    touched.append(to)
                                dist[to] = nd
                                nb = bi + w
                                if nb >= size:
                                    nb -= size
                                bb = buckets[nb]
                                if not bb:
                                    used.append(nb)
                                    if nd > cur:
                                        push(active, nd)
                                bb.append(to)
                                inb += 1
                    cur += 1
                    bi += 1
                    if bi == size:
                        bi = 0
                fill(dist, lst, targets)
                if touched_mode:
                    for v in touched:
                        dist[v] = INF
                for t in targets:
                    istarget[t] = 0
                for nb in used:
                    buckets[nb].clear()
        else:
            if touched_mode:
                dist = [INF] * n
            for s, lst in bysrc.items():
                if not adj[s]:
                    continue
                targets = []
                for t, qi in lst:
                    if not istarget[t]:
                        istarget[t] = 1
                        targets.append(t)
                remaining = len(targets)
                if touched_mode:
                    touched = [s]
                    dist[s] = 0
                else:
                    dist = [INF] * n
                    dist[s] = 0
                h = [s]
                while h:
                    key = pop(h)
                    v = key & mask
                    d = key >> shift
                    if d != dist[v]:
                        continue
                    if istarget[v]:
                        istarget[v] = 0
                        remaining -= 1
                        if remaining == 0:
                            break
                    for e in adj[v]:
                        to = e & mask
                        nd = d + (e >> shift)
                        if nd < dist[to]:
                            if touched_mode and dist[to] == INF:
                                touched.append(to)
                            dist[to] = nd
                            push(h, (nd << shift) | to)
                fill(dist, lst, targets)
                if touched_mode:
                    for v in touched:
                        dist[v] = INF
                for t in targets:
                    istarget[t] = 0
    out = '\n'.join(ans) + '\n'
    os.makedirs('/output', exist_ok=True)
    out_name = name[:-2] + 'out' if name.endswith('.in') else name + '.out'
    with open('/output/' + out_name, 'w') as f:
        f.write(out)


main()
