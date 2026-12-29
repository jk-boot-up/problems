PROBLEMS = [
P(num=460, slug="lfu-cache", title="LFU Cache", diff="Hard", topic="Design", cls="LFUCache",
idea="Group keys by use count; each count has its own recency list, and minFreq points at the list to evict from.",
vname="Frequency buckets with doubly linked lists",
variants=[dict(
name="Scan for the victim",
idea="Store a count and a timestamp per key; when full, scan every key for the smallest (count, time).",
approach=r'''
**Counters and a clock.** Each key stores its value, its use count and the time of its last use. Both operations are a map lookup, except
when the cache is full: then look at every key and drop the one with the smallest count, breaking ties by the oldest time.

* Time: **O(n)** — an evicting put scans all keys; get is O(1).
* Space: **O(n)** — one entry per key.
''',
tc="n", sc="n",
java=r'''
public class LFUCache {

    private final int capacity;
    private final MyHashMap<Integer, int[]> map = new MyHashMap<>(); // key -> {value, count, last use}
    private int clock;

    public LFUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        int[] e = map.get(key);
        if (e == null) return -1;
        e[1]++;
        e[2] = ++clock;
        return e[0];
    }

    public void put(int key, int value) {
        int[] e = map.get(key);
        if (e != null) {
            e[0] = value;
            e[1]++;
            e[2] = ++clock;
            return;
        }
        if (map.size() == capacity) {
            int victim = -1;
            int[] worst = null;
            for (int k : map.keys()) {
                int[] c = map.get(k);
                if (worst == null || c[1] < worst[1] || c[1] == worst[1] && c[2] < worst[2]) {
                    worst = c;
                    victim = k;
                }
            }
            map.remove(victim);
        }
        map.put(key, new int[]{value, 1, ++clock});
    }
}
''',
trace=r'''
function run(cap, ops) {
  const m = new Map(); let t = 0; const rows = () => [['key', 'value', 'count', 'last use'], ...[...m].map(([k, e]) => [k, ...e])];
  A.step(`Capacity ${cap}. Remember a count and a last-use time for every key.`, A.grid('cache', rows()));
  for (const [op, k, v] of ops) {
    if (m.has(k)) { const e = m.get(k); if (op === 'put') e[0] = v; e[1]++; e[2] = ++t; A.step(`${op}(${k}) uses key ${k}: its count is now ${e[1]}.`, A.grid('cache', rows())); }
    else if (op === 'get') A.step(`get(${k}): missing, return −1.`, A.grid('cache', rows()));
    else { if (m.size === cap) { const x = [...m].sort((p, q) => p[1][1] - q[1][1] || p[1][2] - q[1][2])[0][0], i = [...m.keys()].indexOf(x) + 1; A.step(`Full. Scan all ${cap} keys: ${x} has the smallest count and oldest use. Evict it.`, A.grid('cache', rows(), { hl: { [`${i},0`]: 'bad', [`${i},2`]: 'bad', [`${i},3`]: 'bad' } })); m.delete(x); } m.set(k, [v, 1, ++t]); A.step(`put(${k}, ${v}).`, A.grid('cache', rows())); }
  }
  A.step('It works, but every eviction looks at the whole cache.', A.grid('cache', rows()));
}
A.scenario('LeetCode example', 'capacity 2', () => run(2, [['put', 1, 1], ['put', 2, 2], ['get', 1], ['put', 3, 3], ['get', 2], ['get', 3], ['put', 4, 4], ['get', 1]]));
''',
)],
spec=r'''
Design a cache with a fixed `capacity` that evicts the **least frequently used** key when full; ties go to the least recently used key.
`get` and `put` both count as a use, and each must run in O(1) average time.

**Example**
```
capacity = 2
put(1,1), put(2,2), get(1) → 1
put(3,3) evicts 2,  get(2) → -1, get(3) → 3
put(4,4) evicts 1,  get(1) → -1, get(3) → 3, get(4) → 4
```

**Constraints**
* `1 <= capacity <= 10^4`, up to `2 * 10^5` calls
''',
approach=r'''
**One recency list per count.** A hash map finds the node of a key. A second map goes from a use count to a doubly linked list of the nodes
with that count, newest first. Using a key moves its node from list `f` to list `f + 1`. If list `f` was the minimum and is now empty, the
minimum becomes `f + 1`. A new key always resets the minimum to 1. Eviction removes the tail of the `minFreq` list.

* Time: **O(1)** — every operation is a few map lookups and pointer changes.
* Space: **O(capacity)** — one node per key.
''',
tc="1", sc="n",
java=r'''
public class LFUCache {

    private static class Node {
        int key, value, freq = 1;
        Node prev, next;

        Node(int key, int value) {
            this.key = key;
            this.value = value;
        }
    }

    private static class Bucket {
        final Node head = new Node(0, 0), tail = new Node(0, 0);
        int size;

        Bucket() {
            head.next = tail;
            tail.prev = head;
        }

        void addFirst(Node n) {
            n.next = head.next;
            n.prev = head;
            head.next.prev = n;
            head.next = n;
            size++;
        }

        void remove(Node n) {
            n.prev.next = n.next;
            n.next.prev = n.prev;
            size--;
        }
    }

    private final int capacity;
    private final MyHashMap<Integer, Node> nodes = new MyHashMap<>();
    private final MyHashMap<Integer, Bucket> buckets = new MyHashMap<>();
    private int minFreq;

    public LFUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        Node n = nodes.get(key);
        if (n == null) return -1;
        touch(n);
        return n.value;
    }

    public void put(int key, int value) {
        Node n = nodes.get(key);
        if (n != null) {
            n.value = value;
            touch(n);
            return;
        }
        if (nodes.size() == capacity) {
            Bucket b = buckets.get(minFreq);
            Node victim = b.tail.prev;
            b.remove(victim);
            nodes.remove(victim.key);
        }
        n = new Node(key, value);
        nodes.put(key, n);
        buckets.computeIfAbsent(1, f -> new Bucket()).addFirst(n);
        minFreq = 1;
    }

    private void touch(Node n) {
        Bucket b = buckets.get(n.freq);
        b.remove(n);
        if (b.size == 0 && minFreq == n.freq) minFreq++;
        n.freq++;
        buckets.computeIfAbsent(n.freq, f -> new Bucket()).addFirst(n);
    }
}
''',
test=r'''
class LFUCacheTest {

    @Test
    void examples() {
        LFUCache c = new LFUCache(2);
        c.put(1, 1);
        c.put(2, 2);
        assertEquals(1, c.get(1));
        c.put(3, 3);
        assertEquals(-1, c.get(2));
        assertEquals(3, c.get(3));
        c.put(4, 4);
        assertEquals(-1, c.get(1));
        assertEquals(3, c.get(3));
        assertEquals(4, c.get(4));
        LFUCache one = new LFUCache(1);
        one.put(5, 1);
        one.put(5, 2);
        assertEquals(2, one.get(5));
        one.put(6, 9);
        assertEquals(-1, one.get(5));
    }
}
''',
trace=r'''
function run(cap, ops) {
  const val = new Map(), freq = new Map(), b = {}; let min = 0;
  const view = () => Object.entries(b).filter(([, l]) => l.length).map(([f, l]) => A.list(`used ${f}×${+f === min ? ' (minimum)' : ''}, newest first`, l.map(k => `${k}:${val.get(k)}`)));
  const touch = k => { const f = freq.get(k); b[f] = b[f].filter(x => x !== k); if (!b[f].length && min === f) min++; freq.set(k, f + 1); (b[f + 1] ||= []).unshift(k); };
  A.step(`Capacity ${cap}. Keys are grouped by how often they were used.`, A.vars({ capacity: cap }));
  for (const [op, k, v] of ops) {
    if (op === 'get') { if (!val.has(k)) A.step(`get(${k}): not in the cache, return −1.`, view(), A.text('Returned', -1, 'bad')); else { touch(k); A.step(`get(${k}) returns ${val.get(k)}. Its count rises to ${freq.get(k)}, so it moves to that list.`, view(), A.text('Returned', val.get(k), 'ok')); } }
    else if (val.has(k)) { val.set(k, v); touch(k); A.step(`put(${k}, ${v}) updates the value and counts as a use.`, view()); }
    else { let say = ''; if (val.size === cap) { const x = b[min].pop(); val.delete(x); freq.delete(x); say = `Full: evict ${x}, the oldest key in the minimum list. `; } val.set(k, v); freq.set(k, 1); (b[1] ||= []).unshift(k); min = 1; A.step(`${say}put(${k}, ${v}) starts with count 1.`, view()); }
  }
  A.step('Every call only touched a couple of pointers.', view());
}
A.scenario('LeetCode example', 'capacity 2', () => run(2, [['put', 1, 1], ['put', 2, 2], ['get', 1], ['put', 3, 3], ['get', 2], ['get', 3], ['put', 4, 4], ['get', 1], ['get', 3], ['get', 4]]));
A.scenario('Update counts as a use', 'capacity 2', () => run(2, [['put', 1, 1], ['put', 1, 5], ['put', 2, 2], ['put', 3, 3], ['get', 1], ['get', 2]]));
'''),

P(num=1235, slug="maximum-profit-in-job-scheduling", title="Maximum Profit in Job Scheduling", diff="Hard", topic="Dynamic Programming", cls="JobScheduling",
idea="Sort jobs by end time; each job either is skipped or adds its profit to the best result ending no later than its start.",
vname="DP with binary search",
variants=[dict(
name="DP scanning earlier jobs",
idea="Sort by start time and, for each job from the last backwards, scan forward for the next compatible job.",
approach=r'''
**Best from here on.** After sorting by start time, `best[i]` is the most profit from jobs `i..n-1`. For each job walk forward until one starts
at or after its end, then compare taking it with skipping it.

* Time: **O(n²)** — the forward walk can cross all later jobs.
* Space: **O(n)** — order and table.
''',
tc="n2", sc="n",
java=r'''
public class JobScheduling {

    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = profit.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> startTime[i]));
        int[] best = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int next = i + 1;
            while (next < n && startTime[order[next]] < endTime[order[i]]) next++;
            best[i] = Math.max(best[i + 1], profit[order[i]] + best[next]);
        }
        return best[0];
    }
}
''',
trace=r'''
function run(s, e, p) {
  const jobs = s.map((x, i) => [x, e[i], p[i]]).sort((a, b) => a[0] - b[0]), n = jobs.length, best = new Array(n + 1).fill(0), lab = jobs.map(j => `${j[0]}–${j[1]}: $${j[2]}`);
  A.step('Sort by start time and work backwards. best[i] is the most profit from job i onwards.', A.arr('jobs', lab), A.arr('best', best));
  for (let i = n - 1; i >= 0; i--) { let k = i + 1; while (k < n && jobs[k][0] < jobs[i][1]) k++; best[i] = Math.max(best[i + 1], jobs[i][2] + best[k]); A.step(`Job ${lab[i]}: walk forward to ${k < n ? `job ${lab[k]}` : 'the end'}. Take ${jobs[i][2]} + ${best[k]}, or skip for ${best[i + 1]}.`, A.arr('jobs', lab, { hl: { [i]: 'cur', [k]: 'sel' } }), A.arr('best', best, { hl: { [i]: 'ok', [k]: 'sel' } })); }
  A.step(`Maximum profit: ${best[0]}.`, A.text('Result', best[0], 'ok'));
}
A.scenario('Two compatible jobs', 'profit [50,10,40,70]', () => run([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]));
''',
)],
spec=r'''
Job `i` runs from `startTime[i]` to `endTime[i]` and pays `profit[i]`. Choose jobs that do not overlap (one may start exactly when another
ends) and return the maximum total profit.

**Example**
```
start = [1,2,3,3],   end = [3,4,5,6],    profit = [50,10,40,70]       → 120
start = [1,2,3,4,6], end = [3,5,10,6,9], profit = [20,20,100,70,60]   → 150
start = [1,1,1],     end = [2,3,4],      profit = [5,6,4]             → 6
```

**Constraints**
* `1 <= n <= 5 * 10^4`, `1 <= start < end <= 10^9`
''',
approach=r'''
**Take it or leave it.** Sort by end time and let `dp[i]` be the best profit using the first `i` jobs. Skipping job `i` gives `dp[i - 1]`.
Taking it gives its profit plus `dp[j]`, where `j` is how many jobs end at or before its start. The end times are sorted, so binary search
finds `j`.

* Time: **O(n log n)** — sorting, then one binary search per job.
* Space: **O(n)** — the order and the table.
''',
tc="nlogn", sc="n",
java=r'''
public class JobScheduling {

    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = profit.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> endTime[i]));
        int[] ends = new int[n], dp = new int[n + 1];
        for (int i = 0; i < n; i++) ends[i] = endTime[order[i]];
        for (int i = 1; i <= n; i++) {
            int job = order[i - 1], lo = 0, hi = i - 1;
            while (lo < hi) { // count jobs ending at or before this start
                int mid = (lo + hi) >>> 1;
                if (ends[mid] <= startTime[job]) lo = mid + 1;
                else hi = mid;
            }
            dp[i] = Math.max(dp[i - 1], dp[lo] + profit[job]);
        }
        return dp[n];
    }
}
''',
test=r'''
class JobSchedulingTest {

    private final JobScheduling solution = new JobScheduling();

    @Test
    void examples() {
        assertEquals(120, solution.jobScheduling(new int[]{1, 2, 3, 3}, new int[]{3, 4, 5, 6}, new int[]{50, 10, 40, 70}));
        assertEquals(150, solution.jobScheduling(new int[]{1, 2, 3, 4, 6}, new int[]{3, 5, 10, 6, 9}, new int[]{20, 20, 100, 70, 60}));
        assertEquals(6, solution.jobScheduling(new int[]{1, 1, 1}, new int[]{2, 3, 4}, new int[]{5, 6, 4}));
        assertEquals(7, solution.jobScheduling(new int[]{1}, new int[]{9}, new int[]{7}));
    }
}
''',
trace=r'''
function run(s, e, p) {
  const jobs = s.map((x, i) => [x, e[i], p[i]]).sort((a, b) => a[1] - b[1]), dp = [0], lab = jobs.map(j => `${j[0]}–${j[1]}: $${j[2]}`);
  A.step('Sort the jobs by end time.', A.arr('jobs', lab), A.arr('dp', dp));
  jobs.forEach((j, i) => {
    let k = 0; while (k < i && jobs[k][1] <= j[0]) k++;
    const take = dp[k] + j[2], skip = dp[i]; dp.push(Math.max(take, skip));
    A.step(`Job ${lab[i]}. ${k} earlier job${k === 1 ? ' ends' : 's end'} by time ${j[0]}. Take: ${dp[k]} + ${j[2]} = ${take}. Skip: ${skip}. Keep ${dp[i + 1]}.`, A.arr('jobs', lab, { hl: { [i]: 'cur', ...(k ? { [k - 1]: 'sel' } : {}) } }), A.arr('dp', dp, { hl: { [k]: 'sel', [i + 1]: 'ok' } }));
  });
  A.step(`Maximum profit: ${dp.at(-1)}.`, A.text('Result', dp.at(-1), 'ok'));
}
A.scenario('Two compatible jobs', 'profit [50,10,40,70]', () => run([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]));
A.scenario('Five jobs', 'profit [20,20,100,70,60]', () => run([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]));
'''),

P(num=528, slug="random-pick-with-weight", title="Random Pick with Weight", diff="Medium", topic="Randomized", cls="RandomPickWithWeight",
idea="Lay the weights end to end on a line, throw a random dart, and binary search for the segment it hits.",
vname="Prefix sums and binary search",
variants=[dict(
name="Subtract weights one by one",
idea="Draw a random number below the total and walk through the weights, subtracting until it runs out.",
approach=r'''
**Linear walk.** Draw `r` in `0..total-1`. If `r < w[0]`, return 0; otherwise subtract `w[0]` and try the next index. No extra array is needed.

* Time: **O(n)** — per pick.
* Space: **O(1)** — only the total.
''',
tc="n", sc="1",
java=r'''
public class RandomPickWithWeight {

    private final int[] w;
    private final Random random;
    private final int total;

    public RandomPickWithWeight(int[] w) {
        this(w, new Random());
    }

    RandomPickWithWeight(int[] w, Random random) {
        this.w = w;
        this.random = random;
        int sum = 0;
        for (int x : w) sum += x;
        total = sum;
    }

    public int pickIndex() {
        int r = random.nextInt(total), i = 0;
        while (r >= w[i]) r -= w[i++];
        return i;
    }
}
''',
trace=r'''
function run(w, r) {
  const total = w.reduce((a, b) => a + b); A.step(`The weights add up to ${total}. Draw r from 0 to ${total - 1}: r = ${r}.`, A.arr('w', w), A.vars({ r }));
  let i = 0; while (r >= w[i]) { A.step(`r = ${r} is not below ${w[i]}. Subtract it and move on.`, A.arr('w', w, { hl: { [i]: 'bad' } }), A.vars({ r: r - w[i] })); r -= w[i++]; }
  A.step(`r = ${r} is below ${w[i]}: stop here.`, A.arr('w', w, { hl: { [i]: 'ok' } }), A.vars({ r })); A.step(`Return index ${i}.`, A.text('Picked', i, 'ok'));
}
A.scenario('Lands in the last segment', 'w = [1,3,6], r = 7', () => run([1, 3, 6], 7));
A.scenario('Lands in the first', 'w = [2,5], r = 1', () => run([2, 5], 1));
''',
)],
spec=r'''
Given positive weights `w`, implement `pickIndex()` so that index `i` is returned with probability `w[i] / sum(w)`.

**Example**
```
w = [1]    → always 0
w = [1,3]  → 0 about 25% of the time, 1 about 75%
```

**Constraints**
* `1 <= w.length <= 10^4`, `1 <= w[i] <= 10^5`, up to `10^4` picks
''',
approach=r'''
**Darts on a number line.** With prefix sums, index `i` owns the numbers from `prefix[i-1] + 1` to `prefix[i]`, exactly `w[i]` of them. Draw a
uniform number in `1..total` and find the first prefix that is at least that number with binary search.

* Time: **O(log n)** — per pick, after an O(n) setup.
* Space: **O(n)** — the prefix sums.
''',
tc="log", sc="n",
java=r'''
public class RandomPickWithWeight {

    private final int[] prefix;
    private final Random random;

    public RandomPickWithWeight(int[] w) {
        this(w, new Random());
    }

    RandomPickWithWeight(int[] w, Random random) {
        this.random = random;
        prefix = new int[w.length];
        int sum = 0;
        for (int i = 0; i < w.length; i++) prefix[i] = sum += w[i];
    }

    public int pickIndex() {
        int dart = random.nextInt(prefix[prefix.length - 1]) + 1, lo = 0, hi = prefix.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (prefix[mid] < dart) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
''',
test=r'''
class RandomPickWithWeightTest {

    @Test
    void examples() {
        assertEquals(0, new RandomPickWithWeight(new int[]{1}).pickIndex());
        RandomPickWithWeight p = new RandomPickWithWeight(new int[]{1, 3, 6}, new Random(7));
        int[] seen = new int[3];
        for (int i = 0; i < 100_000; i++) seen[p.pickIndex()]++;
        assertEquals(10_000, seen[0], 700);
        assertEquals(30_000, seen[1], 1000);
        assertEquals(60_000, seen[2], 1000);
    }
}
''',
trace=r'''
function run(w, darts) {
  const pre = []; w.reduce((s, x) => (pre.push(s + x), s + x), 0); const total = pre.at(-1), line = w.flatMap((x, i) => new Array(x).fill(i));
  A.step(`Lay the weights on a line of length ${total}. Index i owns w[i] slots.`, A.arr('weights', w), A.arr('line (owner of each slot)', line, { noIdx: true }), A.arr('prefix sums', pre));
  for (const d of darts) {
    let lo = 0, hi = w.length - 1; A.step(`A dart lands on ${d}. Find the first prefix sum that is at least ${d}.`, A.arr('line (owner of each slot)', line, { noIdx: true, hl: { [d - 1]: 'cur' } }), A.arr('prefix sums', pre, { range: [lo, hi] }));
    while (lo < hi) { const m = (lo + hi) >> 1, r = pre[m] < d; A.step(`prefix[${m}] = ${pre[m]} is ${r ? 'too small, go right' : 'big enough, go left'}.`, A.arr('prefix sums', pre, { range: [lo, hi], hl: { [m]: 'cur' } })); if (r) lo = m + 1; else hi = m; }
    A.step(`Return index ${lo}. Its chance is ${w[lo]} out of ${total}.`, A.arr('prefix sums', pre, { hl: { [lo]: 'ok' } }), A.text('Picked', lo, 'ok'));
  }
}
A.scenario('Three weights', 'w = [1,3,6]', () => run([1, 3, 6], [3, 8]));
A.scenario('Two weights', 'w = [1,3]', () => run([1, 3], [1, 4]));
'''),

P(num=1011, slug="capacity-to-ship-packages-within-d-days", title="Capacity To Ship Packages Within D Days", diff="Medium", topic="Binary Search", cls="ShipWithinDays",
idea="If a capacity works, every larger one works too, so binary search for the smallest that ships everything in time.",
vname="Binary search on the capacity",
variants=[dict(
name="Try every capacity",
idea="Start at the heaviest package and raise the capacity by one until the greedy loading fits in time.",
approach=r'''
**Linear search.** Simulate the greedy loading for capacity `max(weights)`, then one more, and so on, stopping at the first success.

* Time: **O(n · S)** — up to `S` capacities, one pass each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ShipWithinDays {

    public int shipWithinDays(int[] weights, int days) {
        int capacity = 0;
        for (int w : weights) capacity = Math.max(capacity, w);
        while (true) {
            int used = 1, load = 0;
            for (int w : weights) {
                if (load + w > capacity) {
                    used++;
                    load = 0;
                }
                load += w;
            }
            if (used <= days) return capacity;
            capacity++;
        }
    }
}
''',
trace=r'''
function run(w, days) {
  let c = Math.max(...w); A.step(`Start at the heaviest package, ${c}. Raise it until ${days} days are enough.`, A.arr('weights', w));
  for (; ; c++) { let d = 1, load = 0; for (const x of w) { if (load + x > c) { d++; load = 0; } load += x; } A.step(`Capacity ${c} needs ${d} days${d <= days ? ': fast enough!' : ', too slow.'}`, A.arr('weights', w), A.vars({ capacity: c, 'days needed': d })); if (d <= days) break; }
  A.step(`The answer is ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Six packages', '3 days', () => run([3, 2, 2, 4, 1, 4], 3));
A.scenario('Ten packages', '5 days', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5));
''',
)],
spec=r'''
Packages with the given `weights` are loaded in order onto a ship that sails once a day. Return the smallest ship capacity that delivers all of
them within `days` days.

**Example**
```
weights = [1,2,3,4,5,6,7,8,9,10], days = 5 → 15
weights = [3,2,2,4,1,4],          days = 3 → 6
weights = [1,2,3,1,1],            days = 4 → 3
```

**Constraints**
* `1 <= days <= weights.length <= 5 * 10^4`, `1 <= weights[i] <= 500`
''',
approach=r'''
**Search the answer.** The capacity must be at least the heaviest package and never needs to exceed the total weight. For a guess, load greedily:
start a new day whenever the next package does not fit. If that takes at most `days` days, try smaller; otherwise try larger.

* Time: **O(n log S)** — `S` is the total weight; one pass per guess.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class ShipWithinDays {

    public int shipWithinDays(int[] weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = Math.max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (daysNeeded(weights, mid) <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int daysNeeded(int[] weights, int capacity) {
        int days = 1, load = 0;
        for (int w : weights) {
            if (load + w > capacity) {
                days++;
                load = 0;
            }
            load += w;
        }
        return days;
    }
}
''',
test=r'''
class ShipWithinDaysTest {

    private final ShipWithinDays solution = new ShipWithinDays();

    @Test
    void examples() {
        assertEquals(15, solution.shipWithinDays(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 5));
        assertEquals(6, solution.shipWithinDays(new int[]{3, 2, 2, 4, 1, 4}, 3));
        assertEquals(3, solution.shipWithinDays(new int[]{1, 2, 3, 1, 1}, 4));
        assertEquals(9, solution.shipWithinDays(new int[]{9}, 1));
    }
}
''',
trace=r'''
function run(w, days) {
  let lo = Math.max(...w), hi = w.reduce((a, b) => a + b);
  A.step(`The capacity is between ${lo} (heaviest package) and ${hi} (everything at once).`, A.arr('weights', w), A.vars({ lo, hi, days }));
  while (lo < hi) {
    const m = (lo + hi) >> 1; let d = 1, load = 0; const day = w.map(x => { if (load + x > m) { d++; load = 0; } load += x; return d; }), ok = d <= days;
    A.step(`Try ${m}: loading in order takes ${d} days. ${ok ? 'Fast enough, try smaller.' : 'Too slow, go bigger.'}`, A.arr('weights', w, { hl: Object.fromEntries(day.map((x, i) => [i, ['cur', 'sel', 'alt'][x % 3]])) }), A.arr('day', day, { noIdx: true }), A.vars({ lo, hi, mid: m, 'days needed': d }));
    if (ok) hi = m; else lo = m + 1;
  }
  A.step(`The smallest working capacity is ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Ten packages', '5 days', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5));
A.scenario('Six packages', '3 days', () => run([3, 2, 2, 4, 1, 4], 3));
'''),

P(num=1200, slug="minimum-absolute-difference", title="Minimum Absolute Difference", diff="Easy", topic="Sorting", cls="MinimumAbsDifference",
idea="After sorting, the closest pairs are always neighbours.",
vname="Sort and compare neighbours",
variants=[dict(
name="Compare every pair",
idea="Compute the difference of all pairs, keep those equal to the minimum, and sort them.",
approach=r'''
**Brute force.** Check all `n(n-1)/2` pairs, resetting the list on a smaller difference. Sort the surviving pairs at the end.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the answer.
''',
tc="n2", sc="n",
java=r'''
public class MinimumAbsDifference {

    public List<List<Integer>> minimumAbsDifference(int[] arr) {
        List<List<Integer>> pairs = new ArrayList<>();
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < arr.length; i++) {
            for (int j = i + 1; j < arr.length; j++) {
                int lo = Math.min(arr[i], arr[j]), hi = Math.max(arr[i], arr[j]);
                if (hi - lo < best) {
                    best = hi - lo;
                    pairs.clear();
                }
                if (hi - lo == best) pairs.add(List.of(lo, hi));
            }
        }
        pairs.sort(Comparator.comparingInt(List::getFirst));
        return pairs;
    }
}
''',
trace=r'''
function run(a) {
  let best = Infinity, out = []; A.step('Compare every pair of numbers.', A.arr('arr', a));
  for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const lo = Math.min(a[i], a[j]), hi = Math.max(a[i], a[j]), g = hi - lo; if (g < best) { best = g; out = []; } if (g === best) out.push([lo, hi]); A.step(`${hi} − ${lo} = ${g}. Smallest so far: ${best}.`, A.arr('arr', a, { hl: { [i]: 'cur', [j]: g === best ? 'ok' : 'sel' } }), A.arr('pairs', out.map(p => `[${p}]`), { noIdx: true })); }
  out.sort((x, y) => x[0] - y[0]); A.step('Sort the pairs that reached the minimum.', A.arr('Result', out.map(p => `[${p}]`), { noIdx: true }));
}
A.scenario('Consecutive numbers', '[4,2,1,3]', () => run([4, 2, 1, 3]));
A.scenario('One pair', '[1,3,6,10,15]', () => run([1, 3, 6, 10, 15]));
''',
)],
spec=r'''
Given distinct integers `arr`, return every pair `[a, b]` with `a < b` whose difference is the minimum over all pairs, in ascending order.

**Example**
```
[4,2,1,3]                   → [[1,2],[2,3],[3,4]]
[1,3,6,10,15]               → [[1,3]]
[3,8,-10,23,19,-4,-14,27]   → [[-14,-10],[19,23],[23,27]]
```

**Constraints**
* `2 <= arr.length <= 10^5`, `-10^6 <= arr[i] <= 10^6`
''',
approach=r'''
**Only neighbours matter.** In sorted order, two numbers that are not adjacent have another number between them, so their gap is larger than some
neighbour gap. Scan neighbours; when a smaller gap appears, throw the collected pairs away and start again.

* Time: **O(n log n)** — sorting dominates.
* Space: **O(n)** — the sorted copy and the answer.
''',
tc="nlogn", sc="n",
java=r'''
public class MinimumAbsDifference {

    public List<List<Integer>> minimumAbsDifference(int[] arr) {
        int[] a = arr.clone();
        Arrays.sort(a);
        List<List<Integer>> pairs = new ArrayList<>();
        int best = Integer.MAX_VALUE;
        for (int i = 1; i < a.length; i++) {
            int gap = a[i] - a[i - 1];
            if (gap < best) {
                best = gap;
                pairs.clear();
            }
            if (gap == best) pairs.add(List.of(a[i - 1], a[i]));
        }
        return pairs;
    }
}
''',
test=r'''
class MinimumAbsDifferenceTest {

    private final MinimumAbsDifference solution = new MinimumAbsDifference();

    @Test
    void examples() {
        assertEquals(List.of(List.of(1, 2), List.of(2, 3), List.of(3, 4)), solution.minimumAbsDifference(new int[]{4, 2, 1, 3}));
        assertEquals(List.of(List.of(1, 3)), solution.minimumAbsDifference(new int[]{1, 3, 6, 10, 15}));
        assertEquals(List.of(List.of(-14, -10), List.of(19, 23), List.of(23, 27)), solution.minimumAbsDifference(new int[]{3, 8, -10, 23, 19, -4, -14, 27}));
    }
}
''',
trace=r'''
function run(arr) {
  const a = arr.slice().sort((x, y) => x - y); let best = Infinity, out = [];
  A.step('Sort, so the closest numbers sit next to each other.', A.arr('arr', arr), A.arr('sorted', a));
  for (let i = 1; i < a.length; i++) { const g = a[i] - a[i - 1]; let say; if (g < best) { best = g; out = [`[${a[i - 1]},${a[i]}]`]; say = 'a new minimum: start the list again.'; } else if (g === best) { out.push(`[${a[i - 1]},${a[i]}]`); say = 'equal to the minimum: add the pair.'; } else say = 'larger: ignore.'; A.step(`${a[i]} − ${a[i - 1]} = ${g}, ${say}`, A.arr('sorted', a, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.arr('pairs', out, { noIdx: true }), A.vars({ minimum: best })); }
  A.step(`Pairs with difference ${best}: ${out.join(', ')}.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('Consecutive numbers', '[4,2,1,3]', () => run([4, 2, 1, 3]));
A.scenario('With negatives', '8 numbers', () => run([3, 8, -10, 23, 19, -4, -14, 27]));
'''),

P(num=815, slug="bus-routes", title="Bus Routes", diff="Hard", topic="Graph BFS", cls="BusRoutes",
idea="Search level by level over buses instead of stops: each level is one more bus boarded.",
vname="BFS over buses",
variants=[dict(
name="Relax the cost of every stop",
idea="Repeat: for each bus, its cheapest stop plus one bus is an upper bound for all its stops, until nothing changes.",
approach=r'''
**Bellman–Ford style.** Keep `cost[stop]`, the fewest buses to get there. For each route, find the cheapest stop on it; every other stop on the
route costs at most one bus more. Repeat full rounds until no cost drops. There can be at most one round per bus.

* Time: **O(B · L)** — `B` rounds over all `L` route entries.
* Space: **O(L)** — a cost per stop.
''',
tc="n2", sc="n",
java=r'''
public class BusRoutes {

    public int numBusesToDestination(int[][] routes, int source, int target) {
        int far = routes.length + 1;
        MyHashMap<Integer, Integer> cost = new MyHashMap<>();
        cost.put(source, 0);
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int[] route : routes) {
                int best = far;
                for (int stop : route) best = Math.min(best, cost.getOrDefault(stop, far));
                for (int stop : route) {
                    if (best + 1 < cost.getOrDefault(stop, far)) {
                        cost.put(stop, best + 1);
                        changed = true;
                    }
                }
            }
        }
        return cost.getOrDefault(target, -1);
    }
}
''',
trace=r'''
function run(routes, s, t) {
  const cost = new Map([[s, 0]]), c = x => cost.has(x) ? cost.get(x) : Infinity; let ch = true, round = 0;
  A.step(`Stop ${s} costs 0 buses. Every other stop is unknown.`, A.grid('routes', routes), A.map('buses to reach stop', cost));
  while (ch) { ch = false; round++; routes.forEach((r, b) => { const m = Math.min(...r.map(c)); let n = 0; r.forEach(x => { if (m + 1 < c(x)) { cost.set(x, m + 1); ch = true; n++; } }); A.step(`Round ${round}, bus ${b}: ${m === Infinity ? 'none of its stops is reachable yet.' : `its cheapest stop costs ${m}, so the rest cost at most ${m + 1}. ${n} improved.`}`, A.grid('routes', routes, { hl: Object.fromEntries(r.map((_, j) => [`${b},${j}`, 'cur'])) }), A.map('buses to reach stop', cost)); }); }
  const ans = cost.has(t) ? cost.get(t) : -1; A.step(`Nothing changed in the last round. Stop ${t} costs ${ans}.`, A.text('Result', ans, ans < 0 ? 'bad' : 'ok'));
}
A.scenario('Change once', '1 → 6', () => run([[1, 2, 7], [3, 6, 7]], 1, 6));
A.scenario('Listed in the wrong order', '1 → 4', () => run([[3, 4], [2, 3], [1, 2]], 1, 4));
''',
)],
spec=r'''
`routes[i]` lists the stops that bus `i` repeats forever. Starting at stop `source`, return the fewest buses you must take to reach stop `target`,
or `-1`.

**Example**
```
routes = [[1,2,7],[3,6,7]], source = 1, target = 6                          → 2
routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12  → -1
```

**Constraints**
* up to `500` routes, `sum(routes[i].length) <= 10^5`
''',
approach=r'''
**Each bus once.** Map every stop to the buses that serve it. From the current stops, board every bus not used yet and add all of its new stops to
the next level. The level at which `target` appears is the number of buses. Marking buses and stops as seen means each route is read once.

* Time: **O(L)** — `L` is the total length of all routes.
* Space: **O(L)** — the stop-to-bus map.
''',
tc="n", sc="n",
java=r'''
public class BusRoutes {

    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        MyHashMap<Integer, List<Integer>> busesAt = new MyHashMap<>();
        for (int b = 0; b < routes.length; b++)
            for (int stop : routes[b]) busesAt.computeIfAbsent(stop, s -> new ArrayList<>()).add(b);
        boolean[] used = new boolean[routes.length];
        MyHashSet<Integer> seen = new MyHashSet<>();
        Deque<Integer> queue = new ArrayDeque<>(List.of(source));
        seen.add(source);
        for (int buses = 1; !queue.isEmpty(); buses++) {
            for (int k = queue.size(); k > 0; k--) {
                for (int b : busesAt.getOrDefault(queue.poll(), List.of())) {
                    if (used[b]) continue;
                    used[b] = true;
                    for (int stop : routes[b]) {
                        if (stop == target) return buses;
                        if (seen.add(stop)) queue.add(stop);
                    }
                }
            }
        }
        return -1;
    }
}
''',
test=r'''
class BusRoutesTest {

    private final BusRoutes solution = new BusRoutes();

    @Test
    void examples() {
        assertEquals(2, solution.numBusesToDestination(new int[][]{{1, 2, 7}, {3, 6, 7}}, 1, 6));
        assertEquals(-1, solution.numBusesToDestination(new int[][]{{7, 12}, {4, 5, 15}, {6}, {15, 19}, {9, 12, 13}}, 15, 12));
        assertEquals(0, solution.numBusesToDestination(new int[][]{{1, 2}}, 5, 5));
        assertEquals(3, solution.numBusesToDestination(new int[][]{{1, 2}, {2, 3}, {3, 4}}, 1, 4));
    }
}
''',
trace=r'''
function run(routes, s, t) {
  const used = new Set(), seen = new Set([s]); let level = [s], buses = 0; const G = hl => A.grid('routes (one bus per row)', routes, { hl });
  A.step(`Start at stop ${s}. Which buses can reach stop ${t}?`, G({}), A.arr('stops reached', level, { noIdx: true }));
  while (level.length) {
    buses++; const next = [], hl = {}; let hit = false, on = [];
    for (const x of level) routes.forEach((r, b) => { if (!used.has(b) && r.includes(x)) { used.add(b); on.push(b); r.forEach((y, j) => { hl[`${b},${j}`] = y === t ? 'ok' : 'cur'; if (y === t) hit = true; if (!seen.has(y)) { seen.add(y); next.push(y); } }); } });
    if (!on.length) { A.step('No unused bus stops here.', G({}), A.arr('used buses', [...used], { noIdx: true })); break; }
    A.step(`Bus number ${buses}: board bus ${on.join(' or ')}. New stops: ${next.join(', ') || 'none'}.`, G(hl), A.arr('stops reached', [...seen], { noIdx: true }));
    if (hit) { A.step(`Stop ${t} is on board bus ${buses} of the trip.`, A.text('Result', buses, 'ok')); return; }
    level = next;
  }
  A.step(`Stop ${t} cannot be reached.`, A.text('Result', -1, 'bad'));
}
A.scenario('Change once', '1 → 6', () => run([[1, 2, 7], [3, 6, 7]], 1, 6));
A.scenario('Unreachable', '15 → 12', () => run([[7, 12], [4, 5, 15], [6], [15, 19], [9, 12, 13]], 15, 12));
'''),

P(num=2502, slug="design-memory-allocator", title="Design Memory Allocator", diff="Medium", topic="Design", cls="MemoryAllocator",
idea="Keep free blocks ordered by start; allocate from the first that fits and merge neighbours when memory is freed.",
vname="Sorted map of free blocks",
variants=[dict(
name="Array of owners",
idea="Store the owner of each unit; scan for a long enough run of zeros to allocate, and clear matching units to free.",
approach=r'''
**Simulate the memory.** `owner[i]` is the mID holding unit `i`, or 0. Allocation counts consecutive zeros and stops at the first run of length `size`.
Freeing scans the whole array.

* Time: **O(n)** — per call.
* Space: **O(n)** — the array.
''',
tc="n", sc="n",
java=r'''
public class MemoryAllocator {

    private final int[] owner;

    public MemoryAllocator(int n) {
        owner = new int[n];
    }

    public int allocate(int size, int mID) {
        for (int i = 0, run = 0; i < owner.length; i++) {
            run = owner[i] == 0 ? run + 1 : 0;
            if (run == size) {
                Arrays.fill(owner, i - size + 1, i + 1, mID);
                return i - size + 1;
            }
        }
        return -1;
    }

    public int freeMemory(int mID) {
        int freed = 0;
        for (int i = 0; i < owner.length; i++) {
            if (owner[i] == mID) {
                owner[i] = 0;
                freed++;
            }
        }
        return freed;
    }
}
''',
trace=r'''
function run(n, ops) {
  const o = new Array(n).fill(0); A.step('Each unit stores its owner; 0 means free.', A.arr('owner', o));
  for (const [op, a, b] of ops) { const hl = {}; if (op === 'alloc') { let r = 0, at = -1; for (let i = 0; i < n; i++) { r = o[i] ? 0 : r + 1; if (r === a) { at = i - a + 1; break; } } if (at >= 0) for (let k = at; k < at + a; k++) { o[k] = b; hl[k] = 'ok'; } A.step(`allocate(${a}, ${b}): ${at < 0 ? 'no run of zeros is long enough, return −1' : `the first run of ${a} zero${a > 1 ? 's' : ''} starts at ${at}`}.`, A.arr('owner', o, { hl })); } else { let c = 0; o.forEach((x, i) => { if (x === a) { o[i] = 0; hl[i] = 'cur'; c++; } }); A.step(`freeMemory(${a}) clears ${c} units.`, A.arr('owner', o, { hl })); } }
  A.step('Every call scans the array once.', A.arr('owner', o));
}
A.scenario('LeetCode example', 'n = 10', () => run(10, [['alloc', 1, 1], ['alloc', 1, 2], ['alloc', 1, 3], ['free', 2], ['alloc', 3, 4], ['alloc', 1, 1], ['alloc', 1, 1], ['free', 1], ['alloc', 10, 2]]));
''',
)],
spec=r'''
A memory array has `n` free units. `allocate(size, mID)` takes the leftmost run of `size` free units for `mID` and returns its start, or `-1`.
`freeMemory(mID)` frees all units owned by `mID` and returns how many there were.

**Example**
```
n = 10: allocate(1,1) → 0, allocate(1,2) → 1, allocate(1,3) → 2
freeMemory(2) → 1, allocate(3,4) → 3, allocate(1,1) → 1
allocate(1,1) → 6, freeMemory(1) → 3, allocate(10,2) → -1, freeMemory(7) → 0
```

**Constraints**
* `1 <= n, size, mID <= 1000`, up to `1000` calls
''',
approach=r'''
**Blocks, not units.** A `TreeMap` holds each free block as `start → length`. Allocation walks the blocks from the left and carves the request off the
first one long enough. A map from `mID` to its blocks makes freeing direct; each freed block is merged with a free block that touches it on
either side.

* Time: **O(b + log b)** — per allocation over `b` free blocks; freeing costs O(log b) per block.
* Space: **O(b)** — the free and used blocks.
''',
tc="n", sc="n",
java=r'''
public class MemoryAllocator {

    private final TreeMap<Integer, Integer> free = new TreeMap<>(); // start -> length
    private final MyHashMap<Integer, List<int[]>> owned = new MyHashMap<>();

    public MemoryAllocator(int n) {
        free.put(0, n);
    }

    public int allocate(int size, int mID) {
        for (Map.Entry<Integer, Integer> block : free.entrySet()) {
            int start = block.getKey(), length = block.getValue();
            if (length < size) continue;
            free.remove(start);
            if (length > size) free.put(start + size, length - size);
            owned.computeIfAbsent(mID, k -> new ArrayList<>()).add(new int[]{start, size});
            return start;
        }
        return -1;
    }

    public int freeMemory(int mID) {
        List<int[]> blocks = owned.remove(mID);
        if (blocks == null) return 0;
        int freed = 0;
        for (int[] b : blocks) {
            freed += b[1];
            int start = b[0], length = b[1];
            Map.Entry<Integer, Integer> left = free.floorEntry(start);
            if (left != null && left.getKey() + left.getValue() == start) {
                start = left.getKey();
                length += left.getValue();
            }
            Integer right = free.remove(b[0] + b[1]);
            if (right != null) length += right;
            free.put(start, length);
        }
        return freed;
    }
}
''',
test=r'''
class MemoryAllocatorTest {

    @Test
    void examples() {
        MemoryAllocator m = new MemoryAllocator(10);
        assertEquals(0, m.allocate(1, 1));
        assertEquals(1, m.allocate(1, 2));
        assertEquals(2, m.allocate(1, 3));
        assertEquals(1, m.freeMemory(2));
        assertEquals(3, m.allocate(3, 4));
        assertEquals(1, m.allocate(1, 1));
        assertEquals(6, m.allocate(1, 1));
        assertEquals(3, m.freeMemory(1));
        assertEquals(-1, m.allocate(10, 2));
        assertEquals(0, m.freeMemory(7));
        assertEquals(1, m.freeMemory(3));
        assertEquals(3, m.freeMemory(4));
        assertEquals(0, m.allocate(10, 9));
    }
}
''',
trace=r'''
function run(n, ops) {
  let free = [[0, n]]; const mem = new Array(n).fill('·'), own = {}; const V = (hl = {}) => [A.arr('memory (owner)', mem, { hl }), A.arr('free blocks start+length', free.map(([s, l]) => `${s}+${l}`), { noIdx: true })];
  A.step(`${n} free units form one free block.`, V());
  for (const [op, a, b] of ops) {
    if (op === 'alloc') { const i = free.findIndex(f => f[1] >= a); if (i < 0) { A.step(`allocate(${a}, ${b}): no free block has ${a} units. Return −1.`, V()); continue; } const [s, l] = free[i], hl = {}; free.splice(i, 1, ...(l > a ? [[s + a, l - a]] : [])); (own[b] ||= []).push([s, a]); for (let k = s; k < s + a; k++) { mem[k] = b; hl[k] = 'ok'; } A.step(`allocate(${a}, ${b}): the first block that fits starts at ${s}.`, V(hl)); }
    else { const bl = own[a] || [], hl = {}; delete own[a]; bl.forEach(([s, l]) => { for (let k = s; k < s + l; k++) { mem[k] = '·'; hl[k] = 'cur'; } free.push([s, l]); }); free.sort((x, y) => x[0] - y[0]); free = free.reduce((r, f) => { const p = r.at(-1); if (p && p[0] + p[1] === f[0]) p[1] += f[1]; else r.push(f.slice()); return r; }, []); A.step(`freeMemory(${a}) releases ${Object.keys(hl).length} units; touching free blocks merge.`, V(hl)); }
  }
  A.step('Only blocks are visited, never single units.', V());
}
A.scenario('LeetCode example', 'n = 10', () => run(10, [['alloc', 1, 1], ['alloc', 1, 2], ['alloc', 1, 3], ['free', 2], ['alloc', 3, 4], ['alloc', 1, 1], ['alloc', 1, 1], ['free', 1], ['alloc', 10, 2], ['free', 7]]));
'''),

P(num=1146, slug="snapshot-array", title="Snapshot Array", diff="Medium", topic="Design", cls="SnapshotArray",
idea="Save only what changes: each index keeps its own list of (snapshot id, value) and reads binary search it.",
vname="History per index with binary search",
variants=[dict(
name="Copy the array on every snap",
idea="Take a full copy of the array each time; reading a snapshot is then a direct lookup.",
approach=r'''
**Full copies.** `snap()` clones the whole array into a list. Simple and fast to read, but `k` snapshots of a long array store `k · length` numbers even
if nothing changed.

* Time: **O(length)** — per snap; set and get are O(1).
* Space: **O(length · snaps)** — one copy each.
''',
tc="n", sc="n2",
java=r'''
public class SnapshotArray {

    private final int[] current;
    private final List<int[]> copies = new ArrayList<>();

    public SnapshotArray(int length) {
        current = new int[length];
    }

    public void set(int index, int val) {
        current[index] = val;
    }

    public int snap() {
        copies.add(current.clone());
        return copies.size() - 1;
    }

    public int get(int index, int snap_id) {
        return copies.get(snap_id)[index];
    }
}
''',
trace=r'''
function run(n, ops) {
  const cur = new Array(n).fill(0), c = []; const V = hl => [A.arr('current', cur), A.grid('copies (row = snap id)', c.length ? c : [['none']], { hl })];
  A.step('Work on one array and copy it at every snapshot.', V());
  for (const [op, a, b] of ops) { if (op === 'set') { cur[a] = b; A.step(`set(${a}, ${b}).`, V()); } else if (op === 'snap') { c.push(cur.slice()); A.step(`snap() copies all ${n} values and returns ${c.length - 1}.`, V()); } else A.step(`get(${a}, ${b}) reads copy ${b}: ${c[b][a]}.`, V({ [`${b},${a}`]: 'ok' })); }
}
A.scenario('LeetCode example', 'length 3', () => run(3, [['set', 0, 5], ['snap'], ['set', 0, 6], ['get', 0, 0]]));
''',
)],
spec=r'''
Implement an array of the given `length`, all zeros at first, with `set(index, val)`, `snap()` which returns the id of the snapshot just taken
(0, 1, 2, …), and `get(index, snap_id)` which returns the value the index had in that snapshot.

**Example**
```
length = 3: set(0,5), snap() → 0, set(0,6), get(0,0) → 5
```

**Constraints**
* `1 <= length <= 5 * 10^4`, up to `5 * 10^4` calls
''',
approach=r'''
**Versions per index.** Setting a value appends `(current snap id, value)` to that index's history, or overwrites the last entry if it belongs to the
same snapshot. A snapshot only increments a counter. To read, find the last entry whose id is at most `snap_id`.

* Time: **O(log s)** — a get over `s` saved versions; set and snap are O(1).
* Space: **O(length + sets)** — only changes are stored.
''',
tc="log", sc="n",
java=r'''
public class SnapshotArray {

    private final List<int[]>[] history;
    private int snapId;

    @SuppressWarnings("unchecked")
    public SnapshotArray(int length) {
        history = new List[length];
        for (int i = 0; i < length; i++) history[i] = new ArrayList<>(List.of(new int[]{0, 0}));
    }

    public void set(int index, int val) {
        int[] last = history[index].getLast();
        if (last[0] == snapId) last[1] = val;
        else history[index].add(new int[]{snapId, val});
    }

    public int snap() {
        return snapId++;
    }

    public int get(int index, int snap_id) {
        List<int[]> h = history[index];
        int lo = 0, hi = h.size() - 1;
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            if (h.get(mid)[0] <= snap_id) lo = mid;
            else hi = mid - 1;
        }
        return h.get(lo)[1];
    }
}
''',
test=r'''
class SnapshotArrayTest {

    @Test
    void examples() {
        SnapshotArray a = new SnapshotArray(3);
        a.set(0, 5);
        assertEquals(0, a.snap());
        a.set(0, 6);
        assertEquals(5, a.get(0, 0));
        assertEquals(1, a.snap());
        assertEquals(2, a.snap());
        a.set(0, 9);
        assertEquals(6, a.get(0, 2));
        assertEquals(0, a.get(1, 2));
        assertEquals(3, a.snap());
        assertEquals(9, a.get(0, 3));
    }
}
''',
trace=r'''
function run(n, ops) {
  const h = Array.from({ length: n }, () => [[0, 0]]); let id = 0; const V = (r, c) => A.grid('history: snap id → value (row = index)', h.map((l, i) => [`[${i}]`, ...l.map(([s, v]) => `${s} → ${v}`)]), { hl: r === undefined ? {} : { [`${r},${c + 1}`]: 'ok' } });
  A.step('Every index starts with value 0 at snapshot 0.', V(), A.vars({ snapId: id }));
  for (const [op, a, b] of ops) {
    if (op === 'set') { const l = h[a].at(-1); if (l[0] === id) l[1] = b; else h[a].push([id, b]); A.step(`set(${a}, ${b}): record it for snapshot ${id}.`, V(a, h[a].length - 1), A.vars({ snapId: id })); }
    else if (op === 'snap') { id++; A.step(`snap() returns ${id - 1}. Nothing is copied.`, V(), A.vars({ snapId: id })); }
    else { let k = 0; h[a].forEach((e, i) => { if (e[0] <= b) k = i; }); A.step(`get(${a}, ${b}): the last version with id at most ${b} holds ${h[a][k][1]}.`, V(a, k), A.text('Returned', h[a][k][1], 'ok')); }
  }
}
A.scenario('LeetCode example', 'length 3', () => run(3, [['set', 0, 5], ['snap'], ['set', 0, 6], ['get', 0, 0]]));
A.scenario('Unchanged between snapshots', 'length 2', () => run(2, [['set', 1, 7], ['snap'], ['snap'], ['snap'], ['set', 1, 8], ['get', 1, 2], ['get', 0, 1]]));
'''),

P(num=721, slug="accounts-merge", title="Accounts Merge", diff="Medium", topic="Union Find", cls="AccountsMerge",
idea="Two accounts that share an email belong to one person: union them, then collect the emails of each group.",
vname="Union–find on accounts",
variants=[dict(
name="DFS on the email graph",
idea="Connect the emails of an account to each other and collect each connected component with a depth-first search.",
approach=r'''
**Emails as nodes.** Link the first email of each account to all its others. Two accounts sharing an email then become one connected component. Walk each
unvisited component, sort its emails and put the name in front.

* Time: **O(E log E)** — building and walking is linear; sorting dominates.
* Space: **O(E)** — the adjacency lists.
''',
tc="nlogn", sc="n",
java=r'''
public class AccountsMerge {

    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        MyHashMap<String, List<String>> graph = new MyHashMap<>();
        for (List<String> account : accounts) {
            String first = account.get(1);
            for (String email : account.subList(1, account.size())) {
                graph.computeIfAbsent(first, k -> new ArrayList<>()).add(email);
                graph.computeIfAbsent(email, k -> new ArrayList<>()).add(first);
            }
        }
        MyHashSet<String> seen = new MyHashSet<>();
        List<List<String>> merged = new ArrayList<>();
        for (List<String> account : accounts) {
            if (!seen.add(account.get(1))) continue;
            List<String> emails = new ArrayList<>();
            Deque<String> stack = new ArrayDeque<>(List.of(account.get(1)));
            while (!stack.isEmpty()) {
                String email = stack.pop();
                emails.add(email);
                for (String next : graph.get(email)) if (seen.add(next)) stack.push(next);
            }
            Collections.sort(emails);
            emails.addFirst(account.getFirst());
            merged.add(emails);
        }
        return merged;
    }
}
''',
trace=r'''
function run(acc) {
  const em = [...new Set(acc.flatMap(a => a.slice(1)))], edges = acc.flatMap(a => a.slice(2).map(e => [a[1], e])), nodes = em.map(e => ({ id: e, label: e })), hl = {}, out = [], seen = new Set();
  A.step('Each email is a node. Link the emails that appear in one account.', A.grid('accounts', acc), A.graph('emails', nodes, edges));
  for (const a of acc) { if (seen.has(a[1])) { A.step(`"${a[1]}" was already collected.`, A.graph('emails', nodes, edges, { hl })); continue; } const st = [a[1]], comp = []; seen.add(a[1]); while (st.length) { const e = st.pop(); comp.push(e); hl[e] = ['cur', 'ok', 'alt', 'sel'][out.length % 4]; edges.forEach(([x, y]) => { const o = x === e ? y : y === e ? x : null; if (o && !seen.has(o)) { seen.add(o); st.push(o); } }); } out.push([a[0], ...comp.sort()]); A.step(`From "${a[1]}" we reach ${comp.join(', ')}. All belong to ${a[0]}.`, A.graph('emails', nodes, edges, { hl }), A.grid('merged', out)); }
  A.step(`${out.length} people remain.`, A.grid('Result', out));
}
A.scenario('Two Johns', '4 accounts', () => run([['John', 'smith@', 'ny@'], ['John', 'smith@', '00@'], ['Mary', 'mary@'], ['John', 'bravo@']]));
''',
)],
spec=r'''
`accounts[i]` is a name followed by emails. Accounts that share an email belong to the same person (equal names alone prove nothing). Merge them and
return each person's name followed by their emails in sorted order.

**Example**
```
[[John, johnsmith@, john_newyork@], [John, johnsmith@, john00@], [Mary, mary@], [John, johnnybravo@]]
→ [[John, john00@, john_newyork@, johnsmith@], [Mary, mary@], [John, johnnybravo@]]
```

**Constraints**
* `1 <= accounts.length <= 1000`, `2 <= accounts[i].length <= 10`
''',
approach=r'''
**Group by shared email.** Remember the first account that listed each email. When another account lists it again, union the two accounts. Afterwards
add every email to the list of its account's root and sort each list.

* Time: **O(E log E)** — `E` emails in total; sorting dominates.
* Space: **O(E)** — the email map and the groups.
''',
tc="nlogn", sc="n",
java=r'''
public class AccountsMerge {

    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        int n = accounts.size();
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        MyHashMap<String, Integer> owner = new MyHashMap<>();
        for (int i = 0; i < n; i++) {
            for (String email : accounts.get(i).subList(1, accounts.get(i).size())) {
                Integer first = owner.putIfAbsent(email, i);
                if (first != null) parent[find(parent, i)] = find(parent, first);
            }
        }
        List<List<String>> groups = new ArrayList<>();
        for (int i = 0; i < n; i++) groups.add(new ArrayList<>());
        for (String email : owner.keys()) groups.get(find(parent, owner.get(email))).add(email);
        List<List<String>> merged = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            List<String> emails = groups.get(i);
            if (emails.isEmpty()) continue;
            Collections.sort(emails);
            emails.addFirst(accounts.get(i).getFirst());
            merged.add(emails);
        }
        return merged;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class AccountsMergeTest {

    private final AccountsMerge solution = new AccountsMerge();

    private Set<List<String>> merged(List<List<String>> accounts) {
        return new HashSet<>(solution.accountsMerge(accounts));
    }

    @Test
    void examples() {
        assertEquals(Set.of(List.of("John", "john00@m", "john_ny@m", "johnsmith@m"), List.of("Mary", "mary@m"), List.of("John", "bravo@m")),
                merged(List.of(List.of("John", "johnsmith@m", "john_ny@m"), List.of("John", "johnsmith@m", "john00@m"), List.of("Mary", "mary@m"), List.of("John", "bravo@m"))));
        assertEquals(Set.of(List.of("A", "a", "b", "c", "d")), merged(List.of(List.of("A", "a", "b"), List.of("A", "c", "d"), List.of("A", "b", "c"))));
    }
}
''',
trace=r'''
function run(acc) {
  const p = acc.map((_, i) => i), f = x => { while (p[x] !== x) x = p[x]; return x; }, own = new Map(); const G = hl => A.grid('accounts', acc, { hl });
  A.step('Every account starts as its own group.', G({}), A.arr('parent', p));
  acc.forEach((a, i) => a.slice(1).forEach((e, j) => { if (own.has(e)) { const o = own.get(e); p[f(i)] = f(o); A.step(`"${e}" was already in account ${o}: account ${i} is the same person.`, G({ [`${i},${j + 1}`]: 'ok', [`${o},0`]: 'sel' }), A.arr('parent', p, { hl: { [i]: 'ok' } })); } else { own.set(e, i); A.step(`"${e}" is first seen in account ${i}.`, G({ [`${i},${j + 1}`]: 'cur' }), A.arr('parent', p)); } }));
  const g = {}; [...own].forEach(([e, i]) => (g[f(i)] ||= []).push(e)); const out = Object.entries(g).map(([i, l]) => [acc[i][0], ...l.sort()]);
  A.step('Collect the emails of each group under its root and sort them.', A.grid('Result', out));
}
A.scenario('Two Johns', '4 accounts', () => run([['John', 'smith@', 'ny@'], ['John', 'smith@', '00@'], ['Mary', 'mary@'], ['John', 'bravo@']]));
A.scenario('A late link', 'the third account joins the first two', () => run([['Ann', 'a@', 'b@'], ['Ann', 'c@', 'd@'], ['Ann', 'b@', 'c@']]));
'''),

P(num=934, slug="shortest-bridge", title="Shortest Bridge", diff="Medium", topic="Graph BFS", cls="ShortestBridge",
idea="Mark one island with a flood fill, then expand it one ring of water at a time until it touches the other.",
vname="DFS one island, BFS outward",
variants=[dict(
name="Compare all pairs of land cells",
idea="List the cells of both islands; the bridge between two cells needs |Δrow| + |Δcol| − 1 flips.",
approach=r'''
**Brute force.** Flood fill splits the land into two lists. A straight (Manhattan) path between a cell of each needs `distance - 1` flips; take the minimum
over all pairs.

* Time: **O(n^4)** — both islands can hold about n² / 2 cells.
* Space: **O(n²)** — the two lists.
''',
tc="exp", sc="n2",
java=r'''
public class ShortestBridge {

    public int shortestBridge(int[][] grid) {
        int n = grid.length;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();
        List<List<int[]>> islands = new ArrayList<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] == 1) {
                    islands.add(new ArrayList<>());
                    fill(g, r, c, islands.getLast());
                }
            }
        }
        int best = Integer.MAX_VALUE;
        for (int[] a : islands.get(0))
            for (int[] b : islands.get(1)) best = Math.min(best, Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) - 1);
        return best;
    }

    private void fill(int[][] g, int r, int c, List<int[]> cells) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] != 1) return;
        g[r][c] = 2;
        cells.add(new int[]{r, c});
        fill(g, r + 1, c, cells);
        fill(g, r - 1, c, cells);
        fill(g, r, c + 1, cells);
        fill(g, r, c - 1, cells);
    }
}
''',
trace=r'''
function run(g) {
  const w = g.map(r => r.slice()), isl = []; g.forEach((r, i) => r.forEach((_, j) => { if (w[i][j] === 1) { const l = []; (function f(a, b) { if (w[a]?.[b] !== 1) return; w[a][b] = 2; l.push([a, b]); f(a + 1, b); f(a - 1, b); f(a, b + 1); f(a, b - 1); })(i, j); isl.push(l); } }));
  const hl = {}; isl.forEach((l, k) => l.forEach(c => (hl[c] = k ? 'alt' : 'sel'))); A.step(`The islands have ${isl[0].length} and ${isl[1].length} cells.`, A.grid('grid', g, { hl })); let best = Infinity;
  for (const a of isl[0]) for (const b of isl[1]) { const d = Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) - 1; best = Math.min(best, d); A.step(`(${a}) to (${b}) needs ${d} flips. Best: ${best}.`, A.grid('grid', g, { hl: { ...hl, [a]: 'cur', [b]: 'cur' } }), A.vars({ best })); }
  A.step(`The shortest bridge needs ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Diagonal islands', '3 × 3', () => run([[0, 1, 0], [0, 0, 0], [0, 0, 1]]));
A.scenario('Longer gap', '4 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 1, 1]]));
''',
)],
spec=r'''
An `n x n` grid contains exactly two islands of `1`s (4-directional). Return the smallest number of `0`s that must be flipped to join them.

**Example**
```
[[0,1],[1,0]]             → 1
[[0,1,0],[0,0,0],[0,0,1]] → 2
[[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]] → 1
```

**Constraints**
* `2 <= n <= 100`
''',
approach=r'''
**Grow the island.** Find any land cell and flood its island, recoloring it to 2 and queueing every cell. Then run a BFS from all of them together: each
level steps onto one more ring of water. The first time a step reaches a `1`, the number of completed rings is the bridge length.

* Time: **O(n²)** — each cell is queued at most once.
* Space: **O(n²)** — the queue.
''',
tc="n2", sc="n2",
java=r'''
public class ShortestBridge {

    private static final int[] D = {0, 1, 0, -1, 0};

    public int shortestBridge(int[][] grid) {
        int n = grid.length;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();
        Deque<int[]> queue = new ArrayDeque<>();
        for (int i = 0; i < n * n && queue.isEmpty(); i++) if (g[i / n][i % n] == 1) fill(g, i / n, i % n, queue);
        for (int flips = 0; ; flips++) {
            for (int k = queue.size(); k > 0; k--) {
                int[] c = queue.poll();
                for (int d = 0; d < 4; d++) {
                    int r = c[0] + D[d], q = c[1] + D[d + 1];
                    if (r < 0 || q < 0 || r == n || q == n || g[r][q] == 2) continue;
                    if (g[r][q] == 1) return flips;
                    g[r][q] = 2;
                    queue.add(new int[]{r, q});
                }
            }
        }
    }

    private void fill(int[][] g, int r, int c, Deque<int[]> queue) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] != 1) return;
        g[r][c] = 2;
        queue.add(new int[]{r, c});
        for (int d = 0; d < 4; d++) fill(g, r + D[d], c + D[d + 1], queue);
    }
}
''',
test=r'''
class ShortestBridgeTest {

    private final ShortestBridge solution = new ShortestBridge();

    @Test
    void examples() {
        assertEquals(1, solution.shortestBridge(new int[][]{{0, 1}, {1, 0}}));
        assertEquals(2, solution.shortestBridge(new int[][]{{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
        assertEquals(1, solution.shortestBridge(new int[][]{{1, 1, 1, 1, 1}, {1, 0, 0, 0, 1}, {1, 0, 1, 0, 1}, {1, 0, 0, 0, 1}, {1, 1, 1, 1, 1}}));
        assertEquals(3, solution.shortestBridge(new int[][]{{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 1, 0}, {0, 0, 1, 1}}));
    }
}
''',
trace=r'''
function run(g) {
  g = g.map(r => r.slice()); const n = g.length, hl = {}, q = []; const V = () => A.grid('grid', g, { hl });
  A.step('Two islands of 1s are separated by water.', V());
  outer: for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (g[i][j]) { const f = (r, c) => { if (g[r]?.[c] !== 1) return; g[r][c] = 2; hl[`${r},${c}`] = 'sel'; q.push([r, c]); f(r + 1, c); f(r - 1, c); f(r, c + 1); f(r, c - 1); }; f(i, j); break outer; }
  A.step(`Flood the first island (${q.length} cells) and mark it 2.`, V());
  let level = q;
  for (let flips = 0; ; flips++) { const next = []; for (const [r, c] of level) for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { const v = g[a]?.[b]; if (v === undefined || v === 2) continue; if (v === 1) { hl[`${a},${b}`] = 'ok'; A.step(`The next ring touches the other island after ${flips} flip${flips === 1 ? '' : 's'}.`, V(), A.text('Result', flips, 'ok')); return; } g[a][b] = 2; hl[`${a},${b}`] = 'cur'; next.push([a, b]); } A.step(`Expand by one ring: ${next.length} water cells are ${flips + 1} away.`, V(), A.vars({ flips: flips + 1 })); level = next; }
}
A.scenario('Diagonal islands', '3 × 3', () => run([[0, 1, 0], [0, 0, 0], [0, 0, 1]]));
A.scenario('Longer gap', '4 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 1, 1]]));
'''),

P(num=827, slug="making-a-large-island", title="Making A Large Island", diff="Hard", topic="Matrix", cls="MakingALargeIsland",
idea="Give every island an id and a size; flipping a 0 joins the distinct islands around it.",
vname="Label islands, then test each zero",
variants=[dict(
name="Flip each zero and flood",
idea="For every 0, set it to 1 and measure the island that contains it from scratch.",
approach=r'''
**Brute force.** Flipping a cell only changes the island that contains it, so flood from the flipped cell and count. Repeat for every zero.

* Time: **O(n^4)** — up to n² floods of up to n² cells.
* Space: **O(n²)** — visited marks.
''',
tc="exp", sc="n2",
java=r'''
public class MakingALargeIsland {

    public int largestIsland(int[][] grid) {
        int n = grid.length, best = 0;
        boolean full = true;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) continue;
                full = false;
                grid[r][c] = 1;
                best = Math.max(best, count(grid, r, c, new boolean[n][n]));
                grid[r][c] = 0;
            }
        }
        return full ? n * n : best;
    }

    private int count(int[][] g, int r, int c, boolean[][] seen) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] == 0 || seen[r][c]) return 0;
        seen[r][c] = true;
        return 1 + count(g, r + 1, c, seen) + count(g, r - 1, c, seen) + count(g, r, c + 1, seen) + count(g, r, c - 1, seen);
    }
}
''',
trace=r'''
function run(g) {
  let best = 0; A.step('Try flipping each 0 in turn.', A.grid('grid', g));
  g.forEach((r, i) => r.forEach((v, j) => { if (v) return; const h = g.map(x => x.slice()), hl = {}; h[i][j] = 1; const f = (a, b) => !h[a]?.[b] || hl[`${a},${b}`] ? 0 : (hl[`${a},${b}`] = 'sel', 1 + f(a + 1, b) + f(a - 1, b) + f(a, b + 1) + f(a, b - 1)), c = f(i, j); hl[`${i},${j}`] = 'cur'; best = Math.max(best, c); A.step(`Flip (${i},${j}) and flood from it: ${c} cells.`, A.grid('grid', h, { hl }), A.vars({ best })); }));
  A.step(`Best: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Join two islands', '2 × 2', () => run([[1, 0], [0, 1]]));
A.scenario('Three islands', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 1, 0]]));
''',
)],
spec=r'''
In an `n x n` grid of 0s and 1s you may change at most one `0` to `1`. Return the size of the largest island (4-directional) you can get.

**Example**
```
[[1,0],[0,1]] → 3
[[1,1],[1,0]] → 4
[[1,1],[1,1]] → 4
```

**Constraints**
* `1 <= n <= 500`
''',
approach=r'''
**Precompute sizes.** Flood each island once, writing an id (2, 3, …) into its cells and storing its size. For each `0`, look at its four neighbours, add the
sizes of the *different* ids found, plus one for the flipped cell. If there is no `0`, the whole grid is the answer.

* Time: **O(n²)** — each cell is flooded once and checked once.
* Space: **O(n²)** — ids and recursion.
''',
tc="n2", sc="n2",
java=r'''
public class MakingALargeIsland {

    public int largestIsland(int[][] grid) {
        int n = grid.length, best = 0;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();
        List<Integer> size = new ArrayList<>(List.of(0, 0)); // ids start at 2
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] == 1) {
                    size.add(fill(g, r, c, size.size()));
                    best = Math.max(best, size.getLast());
                }
            }
        }
        int[] d = {0, 1, 0, -1, 0};
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] != 0) continue;
                int total = 1;
                int[] ids = new int[4];
                for (int k = 0; k < 4; k++) {
                    int a = r + d[k], b = c + d[k + 1];
                    int id = a < 0 || b < 0 || a == n || b == n ? 0 : g[a][b];
                    boolean counted = false;
                    for (int j = 0; j < k; j++) counted |= ids[j] == id;
                    ids[k] = id;
                    if (!counted) total += size.get(id);
                }
                best = Math.max(best, total);
            }
        }
        return best;
    }

    private int fill(int[][] g, int r, int c, int id) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] != 1) return 0;
        g[r][c] = id;
        return 1 + fill(g, r + 1, c, id) + fill(g, r - 1, c, id) + fill(g, r, c + 1, id) + fill(g, r, c - 1, id);
    }
}
''',
test=r'''
class MakingALargeIslandTest {

    private final MakingALargeIsland solution = new MakingALargeIsland();

    @Test
    void examples() {
        assertEquals(3, solution.largestIsland(new int[][]{{1, 0}, {0, 1}}));
        assertEquals(4, solution.largestIsland(new int[][]{{1, 1}, {1, 0}}));
        assertEquals(4, solution.largestIsland(new int[][]{{1, 1}, {1, 1}}));
        assertEquals(1, solution.largestIsland(new int[][]{{0}}));
        assertEquals(6, solution.largestIsland(new int[][]{{1, 1, 0}, {1, 0, 1}, {0, 1, 0}}));
    }
}
''',
trace=r'''
function run(g0) {
  const g = g0.map(r => r.slice()), n = g.length, size = { }, col = ['sel', 'alt', 'ok', 'cur']; let id = 2; const base = () => Object.fromEntries(g.flatMap((r, i) => r.map((v, j) => [`${i},${j}`, v > 1 ? col[v % 4] : '']))); let best = 0;
  A.step('Find the islands first.', A.grid('grid', g));
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (g[i][j] === 1) { const f = (r, c) => g[r]?.[c] === 1 ? (g[r][c] = id, 1 + f(r + 1, c) + f(r - 1, c) + f(r, c + 1) + f(r, c - 1)) : 0; size[id] = f(i, j); best = Math.max(best, size[id]); A.step(`Island ${id} has ${size[id]} cell${size[id] === 1 ? '' : 's'}.`, A.grid('grid with ids', g, { hl: base() }), A.map('size of id', size)); id++; }
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (!g[i][j]) { const ids = [...new Set([[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]].map(([a, b]) => g[a]?.[b]).filter(x => x))], t = 1 + ids.reduce((s, x) => s + size[x], 0); best = Math.max(best, t); A.step(`Flip (${i},${j}): it joins ${ids.length ? 'island ' + ids.join(' and ') : 'nothing'}, total ${t}.`, A.grid('grid with ids', g, { hl: { ...base(), [`${i},${j}`]: 'cur' } }), A.vars({ best })); }
  A.step(`The largest possible island has ${best} cells.`, A.text('Result', best, 'ok'));
}
A.scenario('Join two islands', '2 × 2', () => run([[1, 0], [0, 1]]));
A.scenario('Three islands', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 1, 0]]));
'''),

P(num=2043, slug="simple-bank-system", title="Simple Bank System", diff="Medium", topic="Design", cls="SimpleBankSystem",
idea="Check that the accounts exist and hold enough money before changing any balance.",
vname="Validate, then apply",
variants=[dict(
name="Accounts in a hash map",
idea="Look up each account by its number.",
approach=r'''
**Independent of the numbering.** The map connects each account number to its balance, and `containsKey` replaces the range check. This also works if the numbers have gaps, but it needs more memory and time than an array.

* Time: **O(1)** — per transaction, on average.
* Space: **O(n)** — one entry per account.
''',
tc="1", sc="n",
java=r'''
public class SimpleBankSystem {

    private final MyHashMap<Integer, Long> accounts = new MyHashMap<>();

    public SimpleBankSystem(long[] balance) {
        for (int i = 0; i < balance.length; i++) accounts.put(i + 1, balance[i]);
    }

    public boolean transfer(int account1, int account2, long money) {
        return accounts.containsKey(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    public boolean deposit(int account, long money) {
        if (!accounts.containsKey(account)) return false;
        accounts.put(account, accounts.get(account) + money);
        return true;
    }

    public boolean withdraw(int account, long money) {
        if (!accounts.containsKey(account) || accounts.get(account) < money) return false;
        accounts.put(account, accounts.get(account) - money);
        return true;
    }
}
''',
trace=r'''
function run(bal, ops) {
  const M = new Map(bal.map((x, i) => [i + 1, x])); A.step('Store each account with its balance.', A.hashTable('accounts', M)); for (const [op, a, c, m0] of ops) { const t = op === 'transfer', m = t ? m0 : c, why = t && !M.has(c) ? `there is no account ${c}` : !M.has(a) ? `there is no account ${a}` : op !== 'deposit' && M.get(a) < m ? `account ${a} only has ${M.get(a)}` : ''; if (!why) { M.set(a, M.get(a) + (op === 'deposit' ? m : -m)); if (t) M.set(c, M.get(c) + m); } A.step(`${op}(${t ? `${a}, ${c}, ${m}` : `${a}, ${m}`}): ${why ? `${why}. Nothing changes.` : 'valid, applied.'}`, A.hashTable('accounts', M, { hl: a }), A.text('Returned', !why, why ? 'bad' : 'ok')); }
}
A.scenario('Valid and invalid orders', '[10,100,20,50,30]', () => run([10, 100, 20, 50, 30], [['withdraw', 3, 10], ['transfer', 5, 1, 20], ['deposit', 5, 20], ['transfer', 3, 4, 15], ['withdraw', 10, 50]]));
A.scenario('Transfer to nowhere', '[50,50]', () => run([50, 50], [['transfer', 1, 7, 20], ['transfer', 1, 2, 50], ['withdraw', 1, 1], ['deposit', 1, 5]]));
''',
)],
spec=r'''
A bank has accounts `1..n` with starting balances. `transfer(a, b, money)`, `deposit(a, money)` and `withdraw(a, money)` return whether the transaction is
valid (the accounts exist and the paying account has enough) and apply it only if it is.

**Example**
```
balance = [10,100,20,50,30]
withdraw(3,10) → true, transfer(5,1,20) → true, deposit(5,20) → true
transfer(3,4,15) → false (only 10 left), withdraw(10,50) → false (no such account)
```

**Constraints**
* `1 <= n <= 10^5`, `0 <= balance[i], money <= 10^12`
''',
approach=r'''
**All or nothing.** Account numbers start at 1, so account `a` lives at `balance[a - 1]`. Reject any account outside `1..n`. A transfer is a withdrawal
followed by a deposit, but the target must be validated first, so that no money disappears. Amounts reach 10^12, so use `long`.

* Time: **O(1)** — per transaction.
* Space: **O(n)** — the balances.
''',
tc="1", sc="n",
java=r'''
public class SimpleBankSystem {

    private final long[] balance;

    public SimpleBankSystem(long[] balance) {
        this.balance = balance.clone();
    }

    public boolean transfer(int account1, int account2, long money) {
        return exists(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    public boolean deposit(int account, long money) {
        if (!exists(account)) return false;
        balance[account - 1] += money;
        return true;
    }

    public boolean withdraw(int account, long money) {
        if (!exists(account) || balance[account - 1] < money) return false;
        balance[account - 1] -= money;
        return true;
    }

    private boolean exists(int account) {
        return account >= 1 && account <= balance.length;
    }
}
''',
test=r'''
class SimpleBankSystemTest {

    @Test
    void examples() {
        SimpleBankSystem bank = new SimpleBankSystem(new long[]{10, 100, 20, 50, 30});
        assertTrue(bank.withdraw(3, 10));
        assertTrue(bank.transfer(5, 1, 20));
        assertTrue(bank.deposit(5, 20));
        assertFalse(bank.transfer(3, 4, 15));
        assertFalse(bank.withdraw(10, 50));
        assertFalse(bank.transfer(2, 9, 100));
        assertTrue(bank.withdraw(2, 100));
    }
}
''',
trace=r'''
function run(bal, ops) {
  const b = bal.slice(), ex = a => a >= 1 && a <= b.length, V = hl => A.arr('balance (account = index + 1)', b, { hl });
  A.step(`Accounts 1 to ${b.length}. Check first, change afterwards.`, V({}));
  for (const [op, a, c, m0] of ops) {
    const m = op === 'transfer' ? m0 : c; let why = !ex(a) ? `account ${a} does not exist` : op === 'transfer' && !ex(c) ? `account ${c} does not exist` : op !== 'deposit' && b[a - 1] < m ? `account ${a} only has ${b[a - 1]}` : '';
    if (!why) { b[a - 1] += op === 'deposit' ? m : -m; if (op === 'transfer') b[c - 1] += m; }
    A.step(`${op}(${op === 'transfer' ? `${a}, ${c}, ${m}` : `${a}, ${m}`}): ${why ? why + '. Rejected, nothing changes.' : 'valid, applied.'}`, V({ ...(ex(a) ? { [a - 1]: why ? 'bad' : 'cur' } : {}), ...(op === 'transfer' && ex(c) ? { [c - 1]: why ? 'sel' : 'ok' } : {}) }), A.text('Returned', !why, why ? 'bad' : 'ok'));
  }
}
A.scenario('LeetCode example', '[10,100,20,50,30]', () => run([10, 100, 20, 50, 30], [['withdraw', 3, 10], ['transfer', 5, 1, 20], ['deposit', 5, 20], ['transfer', 3, 4, 15], ['withdraw', 10, 50]]));
A.scenario('Transfer to nowhere', 'the money must not vanish', () => run([50, 50], [['transfer', 1, 7, 20], ['transfer', 1, 2, 50], ['withdraw', 1, 1]]));
'''),

P(num=968, slug="binary-tree-cameras", title="Binary Tree Cameras", diff="Hard", topic="Binary Tree DFS", cls="BinaryTreeCameras",
idea="Never put a camera on a leaf: its parent sees more. Work bottom-up and place a camera only when a child is uncovered.",
vname="Greedy from the leaves", helpers=["TreeNode"],
variants=[dict(
name="Tree DP with three costs",
idea="For every node compute the cheapest cost with a camera here, covered without one, and left for the parent.",
approach=r'''
**Let the numbers decide.** For each subtree compute `cam` (camera at its root), `cov` (root covered from below) and `open` (everything below covered, root not).
`cam = 1 + min of all states of both children`; `open = cov(left) + cov(right)`; `cov` needs at least one child with a camera while the other is
itself covered or a camera. The answer is `min(cam, cov)` at the root.

* Time: **O(n)** — constant work per node.
* Space: **O(h)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class BinaryTreeCameras {

    private static final int INF = 1_000_000;

    public int minCameraCover(TreeNode root) {
        int[] r = solve(root);
        return Math.min(r[0], r[1]);
    }

    /** Returns {camera here, covered by a child, not covered yet}. */
    private int[] solve(TreeNode node) {
        if (node == null) return new int[]{INF, 0, 0};
        int[] l = solve(node.left), r = solve(node.right);
        int leftSafe = Math.min(l[0], l[1]), rightSafe = Math.min(r[0], r[1]);
        int camera = 1 + Math.min(leftSafe, l[2]) + Math.min(rightSafe, r[2]);
        int covered = Math.min(l[0] + rightSafe, r[0] + leftSafe);
        return new int[]{Math.min(camera, INF), Math.min(covered, INF), l[1] + r[1]};
    }
}
''',
trace=r'''
function run(arr) {
  const root = A.mkTree(arr), hl = {}, I = 99, s = x => x >= I ? '∞' : x; (function nm(n, c) { if (!n) return; n.val = c.n++; nm(n.left, c); nm(n.right, c); })(root, { n: 1 });
  A.step('Each node reports three costs: camera here, covered by a child, or still open.', A.tree('tree (nodes numbered)', root));
  const R = (function f(n) { if (!n) return [I, 0, 0]; const l = f(n.left), r = f(n.right), ls = Math.min(l[0], l[1]), rs = Math.min(r[0], r[1]), v = [1 + Math.min(ls, l[2]) + Math.min(rs, r[2]), Math.min(l[0] + rs, r[0] + ls), l[1] + r[1]].map(x => Math.min(x, I)); hl[n.id] = 'cur'; A.step(`Node ${n.val}: camera ${s(v[0])}, covered ${s(v[1])}, open ${s(v[2])}.`, A.tree('tree (nodes numbered)', root, { hl }), A.vars({ camera: s(v[0]), covered: s(v[1]), open: s(v[2]) })); hl[n.id] = 'ok'; return v; })(root);
  A.step(`The root must be safe: min(${s(R[0])}, ${s(R[1])}) = ${Math.min(R[0], R[1])}.`, A.text('Result', Math.min(R[0], R[1]), 'ok'));
}
A.scenario('One is enough', '[0,0,null,0,0]', () => run([0, 0, null, 0, 0]));
A.scenario('Full tree', '7 nodes', () => run([0, 0, 0, 0, 0, 0, 0]));
''',
)],
spec=r'''
A camera on a node monitors that node, its parent and its children. Return the minimum number of cameras that monitor the whole tree.

**Example**
```
[0,0,null,0,0]                  → 1
[0,0,null,0,null,0,null,null,0] → 2
```

**Constraints**
* `1 <= number of nodes <= 1000`, every value is 0
''',
approach=r'''
**Three states.** In post-order each node reports: *uncovered*, *has a camera* or *covered*. If a child is uncovered, this node must take a camera. Otherwise, if
a child has a camera, this node is covered. Otherwise it stays uncovered and leaves the job to its parent. An uncovered root needs one more
camera. A missing child counts as covered.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class BinaryTreeCameras {

    private static final int UNCOVERED = 0, CAMERA = 1, COVERED = 2;
    private int cameras;

    public int minCameraCover(TreeNode root) {
        cameras = 0;
        if (state(root) == UNCOVERED) cameras++;
        return cameras;
    }

    private int state(TreeNode node) {
        if (node == null) return COVERED;
        int left = state(node.left), right = state(node.right);
        if (left == UNCOVERED || right == UNCOVERED) {
            cameras++;
            return CAMERA;
        }
        return left == CAMERA || right == CAMERA ? COVERED : UNCOVERED;
    }
}
''',
test=r'''
class BinaryTreeCamerasTest {

    private final BinaryTreeCameras solution = new BinaryTreeCameras();

    @Test
    void examples() {
        assertEquals(1, solution.minCameraCover(TreeNode.of(0, 0, null, 0, 0)));
        assertEquals(2, solution.minCameraCover(TreeNode.of(0, 0, null, 0, null, 0, null, null, 0)));
        assertEquals(1, solution.minCameraCover(TreeNode.of(0)));
        assertEquals(2, solution.minCameraCover(TreeNode.of(0, 0, 0, 0, 0, 0, 0)));
    }
}
''',
trace=r'''
function run(arr) {
  const root = A.mkTree(arr), hl = {}; let cams = 0; const V = () => [A.tree('tree (blue = camera, green = covered)', root, { hl }), A.vars({ cameras: cams })];
  A.step('Work from the leaves up. A leaf waits for its parent to cover it.', V());
  const st = (function f(n) { if (!n) return 2; const l = f(n.left), r = f(n.right); if (!l || !r) { cams++; n.val = '📷'; hl[n.id] = 'cur'; for (const c of [n.left, n.right]) if (c && hl[c.id] === 'bad') hl[c.id] = 'ok'; A.step('A child is uncovered: put a camera here.', V()); return 1; } if (l === 1 || r === 1) { hl[n.id] = 'ok'; A.step('A child has a camera, so this node is covered.', V()); return 2; } hl[n.id] = 'bad'; A.step('Nothing covers this node yet. Leave it to the parent.', V()); return 0; })(root);
  if (!st) { cams++; root.val = '📷'; hl[root.id] = 'cur'; A.step('The root has no parent, so it needs its own camera.', V()); }
  A.step(`${cams} camera${cams === 1 ? '' : 's'} cover the tree.`, A.text('Result', cams, 'ok'));
}
A.scenario('One is enough', '[0,0,null,0,0]', () => run([0, 0, null, 0, 0]));
A.scenario('A long chain', 'two cameras', () => run([0, 0, null, 0, null, 0, null, null, 0]));
A.scenario('Full tree', '7 nodes', () => run([0, 0, 0, 0, 0, 0, 0]));
'''),

P(num=1797, slug="design-authentication-manager", title="Design Authentication Manager", diff="Medium", topic="Design", cls="AuthenticationManager",
idea="All tokens live equally long, so the order of renewal is the order of expiry: drop dead tokens from the front.",
vname="Expiry order with a linked queue",
variants=[dict(
name="Check every token on count",
idea="Store the expiry of each token and count those later than now.",
approach=r'''
**Lazy map.** `generate` stores `now + timeToLive`. `renew` updates it only if the stored expiry is still in the future. Counting scans all tokens ever
created.

* Time: **O(n)** — per count; the others are O(1).
* Space: **O(n)** — expired tokens are never removed.
''',
tc="n", sc="n",
java=r'''
public class AuthenticationManager {

    private final int timeToLive;
    private final MyHashMap<String, Integer> expiry = new MyHashMap<>();

    public AuthenticationManager(int timeToLive) {
        this.timeToLive = timeToLive;
    }

    public void generate(String tokenId, int currentTime) {
        expiry.put(tokenId, currentTime + timeToLive);
    }

    public void renew(String tokenId, int currentTime) {
        if (expiry.getOrDefault(tokenId, 0) > currentTime) generate(tokenId, currentTime);
    }

    public int countUnexpiredTokens(int currentTime) {
        int alive = 0;
        for (int e : expiry.values()) if (e > currentTime) alive++;
        return alive;
    }
}
''',
trace=r'''
function run(ttl, ops) {
  const exp = new Map(); A.step(`Remember when each token dies (${ttl} seconds after its last renewal).`, A.map('expiry', exp));
  for (const [op, a, b] of ops) { if (op === 'count') { const c = [...exp.values()].filter(e => e > a).length; A.step(`count at ${a}: check all ${exp.size} tokens, ${c} expire later.`, A.map('expiry', exp), A.text('Returned', c, 'ok')); } else if (op === 'renew' && !(exp.get(a) > b)) A.step(`renew("${a}") at ${b}: missing or expired, ignore.`, A.map('expiry', exp)); else { exp.set(a, b + ttl); A.step(`${op}("${a}") at ${b}: expires at ${b + ttl}.`, A.map('expiry', exp)); } }
}
A.scenario('LeetCode example', 'timeToLive 5', () => run(5, [['renew', 'aaa', 1], ['generate', 'aaa', 2], ['count', 6], ['generate', 'bbb', 7], ['renew', 'aaa', 8], ['renew', 'bbb', 10], ['count', 15]]));
''',
)],
spec=r'''
Tokens expire `timeToLive` seconds after they are generated or renewed. Implement `generate(id, now)`, `renew(id, now)` (ignored for missing or expired tokens) and
`countUnexpiredTokens(now)`. A token expiring at time `t` is already dead at time `t`. Times strictly increase.

**Example**
```
timeToLive = 5
renew("aaa",1) ignored, generate("aaa",2), count(6) → 1
generate("bbb",7), renew("aaa",8) ignored (expired at 7), renew("bbb",10), count(15) → 0
```

**Constraints**
* up to `2000` calls of each kind
''',
approach=r'''
**Queue with stale entries.** Time only moves forward and every token lives equally long, so a queue of `(id, expiry)` in call order is sorted by expiry. A map
holds each token's *current* expiry. Before any action, pop entries from the front that have expired; delete the token only if the popped entry is its
current one (a renewed token has a newer entry further back).

* Time: **O(1)** — amortized: every entry is pushed and popped once.
* Space: **O(n)** — live tokens and stale entries.
''',
tc="1", sc="n",
java=r'''
public class AuthenticationManager {

    private record Entry(String id, int expiry) {}

    private final int timeToLive;
    private final MyHashMap<String, Integer> expiry = new MyHashMap<>();
    private final Deque<Entry> queue = new ArrayDeque<>();

    public AuthenticationManager(int timeToLive) {
        this.timeToLive = timeToLive;
    }

    public void generate(String tokenId, int currentTime) {
        expiry.put(tokenId, currentTime + timeToLive);
        queue.addLast(new Entry(tokenId, currentTime + timeToLive));
    }

    public void renew(String tokenId, int currentTime) {
        expire(currentTime);
        if (expiry.containsKey(tokenId)) generate(tokenId, currentTime);
    }

    public int countUnexpiredTokens(int currentTime) {
        expire(currentTime);
        return expiry.size();
    }

    private void expire(int now) {
        while (!queue.isEmpty() && queue.peekFirst().expiry() <= now) {
            Entry e = queue.pollFirst();
            if (expiry.getOrDefault(e.id(), 0) == e.expiry()) expiry.remove(e.id());
        }
    }
}
''',
test=r'''
class AuthenticationManagerTest {

    @Test
    void examples() {
        AuthenticationManager m = new AuthenticationManager(5);
        m.renew("aaa", 1);
        m.generate("aaa", 2);
        assertEquals(1, m.countUnexpiredTokens(6));
        m.generate("bbb", 7);
        m.renew("aaa", 8);
        m.renew("bbb", 10);
        assertEquals(0, m.countUnexpiredTokens(15));
        m.generate("c", 16);
        m.renew("c", 18);
        assertEquals(1, m.countUnexpiredTokens(21));
        assertEquals(0, m.countUnexpiredTokens(23));
    }
}
''',
trace=r'''
function run(ttl, ops) {
  const exp = new Map(), q = []; const V = () => [A.arr('queue id@expiry (front first)', q.map(e => `${e[0]}@${e[1]}`), { noIdx: true }), A.map('current expiry', exp)];
  A.step(`Every token lives ${ttl} seconds.`, V());
  for (const [op, a, b] of ops) {
    const now = op === 'count' ? a : b, dead = []; if (op !== 'generate') while (q.length && q[0][1] <= now) { const e = q.shift(); if (exp.get(e[0]) === e[1]) { exp.delete(e[0]); dead.push(e[0]); } }
    if (dead.length) A.step(`Time ${now}: ${dead.join(', ')} expired.`, V());
    if (op === 'count') A.step(`count at ${now}: ${exp.size} alive.`, V(), A.text('Returned', exp.size, 'ok'));
    else if (op === 'renew' && !exp.has(a)) A.step(`renew("${a}") at ${now}: no live token, ignore.`, V());
    else { exp.set(a, now + ttl); q.push([a, now + ttl]); A.step(`${op}("${a}") at ${now}: now expires at ${now + ttl}.`, V()); }
  }
}
A.scenario('LeetCode example', 'timeToLive 5', () => run(5, [['renew', 'aaa', 1], ['generate', 'aaa', 2], ['count', 6], ['generate', 'bbb', 7], ['renew', 'aaa', 8], ['renew', 'bbb', 10], ['count', 15]]));
A.scenario('Renewal leaves a stale entry', 'timeToLive 5', () => run(5, [['generate', 'c', 1], ['renew', 'c', 4], ['count', 7], ['count', 9]]));
'''),

P(num=1353, slug="maximum-number-of-events-that-can-be-attended", title="Maximum Number of Events That Can Be Attended", diff="Medium", topic="Heap", cls="MaxEventsAttended",
idea="Each day, attend the open event that ends soonest.",
vname="Day by day with a min-heap",
variants=[dict(
name="Next free day with union–find",
idea="Sort by end day and book the first free day at or after each start; a union–find skips over booked days.",
approach=r'''
**Book the earliest free day.** Handle events in order of end day. `next[d]` leads to the first free day `>= d`. If that day is within the event, book it and link
it to the following day. Path compression keeps lookups short.

* Time: **O(n log n + D)** — sorting, plus near-constant lookups over `D` days.
* Space: **O(D)** — one link per day.
''',
tc="nlogn", sc="n",
java=r'''
public class MaxEventsAttended {

    private int[] next;

    public int maxEvents(int[][] events) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[1]));
        next = new int[e[e.length - 1][1] + 2];
        for (int d = 0; d < next.length; d++) next[d] = d;
        int attended = 0;
        for (int[] x : e) {
            int day = find(x[0]);
            if (day <= x[1]) {
                attended++;
                next[day] = day + 1;
            }
        }
        return attended;
    }

    private int find(int d) {
        while (next[d] != d) d = next[d] = next[next[d]];
        return d;
    }
}
''',
trace=r'''
function run(ev) {
  const e = ev.slice().sort((a, b) => a[1] - b[1]), D = e.at(-1)[1] + 2, nx = [...Array(D).keys()], f = d => { while (nx[d] !== d) d = nx[d]; return d; }, L = e.map(x => `${x[0]}–${x[1]}`), book = new Array(D).fill(''); let c = 0;
  A.step('Sort by end day. next[d] leads to the first free day from d on.', A.arr('events', L), A.arr('next', nx));
  e.forEach((x, i) => { const d = f(x[0]), ok = d <= x[1]; if (ok) { c++; nx[d] = d + 1; book[d] = L[i]; } A.step(`${L[i]}: the first free day from ${x[0]} is ${d}. ${ok ? 'Book it.' : 'Too late, skip.'}`, A.arr('events', L, { hl: { [i]: ok ? 'ok' : 'bad' } }), A.arr('day booked by', book, { hl: ok ? { [d]: 'ok' } : {} }), A.arr('next', nx)); });
  A.step(`${c} events attended.`, A.text('Result', c, 'ok'));
}
A.scenario('Everything fits', '4 events', () => run([[1, 2], [2, 3], [3, 4], [1, 2]]));
A.scenario('Tight schedule', 'one is missed', () => run([[1, 4], [4, 4], [2, 2], [3, 4], [1, 1]]));
''',
)],
spec=r'''
`events[i] = [start, end]` can be attended on any single day from `start` to `end`. You can attend one event per day. Return the maximum number of events
you can attend.

**Example**
```
[[1,2],[2,3],[3,4]]       → 3
[[1,2],[2,3],[3,4],[1,2]] → 4
```

**Constraints**
* `1 <= events.length <= 10^5`, `1 <= start <= end <= 10^5`
''',
approach=r'''
**Most urgent first.** Sort by start day. Move through the days with a heap of end days of the events already open. Each day: add the events that start, throw
away those that have ended, and attend the one with the earliest end. When the heap is empty, jump to the next start.

* Time: **O(n log n)** — sorting, plus one push and pop per event.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class MaxEventsAttended {

    public int maxEvents(int[][] events) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[0]));
        PriorityQueue<Integer> ends = new PriorityQueue<>();
        int attended = 0, i = 0, day = 0;
        while (i < e.length || !ends.isEmpty()) {
            if (ends.isEmpty()) day = Math.max(day, e[i][0]);
            while (i < e.length && e[i][0] <= day) ends.add(e[i++][1]);
            while (!ends.isEmpty() && ends.peek() < day) ends.poll();
            if (!ends.isEmpty()) {
                ends.poll();
                attended++;
                day++;
            }
        }
        return attended;
    }
}
''',
test=r'''
class MaxEventsAttendedTest {

    private final MaxEventsAttended solution = new MaxEventsAttended();

    @Test
    void examples() {
        assertEquals(3, solution.maxEvents(new int[][]{{1, 2}, {2, 3}, {3, 4}}));
        assertEquals(4, solution.maxEvents(new int[][]{{1, 2}, {2, 3}, {3, 4}, {1, 2}}));
        assertEquals(4, solution.maxEvents(new int[][]{{1, 4}, {4, 4}, {2, 2}, {3, 4}, {1, 1}}));
        assertEquals(1, solution.maxEvents(new int[][]{{5, 5}, {5, 5}}));
    }
}
''',
trace=r'''
function run(ev) {
  const e = ev.slice().sort((a, b) => a[0] - b[0]), L = e.map(x => `${x[0]}–${x[1]}`); let h = [], i = 0, day = 0, c = 0; const hl = {};
  A.step('Sort the events by start day and go through the days.', A.arr('events', L));
  while (i < e.length || h.length) {
    if (!h.length) day = Math.max(day, e[i][0]); while (i < e.length && e[i][0] <= day) h.push(i++);
    const late = h.filter(k => e[k][1] < day); late.forEach(k => (hl[k] = 'bad')); h = h.filter(k => e[k][1] >= day).sort((a, b) => e[a][1] - e[b][1]);
    if (!h.length) { A.step(`Day ${day}: every open event has ended.`, A.arr('events', L, { hl })); continue; }
    const k = h.shift(); hl[k] = 'ok'; c++; A.step(`Day ${day}: ${late.length ? `${late.length} missed. ` : ''}Attend ${L[k]}, the open event that ends first.`, A.arr('events', L, { hl: { ...hl, [k]: 'cur' } }), A.arr('still open (end days)', h.map(x => e[x][1]), { noIdx: true }), A.vars({ attended: c })); day++;
  }
  A.step(`${c} of ${e.length} events attended.`, A.arr('events', L, { hl }), A.text('Result', c, 'ok'));
}
A.scenario('Everything fits', '4 events', () => run([[1, 2], [2, 3], [3, 4], [1, 2]]));
A.scenario('Tight schedule', 'one is missed', () => run([[1, 4], [4, 4], [2, 2], [3, 4], [1, 1]]));
'''),

P(num=354, slug="russian-doll-envelopes", title="Russian Doll Envelopes", diff="Hard", topic="Binary Search", cls="RussianDollEnvelopes",
idea="Sort by width, and by falling height for equal widths; the answer is the longest increasing run of heights.",
vname="Sort, then longest increasing subsequence",
variants=[dict(
name="Quadratic DP",
idea="Sort by width; the longest nest ending at an envelope extends the best one that fits inside it.",
approach=r'''
**Check all smaller ones.** After sorting by width, `dp[i] = 1 + max(dp[j])` over earlier envelopes `j` that are strictly smaller in both dimensions.

* Time: **O(n²)** — every pair.
* Space: **O(n)** — one value per envelope.
''',
tc="n2", sc="n",
java=r'''
public class RussianDollEnvelopes {

    public int maxEnvelopes(int[][] envelopes) {
        int[][] e = envelopes.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[0]));
        int[] dp = new int[e.length];
        int best = 0;
        for (int i = 0; i < e.length; i++) {
            for (int j = 0; j < i; j++)
                if (e[j][0] < e[i][0] && e[j][1] < e[i][1]) dp[i] = Math.max(dp[i], dp[j]);
            best = Math.max(best, ++dp[i]);
        }
        return best;
    }
}
''',
trace=r'''
function run(env) {
  const e = env.slice().sort((a, b) => a[0] - b[0]), L = e.map(x => `${x[0]}×${x[1]}`), dp = [];
  A.step('Sort by width. dp[i] is the deepest nest whose outer envelope is i.', A.arr('envelopes', L));
  e.forEach((x, i) => { const fit = e.map((y, j) => j).filter(j => j < i && e[j][0] < x[0] && e[j][1] < x[1]); dp.push(1 + Math.max(0, ...fit.map(j => dp[j]))); A.step(`${L[i]} can hold ${fit.length ? fit.map(j => L[j]).join(', ') : 'none of the earlier ones'}: depth ${dp[i]}.`, A.arr('envelopes', L, { hl: { ...Object.fromEntries(fit.map(j => [j, 'sel'])), [i]: 'cur' } }), A.arr('dp', dp, { hl: { [i]: 'ok' } })); });
  A.step(`Deepest nest: ${Math.max(...dp)}.`, A.text('Result', Math.max(...dp), 'ok'));
}
A.scenario('LeetCode example', '4 envelopes', () => run([[5, 4], [6, 4], [6, 7], [2, 3]]));
''',
)],
spec=r'''
`envelopes[i] = [w, h]`. One envelope fits into another only if both its width and its height are strictly smaller (no rotation). Return the most
envelopes that can be nested.

**Example**
```
[[5,4],[6,4],[6,7],[2,3]] → 3   ([2,3] → [5,4] → [6,7])
[[1,1],[1,1],[1,1]]       → 1
```

**Constraints**
* `1 <= envelopes.length <= 10^5`
''',
approach=r'''
**Reduce to one dimension.** After sorting by width, only heights matter. Envelopes of equal width must not nest, and listing their heights in *descending* order
makes that impossible in an increasing subsequence. Then run the classic LIS: `tails[k]` is the smallest height that ends a chain of length `k + 1`,
and each height replaces the first tail that is not smaller.

* Time: **O(n log n)** — sorting, then a binary search each.
* Space: **O(n)** — the tails.
''',
tc="nlogn", sc="n",
java=r'''
public class RussianDollEnvelopes {

    public int maxEnvelopes(int[][] envelopes) {
        int[][] e = envelopes.clone();
        Arrays.sort(e, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int[] tails = new int[e.length];
        int size = 0;
        for (int[] x : e) {
            int at = Arrays.binarySearch(tails, 0, size, x[1]);
            if (at < 0) at = -at - 1;
            tails[at] = x[1];
            if (at == size) size++;
        }
        return size;
    }
}
''',
test=r'''
class RussianDollEnvelopesTest {

    private final RussianDollEnvelopes solution = new RussianDollEnvelopes();

    @Test
    void examples() {
        assertEquals(3, solution.maxEnvelopes(new int[][]{{5, 4}, {6, 4}, {6, 7}, {2, 3}}));
        assertEquals(1, solution.maxEnvelopes(new int[][]{{1, 1}, {1, 1}, {1, 1}}));
        assertEquals(5, solution.maxEnvelopes(new int[][]{{2, 100}, {3, 200}, {4, 300}, {5, 500}, {5, 400}, {5, 250}, {6, 370}, {6, 360}, {7, 380}}));
        assertEquals(1, solution.maxEnvelopes(new int[][]{{4, 5}, {4, 6}, {4, 7}}));
    }
}
''',
trace=r'''
function run(env) {
  const e = env.slice().sort((a, b) => a[0] - b[0] || b[1] - a[1]), L = e.map(x => `${x[0]}×${x[1]}`), t = [];
  A.step('Sort by width; equal widths go from tall to short so that they cannot nest.', A.arr('envelopes', L), A.arr('heights', e.map(x => x[1])));
  e.forEach((x, i) => { let k = t.findIndex(v => v >= x[1]); const add = k < 0; if (add) k = t.length; const old = t[k]; t[k] = x[1]; A.step(add ? `Height ${x[1]} is larger than every tail: the longest chain grows to ${t.length}.` : `Height ${x[1]} replaces ${old}: chains of length ${k + 1} can now end lower.`, A.arr('envelopes', L, { hl: { [i]: 'cur' } }), A.arr('tails', t, { hl: { [k]: add ? 'ok' : 'sel' } })); });
  A.step(`At most ${t.length} envelopes nest.`, A.text('Result', t.length, 'ok'));
}
A.scenario('LeetCode example', '4 envelopes', () => run([[5, 4], [6, 4], [6, 7], [2, 3]]));
A.scenario('Equal widths', '9 envelopes', () => run([[2, 100], [3, 200], [4, 300], [5, 500], [5, 400], [5, 250], [6, 370], [6, 360], [7, 380]]));
'''),

P(num=540, slug="single-element-in-a-sorted-array", title="Single Element in a Sorted Array", diff="Medium", topic="Binary Search", cls="SingleElementSorted",
idea="Before the single element, pairs start at even indices; after it, at odd ones. Binary search for the switch.",
vname="Binary search on pairs",
variants=[dict(
name="XOR everything",
idea="Equal numbers cancel under XOR, so only the single one remains.",
approach=r'''
**Cancel the pairs.** `x ^ x = 0` and `x ^ 0 = x`. XOR of the whole array leaves the unpaired value. It ignores that the array is sorted.

* Time: **O(n)** — reads every number.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SingleElementSorted {

    public int singleNonDuplicate(int[] nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        return x;
    }
}
''',
trace=r'''
function run(a) { let x = 0; A.step('XOR all numbers. Pairs cancel out.', A.arr('nums', a), A.vars({ x })); a.forEach((v, i) => { const o = x; x ^= v; A.step(`${o} XOR ${v} = ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ x, binary: x.toString(2) })); }); A.step(`What is left is ${x}.`, A.text('Result', x, 'ok')); }
A.scenario('Example', '[3,3,7,7,10,11,11]', () => run([3, 3, 7, 7, 10, 11, 11]));
''',
)],
spec=r'''
In the sorted array `nums` every value appears exactly twice except one, which appears once. Find it in O(log n) time and O(1) space.

**Example**
```
[1,1,2,3,3,4,4,8,8]   → 2
[3,3,7,7,10,11,11]    → 10
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Parity tells the side.** Take an even `mid`. If `nums[mid] == nums[mid + 1]`, all pairs up to here are intact and the single element is to the right.
Otherwise the pattern is already broken, so it is at `mid` or to the left.

* Time: **O(log n)** — half the range disappears each time.
* Space: **O(1)**
''',
tc="log", sc="1",
java=r'''
public class SingleElementSorted {

    public int singleNonDuplicate(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (mid % 2 == 1) mid--;
            if (nums[mid] == nums[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return nums[lo];
    }
}
''',
test=r'''
class SingleElementSortedTest {

    private final SingleElementSorted solution = new SingleElementSorted();

    @Test
    void examples() {
        assertEquals(2, solution.singleNonDuplicate(new int[]{1, 1, 2, 3, 3, 4, 4, 8, 8}));
        assertEquals(10, solution.singleNonDuplicate(new int[]{3, 3, 7, 7, 10, 11, 11}));
        assertEquals(5, solution.singleNonDuplicate(new int[]{5}));
        assertEquals(1, solution.singleNonDuplicate(new int[]{1, 2, 2, 3, 3}));
        assertEquals(9, solution.singleNonDuplicate(new int[]{2, 2, 3, 3, 9}));
    }
}
''',
trace=r'''
function run(a) {
  let lo = 0, hi = a.length - 1; A.step('Left of the single value, every pair starts at an even index.', A.arr('nums', a));
  while (lo < hi) { let m = (lo + hi) >> 1; if (m % 2) m--; const same = a[m] === a[m + 1]; A.step(`Indices ${m} and ${m + 1} hold ${a[m]} and ${a[m + 1]}: ${same ? 'a proper pair, so look right.' : 'the pattern is broken, so look left.'}`, A.arr('nums', a, { range: [lo, hi], hl: { [m]: 'cur', [m + 1]: same ? 'cur' : 'bad' } }), A.vars({ lo, hi })); if (same) lo = m + 2; else hi = m; }
  A.step(`Only index ${lo} is left: ${a[lo]}.`, A.arr('nums', a, { hl: { [lo]: 'ok' } }), A.text('Result', a[lo], 'ok'));
}
A.scenario('Near the front', '9 numbers', () => run([1, 1, 2, 3, 3, 4, 4, 8, 8]));
A.scenario('Near the back', '7 numbers', () => run([3, 3, 7, 7, 10, 11, 11]));
'''),

P(num=741, slug="cherry-pickup", title="Cherry Pickup", diff="Hard", topic="Multidimensional DP", cls="CherryPickup",
idea="Going there and back equals two walkers going there together; track both by diagonal.",
vname="Two walkers at once",
variants=[dict(
name="Memoized recursion over both walkers",
idea="Recurse on (r1, c1, r2) with a cache; the fourth coordinate follows from the step count.",
approach=r'''
**Top-down.** `best(r1, c1, r2)` is the most cherries both walkers can still collect; `c2 = r1 + c1 - r2`. Try all four combinations of moves and cache the result.
Same number of states as the table, but all of them stay in memory.

* Time: **O(n³)** — states, four moves each.
* Space: **O(n³)** — the cache.
''',
tc="exp", sc="exp",
java=r'''
public class CherryPickup {

    private int[][] grid;
    private Integer[][][] memo;

    public int cherryPickup(int[][] grid) {
        int n = grid.length;
        this.grid = grid;
        memo = new Integer[n][n][n];
        return Math.max(0, best(0, 0, 0));
    }

    private int best(int r1, int c1, int r2) {
        int n = grid.length, c2 = r1 + c1 - r2;
        if (r1 == n || c1 == n || r2 == n || c2 == n || grid[r1][c1] < 0 || grid[r2][c2] < 0) return -1_000_000;
        if (r1 == n - 1 && c1 == n - 1) return grid[r1][c1];
        if (memo[r1][c1][r2] != null) return memo[r1][c1][r2];
        int next = Math.max(Math.max(best(r1 + 1, c1, r2 + 1), best(r1, c1 + 1, r2)), Math.max(best(r1 + 1, c1, r2), best(r1, c1 + 1, r2 + 1)));
        return memo[r1][c1][r2] = next + grid[r1][c1] + (r1 == r2 ? 0 : grid[r2][c2]);
    }
}
''',
trace=r'''
function run(g) {
  const n = g.length, memo = new Map(); let hits = 0; A.step('best(r1, c1, r2) asks how much two walkers can still collect.', A.grid('grid', g));
  const f = (a, b, c) => { const d = a + b - c; if (a === n || b === n || c === n || d === n || g[a][b] < 0 || g[c][d] < 0) return -99; if (a === n - 1 && b === n - 1) return g[a][b]; const k = `${a},${b},${c}`; if (memo.has(k)) { hits++; return memo.get(k); } const v = Math.max(f(a + 1, b, c + 1), f(a, b + 1, c), f(a + 1, b, c), f(a, b + 1, c + 1)) + g[a][b] + (a === c ? 0 : g[c][d]); memo.set(k, v); A.step(`Walkers at (${a},${b}) and (${c},${d}): ${v < -50 ? 'no way through' : `${v} still to collect`}. Remember it.`, A.grid('grid', g, { hl: { [`${a},${b}`]: 'cur', [`${c},${d}`]: a === c ? 'cur' : 'alt' } }), A.vars({ states: memo.size, 'cache hits': hits })); return v; };
  const r = Math.max(0, f(0, 0, 0)); A.step(`Result: ${r} cherries.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[0, 1, -1], [1, 0, -1], [1, 1, 1]]));
''',
)],
spec=r'''
An `n x n` grid holds `1` (cherry), `0` (empty) or `-1` (thorn). Walk from the top-left to the bottom-right moving right or down, then back moving left or up,
picking up cherries (each only once) and avoiding thorns. Return the most cherries, or `0` if there is no way through.

**Example**
```
[[0,1,-1],[1,0,-1],[1,1,1]]  → 5
[[1,1,-1],[1,-1,1],[-1,1,1]] → 0
```

**Constraints**
* `1 <= n <= 50`, both corners are free of thorns
''',
approach=r'''
**Two walkers.** The way back, reversed, is another way there. So send two walkers from the start at the same time. After `t` steps they stand on the same
diagonal, so rows `r1` and `r2` describe the state (`c = t - r`). They share a cell only if `r1 == r2`; then count its cherry once. Each state comes from four
earlier ones: each walker came from above or from the left.

* Time: **O(n³)** — 2n diagonals times n² pairs of rows.
* Space: **O(n²)** — one table per diagonal.
''',
tc="exp", sc="n2",
java=r'''
public class CherryPickup {

    public int cherryPickup(int[][] grid) {
        int n = grid.length, none = -1_000_000;
        int[][] dp = new int[n][n];
        for (int[] row : dp) Arrays.fill(row, none);
        dp[0][0] = grid[0][0];
        for (int t = 1; t <= 2 * n - 2; t++) {
            int[][] next = new int[n][n];
            for (int[] row : next) Arrays.fill(row, none);
            for (int a = Math.max(0, t - n + 1); a <= Math.min(n - 1, t); a++) {
                for (int b = a; b <= Math.min(n - 1, t); b++) {
                    int ga = grid[a][t - a], gb = grid[b][t - b];
                    if (ga < 0 || gb < 0) continue;
                    int best = dp[a][b];
                    if (a > 0) best = Math.max(best, dp[a - 1][b]);
                    if (b > a) best = Math.max(best, dp[a][b - 1]);
                    if (a > 0) best = Math.max(best, dp[a - 1][b - 1]);
                    next[a][b] = best + (a == b ? ga : ga + gb);
                }
            }
            dp = next;
        }
        return Math.max(0, dp[n - 1][n - 1]);
    }
}
''',
test=r'''
class CherryPickupTest {

    private final CherryPickup solution = new CherryPickup();

    @Test
    void examples() {
        assertEquals(5, solution.cherryPickup(new int[][]{{0, 1, -1}, {1, 0, -1}, {1, 1, 1}}));
        assertEquals(0, solution.cherryPickup(new int[][]{{1, 1, -1}, {1, -1, 1}, {-1, 1, 1}}));
        assertEquals(1, solution.cherryPickup(new int[][]{{1}}));
        assertEquals(15, solution.cherryPickup(new int[][]{{1, 1, 1, 1, 0, 0, 0}, {0, 0, 0, 1, 0, 0, 0}, {0, 0, 0, 1, 0, 0, 1}, {1, 0, 0, 1, 0, 0, 0}, {0, 0, 0, 1, 0, 0, 0}, {0, 0, 0, 1, 0, 0, 0}, {0, 0, 0, 1, 1, 1, 1}}));
    }
}
''',
trace=r'''
function run(g) {
  const n = g.length, N = -99; let dp = [[...Array(n)].map((_, i) => i ? N : g[0][0]), ...Array.from({ length: n - 1 }, () => new Array(n).fill(N))]; const s = m => m.map(r => r.map(v => v < -50 ? '✗' : v));
  A.step('Send two walkers from the start together. Both only move right or down.', A.grid('grid', g, { hl: { '0,0': 'cur' } }), A.grid('dp[row 1][row 2]', s(dp)));
  for (let t = 1; t <= 2 * n - 2; t++) { const nx = Array.from({ length: n }, () => new Array(n).fill(N)), hl = {}; for (let a = Math.max(0, t - n + 1); a <= Math.min(n - 1, t); a++) { hl[`${a},${t - a}`] = g[a][t - a] < 0 ? 'bad' : 'cur'; for (let b = a; b <= Math.min(n - 1, t); b++) { const x = g[a][t - a], y = g[b][t - b]; if (x < 0 || y < 0) continue; nx[a][b] = Math.max(dp[a][b], a ? dp[a - 1][b] : N, b > a ? dp[a][b - 1] : N, a ? dp[a - 1][b - 1] : N) + (a === b ? x : x + y); } } dp = nx; A.step(`Step ${t}: both walkers are on this diagonal. Each pair of rows keeps its best haul.`, A.grid('grid', g, { hl }), A.grid('dp[row 1][row 2]', s(dp))); }
  const r = Math.max(0, dp[n - 1][n - 1]); A.step(r ? `Both arrive with ${r} cherries in total.` : 'Thorns block every way through.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[0, 1, -1], [1, 0, -1], [1, 1, 1]]));
A.scenario('Blocked', '3 × 3', () => run([[1, 1, -1], [1, -1, 1], [-1, 1, 1]]));
'''),

P(num=126, slug="word-ladder-ii", title="Word Ladder II", diff="Hard", topic="Graph BFS", cls="WordLadderII",
idea="BFS records how far each word is from the start; walk back from the end through words exactly one step closer.",
vname="BFS distances, then backtrack",
variants=[dict(
name="BFS over whole paths",
idea="Keep complete paths in the queue; the first level that reaches the end word holds all answers.",
approach=r'''
**Queue of paths.** Extend every path of the current level by each unused neighbour. Words are removed only after a level is finished, so several paths may share a
word on the same level. Stop after the level in which `endWord` appears.

* Time: **O(P · N · L)** — `P` partial paths may be exponential in the worst case.
* Space: **O(P · N)** — all partial paths are stored.
''',
tc="exp", sc="exp",
java=r'''
public class WordLadderII {

    public List<List<String>> findLadders(String beginWord, String endWord, List<String> wordList) {
        List<String> unused = new ArrayList<>(wordList);
        unused.remove(beginWord);
        List<List<String>> level = List.of(List.of(beginWord)), ladders = new ArrayList<>();
        while (!level.isEmpty() && ladders.isEmpty()) {
            List<List<String>> next = new ArrayList<>();
            MyHashSet<String> used = new MyHashSet<>();
            for (List<String> path : level) {
                for (String w : unused) {
                    if (!oneApart(path.getLast(), w)) continue;
                    List<String> longer = new ArrayList<>(path);
                    longer.add(w);
                    used.add(w);
                    next.add(longer);
                    if (w.equals(endWord)) ladders.add(longer);
                }
            }
            unused.removeIf(used::contains);
            level = next;
        }
        return ladders;
    }

    private boolean oneApart(String a, String b) {
        int diff = 0;
        for (int i = 0; i < a.length(); i++) if (a.charAt(i) != b.charAt(i)) diff++;
        return diff == 1;
    }
}
''',
trace=r'''
const near = (a, b) => [...a].filter((c, i) => c !== b[i]).length === 1;
function run(s, e, list) {
  let un = list.filter(w => w !== s), L = [[s]], ans = []; A.step('Keep whole paths and extend all of them by one word per level.', A.arr('unused words', un, { noIdx: true }), A.grid('paths', L));
  while (L.length && !ans.length) { const nx = []; for (const p of L) for (const w of un) if (near(p.at(-1), w)) nx.push([...p, w]); const used = new Set(nx.map(p => p.at(-1))); un = un.filter(w => !used.has(w)); ans = nx.filter(p => p.at(-1) === e); A.step(nx.length ? `${nx.length} path${nx.length === 1 ? '' : 's'} now. Remove ${[...used].join(', ')} from the unused words.` : 'No path can be extended.', A.arr('unused words', un, { noIdx: true }), A.grid('paths', nx.length ? nx : [['none']])); L = nx; }
  A.step(`${ans.length} shortest sequence${ans.length === 1 ? '' : 's'} to "${e}".`, A.grid('Result', ans.length ? ans : [['none']]));
}
A.scenario('Two ladders', 'hit → cog', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']));
''',
)],
spec=r'''
Return **all** shortest transformation sequences from `beginWord` to `endWord`, changing one letter at a time, where every word after the first must be in `wordList`.

**Example**
```
hit → cog, [hot,dot,dog,lot,log,cog] → [[hit,hot,dot,dog,cog],[hit,hot,lot,log,cog]]
hit → cog, [hot,dot,dog,lot,log]     → []
```

**Constraints**
* word length up to `5`, up to `500` distinct words
''',
approach=r'''
**Layers first, paths second.** A BFS from `beginWord` stores the distance of every reachable word. Then a depth-first search starts at `endWord` and only steps to
neighbours whose distance is exactly one less, so every completed path is a shortest one and no dead ends are explored.

* Time: **O(N · L · 26 + P)** — `N` words of length `L`, plus the size `P` of the output.
* Space: **O(N · L)** — distances and the current path.
''',
tc="exp", sc="n",
java=r'''
public class WordLadderII {

    public List<List<String>> findLadders(String beginWord, String endWord, List<String> wordList) {
        MyHashSet<String> words = new MyHashSet<>();
        for (String w : wordList) words.add(w);
        List<List<String>> ladders = new ArrayList<>();
        if (!words.contains(endWord)) return ladders;
        words.add(beginWord);
        MyHashMap<String, Integer> dist = new MyHashMap<>();
        dist.put(beginWord, 0);
        Deque<String> queue = new ArrayDeque<>(List.of(beginWord));
        while (!queue.isEmpty() && !dist.containsKey(endWord)) {
            String w = queue.poll();
            for (String next : neighbours(w, words)) if (dist.putIfAbsent(next, dist.get(w) + 1) == null) queue.add(next);
        }
        if (dist.containsKey(endWord)) walkBack(endWord, dist, words, new LinkedList<>(List.of(endWord)), ladders);
        return ladders;
    }

    private void walkBack(String word, MyHashMap<String, Integer> dist, MyHashSet<String> words, LinkedList<String> path, List<List<String>> out) {
        int d = dist.get(word);
        if (d == 0) {
            out.add(new ArrayList<>(path));
            return;
        }
        for (String prev : neighbours(word, words)) {
            if (dist.getOrDefault(prev, -1) != d - 1) continue;
            path.addFirst(prev);
            walkBack(prev, dist, words, path, out);
            path.removeFirst();
        }
    }

    private List<String> neighbours(String word, MyHashSet<String> words) {
        List<String> out = new ArrayList<>();
        char[] c = word.toCharArray();
        for (int i = 0; i < c.length; i++) {
            char old = c[i];
            for (char x = 'a'; x <= 'z'; x++) {
                if (x == old) continue;
                c[i] = x;
                String s = new String(c);
                if (words.contains(s)) out.add(s);
            }
            c[i] = old;
        }
        return out;
    }
}
''',
test=r'''
class WordLadderIITest {

    private final WordLadderII solution = new WordLadderII();

    @Test
    void examples() {
        assertEquals(Set.of(List.of("hit", "hot", "dot", "dog", "cog"), List.of("hit", "hot", "lot", "log", "cog")),
                Set.copyOf(solution.findLadders("hit", "cog", List.of("hot", "dot", "dog", "lot", "log", "cog"))));
        assertEquals(List.of(), solution.findLadders("hit", "cog", List.of("hot", "dot", "dog", "lot", "log")));
        assertEquals(List.of(List.of("a", "c")), solution.findLadders("a", "c", List.of("a", "b", "c")));
    }
}
''',
trace=r'''
const near = (a, b) => [...a].filter((c, i) => c !== b[i]).length === 1;
function run(s, e, list) {
  const W = [...new Set([s, ...list])], nodes = W.map(w => ({ id: w })), ed = []; W.forEach((a, i) => W.slice(i + 1).forEach(b => near(a, b) && ed.push([a, b])));
  A.step('Words that differ in one letter are neighbours.', A.graph('words', nodes, ed, { hl: { [s]: 'cur', [e]: 'alt' } }));
  if (!list.includes(e)) { A.step(`"${e}" is not in the list.`, A.graph('words', nodes, ed)); A.step('No sequence is possible.', A.text('Result', '[]', 'bad')); return; }
  const d = new Map([[s, 0]]); let L = [s];
  while (L.length && !d.has(e)) { const nx = []; for (const w of L) for (const x of W) if (near(w, x) && !d.has(x)) { d.set(x, d.get(w) + 1); nx.push(x); } A.step(`Distance ${d.get(nx[0]) ?? '–'}: ${nx.join(', ') || 'nothing new'}.`, A.graph('words', nodes, ed, { hl: Object.fromEntries([...d.keys()].map(w => [w, nx.includes(w) ? 'cur' : 'sel'])) }), A.map('distance', d)); L = nx; }
  const out = []; (function back(w, p) { if (!d.get(w)) { out.push(p); A.step(`Walking back to the start gives ${p.join(' → ')}.`, A.graph('words', nodes, ed, { hl: Object.fromEntries(p.map(x => [x, 'ok'])) }), A.arr('found', out.map(x => x.join(' ')), { noIdx: true })); return; } for (const x of W) if (near(w, x) && d.get(x) === d.get(w) - 1) back(x, [x, ...p]); })(e, [e]);
  A.step(`${out.length} shortest sequence${out.length === 1 ? '' : 's'}.`, A.grid('Result', out));
}
A.scenario('Two ladders', 'hit → cog', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']));
A.scenario('End word missing', 'hit → cog', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log']));
'''),

P(num=1048, slug="longest-string-chain", title="Longest String Chain", diff="Medium", topic="Hash Map", cls="LongestStringChain",
idea="Process words from short to long; removing each letter in turn finds every possible predecessor by lookup.",
vname="DP with a hash map of words",
variants=[dict(
name="Compare every pair of words",
idea="Sort by length and check for each pair with two pointers whether one is the other plus a letter.",
approach=r'''
**Pairwise DP.** `dp[i] = 1 + max(dp[j])` over earlier words `j` that are one letter shorter and a subsequence of word `i`.

* Time: **O(n² · L)** — a two-pointer check per pair.
* Space: **O(n)** — one value per word.
''',
tc="n2", sc="n",
java=r'''
public class LongestStringChain {

    public int longestStrChain(String[] words) {
        String[] w = words.clone();
        Arrays.sort(w, Comparator.comparingInt(String::length));
        int[] dp = new int[w.length];
        int best = 0;
        for (int i = 0; i < w.length; i++) {
            for (int j = 0; j < i; j++) if (dp[j] > dp[i] && precedes(w[j], w[i])) dp[i] = dp[j];
            best = Math.max(best, ++dp[i]);
        }
        return best;
    }

    private boolean precedes(String a, String b) {
        if (a.length() + 1 != b.length()) return false;
        int i = 0;
        for (int j = 0; j < b.length() && i < a.length(); j++) if (a.charAt(i) == b.charAt(j)) i++;
        return i == a.length();
    }
}
''',
trace=r'''
function run(words) {
  const w = words.slice().sort((a, b) => a.length - b.length), dp = [], pre = (a, b) => { if (a.length + 1 !== b.length) return false; let i = 0; for (const c of b) if (c === a[i]) i++; return i === a.length; };
  A.step('Sort by length and compare each word with all shorter ones.', A.arr('words', w));
  w.forEach((s, i) => { const p = w.map((_, j) => j).filter(j => j < i && pre(w[j], s)); dp.push(1 + Math.max(0, ...p.map(j => dp[j]))); A.step(`"${s}" ${p.length ? `can follow ${p.map(j => `"${w[j]}"`).join(', ')}` : 'has no predecessor'}: chain ${dp[i]}.`, A.arr('words', w, { hl: { ...Object.fromEntries(p.map(j => [j, 'sel'])), [i]: 'cur' } }), A.arr('dp', dp, { hl: { [i]: 'ok' } })); });
  A.step(`Longest chain: ${Math.max(...dp)}.`, A.text('Result', Math.max(...dp), 'ok'));
}
A.scenario('LeetCode example', '6 words', () => run(['a', 'b', 'ba', 'bca', 'bda', 'bdca']));
''',
)],
spec=r'''
`wordA` is a predecessor of `wordB` if inserting exactly one letter somewhere in `wordA` gives `wordB`. Return the length of the longest chain of words in
which each is a predecessor of the next.

**Example**
```
["a","b","ba","bca","bda","bdca"]      → 4   (a, ba, bda, bdca)
["xbc","pcxbcf","xb","cxbc","pcxbc"]   → 5
["abcd","dbqca"]                       → 1
```

**Constraints**
* up to `1000` words of length up to `16`
''',
approach=r'''
**Delete instead of insert.** Sort by length. For each word, delete each letter once and look the result up in a map from word to its longest chain. The chain for
this word is one more than the best found.

* Time: **O(n log n + n · L²)** — `L` deletions per word, each building a string of length `L`.
* Space: **O(n · L)** — the map.
''',
tc="nlogn", sc="n",
java=r'''
public class LongestStringChain {

    public int longestStrChain(String[] words) {
        String[] w = words.clone();
        Arrays.sort(w, Comparator.comparingInt(String::length));
        MyHashMap<String, Integer> chain = new MyHashMap<>();
        int best = 0;
        for (String s : w) {
            int len = 1;
            for (int i = 0; i < s.length(); i++)
                len = Math.max(len, chain.getOrDefault(s.substring(0, i) + s.substring(i + 1), 0) + 1);
            chain.put(s, len);
            best = Math.max(best, len);
        }
        return best;
    }
}
''',
test=r'''
class LongestStringChainTest {

    private final LongestStringChain solution = new LongestStringChain();

    @Test
    void examples() {
        assertEquals(4, solution.longestStrChain(new String[]{"a","b","ba","bca","bda","bdca"}));
        assertEquals(5, solution.longestStrChain(new String[]{"xbc","pcxbcf","xb","cxbc","pcxbc"}));
        assertEquals(1, solution.longestStrChain(new String[]{"abcd","dbqca"}));
    }
}
''',
trace=r'''
function run(words) {
  const w = words.slice().sort((a, b) => a.length - b.length), m = new Map(); let best = 0; A.step('Sort by length, so predecessors come first.', A.arr('words', w));
  w.forEach((s, i) => { let len = 1, from = ''; const del = [...s].map((_, k) => s.slice(0, k) + s.slice(k + 1)); del.forEach(x => { if ((m.get(x) || 0) + 1 > len) { len = m.get(x) + 1; from = x; } }); m.set(s, len); best = Math.max(best, len); A.step(`"${s}": deleting one letter gives ${del.map(x => `"${x}"`).join(', ')}. ${from ? `"${from}" continues a chain, now ${len} long.` : 'None is known, so it starts a chain.'}`, A.arr('words', w, { hl: { [i]: 'cur', ...(from ? { [w.indexOf(from)]: 'ok' } : {}) } }), A.hashTable('longest chain ending at word', m, { hl: s })); });
  A.step(`Longest chain: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('LeetCode example', '6 words', () => run(['a', 'b', 'ba', 'bca', 'bda', 'bdca']));
A.scenario('All five link up', '5 words', () => run(['xbc', 'pcxbcf', 'xb', 'cxbc', 'pcxbc']));
'''),
]
