PROBLEMS = [
P(num=1394, slug="find-lucky-integer-in-an-array", title="Find Lucky Integer in an Array", diff="Easy", topic="Counting", cls="LuckyInteger",
idea="Compare each value with its own counter, starting with the largest.",
vname="Count, then search from the top",
variants=[dict(
name="Sort and measure groups",
idea="Equal values stand together; the first lucky group from the right wins.",
approach=r'''
**Runs in a sorted array.** Go from the right and measure the length of each group of equal values.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
''',
tc="nlogn", sc="n",
java=r'''
public class LuckyInteger {

    public int findLucky(int[] arr) {
        int[] a = arr.clone();
        Arrays.sort(a);
        for (int end = a.length - 1; end >= 0; ) {
            int start = end;
            while (start >= 0 && a[start] == a[end]) start--;
            if (end - start == a[end]) return a[end];
            end = start;
        }
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  A.step('The numbers in the given order.', A.arr('arr', a)); a = a.slice().sort((x, y) => x - y); A.step('Sort them.', A.arr('sorted', a)); for (let e = a.length - 1; e >= 0;) { let s = e; while (s >= 0 && a[s] === a[e]) s--; const o = e - s === a[e]; A.step(`Group of ${a[e]}: length ${e - s}${o ? ', lucky' : ''}.`, A.arr('sorted', a, { range: [s + 1, e], hl: Object.fromEntries([...Array(e - s).keys()].map(k => [e - k, o ? 'ok' : 'bad'])) })); if (o) { A.step(`Largest lucky integer: ${a[e]}.`, A.text('Result', a[e], 'ok')); return; } e = s; } A.step('There is no lucky integer.', A.text('Result', -1, 'bad'));
}
A.scenario('Larger groups fail', '[4,2,3,2,4]', () => run([4, 2, 3, 2, 4]));
''',
)],
spec=r'''
An integer is lucky if it occurs exactly as often as its value. Return the largest lucky integer in `arr`, or -1.

**Example**
```
[2,2,3,4]     → 2
[1,2,2,3,3,3] → 3
[2,2,2,3,3]   → -1
```

**Constraints**
* `1 <= arr.length <= 500`, `1 <= arr[i] <= 500`
''',
approach=r'''
**Counters.** A value larger than `n` can never be lucky, so `n + 1` counters are enough. Go from the largest index down; the first one with `count[v] == v` is the answer.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class LuckyInteger {

    public int findLucky(int[] arr) {
        int[] count = new int[arr.length + 1];
        for (int x : arr) if (x <= arr.length) count[x]++;
        for (int v = arr.length; v > 0; v--) if (count[v] == v) return v;
        return -1;
    }
}
''',
test=r'''
class LuckyIntegerTest {

    private final LuckyInteger solution = new LuckyInteger();

    @Test
    void examples() {
        assertEquals(2, solution.findLucky(new int[]{2, 2, 3, 4}));
        assertEquals(3, solution.findLucky(new int[]{1, 2, 2, 3, 3, 3}));
        assertEquals(-1, solution.findLucky(new int[]{2, 2, 2, 3, 3}));
        assertEquals(-1, solution.findLucky(new int[]{500}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, c = new Array(n + 1).fill(0); A.step('One counter for each value up to n.', A.arr('arr', a), A.arr('count', c)); a.forEach((x, i) => { if (x <= n) c[x]++; A.step(x <= n ? `Count ${x}.` : `${x} is larger than ${n} and cannot be lucky.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('count', c, { hl: { [x]: 'cur' } })); }); for (let v = n; v > 0; v--) { const o = c[v] === v; A.step(`${v} occurs ${c[v]} time${c[v] === 1 ? '' : 's'}${o ? ': lucky' : ''}.`, A.arr('count', c, { hl: { [v]: o ? 'ok' : 'bad' } })); if (o) { A.step(`Largest lucky integer: ${v}.`, A.text('Result', v, 'ok')); return; } } A.step('There is no lucky integer.', A.text('Result', -1, 'bad'));
}
A.scenario('Two lucky integers', '[1,2,2,3,3,3]', () => run([1, 2, 2, 3, 3, 3]));
A.scenario('None', '[2,2,2,3,3]', () => run([2, 2, 2, 3, 3]));
'''),

P(num=834, slug="sum-of-distances-in-tree", title="Sum of Distances in Tree", diff="Hard", topic="Tree", cls="SumOfDistances",
idea="Stepping from a parent to its child brings the child's subtree closer and everything else further away.",
vname="Move the root",
variants=[dict(
name="Search from every node",
idea="Run a breadth-first search from each node and add up the levels.",
approach=r'''
**Direct solution.** One search gives all distances from its start.

* Time: **O(n²)** — `n` searches.
* Space: **O(n)** — adjacency lists, queue and distances.
''',
tc="n2", sc="n",
java=r'''
public class SumOfDistances {

    public int[] sumOfDistancesInTree(int n, int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] answer = new int[n];
        for (int start = 0; start < n; start++) {
            int[] distance = new int[n];
            Arrays.fill(distance, -1);
            distance[start] = 0;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            while (!queue.isEmpty()) {
                int node = queue.poll();
                answer[start] += distance[node];
                for (int to : next.get(node)) {
                    if (distance[to] >= 0) continue;
                    distance[to] = distance[node] + 1;
                    queue.add(to);
                }
            }
        }
        return answer;
    }
}
''',
trace=r'''
function run(n, E, P) {
  const X = P.map((_, i) => E.filter(e => e.includes(i)).map(e => (e[0] === i ? e[1] : e[0]))), r = new Array(n).fill(''); A.step('Search from every node.', A.graph('tree', P.map(([x, y], i) => ({ id: i, label: i, x, y })), E)); for (let s = 0; s < n; s++) { const d = new Array(n).fill(-1), q = [s]; d[s] = 0; for (const v of q) for (const w of X[v]) if (d[w] < 0) { d[w] = d[v] + 1; q.push(w); } r[s] = d.reduce((a, b) => a + b); A.step(`From ${s}: ${d.filter((_, i) => i !== s).join(' + ')} = ${r[s]}.`, A.graph('tree with distances', P.map(([x, y], i) => ({ id: i, label: `${i}: ${d[i]}`, x, y })), E, { hl: { [s]: 'cur' } }), A.arr('sum of distances', r, { hl: { [s]: 'ok' } })); } A.step('All sums are known.', A.arr('Result', r));
}
A.scenario('Six nodes', 'two levels', () => run(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]], [[150, 30], [70, 110], [230, 110], [150, 200], [230, 200], [310, 200]]));
''',
)],
spec=r'''
A tree has `n` nodes. Return for every node the sum of its distances to all others.

**Example**
```
n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]] → [8,12,6,10,10,10]
```

**Constraints**
* `1 <= n <= 3 * 10^4`
''',
approach=r'''
**Two passes.** Find an order in which parents come before children. Backwards, compute the size of each subtree and the sum of distances for the root. Forwards: from the parent to a child with subtree size `s`, `s` nodes get closer by 1 and `n - s` further away, so `answer[child] = answer[parent] + n - 2 · s`.

* Time: **O(n)** — one search and two passes.
* Space: **O(n)** — adjacency lists and arrays.
''',
tc="n", sc="n",
java=r'''
public class SumOfDistances {

    public int[] sumOfDistancesInTree(int n, int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] parent = new int[n], order = new int[n], size = new int[n], answer = new int[n];
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; i++) {
            for (int child : next.get(order[i])) {
                if (child == parent[order[i]]) continue;
                parent[child] = order[i];
                order[found++] = child;
            }
        }
        Arrays.fill(size, 1);
        for (int i = n - 1; i > 0; i--) {
            size[parent[order[i]]] += size[order[i]];
            answer[0] += size[order[i]]; // each node of this subtree uses the edge to the parent
        }
        for (int i = 1; i < n; i++) answer[order[i]] = answer[parent[order[i]]] + n - 2 * size[order[i]];
        return answer;
    }
}
''',
test=r'''
class SumOfDistancesTest {

    private final SumOfDistances solution = new SumOfDistances();

    @Test
    void examples() {
        assertArrayEquals(new int[]{8, 12, 6, 10, 10, 10}, solution.sumOfDistancesInTree(6, new int[][]{{0, 1}, {0, 2}, {2, 3}, {2, 4}, {2, 5}}));
        assertArrayEquals(new int[]{0}, solution.sumOfDistancesInTree(1, new int[][]{}));
        assertArrayEquals(new int[]{1, 1}, solution.sumOfDistancesInTree(2, new int[][]{{1, 0}}));
        assertArrayEquals(new int[]{4, 4, 6, 6}, solution.sumOfDistancesInTree(4, new int[][]{{0, 1}, {1, 2}, {0, 3}}));
    }
}
''',
trace=r'''
function run(n, E, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: i, x, y })), X = N.map((_, i) => E.filter(e => e.includes(i)).map(e => (e[0] === i ? e[1] : e[0]))), p = [-1], o = [0]; for (let i = 0; i < n; i++) for (const c of X[o[i]]) if (c !== p[o[i]]) { p[c] = o[i]; o.push(c); } const s = new Array(n).fill(1), r = new Array(n).fill(''); const V = h => [A.graph('tree with root 0', N, E, { hl: h }), A.arr('subtree size', s), A.arr('sum of distances', r)]; A.step('Order the nodes from the root down.', V({ 0: 'cur' }), A.arr('order', o, { noIdx: true })); r[0] = 0; for (let i = n - 1; i > 0; i--) { s[p[o[i]]] += s[o[i]]; r[0] += s[o[i]]; A.step(`Node ${o[i]}: ${s[o[i]]} node${s[o[i]] > 1 ? 's use' : ' uses'} the edge to ${p[o[i]]} on the way from the root.`, V({ [o[i]]: 'cur', [p[o[i]]]: 'alt' })); } for (let i = 1; i < n; i++) { const c = o[i], q = p[c]; r[c] = r[q] + n - 2 * s[c]; A.step(`From ${q} to ${c}: ${s[c]} closer, ${n - s[c]} further away: ${r[q]} + ${n - s[c]} − ${s[c]} = ${r[c]}.`, V({ [c]: 'ok', [q]: 'alt' })); } A.step('All sums are known.', A.arr('Result', r));
}
A.scenario('Six nodes', 'two levels', () => run(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]], [[150, 30], [70, 110], [230, 110], [150, 200], [230, 200], [310, 200]]));
A.scenario('Path', 'four nodes', () => run(4, [[0, 1], [1, 2], [2, 3]], [[40, 110], [140, 110], [240, 110], [340, 110]]));
'''),

P(num=1976, slug="number-of-ways-to-arrive-at-destination", title="Number of Ways to Arrive at Destination", diff="Medium", topic="Shortest Path", cls="CountShortestPaths",
idea="When a node is reached equally fast in another way, add the number of ways.",
vname="Dijkstra with counters",
variants=[dict(
name="Floyd-Warshall with counters",
idea="Allow one intermediate node after another and combine the ways.",
approach=r'''
**All pairs.** For each intermediate node `k`, a pair `(i, j)` can use the ways from `i` to `k` times the ways from `k` to `j`. A shorter time replaces the counter, an equal one adds to it. Every shortest path is counted once, namely when its largest inner node is `k`.

* Time: **O(n³)** — three nested loops; 8 million steps for 200 nodes.
* Space: **O(n²)** — two tables.
''',
tc="n3", sc="n2",
java=r'''
public class CountShortestPaths {

    public int countPaths(int n, int[][] roads) {
        long far = Long.MAX_VALUE / 4;
        long[][] time = new long[n][n], ways = new long[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(time[i], far);
            time[i][i] = 0;
            ways[i][i] = 1;
        }
        for (int[] r : roads) {
            time[r[0]][r[1]] = time[r[1]][r[0]] = r[2];
            ways[r[0]][r[1]] = ways[r[1]][r[0]] = 1;
        }
        for (int k = 0; k < n; k++) {
            for (int i = 0; i < n; i++) {
                for (int j = 0; j < n; j++) {
                    if (i == k || j == k || time[i][k] + time[k][j] >= far) continue;
                    long t = time[i][k] + time[k][j], w = ways[i][k] * ways[k][j] % 1_000_000_007;
                    if (t < time[i][j]) {
                        time[i][j] = t;
                        ways[i][j] = w;
                    } else if (t == time[i][j]) ways[i][j] = (ways[i][j] + w) % 1_000_000_007;
                }
            }
        }
        return (int) ways[0][n - 1];
    }
}
''',
trace=r'''
function run(n, R, P) {
  const T = [...Array(n)].map((_, i) => [...Array(n)].map((_, j) => (i === j ? 0 : Infinity))), W = T.map((r, i) => r.map((_, j) => +(i === j))); R.forEach(([a, b, t]) => { T[a][b] = T[b][a] = t; W[a][b] = W[b][a] = 1; }); const V = (k, h) => [A.graph('roads with times', P.map(([x, y], i) => ({ id: i, label: i, x, y })), R, { hl: { [k]: 'cur' } }), A.grid('time', T.map(r => r.map(x => (x === Infinity ? '' : x))), { hl: h }), A.grid('ways', W, { hl: h })]; A.step('Start with the direct roads.', V(-1, {})); for (let k = 0; k < n; k++) { const h = {}; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { if (i === k || j === k || T[i][k] + T[k][j] === Infinity) continue; const t = T[i][k] + T[k][j], w = W[i][k] * W[k][j]; if (t < T[i][j]) { T[i][j] = t; W[i][j] = w; h[`${i},${j}`] = 'cur'; } else if (t === T[i][j] && i !== j) { W[i][j] += w; h[`${i},${j}`] = 'ok'; } } A.step(`Allow ways through ${k}: ${Object.keys(h).length} entries change.`, V(k, h)); } A.step(`${W[0][n - 1]} ways from 0 to ${n - 1}.`, A.text('Result', W[0][n - 1], 'ok'));
}
A.scenario('Two equal ways', '4 intersections', () => run(4, [[0, 1, 2], [0, 2, 3], [1, 3, 4], [2, 3, 3], [1, 2, 2]], [[40, 120], [190, 40], [190, 200], [340, 120]]));
''',
)],
spec=r'''
`roads[i] = [u, v, time]` are roads in both directions between `n` intersections. Return in how many ways one can travel from 0 to `n - 1` in the shortest possible time, modulo `10^9 + 7`.

**Example**
```
n = 7, roads = [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],[3,5,1],[6,5,1],[2,5,1],[0,4,5],[4,6,2]] → 4
n = 2, roads = [[1,0,10]] → 1
```

**Constraints**
* `1 <= n <= 200`, times up to `10^9`
''',
approach=r'''
**Count along the way.** Dijkstra finishes the nodes in the order of their distance. For each edge: a shorter time replaces both time and number of ways; an equal time adds the ways of the current node. All times are positive, so the counter of a node is final when it is taken from the heap.

* Time: **O(e log e)** — heap operations for `e` roads.
* Space: **O(n + e)** — adjacency lists and heap.
''',
tc="nlogn", sc="n",
java=r'''
public class CountShortestPaths {

    public int countPaths(int n, int[][] roads) {
        List<List<int[]>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] r : roads) {
            next.get(r[0]).add(new int[]{r[1], r[2]});
            next.get(r[1]).add(new int[]{r[0], r[2]});
        }
        long[] time = new long[n];
        int[] ways = new int[n];
        Arrays.fill(time, Long.MAX_VALUE);
        time[0] = 0;
        ways[0] = 1;
        PriorityQueue<long[]> queue = new PriorityQueue<>(Comparator.comparingLong(a -> a[0]));
        queue.add(new long[]{0, 0});
        while (!queue.isEmpty()) {
            long[] p = queue.poll();
            int node = (int) p[1];
            if (p[0] > time[node]) continue;
            for (int[] e : next.get(node)) {
                long t = p[0] + e[1];
                if (t < time[e[0]]) {
                    time[e[0]] = t;
                    ways[e[0]] = ways[node];
                    queue.add(new long[]{t, e[0]});
                } else if (t == time[e[0]]) ways[e[0]] = (ways[e[0]] + ways[node]) % 1_000_000_007;
            }
        }
        return ways[n - 1];
    }
}
''',
test=r'''
class CountShortestPathsTest {

    private final CountShortestPaths solution = new CountShortestPaths();

    @Test
    void examples() {
        assertEquals(4, solution.countPaths(7, new int[][]{{0, 6, 7}, {0, 1, 2}, {1, 2, 3}, {1, 3, 3}, {6, 3, 3}, {3, 5, 1}, {6, 5, 1}, {2, 5, 1}, {0, 4, 5}, {4, 6, 2}}));
        assertEquals(1, solution.countPaths(2, new int[][]{{1, 0, 10}}));
        assertEquals(1, solution.countPaths(1, new int[][]{}));
        assertEquals(2, solution.countPaths(4, new int[][]{{0, 1, 1000000000}, {0, 2, 1000000000}, {1, 3, 1000000000}, {2, 3, 1000000000}}));
    }
}
''',
trace=r'''
function run(n, R, P) {
  const D = new Array(n).fill(Infinity), W = new Array(n).fill(0), F = {}, N = P.map(([x, y], i) => ({ id: i, label: i, x, y })), E = R.map(r => [r[0], r[1], r[2]]); D[0] = 0; W[0] = 1; const V = h => [A.graph('roads with times', N, E, { hl: { ...F, ...h } }), A.arr('shortest time', D.map(x => (x === Infinity ? '' : x))), A.arr('ways', W)]; A.step('Start at 0 with one way.', V({ 0: 'cur' })); for (;;) { let u = -1; for (let i = 0; i < n; i++) if (!F[i] && D[i] < Infinity && (u < 0 || D[i] < D[u])) u = i; if (u < 0) break; F[u] = 'sel'; const t = [], h = { [u]: 'cur' }; for (const [a, b, w] of R) { if (a !== u && b !== u) continue; const v = a === u ? b : a, x = D[u] + w; if (x < D[v]) { D[v] = x; W[v] = W[u]; t.push(`${v} in ${x} with ${W[u]} way${W[u] > 1 ? 's' : ''}`); h[v] = 'alt'; } else if (x === D[v]) { W[v] += W[u]; t.push(`${v} equally fast, add ${W[u]}`); h[v] = 'ok'; } } A.step(`Finish ${u} (time ${D[u]}): ${t.join('; ') || 'nothing improves'}.`, V(h)); } A.step(`${W[n - 1]} way${W[n - 1] === 1 ? '' : 's'} with time ${D[n - 1]}.`, A.text('Result', W[n - 1], 'ok'));
}
A.scenario('Seven intersections', '10 roads', () => run(7, [[0, 6, 7], [0, 1, 2], [1, 2, 3], [1, 3, 3], [6, 3, 3], [3, 5, 1], [6, 5, 1], [2, 5, 1], [0, 4, 5], [4, 6, 2]], [[30, 120], [120, 40], [210, 30], [230, 110], [120, 215], [320, 70], [320, 180]]));
A.scenario('Two equal ways', '4 intersections', () => run(4, [[0, 1, 2], [0, 2, 3], [1, 3, 4], [2, 3, 3], [1, 2, 2]], [[40, 120], [190, 40], [190, 200], [340, 120]]));
'''),

P(num=2303, slug="calculate-amount-paid-in-taxes", title="Calculate Amount Paid in Taxes", diff="Easy", topic="Simulation", cls="CalculateTax",
idea="Each bracket taxes only the part of the income between its limits.",
vname="Bracket by bracket",
variants=[dict(
name="Changes of the rate",
idea="At each limit, only the difference between the new and the old rate is added for everything above it.",
approach=r'''
**Another view.** Tax the whole income with the first rate. At each limit, the income above it is taxed with the difference to the next rate, which may be negative. The sum is the same.

* Time: **O(b)** — `b` brackets.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CalculateTax {

    public double calculateTax(int[][] brackets, int income) {
        int tax = 0, limit = 0, rate = 0;
        for (int[] b : brackets) {
            tax += Math.max(0, income - limit) * (b[1] - rate);
            limit = b[0];
            rate = b[1];
        }
        return tax / 100.0;
    }
}
''',
trace=r'''
function run(B, x) {
  let t = 0, l = 0, r = 0; const L = B.map((b, i) => `from ${i ? B[i - 1][0] : 0}: ${b[1]}%`); A.step(`Income ${x}. Look only at the changes of the rate.`, A.arr('rates', L, { noIdx: true })); B.forEach(([u, p], i) => { const a = Math.max(0, x - l), d = p - r; t += a * d; A.step(`Above ${l}, the rate changes by ${d > 0 ? '+' : ''}${d}%: ${a} × ${d}% = ${(a * d / 100).toFixed(2)}.`, A.arr('rates', L, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ tax: (t / 100).toFixed(2) })); l = u; r = p; }); A.step(`Tax ${(t / 100).toFixed(2)}.`, A.text('Result', (t / 100).toFixed(2), 'ok'));
}
A.scenario('Three brackets', 'income 10', () => run([[3, 50], [7, 10], [12, 25]], 10));
''',
)],
spec=r'''
`brackets[i] = [upper, percent]`, sorted by upper limit: the income above the previous limit and up to `upper` is taxed with `percent`. Return the tax for `income`.

**Example**
```
[[3,50],[7,10],[12,25]], income = 10 → 2.65   (1.5 + 0.4 + 0.75)
[[1,0],[4,25],[5,50]], income = 2    → 0.25
```

**Constraints**
* up to `100` brackets, `income <= 1000`
''',
approach=r'''
**One pass.** In each bracket, `min(upper, income) - lower` is taxed. Stop when the income is used up. Adding whole numbers of percent and dividing at the end avoids rounding errors.

* Time: **O(b)** — `b` brackets.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CalculateTax {

    public double calculateTax(int[][] brackets, int income) {
        int tax = 0, lower = 0;
        for (int[] b : brackets) {
            if (income <= lower) break;
            tax += (Math.min(b[0], income) - lower) * b[1];
            lower = b[0];
        }
        return tax / 100.0;
    }
}
''',
test=r'''
class CalculateTaxTest {

    private final CalculateTax solution = new CalculateTax();

    @Test
    void examples() {
        assertEquals(2.65, solution.calculateTax(new int[][]{{3, 50}, {7, 10}, {12, 25}}, 10), 1e-5);
        assertEquals(0.25, solution.calculateTax(new int[][]{{1, 0}, {4, 25}, {5, 50}}, 2), 1e-5);
        assertEquals(0.0, solution.calculateTax(new int[][]{{2, 50}}, 0), 1e-5);
    }
}
''',
trace=r'''
function run(B, x) {
  let t = 0, l = 0; const L = B.map((b, i) => `${i ? B[i - 1][0] : 0}–${b[0]}: ${b[1]}%`); A.step(`Income ${x}.`, A.arr('brackets', L, { noIdx: true })); for (let i = 0; i < B.length; i++) { const [u, p] = B[i]; if (x <= l) { A.step(`The income does not reach the bracket ${L[i]}.`, A.arr('brackets', L, { noIdx: true, hl: { [i]: 'bad' } })); break; } const a = Math.min(u, x) - l; t += a * p; A.step(`${a} at ${p}%: ${(a * p / 100).toFixed(2)}.`, A.arr('brackets', L, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ tax: (t / 100).toFixed(2) })); l = u; } A.step(`Tax ${(t / 100).toFixed(2)}.`, A.text('Result', (t / 100).toFixed(2), 'ok'));
}
A.scenario('Three brackets', 'income 10', () => run([[3, 50], [7, 10], [12, 25]], 10));
A.scenario('Small income', 'income 2', () => run([[1, 0], [4, 25], [5, 50]], 2));
'''),

P(num=1854, slug="maximum-population-year", title="Maximum Population Year", diff="Easy", topic="Prefix Sum", cls="MaximumPopulationYear",
idea="Record +1 for a birth and -1 for a death and add up over the years.",
vname="Births and deaths per year",
variants=[dict(
name="Count for each birth year",
idea="The population is largest in some year of birth; count the living people there.",
approach=r'''
**Candidates.** The population only rises when somebody is born, so the earliest maximum is a birth year. Count for each of them; for ties, take the earlier one.

* Time: **O(n²)** — `n` candidates, `n` people each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumPopulationYear {

    public int maximumPopulation(int[][] logs) {
        int best = 0, year = 0;
        for (int[] candidate : logs) {
            int alive = 0, y = candidate[0];
            for (int[] p : logs) if (p[0] <= y && y < p[1]) alive++;
            if (alive > best || alive == best && y < year) {
                best = alive;
                year = y;
            }
        }
        return year;
    }
}
''',
trace=r'''
function run(L) {
  let m = 0, y = 0; const T = L.map(p => p.join('–')); A.step('Check every year of birth.', A.arr('logs', T, { noIdx: true })); L.forEach(([b], i) => { const o = L.map(p => p[0] <= b && b < p[1]), n = o.filter(Boolean).length; if (n > m || (n === m && b < y)) { m = n; y = b; } A.step(`${b}: ${n} alive.`, A.arr('logs', T, { noIdx: true, hl: Object.fromEntries(o.map((x, j) => [j, x ? 'ok' : ''])) }), A.vars({ best: m, year: y })); }); A.step(`Year ${y}.`, A.text('Result', y, 'ok'));
}
A.scenario('Four people', '4 people', () => run([[1980, 2000], [1990, 1995], [1994, 2010], [1995, 2005]]));
''',
)],
spec=r'''
`logs[i] = [birth, death]`; a person counts from the year of birth up to the year before death. Return the earliest year with the largest population.

**Example**
```
[[1993,1999],[2000,2010]]             → 1993
[[1950,1961],[1960,1971],[1970,1981]] → 1960
```

**Constraints**
* `1 <= logs.length <= 100`, years 1950 to 2050
''',
approach=r'''
**Difference array.** The population changes only in years with a birth or a death. The prefix sum over 101 years gives the population of each; a strict comparison keeps the earliest maximum.

* Time: **O(n)** — plus 101 years.
* Space: **O(1)** — 101 counters.
''',
tc="n", sc="1",
java=r'''
public class MaximumPopulationYear {

    public int maximumPopulation(int[][] logs) {
        int[] change = new int[101];
        for (int[] p : logs) {
            change[p[0] - 1950]++;
            change[p[1] - 1950]--;
        }
        int best = 0, year = 0, alive = 0;
        for (int i = 0; i < 101; i++) {
            alive += change[i];
            if (alive > best) {
                best = alive;
                year = 1950 + i;
            }
        }
        return year;
    }
}
''',
test=r'''
class MaximumPopulationYearTest {

    private final MaximumPopulationYear solution = new MaximumPopulationYear();

    @Test
    void examples() {
        assertEquals(1993, solution.maximumPopulation(new int[][]{{1993, 1999}, {2000, 2010}}));
        assertEquals(1960, solution.maximumPopulation(new int[][]{{1950, 1961}, {1960, 1971}, {1970, 1981}}));
        assertEquals(1950, solution.maximumPopulation(new int[][]{{1950, 2050}}));
    }
}
''',
trace=r'''
function run(L) {
  const Y = [...new Set(L.flat())].sort((a, b) => a - b), c = Y.map(() => 0); A.step('Record the changes per year. Only years with a change are shown.', A.arr('logs', L.map(p => p.join('–')), { noIdx: true }), A.arr('year', Y, { noIdx: true }), A.arr('change', c, { noIdx: true })); for (const [b, d] of L) { c[Y.indexOf(b)]++; c[Y.indexOf(d)]--; A.step(`${b} to ${d}: +1 and −1.`, A.arr('year', Y, { noIdx: true, hl: { [Y.indexOf(b)]: 'ok', [Y.indexOf(d)]: 'bad' } }), A.arr('change', c, { noIdx: true })); } let a = 0, m = 0, y = 0; Y.forEach((q, i) => { a += c[i]; if (a > m) { m = a; y = q; } A.step(`${q}: ${a} alive.`, A.arr('year', Y, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('change', c, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ alive: a, best: m, year: y })); }); A.step(`Year ${y}.`, A.text('Result', y, 'ok'));
}
A.scenario('Overlapping lives', '3 people', () => run([[1950, 1961], [1960, 1971], [1970, 1981]]));
A.scenario('Four people', '4 people', () => run([[1980, 2000], [1990, 1995], [1994, 2010], [1995, 2005]]));
'''),

P(num=1901, slug="find-a-peak-element-ii", title="Find a Peak Element II", diff="Medium", topic="Binary Search", cls="PeakInGrid",
idea="The largest element of the middle column shows on which side a peak must exist.",
vname="Binary search over the columns",
variants=[dict(
name="Climb to a larger neighbour",
idea="Start anywhere and always move to a larger neighbour.",
approach=r'''
**Hill climbing.** The values rise with each step, so no cell is visited twice and the walk ends at a peak. In a winding grid it can pass almost half of all cells.

* Time: **O(m · n)** — in the worst case.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class PeakInGrid {

    public int[] findPeakGrid(int[][] mat) {
        int r = 0, c = 0, m = mat.length, n = mat[0].length;
        while (true) {
            int x = mat[r][c];
            if (r > 0 && mat[r - 1][c] > x) r--;
            else if (r + 1 < m && mat[r + 1][c] > x) r++;
            else if (c > 0 && mat[r][c - 1] > x) c--;
            else if (c + 1 < n && mat[r][c + 1] > x) c++;
            else return new int[]{r, c};
        }
    }
}
''',
trace=r'''
function run(M) {
  let r = 0, c = 0; const T = {}; A.step('Start at the top left.', A.grid('mat', M, { hl: { '0,0': 'cur' } })); for (;;) { T[`${r},${c}`] = 'sel'; const n = [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]].find(([a, b]) => M[a]?.[b] > M[r][c]); if (!n) break; A.step(`${M[n[0]][n[1]]} is larger than ${M[r][c]}: move there.`, A.grid('mat', M, { hl: { ...T, [n.join(',')]: 'cur' } })); [r, c] = n; } A.step(`No neighbour is larger than ${M[r][c]}.`, A.grid('mat', M, { hl: { ...T, [`${r},${c}`]: 'ok' } })); A.step(`Position (${r}, ${c}).`, A.arr('Result', [r, c]));
}
A.scenario('Climb', '3 × 5', () => run([[3, 5, 6, 9, 2], [4, 1, 8, 11, 7], [2, 7, 5, 10, 12]]));
''',
)],
spec=r'''
No two neighbouring cells are equal; outside the grid the value is -1. Return the position `[i, j]` of any element that is larger than its neighbours in all four directions.

**Example**
```
[[1,4],[3,2]]                      → [0,1] (or [1,0])
[[10,20,15],[21,30,14],[7,16,32]]  → [1,1] (or [2,2])
```

**Constraints**
* `1 <= m, n <= 500`
''',
approach=r'''
**Follow the larger neighbour.** Take the maximum of the middle column. It already beats its neighbours above and below. If the right neighbour is larger, there is a peak on the right: the largest element of the right half is at least that neighbour and larger than everything in the middle column. The same holds on the left. Otherwise it is a peak itself.

* Time: **O(m log n)** — a column scan per halving.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class PeakInGrid {

    public int[] findPeakGrid(int[][] mat) {
        int lo = 0, hi = mat[0].length - 1;
        while (true) {
            int c = (lo + hi) >>> 1, r = 0;
            for (int i = 1; i < mat.length; i++) if (mat[i][c] > mat[r][c]) r = i;
            if (c > lo && mat[r][c - 1] > mat[r][c]) hi = c - 1;
            else if (c < hi && mat[r][c + 1] > mat[r][c]) lo = c + 1;
            else return new int[]{r, c};
        }
    }
}
''',
test=r'''
class PeakInGridTest {

    private final PeakInGrid solution = new PeakInGrid();

    private void check(int[]... m) {
        int[] p = solution.findPeakGrid(m);
        int r = p[0], c = p[1], x = m[r][c];
        assertTrue(r == 0 || m[r - 1][c] < x);
        assertTrue(c == 0 || m[r][c - 1] < x);
        assertTrue(r == m.length - 1 || m[r + 1][c] < x);
        assertTrue(c == m[0].length - 1 || m[r][c + 1] < x);
    }

    @Test
    void examples() {
        check(new int[]{1, 4}, new int[]{3, 2});
        check(new int[]{10, 20, 15}, new int[]{21, 30, 14}, new int[]{7, 16, 32});
        check(new int[]{5});
        check(new int[]{1, 2, 3, 4, 5}, new int[]{2, 3, 4, 5, 6});
        check(new int[]{9, 1, 2, 3}, new int[]{8, 7, 6, 4}, new int[]{1, 2, 5, 3});
    }
}
''',
trace=r'''
function run(M) {
  let l = 0, h = M[0].length - 1; A.step('Look at the middle column.', A.grid('mat', M)); for (;;) { const c = (l + h) >> 1; let r = 0; M.forEach((q, i) => { if (q[c] > M[r][c]) r = i; }); const H = {}; M.forEach((q, i) => q.forEach((_, j) => { if (j < l || j > h) H[`${i},${j}`] = 'bad'; if (j === c) H[`${i},${j}`] = 'sel'; })); H[`${r},${c}`] = 'cur'; A.step(`Column ${c}: the largest value is ${M[r][c]}.`, A.grid('mat', M, { hl: H }), A.vars({ 'first column': l, 'last column': h })); if (c > l && M[r][c - 1] > M[r][c]) { A.step(`The left neighbour ${M[r][c - 1]} is larger: go left.`, A.grid('mat', M, { hl: { ...H, [`${r},${c - 1}`]: 'alt' } })); h = c - 1; } else if (c < h && M[r][c + 1] > M[r][c]) { A.step(`The right neighbour ${M[r][c + 1]} is larger: go right.`, A.grid('mat', M, { hl: { ...H, [`${r},${c + 1}`]: 'alt' } })); l = c + 1; } else { A.step(`No neighbour is larger than ${M[r][c]}: a peak.`, A.grid('mat', M, { hl: { [`${r},${c}`]: 'ok' } })); A.step(`Position (${r}, ${c}).`, A.arr('Result', [r, c])); return; } }
}
A.scenario('Peak in the middle', '3 × 3', () => run([[10, 20, 15], [21, 30, 14], [7, 16, 32]]));
A.scenario('Go to the right', '3 × 5', () => run([[3, 5, 6, 9, 2], [4, 1, 8, 11, 7], [2, 7, 5, 10, 12]]));
'''),

P(num=2104, slug="sum-of-subarray-ranges", title="Sum of Subarray Ranges", diff="Medium", topic="Monotonic Stack", cls="SumOfSubarrayRanges",
idea="Count for each element in how many subarrays it is the maximum and in how many the minimum.",
vname="Contribution as maximum and minimum",
variants=[dict(
name="Extend every subarray",
idea="Keep the maximum and minimum while extending to the right.",
approach=r'''
**Two loops.** For each start, the maximum and minimum are updated with every new element. Fast enough for 1000 elements.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SumOfSubarrayRanges {

    public long subArrayRanges(int[] nums) {
        long sum = 0;
        for (int i = 0; i < nums.length; i++) {
            int min = nums[i], max = nums[i];
            for (int j = i + 1; j < nums.length; j++) {
                min = Math.min(min, nums[j]);
                max = Math.max(max, nums[j]);
                sum += (long) max - min;
            }
        }
        return sum;
    }
}
''',
trace=r'''
function run(a) {
  let s = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((x, i) => { let m = x, M = x; const R = a.map(() => ''); for (let j = i; j < a.length; j++) { m = Math.min(m, a[j]); M = Math.max(M, a[j]); R[j] = M - m; s += M - m; } A.step(`From index ${i}: the ranges are ${R.slice(i).join(', ')}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('range up to here', R), A.vars({ sum: s })); }); A.step(`Sum ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Negative numbers', '[4,-2,-3,4,1]', () => run([4, -2, -3, 4, 1]));
''',
)],
spec=r'''
The range of a subarray is its largest minus its smallest element. Return the sum of the ranges of all subarrays.

**Example**
```
[1,2,3]        → 4
[1,3,3]        → 4
[4,-2,-3,4,1]  → 59
```

**Constraints**
* `1 <= nums.length <= 1000`
''',
approach=r'''
**Sum of maxima minus sum of minima.** A stack with falling values finds for every element the next larger one on both sides. If an element at `i` is the maximum between the borders `l` and `r`, this holds for `(i - l) · (r - i)` subarrays. For equal values, one side is strict and the other is not, so that nothing is counted twice. For the minima, run the same with negated values.

* Time: **O(n)** — each index is pushed and popped once per run.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class SumOfSubarrayRanges {

    public long subArrayRanges(int[] nums) {
        return sumOfMaxima(nums, 1) + sumOfMaxima(nums, -1);
    }

    private long sumOfMaxima(int[] nums, int sign) {
        long sum = 0;
        Deque<Integer> stack = new ArrayDeque<>();
        for (int r = 0; r <= nums.length; r++) {
            while (!stack.isEmpty() && (r == nums.length || (long) sign * nums[r] > (long) sign * nums[stack.peek()])) {
                int i = stack.pop(), l = stack.isEmpty() ? -1 : stack.peek();
                sum += (long) sign * nums[i] * (i - l) * (r - i);
            }
            stack.push(r);
        }
        return sum;
    }
}
''',
test=r'''
class SumOfSubarrayRangesTest {

    private final SumOfSubarrayRanges solution = new SumOfSubarrayRanges();

    @Test
    void examples() {
        assertEquals(4L, solution.subArrayRanges(new int[]{1, 2, 3}));
        assertEquals(4L, solution.subArrayRanges(new int[]{1, 3, 3}));
        assertEquals(59L, solution.subArrayRanges(new int[]{4, -2, -3, 4, 1}));
        assertEquals(0L, solution.subArrayRanges(new int[]{7}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length; A.step('Add up all maxima, then subtract all minima.', A.arr('nums', a)); const f = g => { let s = 0; const k = [], W = g > 0 ? 'maximum' : 'minimum'; for (let r = 0; r <= n; r++) { while (k.length && (r === n || g * a[r] > g * a[k.at(-1)])) { const i = k.pop(), l = k.length ? k.at(-1) : -1, c = (i - l) * (r - i); s += a[i] * c; A.step(`${a[i]} is the ${W} from ${l + 1} to ${r - 1}: ${i - l} × ${r - i} = ${c} subarray${c > 1 ? 's' : ''}, add ${a[i] * c}.`, A.arr('nums', a, { range: [l + 1, r - 1], hl: { [i]: g > 0 ? 'ok' : 'alt' } }), A.stack('stack', k.map(j => a[j])), A.vars({ [`sum of ${g > 0 ? 'maxima' : 'minima'}`]: s })); } k.push(r); } return s; }; const x = f(1), y = f(-1); A.step(`${x} − ${y < 0 ? `(${y})` : y} = ${x - y}.`, A.text('Result', x - y, 'ok'));
}
A.scenario('Negative numbers', '[4,-2,-3,4,1]', () => run([4, -2, -3, 4, 1]));
A.scenario('Equal values', '[1,3,3]', () => run([1, 3, 3]));
'''),

P(num=1800, slug="maximum-ascending-subarray-sum", title="Maximum Ascending Subarray Sum", diff="Easy", topic="Array", cls="MaximumAscendingSum",
idea="Add while the numbers rise; otherwise begin a new sum.",
vname="Restart when the values stop rising",
variants=[dict(
name="Extend from each start",
idea="Add from each start until the numbers stop rising.",
approach=r'''
**Brute force.** The same runs are added up several times.

* Time: **O(n²)** — if the whole array is ascending.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumAscendingSum {

    public int maxAscendingSum(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = nums[i];
            for (int j = i + 1; j < nums.length && nums[j] > nums[j - 1]; j++) sum += nums[j];
            best = Math.max(best, sum);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((x, i) => { let j = i + 1, s = x; while (j < a.length && a[j] > a[j - 1]) s += a[j++]; b = Math.max(b, s); A.step(`From ${i}: ${a.slice(i, j).join(' + ')}${j - i > 1 ? ` = ${s}` : ''}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs', '6 numbers', () => run([10, 20, 30, 5, 10, 50]));
''',
)],
spec=r'''
Return the largest sum of a strictly ascending subarray of positive numbers.

**Example**
```
[10,20,30,5,10,50]     → 65
[10,20,30,40,50]       → 150
[12,17,15,13,10,11,12] → 33
```

**Constraints**
* `1 <= nums.length <= 100`
''',
approach=r'''
**One pass.** All numbers are positive, so the longest possible run up to each index has the largest sum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumAscendingSum {

    public int maxAscendingSum(int[] nums) {
        int sum = 0, best = 0, last = 0;
        for (int x : nums) {
            sum = x > last ? sum + x : x;
            best = Math.max(best, sum);
            last = x;
        }
        return best;
    }
}
''',
test=r'''
class MaximumAscendingSumTest {

    private final MaximumAscendingSum solution = new MaximumAscendingSum();

    @Test
    void examples() {
        assertEquals(65, solution.maxAscendingSum(new int[]{10, 20, 30, 5, 10, 50}));
        assertEquals(150, solution.maxAscendingSum(new int[]{10, 20, 30, 40, 50}));
        assertEquals(33, solution.maxAscendingSum(new int[]{12, 17, 15, 13, 10, 11, 12}));
        assertEquals(3, solution.maxAscendingSum(new int[]{3, 3, 3}));
    }
}
''',
trace=r'''
function run(a) {
  let s = 0, b = 0, f = 0; A.step('Add up while the numbers rise.', A.arr('nums', a)); a.forEach((x, i) => { const u = !i || x > a[i - 1]; if (u) s += x; else { s = x; f = i; } b = Math.max(b, s); A.step(u ? `${x}: the sum rises to ${s}.` : `${x} is not larger than ${a[i - 1]}: start again.`, A.arr('nums', a, { range: [f, i], hl: { [i]: u ? 'ok' : 'bad' } }), A.vars({ sum: s, best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs', '6 numbers', () => run([10, 20, 30, 5, 10, 50]));
A.scenario('Several restarts', '7 numbers', () => run([12, 17, 15, 13, 10, 11, 12]));
'''),

P(num=233, slug="number-of-digit-one", title="Number of Digit One", diff="Hard", topic="Math", cls="NumberOfDigitOne",
idea="At each position, the digit 1 appears in regular blocks; only the last block may be incomplete.",
vname="Count per decimal position",
variants=[dict(
name="Look at every number",
idea="Count the ones in each number up to n.",
approach=r'''
**Brute force.** Split every number into its digits. For `10^9` this takes far too long.

* Time: **O(n log n)** — all digits of all numbers.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class NumberOfDigitOne {

    public int countDigitOne(int n) {
        int count = 0;
        for (int i = 1; i <= n; i++)
            for (int x = i; x > 0; x /= 10) if (x % 10 == 1) count++;
        return count;
    }
}
''',
trace=r'''
function run(n) {
  let c = 0; A.step(`Go through the numbers from 1 to ${n}.`, A.vars({ count: 0 })); for (let i = 1; i <= n; i++) { const s = String(i), k = [...s].filter(x => x === '1').length; c += k; A.step(`${i}: ${k || 'no'} one${k === 1 ? '' : 's'}.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((x, j) => [j, x === '1' ? 'ok' : ''])) }), A.vars({ count: c })); } A.step(`${c} ones.`, A.text('Result', c, 'ok'));
}
A.scenario('Two digits', 'n = 13', () => run(13));
''',
)],
spec=r'''
Return how often the digit 1 occurs in all numbers from 0 to `n`.

**Example**
```
13 → 6   (1, 10, 11 twice, 12, 13)
0  → 0
```

**Constraints**
* `0 <= n <= 10^9`
''',
approach=r'''
**Split at each position.** For the place value `p`, let `high = n / (10p)`, `digit = n / p % 10` and `low = n % p`. There are `high` complete blocks with `p` ones each. In the last block: `p` more if the digit is above 1, `low + 1` if it is 1, none if it is 0.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class NumberOfDigitOne {

    public int countDigitOne(int n) {
        long count = 0;
        for (long p = 1; p <= n; p *= 10) {
            long high = n / (10 * p), digit = n / p % 10, low = n % p;
            count += high * p;
            if (digit > 1) count += p;
            else if (digit == 1) count += low + 1;
        }
        return (int) count;
    }
}
''',
test=r'''
class NumberOfDigitOneTest {

    private final NumberOfDigitOne solution = new NumberOfDigitOne();

    @Test
    void examples() {
        assertEquals(6, solution.countDigitOne(13));
        assertEquals(0, solution.countDigitOne(0));
        assertEquals(1, solution.countDigitOne(1));
        assertEquals(301, solution.countDigitOne(1000));
        assertEquals(600001, solution.countDigitOne(1000000));
    }
}
''',
trace=r'''
function run(n) {
  let c = 0; const s = String(n); A.step(`Look at each digit position of ${n}.`, A.chars('n', s)); let i = s.length - 1; for (let p = 1; p <= n; p *= 10, i--) { const h = Math.floor(n / (10 * p)), d = Math.floor(n / p) % 10, l = n % p, x = d > 1 ? p : d === 1 ? l + 1 : 0; c += h * p; A.step(`Place value ${p}: ${h} complete block${h === 1 ? '' : 's'} with ${p} one${p > 1 ? 's' : ''} each.`, A.chars('n', s, { hl: { [i]: 'cur' } }), A.vars({ high: h, digit: d, low: l, count: c })); c += x; A.step(d > 1 ? `The digit ${d} is above 1: the last block is complete as well, add ${p}.` : d === 1 ? `The digit is 1: the last block has ${l} + 1 = ${x}.` : 'The digit is 0: nothing in the last block.', A.chars('n', s, { hl: { [i]: d ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} ones.`, A.text('Result', c, 'ok'));
}
A.scenario('Two digits', 'n = 13', () => run(13));
A.scenario('Four digits', 'n = 3105', () => run(3105));
'''),

P(num=400, slug="nth-digit", title="Nth Digit", diff="Medium", topic="Math", cls="NthDigit",
idea="There are 9 numbers with one digit, 90 with two, 900 with three, and so on.",
vname="Skip blocks of equal length",
variants=[dict(
name="Go through the numbers",
idea="Subtract the length of each number until the digit is reached.",
approach=r'''
**Simulation.** Keep the current number of digits and raise it when a power of ten is passed.

* Time: **O(n)** — up to about `n / 9` numbers for large `n`.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class NthDigit {

    public int findNthDigit(int n) {
        int number = 1, digits = 1;
        for (long limit = 10; n > digits; number++) {
            n -= digits;
            if (number + 1 == limit) {
                limit *= 10;
                digits++;
            }
        }
        return String.valueOf(number).charAt(n - 1) - '0';
    }
}
''',
trace=r'''
function run(n) {
  let r = n, x = 1; const S = []; A.step(`Write the numbers until ${n} digits are reached.`, A.vars({ rest: r })); while (r > String(x).length) { r -= String(x).length; S.push(x); A.step(`Pass ${x}: ${r} digit${r === 1 ? '' : 's'} to go.`, A.arr('numbers', S, { noIdx: true, hl: { [S.length - 1]: 'cur' } }), A.vars({ rest: r })); x++; } A.step(`Digit ${r} of ${x} is ${String(x)[r - 1]}.`, A.chars('number', String(x), { hl: { [r - 1]: 'ok' } }), A.text('Result', String(x)[r - 1], 'ok'));
}
A.scenario('Two-digit number', 'n = 15', () => run(15));
''',
)],
spec=r'''
Return the `n`-th digit of the sequence `1, 2, 3, …, 9, 10, 11, …` written without gaps.

**Example**
```
3  → 3
11 → 0   (the 0 of 10)
```

**Constraints**
* `1 <= n <= 2^31 - 1`
''',
approach=r'''
**Three steps.** Subtract the blocks `9 · 1`, `90 · 2`, `900 · 3`, … while `n` lies behind them. In the remaining block of numbers with `d` digits, the number is `first + (n - 1) / d`, and the digit in it has the index `(n - 1) % d`.

* Time: **O(log n)** — at most nine blocks.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class NthDigit {

    public int findNthDigit(int n) {
        long rest = n, first = 1;
        int digits = 1;
        while (rest > 9 * first * digits) {
            rest -= 9 * first * digits;
            first *= 10;
            digits++;
        }
        long number = first + (rest - 1) / digits;
        return String.valueOf(number).charAt((int) ((rest - 1) % digits)) - '0';
    }
}
''',
test=r'''
class NthDigitTest {

    private final NthDigit solution = new NthDigit();

    @Test
    void examples() {
        assertEquals(3, solution.findNthDigit(3));
        assertEquals(0, solution.findNthDigit(11));
        assertEquals(9, solution.findNthDigit(9));
        assertEquals(1, solution.findNthDigit(1000000));
        assertEquals(2, solution.findNthDigit(2147483647));
    }
}
''',
trace=r'''
function run(n) {
  let r = n, f = 1, d = 1; A.step(`Look for digit number ${n}.`, A.vars({ rest: r })); while (r > 9 * f * d) { r -= 9 * f * d; A.step(`Skip the ${9 * f} numbers with ${d} digit${d > 1 ? 's' : ''}: ${9 * f * d} digits.`, A.vars({ rest: r })); f *= 10; d++; } A.step(`Digit ${r} within the numbers with ${d} digit${d > 1 ? 's' : ''}, which begin at ${f}.`, A.vars({ rest: r, first: f, digits: d })); const x = f + Math.floor((r - 1) / d), i = (r - 1) % d; A.step(`Number: ${f} + ⌊${r - 1} / ${d}⌋ = ${x}.`, A.chars('number', String(x))); A.step(`Index ${r - 1} mod ${d} = ${i}: the digit is ${String(x)[i]}.`, A.chars('number', String(x), { hl: { [i]: 'ok' } }), A.text('Result', String(x)[i], 'ok'));
}
A.scenario('Three-digit number', 'n = 250', () => run(250));
A.scenario('Two-digit number', 'n = 11', () => run(11));
'''),

P(num=707, slug="design-linked-list", title="Design Linked List", diff="Medium", topic="Linked List", cls="MyLinkedList",
idea="Two dummy nodes at the ends remove all special cases; walk from the closer end.",
vname="Doubly linked with sentinels",
variants=[dict(
name="Singly linked",
idea="One pointer per node and one sentinel in front of the head.",
approach=r'''
**Find the node before.** Inserting and deleting change the pointer of the previous node; the sentinel makes sure that there always is one. Appending needs a walk through the whole list.

* Time: **O(n)** — per access, also at the tail; O(1) at the head.
* Space: **O(n)** — the nodes, with one pointer each.
''',
tc="n", sc="n",
java=r'''
public class MyLinkedList {

    private static class Node {
        final int val;
        Node next;

        Node(int val, Node next) {
            this.val = val;
            this.next = next;
        }
    }

    private final Node start = new Node(0, null);
    private int size;

    public MyLinkedList() {
    }

    public int get(int index) {
        return index < 0 || index >= size ? -1 : before(index).next.val;
    }

    public void addAtHead(int val) {
        addAtIndex(0, val);
    }

    public void addAtTail(int val) {
        addAtIndex(size, val);
    }

    public void addAtIndex(int index, int val) {
        if (index > size) return;
        Node b = before(index);
        b.next = new Node(val, b.next);
        size++;
    }

    public void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node b = before(index);
        b.next = b.next.next;
        size--;
    }

    private Node before(int index) {
        Node n = start;
        while (index-- > 0) n = n.next;
        return n;
    }
}
''',
trace=r'''
function run(O) {
  const l = []; const V = h => A.list('list with one sentinel', ['start', ...l], { hl: h }); A.step('Only the sentinel.', V({})); for (const [o, i, v] of O) { const n = l.length; if (o === 'get') { const b = i >= n; A.step(b ? `get(${i}): there is no such index.` : `get(${i}): walk ${i + 1} step${i ? 's' : ''}.`, V(Object.fromEntries([...Array(b ? 0 : i + 2).keys()].map(k => [k, k === i + 1 ? 'ok' : 'sel']))), A.text('Result', b ? -1 : l[i], b ? 'bad' : 'ok')); continue; } const k = o === 'head' ? 0 : o === 'tail' ? n : i; A.step(`${o === 'delete' ? 'Delete' : `Insert ${v}`} at ${k}: walk to the node before it.`, V(Object.fromEntries([...Array(k + 1).keys()].map(j => [j, j === k ? 'cur' : 'sel'])))); if (o === 'delete') l.splice(k, 1); else l.splice(k, 0, v); A.step(o === 'delete' ? 'It now points to the node after next.' : 'It now points to the new node.', V(o === 'delete' ? { [k]: 'cur' } : { [k + 1]: 'ok' })); }
}
A.scenario('Insert, read, delete', '6 calls', () => run([['head', 0, 1], ['tail', 0, 3], ['add', 1, 2], ['get', 1], ['delete', 1], ['get', 1]]));
''',
)],
spec=r'''
Implement a list without library classes: `get(index)` (or -1), `addAtHead`, `addAtTail`, `addAtIndex(index, val)` (insert before this index; at the end if `index` equals the length; ignore larger ones), `deleteAtIndex(index)`.

**Example**
```
addAtHead(1), addAtTail(3), addAtIndex(1, 2) → 1, 2, 3
get(1) → 2, deleteAtIndex(1), get(1) → 3
```

**Constraints**
* up to `2000` calls
''',
approach=r'''
**Every node has two neighbours.** With sentinels before the head and behind the tail, inserting and removing always look the same. A helper finds the node at an index from the nearer end; index `size` is the sentinel at the end, so inserting before it appends.

* Time: **O(n)** — per access by index, at most `n / 2` steps; O(1) at both ends.
* Space: **O(n)** — the nodes.
''',
tc="n", sc="n",
java=r'''
public class MyLinkedList {

    private static class Node {
        int val;
        Node prev, next;
    }

    private final Node first = new Node(), last = new Node();
    private int size;

    public MyLinkedList() {
        first.next = last;
        last.prev = first;
    }

    public int get(int index) {
        return index < 0 || index >= size ? -1 : node(index).val;
    }

    public void addAtHead(int val) {
        addAtIndex(0, val);
    }

    public void addAtTail(int val) {
        addAtIndex(size, val);
    }

    public void addAtIndex(int index, int val) {
        if (index > size) return;
        Node after = node(index), n = new Node();
        n.val = val;
        n.prev = after.prev;
        n.next = after;
        after.prev.next = n;
        after.prev = n;
        size++;
    }

    public void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node n = node(index);
        n.prev.next = n.next;
        n.next.prev = n.prev;
        size--;
    }

    private Node node(int index) {
        Node n;
        if (index < size / 2) {
            n = first.next;
            while (index-- > 0) n = n.next;
        } else {
            n = last;
            while (index++ < size) n = n.prev;
        }
        return n;
    }
}
''',
test=r'''
class MyLinkedListTest {

    @Test
    void examples() {
        MyLinkedList l = new MyLinkedList();
        l.addAtHead(1);
        l.addAtTail(3);
        l.addAtIndex(1, 2);
        assertEquals(2, l.get(1));
        l.deleteAtIndex(1);
        assertEquals(3, l.get(1));
        assertEquals(-1, l.get(2));
        l.addAtIndex(5, 9);
        assertEquals(-1, l.get(5));
        l.addAtIndex(2, 7);
        assertEquals(7, l.get(2));
        l.deleteAtIndex(0);
        assertEquals(3, l.get(0));
        l.deleteAtIndex(3);
        assertEquals(7, l.get(1));
    }
}
''',
trace=r'''
function run(O) {
  const l = []; const V = h => A.list('list with sentinels', ['first', ...l, 'last'], { hl: h }); A.step('Only the two sentinels.', V({})); for (const [o, i, v] of O) { const n = l.length; if (o === 'get') { const b = i >= n; A.step(b ? `get(${i}): there is no such index.` : `get(${i}): walk from the ${i < n >> 1 ? 'front' : 'back'}.`, V(b ? {} : { [i + 1]: 'ok' }), A.text('Result', b ? -1 : l[i], b ? 'bad' : 'ok')); } else if (o === 'delete') { if (i >= n) { A.step(`deleteAtIndex(${i}): nothing happens.`, V({})); continue; } A.step(`deleteAtIndex(${i}): connect both neighbours of ${l[i]}.`, V({ [i + 1]: 'bad', [i]: 'alt', [i + 2]: 'alt' })); l.splice(i, 1); A.step('The node is gone.', V({})); } else { const k = o === 'head' ? 0 : o === 'tail' ? n : i; if (k > n) { A.step(`addAtIndex(${k}, ${v}): the index is too large.`, V({})); continue; } l.splice(k, 0, v); A.step(`${o === 'head' ? `addAtHead(${v})` : o === 'tail' ? `addAtTail(${v})` : `addAtIndex(${k}, ${v})`}: insert before ${k === n ? 'the last sentinel' : l[k + 1]}.`, V({ [k + 1]: 'ok' })); } }
}
A.scenario('Insert, read, delete', '7 calls', () => run([['head', 0, 1], ['tail', 0, 3], ['add', 1, 2], ['get', 1], ['delete', 1], ['get', 1], ['get', 2]]));
A.scenario('Index at and behind the end', '5 calls', () => run([['add', 0, 5], ['add', 1, 8], ['add', 4, 9], ['delete', 0], ['get', 0]]));
'''),

P(num=799, slug="champagne-tower", title="Champagne Tower", diff="Medium", topic="Multidimensional DP", cls="ChampagneTower",
idea="Let everything flow into a glass first and pass on half of what is above one cup to each side.",
vname="Pour row by row",
variants=[dict(
name="Ask the glasses above",
idea="A glass receives half of the overflow of its two upper neighbours.",
approach=r'''
**Top down with memory.** The amount of a glass is defined by the two above it. Without storing the results, the number of calls would double with each row.

* Time: **O(r²)** — each glass once.
* Space: **O(r²)** — the stored amounts.
''',
tc="n2", sc="n2",
java=r'''
public class ChampagneTower {

    private double[][] memo;
    private int poured;

    public double champagneTower(int poured, int query_row, int query_glass) {
        this.poured = poured;
        memo = new double[query_row + 1][query_row + 1];
        for (double[] row : memo) Arrays.fill(row, -1);
        return Math.min(1, amount(query_row, query_glass));
    }

    private double amount(int row, int glass) {
        if (glass < 0 || glass > row) return 0;
        if (row == 0) return poured;
        if (memo[row][glass] < 0) {
            double left = Math.max(0, amount(row - 1, glass - 1) - 1), right = Math.max(0, amount(row - 1, glass) - 1);
            memo[row][glass] = (left + right) / 2;
        }
        return memo[row][glass];
    }
}
''',
trace=r'''
function run(p, R, G) {
  const M = [...Array(R + 1)].map((_, r) => [...Array(R + 1)].map((_, g) => (g <= r ? '?' : ''))); A.step(`How much arrives at row ${R}, glass ${G}?`, A.grid('amount', M, { hl: { [`${R},${G}`]: 'cur' } })); const f = (r, g) => { if (g < 0 || g > r) return 0; if (M[r][g] !== '?') return M[r][g]; if (!r) { M[0][0] = p; A.step(`The top glass gets ${p}.`, A.grid('amount', M, { hl: { '0,0': 'ok' } })); return p; } const a = Math.max(0, f(r - 1, g - 1) - 1), b = Math.max(0, f(r - 1, g) - 1); M[r][g] = +((a + b) / 2).toFixed(4); A.step(`Row ${r}, glass ${g}: (${+a.toFixed(3)} + ${+b.toFixed(3)}) / 2 = ${M[r][g]}.`, A.grid('amount', M, { hl: { [`${r},${g}`]: 'ok', [`${r - 1},${g - 1}`]: 'alt', [`${r - 1},${g}`]: 'alt' } })); return M[r][g]; }; const x = Math.min(1, f(R, G)); A.step(`The glass is filled to ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Six cups', 'row 3, glass 1', () => run(6, 3, 1));
''',
)],
spec=r'''
Glasses form a pyramid with `i + 1` glasses in row `i`. `poured` cups are poured into the top glass; what a full glass cannot hold flows in equal parts to the two glasses below. Return how full glass `query_glass` in row `query_row` is.

**Example**
```
poured = 1, row 1, glass 1 → 0.0
poured = 2, row 1, glass 1 → 0.5
poured = 100000009, row 33, glass 17 → 1.0
```

**Constraints**
* `0 <= poured <= 10^9`, `query_row < 100`
''',
approach=r'''
**Simulate amounts, not time.** Compute how much arrives at each glass in total. The next row gets `(amount - 1) / 2` from every overflowing glass on both sides. Going from right to left allows a single array.

* Time: **O(r²)** — all glasses down to row `r`.
* Space: **O(r)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class ChampagneTower {

    public double champagneTower(int poured, int query_row, int query_glass) {
        double[] row = new double[query_row + 2];
        row[0] = poured;
        for (int r = 0; r < query_row; r++) {
            for (int g = r; g >= 0; g--) {
                double half = Math.max(0, (row[g] - 1) / 2);
                row[g + 1] += half;
                row[g] = half;
            }
        }
        return Math.min(1, row[query_glass]);
    }
}
''',
test=r'''
class ChampagneTowerTest {

    private final ChampagneTower solution = new ChampagneTower();

    @Test
    void examples() {
        assertEquals(0.0, solution.champagneTower(1, 1, 1), 1e-5);
        assertEquals(0.5, solution.champagneTower(2, 1, 1), 1e-5);
        assertEquals(1.0, solution.champagneTower(100000009, 33, 17), 1e-5);
        assertEquals(0.25, solution.champagneTower(4, 2, 0), 1e-5);
    }
}
''',
trace=r'''
function run(p, R, G) {
  const T = [...Array(R + 1)].map((_, r) => [...Array(R + 1)].map((_, g) => (g <= r ? 0 : ''))), S = () => A.grid('amount arriving at each glass', T.map(r => r.map(x => (x === '' ? '' : +x.toFixed(3))))); const H = h => A.grid('amount arriving at each glass', T.map(r => r.map(x => (x === '' ? '' : +x.toFixed(3)))), { hl: h }); T[0][0] = p; A.step(`Pour ${p} cups into the top glass.`, H({ '0,0': 'cur' })); for (let r = 0; r < R; r++) for (let g = 0; g <= r; g++) { const o = Math.max(0, T[r][g] - 1); if (o) { T[r + 1][g] += o / 2; T[r + 1][g + 1] += o / 2; } A.step(o ? `Row ${r}, glass ${g}: ${+o.toFixed(3)} flows over, half to each side.` : `Row ${r}, glass ${g}: nothing flows over.`, H({ [`${r},${g}`]: 'cur', ...(o ? { [`${r + 1},${g}`]: 'ok', [`${r + 1},${g + 1}`]: 'ok' } : {}) })); } const x = Math.min(1, T[R][G]); A.step(`Row ${R}, glass ${G}: ${x < T[R][G] ? 'full' : `${x}`}.`, H({ [`${R},${G}`]: 'ok' }), A.text('Result', +x.toFixed(5), 'ok'));
}
A.scenario('Six cups', 'row 3, glass 1', () => run(6, 3, 1));
A.scenario('Two cups', 'row 1, glass 1', () => run(2, 1, 1));
'''),

P(num=1590, slug="make-sum-divisible-by-p", title="Make Sum Divisible by P", diff="Medium", topic="Prefix Sum", cls="SumDivisibleByP",
idea="The removed part must have the same remainder as the whole sum.",
vname="Last position of each remainder",
variants=[dict(
name="Try all parts by length",
idea="Slide a window of each length and test the remainder.",
approach=r'''
**Brute force.** Start with length 1 and stop at the first window with the right remainder.

* Time: **O(n²)** — a pass for each length.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SumDivisibleByP {

    public int minSubarray(int[] nums, int p) {
        long total = 0;
        for (int x : nums) total += x;
        if (total % p == 0) return 0;
        for (int length = 1; length < nums.length; length++) {
            long part = 0;
            for (int i = 0; i < nums.length; i++) {
                part += nums[i];
                if (i >= length) part -= nums[i - length];
                if (i >= length - 1 && (total - part) % p == 0) return length;
            }
        }
        return -1;
    }
}
''',
trace=r'''
function run(a, p) {
  const t = a.reduce((x, y) => x + y); A.step(`Sum ${t}, remainder ${t % p}.`, A.arr('nums', a), A.vars({ p })); for (let l = 1; l < a.length; l++) for (let i = 0; i + l <= a.length; i++) { const r = t - a.slice(i, i + l).reduce((x, y) => x + y), o = r % p === 0; A.step(`Without ${a.slice(i, i + l).join(', ')}: ${r}, remainder ${r % p}.`, A.arr('nums', a, { hl: Object.fromEntries([...Array(l).keys()].map(j => [i + j, o ? 'ok' : 'bad'])) })); if (o) { A.step(`Shortest part: ${l}.`, A.text('Result', l, 'ok')); return; } } A.step('Impossible.', A.text('Result', -1, 'bad'));
}
A.scenario('Two elements', 'p = 9', () => run([6, 3, 5, 2], 9));
''',
)],
spec=r'''
Remove the shortest subarray (possibly empty, but not the whole array) so that the sum of the rest is divisible by `p`. Return its length or -1.

**Example**
```
[3,1,4,2], p = 6 → 1   (remove 4)
[6,3,5,2], p = 9 → 2   (remove 5, 2)
[1,2,3], p = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= p <= 10^9`
''',
approach=r'''
**Prefix remainders.** Let `r` be the remainder of the total. If the prefix up to the end of the removed part has the remainder `x`, the prefix before it must have `(x - r) mod p`. A map stores the last position of every remainder; the latest gives the shortest part.

* Time: **O(n)** — one pass with a map lookup.
* Space: **O(n)** — up to `n` remainders.
''',
tc="n", sc="n",
java=r'''
public class SumDivisibleByP {

    public int minSubarray(int[] nums, int p) {
        int target = 0, prefix = 0, best = nums.length;
        for (int x : nums) target = (int) (((long) target + x) % p);
        if (target == 0) return 0;
        MyHashMap<Integer, Integer> last = new MyHashMap<>();
        last.put(0, -1);
        for (int i = 0; i < nums.length; i++) {
            prefix = (int) (((long) prefix + nums[i]) % p);
            Integer before = last.get((prefix - target + p) % p);
            if (before != null) best = Math.min(best, i - before);
            last.put(prefix, i);
        }
        return best == nums.length ? -1 : best;
    }
}
''',
test=r'''
class SumDivisibleByPTest {

    private final SumDivisibleByP solution = new SumDivisibleByP();

    @Test
    void examples() {
        assertEquals(1, solution.minSubarray(new int[]{3, 1, 4, 2}, 6));
        assertEquals(2, solution.minSubarray(new int[]{6, 3, 5, 2}, 9));
        assertEquals(0, solution.minSubarray(new int[]{1, 2, 3}, 3));
        assertEquals(-1, solution.minSubarray(new int[]{1, 2, 3}, 7));
        assertEquals(0, solution.minSubarray(new int[]{1000000000, 1000000000, 1000000000}, 3));
    }
}
''',
trace=r'''
function run(a, p) {
  const t = a.reduce((x, y) => x + y) % p, L = { 0: -1 }; let s = 0, b = a.length; A.step(`The total has the remainder ${t} when divided by ${p}.`, A.arr('nums', a), A.vars({ p, target: t })); if (!t) { A.step('Already divisible: remove nothing.', A.text('Result', 0, 'ok')); return; } a.forEach((x, i) => { s = (s + x) % p; const q = (s - t + p) % p, k = L[q]; if (k !== undefined) b = Math.min(b, i - k); A.step(`Prefix remainder ${s}: look for ${q}${k === undefined ? ', not seen' : `, last seen ${k < 0 ? 'before the start' : `at ${k}`}: length ${i - k}`}.`, A.arr('nums', a, { hl: { ...(k !== undefined ? Object.fromEntries([...Array(i - k).keys()].map(j => [i - j, 'ok'])) : { [i]: 'cur' }) } }), A.map('last position of remainder', L), A.vars({ best: b })); L[s] = i; }); const o = b < a.length; A.step(o ? `Shortest part: ${b}.` : 'Only the whole array would work.', A.text('Result', o ? b : -1, o ? 'ok' : 'bad'));
}
A.scenario('Two elements', 'p = 9', () => run([6, 3, 5, 2], 9));
A.scenario('Impossible', 'p = 7', () => run([1, 2, 3], 7));
'''),

P(num=3336, slug="find-the-number-of-subsequences-with-equal-gcd", title="Find the Number of Subsequences With Equal GCD", diff="Hard", topic="Multidimensional DP", cls="EqualGcdSubsequences",
idea="Each number goes to the first, the second or neither subsequence; only both greatest common divisors matter.",
vname="DP over both divisors",
variants=[dict(
name="Try all assignments",
idea="Put each number into the first, the second or no subsequence.",
approach=r'''
**Recursion.** Carry both divisors along and compare them at the end. Every combination is visited separately.

* Time: **O(3^n)** — three choices per number.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class EqualGcdSubsequences {

    public int subsequencePairCount(int[] nums) {
        return (int) (count(nums, 0, 0, 0) % 1_000_000_007);
    }

    private long count(int[] nums, int i, int a, int b) {
        if (i == nums.length) return a == b && a > 0 ? 1 : 0;
        return count(nums, i + 1, a, b) + count(nums, i + 1, gcd(a, nums[i]), b) + count(nums, i + 1, a, gcd(b, nums[i]));
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
''',
trace=r'''
function run(a) {
  const G = (x, y) => (y ? G(y, x % y) : x), S = []; let t = 0; A.step('Assign each number: 1 for the first, 2 for the second, – for none.', A.arr('nums', a)); (function f(i, p, q) { if (i === a.length) { const o = p === q && p > 0; if (o) t++; A.step(`${o ? `Both divisors are ${p}` : !p || !q ? 'One subsequence is empty' : `Divisors ${p} and ${q}`}.`, A.arr('nums', a), A.arr('assignment', S, { noIdx: true, hl: Object.fromEntries(S.map((x, k) => [k, x === '–' ? '' : o ? 'ok' : x === 1 ? 'cur' : 'alt'])) }), A.vars({ pairs: t })); return; } S.push('–'); f(i + 1, p, q); S.pop(); S.push(1); f(i + 1, G(p, a[i]), q); S.pop(); S.push(2); f(i + 1, p, G(q, a[i])); S.pop(); })(0, 0, 0); A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Multiples of ten', '[10,20,30]', () => run([10, 20, 30]));
''',
)],
spec=r'''
Count the pairs of non-empty subsequences of `nums` that have no index in common and the same greatest common divisor, modulo `10^9 + 7`. The order of the two matters.

**Example**
```
[1,2,3,4]  → 10
[10,20,30] → 2
[1,1,1,1]  → 50
```

**Constraints**
* `1 <= nums.length, nums[i] <= 200`
''',
approach=r'''
**State = two divisors.** `ways[a][b]` counts the assignments so far with the divisors `a` and `b`; 0 stands for an empty subsequence, since `gcd(0, x) = x`. For every number, each state goes on in three ways: skip, `gcd(a, x)`, or `gcd(b, x)`. At the end, add `ways[g][g]` for all `g > 0`. A precomputed gcd table saves time.

* Time: **O(n · V²)** — `V` is the largest number.
* Space: **O(V²)** — two tables.
''',
tc="n3", sc="n2",
java=r'''
public class EqualGcdSubsequences {

    public int subsequencePairCount(int[] nums) {
        int mod = 1_000_000_007, max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[][] ways = new int[max + 1][max + 1];
        ways[0][0] = 1;
        for (int x : nums) {
            int[] g = new int[max + 1];
            for (int a = 0; a <= max; a++) g[a] = gcd(a, x);
            int[][] next = new int[max + 1][];
            for (int a = 0; a <= max; a++) next[a] = ways[a].clone();
            for (int a = 0; a <= max; a++) {
                for (int b = 0; b <= max; b++) {
                    int w = ways[a][b];
                    if (w == 0) continue;
                    next[g[a]][b] = (next[g[a]][b] + w) % mod;
                    next[a][g[b]] = (next[a][g[b]] + w) % mod;
                }
            }
            ways = next;
        }
        long total = 0;
        for (int d = 1; d <= max; d++) total += ways[d][d];
        return (int) (total % mod);
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
''',
test=r'''
class EqualGcdSubsequencesTest {

    private final EqualGcdSubsequences solution = new EqualGcdSubsequences();

    @Test
    void examples() {
        assertEquals(10, solution.subsequencePairCount(new int[]{1, 2, 3, 4}));
        assertEquals(2, solution.subsequencePairCount(new int[]{10, 20, 30}));
        assertEquals(50, solution.subsequencePairCount(new int[]{1, 1, 1, 1}));
        assertEquals(0, solution.subsequencePairCount(new int[]{7}));
    }
}
''',
trace=r'''
function run(a) {
  const G = (x, y) => (y ? G(y, x % y) : x); let W = { '0, 0': 1 }; const S = () => Object.fromEntries(Object.entries(W).sort((p, q) => p[0].localeCompare(q[0], 'en', { numeric: true }))); A.step('State: divisor of the first and of the second subsequence. 0 means empty.', A.arr('nums', a), A.map('ways', S())); a.forEach((x, i) => { const N = { ...W }; for (const [k, w] of Object.entries(W)) { const [p, q] = k.split(', ').map(Number); for (const t of [`${G(p, x)}, ${q}`, `${p}, ${G(q, x)}`]) N[t] = (N[t] || 0) + w; } W = N; A.step(`Number ${x}: skip it, or put it into the first or second one. ${Object.keys(W).length} states.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map('ways', S())); }); const E = Object.entries(W).filter(([k]) => { const [p, q] = k.split(', '); return p === q && p !== '0'; }); let t = 0; E.forEach(([k, w]) => { t += w; A.step(`Equal divisors ${k.split(', ')[0]}: ${w} way${w === 1 ? '' : 's'}.`, A.map('ways', S(), { hl: k }), A.vars({ total: t })); }); if (!E.length) A.step('No state has equal divisors.', A.map('ways', S())); A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Multiples of ten', '[10,20,30]', () => run([10, 20, 30]));
A.scenario('One to four', '[1,2,3,4]', () => run([1, 2, 3, 4]));
'''),

P(num=3408, slug="design-task-manager", title="Design Task Manager", diff="Medium", topic="Design", cls="TaskManager",
idea="Changes add a new entry; old ones are recognized and skipped at the top.",
vname="Heap with outdated entries",
variants=[dict(
name="Sorted set",
idea="Keep exactly one entry per task in a TreeSet and remove it when something changes.",
approach=r'''
**No outdated entries.** The set is ordered by priority and task id. Thanks to the map, the old entry of a task is known and can be deleted directly.

* Time: **O(log n)** — per call.
* Space: **O(n)** — one entry per task.
''',
tc="logn", sc="n",
java=r'''
public class TaskManager {

    private final MyHashMap<Integer, int[]> tasks = new MyHashMap<>(); // taskId -> priority, taskId, user
    private final TreeSet<int[]> order = new TreeSet<>((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));

    public TaskManager(List<List<Integer>> tasks) {
        for (List<Integer> t : tasks) add(t.get(0), t.get(1), t.get(2));
    }

    public void add(int userId, int taskId, int priority) {
        int[] task = {priority, taskId, userId};
        tasks.put(taskId, task);
        order.add(task);
    }

    public void edit(int taskId, int newPriority) {
        int user = tasks.get(taskId)[2];
        rmv(taskId);
        add(user, taskId, newPriority);
    }

    public void rmv(int taskId) {
        order.remove(tasks.get(taskId));
        tasks.remove(taskId);
    }

    public int execTop() {
        if (order.isEmpty()) return -1;
        int[] top = order.last();
        rmv(top[1]);
        return top[2];
    }
}
''',
trace=r'''
function run(T, O) {
  let S = T.map(([u, t, p]) => [p, t, u]); const V = t => { S.sort((a, b) => a[0] - b[0] || a[1] - b[1]); return A.arr('sorted set (priority: task of user)', S.map(([p, q, u]) => `${p}: ${q} of ${u}`), { noIdx: true, hl: { [S.findIndex(x => x[1] === t)]: 'cur' } }); }; A.step('One entry per task, ordered by priority.', V()); for (const [o, ...x] of O) { if (o === 'add') { S.push([x[2], x[1], x[0]]); A.step(`add(${x.join(', ')}).`, V(x[1])); } else if (o === 'edit') { const e = S.find(y => y[1] === x[0]); S = S.filter(y => y !== e); S.push([x[1], x[0], e[2]]); A.step(`edit(${x.join(', ')}): remove the old entry, insert the new one.`, V(x[0])); } else if (o === 'rmv') { S = S.filter(y => y[1] !== x[0]); A.step(`rmv(${x[0]}).`, V()); } else { const e = S.pop(); A.step(e ? `execTop(): the last entry is task ${e[1]} of user ${e[2]}.` : 'execTop(): the set is empty.', V(), A.text('Result', e ? e[2] : -1, e ? 'ok' : 'bad')); } }
}
A.scenario('Changed priority', '6 calls', () => run([[1, 101, 10], [2, 102, 20], [3, 103, 15]], [['add', 4, 104, 5], ['edit', 102, 8], ['exec'], ['rmv', 101], ['add', 5, 105, 15], ['exec']]));
''',
)],
spec=r'''
Tasks are `[userId, taskId, priority]`. Support `add(userId, taskId, priority)`, `edit(taskId, newPriority)`, `rmv(taskId)` and `execTop()`, which removes the task with the highest priority (for ties, the highest `taskId`) and returns its user, or -1 if there is none.

**Example**
```
tasks = [[1,101,10],[2,102,20],[3,103,15]]
add(4,104,5), edit(102,8), execTop() → 3, rmv(101), add(5,105,15), execTop() → 5
```

**Constraints**
* up to `10^5` tasks and `2 * 10^5` calls
''',
approach=r'''
**Lazy deletion.** A map holds the current user and priority of each task. `edit` updates the map and adds a new heap entry; `rmv` only deletes from the map. `execTop` removes entries until one agrees with the map.

* Time: **O(log n)** — amortized per call; every entry is removed once.
* Space: **O(n + c)** — tasks and up to one entry per change.
''',
tc="logn", sc="n",
java=r'''
public class TaskManager {

    private final MyHashMap<Integer, int[]> tasks = new MyHashMap<>(); // taskId -> user, priority
    private final PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(b[1], a[1])); // priority, taskId

    public TaskManager(List<List<Integer>> tasks) {
        for (List<Integer> t : tasks) add(t.get(0), t.get(1), t.get(2));
    }

    public void add(int userId, int taskId, int priority) {
        tasks.put(taskId, new int[]{userId, priority});
        heap.add(new int[]{priority, taskId});
    }

    public void edit(int taskId, int newPriority) {
        add(tasks.get(taskId)[0], taskId, newPriority);
    }

    public void rmv(int taskId) {
        tasks.remove(taskId);
    }

    public int execTop() {
        while (!heap.isEmpty()) {
            int[] top = heap.poll(), task = tasks.get(top[1]);
            if (task == null || task[1] != top[0]) continue;
            tasks.remove(top[1]);
            return task[0];
        }
        return -1;
    }
}
''',
test=r'''
class TaskManagerTest {

    @Test
    void examples() {
        TaskManager m = new TaskManager(List.of(List.of(1, 101, 10), List.of(2, 102, 20), List.of(3, 103, 15)));
        m.add(4, 104, 5);
        m.edit(102, 8);
        assertEquals(3, m.execTop());
        m.rmv(101);
        m.add(5, 105, 15);
        assertEquals(5, m.execTop());
        m.edit(104, 8);
        assertEquals(4, m.execTop());
        assertEquals(2, m.execTop());
        assertEquals(-1, m.execTop());
    }
}
''',
trace=r'''
function run(T, O) {
  const M = {}, H = []; const add = (u, t, p) => { M[t] = [u, p]; H.push([p, t]); H.sort((a, b) => b[0] - a[0] || b[1] - a[1]); }; T.forEach(x => add(...x)); const V = h => [A.map('current tasks', Object.fromEntries(Object.entries(M).map(([t, [u, p]]) => [t, `user ${u}, priority ${p}`])), { hl: h }), A.arr('heap (priority: task)', H.map(([p, t]) => `${p}: ${t}`), { noIdx: true, hl: Object.fromEntries(H.map(([p, t], i) => [i, M[t]?.[1] === p ? '' : 'bad'])) })]; A.step('All tasks are in the map and in the heap.', V()); for (const [o, ...x] of O) { if (o === 'add') { add(...x); A.step(`add(${x.join(', ')}).`, V(x[1])); } else if (o === 'edit') { add(M[x[0]][0], x[0], x[1]); A.step(`edit(${x.join(', ')}): a new entry, the old one is outdated.`, V(x[0])); } else if (o === 'rmv') { delete M[x[0]]; A.step(`rmv(${x[0]}): only delete it from the map.`, V()); } else { const d = []; let r = -1, k; while (H.length) { const [p, t] = H.shift(); if (M[t]?.[1] !== p) { d.push(`${p}: ${t}`); continue; } r = M[t][0]; k = t; delete M[t]; break; } A.step(`execTop(): ${d.length ? `skip the outdated ${d.join(', ')}; ` : ''}${r < 0 ? 'nothing is left' : `task ${k} of user ${r}`}.`, V(), A.text('Result', r, r < 0 ? 'bad' : 'ok')); } }
}
A.scenario('Changed priority', '6 calls', () => run([[1, 101, 10], [2, 102, 20], [3, 103, 15]], [['add', 4, 104, 5], ['edit', 102, 8], ['exec'], ['rmv', 101], ['add', 5, 105, 15], ['exec']]));
A.scenario('Until nothing is left', '4 calls', () => run([[1, 7, 5], [2, 8, 5]], [['exec'], ['edit', 7, 9], ['exec'], ['exec']]));
'''),

P(num=2791, slug="count-paths-that-can-form-a-palindrome-in-a-tree", title="Count Paths That Can Form a Palindrome in a Tree", diff="Hard", topic="Tree", cls="PalindromePaths",
idea="The parities of a path are the XOR of the masks of its two ends.",
vname="Letter parity from the root",
variants=[dict(
name="Compare all pairs of masks",
idea="Compute the masks and test every pair of nodes.",
approach=r'''
**Without a map.** `x & (x - 1)` removes the lowest 1 bit; the result is 0 if there was at most one.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the masks.
''',
tc="n2", sc="n",
java=r'''
public class PalindromePaths {

    public long countPalindromePaths(List<Integer> parent, String s) {
        int n = parent.size();
        int[] mask = new int[n];
        long pairs = 0;
        for (int i = 0; i < n; i++) {
            for (int v = i; v > 0; v = parent.get(v)) mask[i] ^= 1 << s.charAt(v) - 'a';
            for (int j = 0; j < i; j++) {
                int odd = mask[i] ^ mask[j];
                if ((odd & odd - 1) == 0) pairs++;
            }
        }
        return pairs;
    }
}
''',
trace=r'''
function run(P, s) {
  const n = P.length, L = [...new Set(s.slice(1))].sort(), M = P.map((_, i) => { let m = 0; for (let v = i; v > 0; v = P[v]) m ^= 1 << L.indexOf(s[v]); return m; }), T = m => L.filter((_, b) => m >> b & 1).join('') || '∅'; let t = 0; A.step('Letters with an odd count on the way from the root to each node.', A.arr('parent', P), A.arr('odd letters', M.map(T))); for (let i = 1; i < n; i++) { const D = M.map((q, j) => (j < i ? T(q ^ M[i]) : '')), h = {}; let e = 0; for (let j = 0; j < i; j++) { const x = M[i] ^ M[j], o = !(x & (x - 1)); h[j] = o ? 'ok' : 'bad'; if (o) e++; } t += e; A.step(`Paths from ${i}: ${e} with at most one odd letter.`, A.arr('odd letters', M.map(T), { hl: { [i]: 'cur' } }), A.arr(`odd letters on the path to ${i}`, D, { hl: h }), A.vars({ pairs: t })); } A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Six nodes', '"acaabc"', () => run([-1, 0, 0, 1, 1, 2], 'acaabc'));
''',
)],
spec=r'''
A tree is given by `parent`; `s[i]` is the letter on the edge from `i` to its parent. Return the number of pairs `u < v` for which the letters on the path between them can be rearranged into a palindrome.

**Example**
```
parent = [-1,0,0,1,1,2], s = "acaabc" → 8
parent = [-1,0,0,0,0], s = "aaaaa"    → 10
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Bit masks.** For every node, bit `c` tells whether letter `c` occurs an odd number of times on the way from the root. On the path `u–v`, the common part cancels out: its parity mask is `mask[u] ^ mask[v]`. A palindrome allows at most one odd letter. So for each node, count earlier nodes with the same mask or a mask that differs in one of the 26 bits.

* Time: **O(26 · n)** — 27 lookups per node.
* Space: **O(n)** — masks and map.
''',
tc="n", sc="n",
java=r'''
public class PalindromePaths {

    private int[] mask;

    public long countPalindromePaths(List<Integer> parent, String s) {
        mask = new int[parent.size()];
        Arrays.fill(mask, -1);
        mask[0] = 0;
        MyHashMap<Integer, Integer> seen = new MyHashMap<>();
        long pairs = 0;
        for (int i = 0; i < mask.length; i++) {
            int m = maskOf(i, parent, s);
            pairs += seen.getOrDefault(m, 0);
            for (int bit = 0; bit < 26; bit++) pairs += seen.getOrDefault(m ^ 1 << bit, 0);
            seen.merge(m, 1, Integer::sum);
        }
        return pairs;
    }

    private int maskOf(int node, List<Integer> parent, String s) {
        Deque<Integer> path = new ArrayDeque<>();
        for (; mask[node] < 0; node = parent.get(node)) path.push(node);
        int m = mask[node];
        while (!path.isEmpty()) {
            int next = path.pop();
            m ^= 1 << s.charAt(next) - 'a';
            mask[next] = m;
            node = next;
        }
        return mask[node];
    }
}
''',
test=r'''
class PalindromePathsTest {

    private final PalindromePaths solution = new PalindromePaths();

    @Test
    void examples() {
        assertEquals(8L, solution.countPalindromePaths(List.of(-1, 0, 0, 1, 1, 2), "acaabc"));
        assertEquals(10L, solution.countPalindromePaths(List.of(-1, 0, 0, 0, 0), "aaaaa"));
        assertEquals(0L, solution.countPalindromePaths(List.of(-1), "a"));
        assertEquals(2L, solution.countPalindromePaths(List.of(-1, 2, 0), "xba"));
    }
}
''',
trace=r'''
function run(P, s, X) {
  const n = P.length, N = X.map(([x, y], i) => ({ id: i, label: i, x, y })), E = P.map((p, i) => [p, i, s[i]]).slice(1), M = P.map((_, i) => { let m = 0; for (let v = i; v > 0; v = P[v]) m ^= 1 << s.charCodeAt(v) - 97; return m; }), T = m => [...'abcdefghijklmnopqrstuvwxyz'].filter((_, b) => m >> b & 1).join('') || '∅'; A.step('The letters are on the edges.', A.graph('tree', N, E)); A.step('Letters with an odd count on the way from the root.', A.graph('tree', N, E), A.arr('odd letters by node', M.map(T))); const S = {}; let t = 0; M.forEach((m, i) => { const h = { [i]: 'cur' }; let e = 0; M.slice(0, i).forEach((q, j) => { const x = m ^ q; if (!(x & (x - 1))) { h[j] = 'ok'; e++; } }); t += e; S[T(m)] = (S[T(m)] || 0) + 1; A.step(`Node ${i} with ${T(m)}: ${e} earlier node${e === 1 ? '' : 's'} differ${e === 1 ? 's' : ''} in at most one letter.`, A.graph('tree', N, E, { hl: h }), A.map('nodes by odd letters', S, { hl: T(m) }), A.vars({ pairs: t })); }); A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Six nodes', '"acaabc"', () => run([-1, 0, 0, 1, 1, 2], 'acaabc', [[190, 30], [100, 115], [280, 115], [40, 205], [160, 205], [280, 205]]));
A.scenario('Only one letter', '"aaaa"', () => run([-1, 0, 0, 0], 'aaaa', [[190, 40], [80, 170], [190, 170], [300, 170]]));
'''),

P(num=1095, slug="find-in-mountain-array", title="Find in Mountain Array", diff="Hard", topic="Binary Search", cls="FindInMountainArray",
idea="Find the peak first, then search the rising and the falling side.",
vname="Three binary searches",
variants=[dict(
name="Read from the left",
idea="Go through the array until the target appears.",
approach=r'''
**Linear search.** Correct, but with up to 10 000 calls of `get` it breaks the limit of 100.

* Time: **O(n)** — up to `n` calls.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FindInMountainArray {

    interface MountainArray {
        int get(int index);

        int length();
    }

    public int findInMountainArray(int target, MountainArray mountainArr) {
        for (int i = 0; i < mountainArr.length(); i++) if (mountainArr.get(i) == target) return i;
        return -1;
    }
}
''',
trace=r'''
function run(a, t) {
  A.step(`Read from the left until ${t} appears.`, A.arr('mountain', a)); for (let i = 0; i < a.length; i++) { const o = a[i] === t; A.step(`${a[i]} ${o ? 'is the target' : 'is not the target'}.`, A.arr('mountain', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ 'calls of get': i + 1 })); if (o) { A.step(`Smallest index ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('The target does not occur.', A.text('Result', -1, 'bad'));
}
A.scenario('Only on the falling side', 'target 6', () => run([2, 5, 9, 12, 8, 6, 4, 1], 6));
''',
)],
spec=r'''
A mountain array rises strictly to a peak and then falls strictly. It can only be read by `get(index)` and `length()`, with at most 100 calls of `get`. Return the smallest index with the value `target`, or -1.

**Example**
```
[1,2,3,4,5,3,1], target = 3 → 2
[0,1,2,4,2,1], target = 3   → -1
```

**Constraints**
* `3 <= length <= 10^4`
''',
approach=r'''
**Peak, left, right.** Compare neighbours to find the peak: if `get(m) < get(m + 1)`, it lies to the right. Search the rising part up to the peak; only if the target is not there, search the falling part with the comparison reversed. This takes at most about 14 · 4 calls.

* Time: **O(log n)** — three binary searches.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class FindInMountainArray {

    interface MountainArray {
        int get(int index);

        int length();
    }

    public int findInMountainArray(int target, MountainArray mountainArr) {
        int lo = 0, hi = mountainArr.length() - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (mountainArr.get(mid) < mountainArr.get(mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        int peak = lo, left = search(mountainArr, target, 0, peak, 1);
        return left >= 0 ? left : search(mountainArr, target, peak, mountainArr.length() - 1, -1);
    }

    private int search(MountainArray a, int target, int lo, int hi, int sign) {
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1, compare = sign * Integer.compare(a.get(mid), target);
            if (compare == 0) return mid;
            if (compare < 0) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
}
''',
test=r'''
class FindInMountainArrayTest {

    private final FindInMountainArray solution = new FindInMountainArray();

    private int find(int target, int... a) {
        return solution.findInMountainArray(target, new FindInMountainArray.MountainArray() {
            public int get(int index) {
                return a[index];
            }

            public int length() {
                return a.length;
            }
        });
    }

    @Test
    void examples() {
        assertEquals(2, find(3, 1, 2, 3, 4, 5, 3, 1));
        assertEquals(-1, find(3, 0, 1, 2, 4, 2, 1));
        assertEquals(3, find(9, 1, 3, 5, 9, 2));
        assertEquals(4, find(2, 1, 3, 5, 9, 2));
        assertEquals(0, find(1, 1, 5, 1));
    }
}
''',
trace=r'''
function run(a, t) {
  const n = a.length; let l = 0, h = n - 1, c = 0; A.step(`Look for ${t}. First find the peak.`, A.arr('mountain', a)); while (l < h) { const m = (l + h) >> 1, u = a[m] < a[m + 1]; c += 2; A.step(`${a[m]} ${u ? '<' : '>'} ${a[m + 1]}: the peak is ${u ? 'further right' : 'here or further left'}.`, A.arr('mountain', a, { range: [l, h], hl: { [m]: 'cur', [m + 1]: 'alt' } }), A.vars({ 'calls of get': c })); if (u) l = m + 1; else h = m; } const p = l; A.step(`Peak ${a[p]} at index ${p}.`, A.arr('mountain', a, { hl: { [p]: 'ok' } })); for (const [x, y, s] of [[0, p, 1], [p, n - 1, -1]]) { l = x; h = y; while (l <= h) { const m = (l + h) >> 1, d = s * (a[m] - t); c++; A.step(`${s > 0 ? 'Rising' : 'Falling'} side: ${a[m]} ${d === 0 ? 'is the target' : a[m] < t ? 'is too small' : 'is too large'}.`, A.arr('mountain', a, { range: [l, h], hl: { [m]: d ? 'cur' : 'ok' } }), A.vars({ 'calls of get': c })); if (!d) { A.step(`Smallest index ${m}.`, A.text('Result', m, 'ok')); return; } if (d < 0) l = m + 1; else h = m - 1; } } A.step('The target does not occur.', A.text('Result', -1, 'bad'));
}
A.scenario('Target on both sides', 'target 3', () => run([1, 2, 3, 4, 5, 3, 1], 3));
A.scenario('Only on the falling side', 'target 6', () => run([2, 5, 9, 12, 8, 6, 4, 1], 6));
'''),

P(num=1832, slug="check-if-the-sentence-is-pangram", title="Check if the Sentence Is Pangram", diff="Easy", topic="Strings", cls="Pangram",
idea="Set a bit for each letter; in the end, all 26 must be set.",
vname="One bit per letter",
variants=[dict(
name="Search each letter",
idea="Look for all 26 letters one after another.",
approach=r'''
**26 searches.** `indexOf` stops at the first occurrence; the first missing letter ends the check.

* Time: **O(26 · n)** — at most 26 passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class Pangram {

    public boolean checkIfPangram(String sentence) {
        for (char c = 'a'; c <= 'z'; c++) if (sentence.indexOf(c) < 0) return false;
        return true;
    }
}
''',
trace=r'''
function run(s) {
  A.step('Search the letters from a to z.', A.chars('sentence', s)); for (const c of 'abcdefghijklmnopqrstuvwxyz') { const i = s.indexOf(c); A.step(i < 0 ? `${c} does not occur.` : `${c} is at index ${i}.`, A.chars('sentence', s, { hl: { [i]: 'ok' } })); if (i < 0) { A.step('Not a pangram.', A.text('Result', false, 'bad')); return; } } A.step('Every letter occurs.', A.text('Result', true, 'ok'));
}
A.scenario('Stops early', '"abcdxyz"', () => run('abcdxyz'));
A.scenario('Pangram', 'the quick brown fox', () => run('thequickbrownfoxjumpsoverthelazydog'));
''',
)],
spec=r'''
Return whether `sentence` contains every letter from `a` to `z` at least once.

**Example**
```
"thequickbrownfoxjumpsoverthelazydog" → true
"leetcode"                            → false
```

**Constraints**
* `1 <= sentence.length <= 1000`, lowercase letters
''',
approach=r'''
**Bit mask.** Setting a bit twice changes nothing, so an `int` is a perfect set for 26 letters. Compare with `2^26 - 1`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one number.
''',
tc="n", sc="1",
java=r'''
public class Pangram {

    public boolean checkIfPangram(String sentence) {
        int seen = 0;
        for (char c : sentence.toCharArray()) seen |= 1 << c - 'a';
        return seen == (1 << 26) - 1;
    }
}
''',
test=r'''
class PangramTest {

    private final Pangram solution = new Pangram();

    @Test
    void examples() {
        assertTrue(solution.checkIfPangram("thequickbrownfoxjumpsoverthelazydog"));
        assertFalse(solution.checkIfPangram("leetcode"));
        assertTrue(solution.checkIfPangram("abcdefghijklmnopqrstuvwxyz"));
    }
}
''',
trace=r'''
function run(s) {
  const Z = [...'abcdefghijklmnopqrstuvwxyz'], S = new Set(); const V = c => A.chars('letters', Z, { hl: Object.fromEntries(Z.map((x, i) => [i, x === c ? 'cur' : S.has(x) ? 'ok' : ''])) }); A.step('Every letter has its own bit.', A.chars('sentence', s), V()); [...s].forEach((c, i) => { const n = !S.has(c); S.add(c); if (n) A.step(`${c} is new: ${S.size} of 26.`, A.chars('sentence', s, { hl: { [i]: 'cur' } }), V(c)); }); const o = S.size === 26; A.step(o ? 'All bits are set.' : `Missing: ${Z.filter(c => !S.has(c)).join(' ')}.`, V(), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Pangram', 'the quick brown fox', () => run('thequickbrownfoxjumpsoverthelazydog'));
A.scenario('Letters missing', '"leetcode"', () => run('leetcode'));
'''),

P(num=564, slug="find-the-closest-palindrome", title="Find the Closest Palindrome", diff="Hard", topic="Math", cls="ClosestPalindrome",
idea="Mirror the first half, once as it is and once raised or lowered by 1.",
vname="Five candidates",
variants=[dict(
name="Walk in both directions",
idea="Test n - 1, n + 1, n - 2, n + 2, … until a palindrome appears.",
approach=r'''
**Brute force.** Checking the smaller number first solves ties correctly. The distance can reach about `10^(d/2)`, so this is only usable up to roughly 14 digits.

* Time: **O(10^(d/2) · d)** — `d` digits.
* Space: **O(1)**
''',
tc="exp", sc="1",
java=r'''
public class ClosestPalindrome {

    public String nearestPalindromic(String n) {
        long number = Long.parseLong(n);
        for (long distance = 1; ; distance++) {
            if (number >= distance && isPalindrome(number - distance)) return String.valueOf(number - distance);
            if (isPalindrome(number + distance)) return String.valueOf(number + distance);
        }
    }

    private boolean isPalindrome(long x) {
        long reversed = 0;
        for (long rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
        return reversed == x;
    }
}
''',
trace=r'''
function run(s) {
  const x = +s, P = q => String(q) === [...String(q)].reverse().join(''); A.step(`Go away from ${x} in both directions.`, A.vars({ n: x })); for (let d = 1; ; d++) { const a = P(x - d), b = P(x + d); A.step(`Distance ${d}: ${x - d} ${a ? 'is' : 'is not'}, ${x + d} ${b ? 'is' : 'is not'} a palindrome.`, A.arr('numbers', [x - d, x, x + d], { noIdx: true, hl: { 0: a ? 'ok' : 'bad', 2: b ? 'ok' : 'bad' } })); if (a || b) { const r = a ? x - d : x + d; if (a && b) A.step('Equal distance: take the smaller one.', A.arr('numbers', [x - d, x, x + d], { noIdx: true, hl: { 0: 'ok' } })); A.step(`Closest palindrome: ${r}.`, A.text('Result', r, 'ok')); return; } }
}
A.scenario('Several steps', '"226"', () => run('226'));
A.scenario('Longer walk', '"1230"', () => run('1230'));
''',
)],
spec=r'''
`n` is a number as a string. Return the closest palindrome that is not `n` itself; for equal distances, the smaller one.

**Example**
```
"123" → "121"
"1"   → "0"
```

**Constraints**
* up to `18` digits, `1 <= n < 10^18`
''',
approach=r'''
**Only a few can be closest.** Mirroring the first half (with the middle digit) keeps the high digits, so the result is close. If the mirror image is `n` itself or lies on the far side, the prefix plus or minus 1 is better. If the number of digits changes, the candidates are `99…9` with one digit less and `10…01` with one more. Compare the five.

* Time: **O(d)** — `d` digits, a constant number of candidates.
* Space: **O(d)** — the strings.
''',
tc="n", sc="n",
java=r'''
public class ClosestPalindrome {

    public String nearestPalindromic(String n) {
        int d = n.length();
        long number = Long.parseLong(n), prefix = Long.parseLong(n.substring(0, (d + 1) / 2));
        long[] candidates = {power(d - 1) - 1, power(d) + 1, mirror(prefix - 1, d), mirror(prefix, d), mirror(prefix + 1, d)};
        long best = -1;
        for (long c : candidates) {
            if (c == number || c < 0) continue;
            long now = Math.abs(c - number), before = Math.abs(best - number);
            if (best < 0 || now < before || now == before && c < best) best = c;
        }
        return String.valueOf(best);
    }

    private long mirror(long prefix, int digits) {
        long result = prefix;
        for (long rest = digits % 2 == 0 ? prefix : prefix / 10; rest > 0; rest /= 10) result = 10 * result + rest % 10;
        return result;
    }

    private long power(int exponent) {
        long p = 1;
        while (exponent-- > 0) p *= 10;
        return p;
    }
}
''',
test=r'''
class ClosestPalindromeTest {

    private final ClosestPalindrome solution = new ClosestPalindrome();

    @Test
    void examples() {
        assertEquals("121", solution.nearestPalindromic("123"));
        assertEquals("0", solution.nearestPalindromic("1"));
        assertEquals("9", solution.nearestPalindromic("10"));
        assertEquals("9", solution.nearestPalindromic("11"));
        assertEquals("101", solution.nearestPalindromic("99"));
        assertEquals("999", solution.nearestPalindromic("1000"));
        assertEquals("1001", solution.nearestPalindromic("999"));
        assertEquals("88", solution.nearestPalindromic("89"));
        assertEquals("12344321", solution.nearestPalindromic("12345678"));
    }
}
''',
trace=r'''
function run(s) {
  const d = s.length, x = Number(s), p = Number(s.slice(0, Math.ceil(d / 2))), mi = q => { let r = q; for (let t = d % 2 ? Math.floor(q / 10) : q; t > 0; t = Math.floor(t / 10)) r = 10 * r + t % 10; return r; }; const C = [[10 ** (d - 1) - 1, 'one digit less'], [10 ** d + 1, 'one digit more'], [mi(p - 1), `mirror ${p - 1}`], [mi(p), `mirror ${p}`], [mi(p + 1), `mirror ${p + 1}`]]; A.step(`The first half is ${p}.`, A.chars('n', s, { range: [0, Math.ceil(d / 2) - 1] })); let b = -1; const L = C.map(c => `${c[0]} (${c[1]})`); A.step('Five candidates.', A.arr('candidates', L)); C.forEach(([c, t], i) => { if (c === x) { A.step(`${c} is the number itself: not allowed.`, A.arr('candidates', L, { hl: { [i]: 'bad' } })); return; } const n = Math.abs(c - x), o = Math.abs(b - x), w = b < 0 || n < o || (n === o && c < b); if (w) b = c; A.step(`${c} has the distance ${n}${w ? ': the best so far' : ''}.`, A.arr('candidates', L, { hl: { [i]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); }); A.step(`Closest palindrome: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Middle digit changes', '"123"', () => run('123'));
A.scenario('Already a palindrome', '"1221"', () => run('1221'));
A.scenario('Fewer digits', '"1000"', () => run('1000'));
'''),

P(num=2657, slug="find-the-prefix-common-array-of-two-arrays", title="Find the Prefix Common Array of Two Arrays", diff="Medium", topic="Counting", cls="PrefixCommonArray",
idea="A number is common as soon as it has been seen for the second time.",
vname="Count numbers seen twice",
variants=[dict(
name="Intersect bit sets",
idea="Represent both prefixes as bits and count the common ones.",
approach=r'''
**Up to 63 values.** Every prefix is a `long` with one bit per value. The AND of both holds the common values; `bitCount` counts them. The limit of 50 makes this possible.

* Time: **O(n)** — constant work per index.
* Space: **O(1)** — two numbers besides the result.
''',
tc="n", sc="1",
java=r'''
public class PrefixCommonArray {

    public int[] findThePrefixCommonArray(int[] A, int[] B) {
        int[] out = new int[A.length];
        long a = 0, b = 0;
        for (int i = 0; i < A.length; i++) {
            a |= 1L << A[i];
            b |= 1L << B[i];
            out[i] = Long.bitCount(a & b);
        }
        return out;
    }
}
''',
trace=r'''
function run(a, b) {
  const n = a.length, F = s => [...Array(n).keys()].map(i => (s.has(i + 1) ? 1 : 0)), P = new Set(), Q = new Set(), o = a.map(() => ''); A.step('One bit for each value from 1 to n.', A.arr('A', a), A.arr('B', b)); a.forEach((x, i) => { P.add(x); Q.add(b[i]); const c = F(P).map((p, j) => p & F(Q)[j]); o[i] = c.reduce((p, q) => p + q); A.step(`Set the bits for ${x} in A and ${b[i]} in B: ${o[i]} in common.`, A.arr('bits of A', F(P), { noIdx: true }), A.arr('bits of B', F(Q), { noIdx: true }), A.arr('common', c, { noIdx: true, hl: Object.fromEntries(c.map((y, j) => [j, y ? 'ok' : ''])) }), A.arr('C', o)); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Four numbers', 'n = 4', () => run([1, 3, 2, 4], [3, 1, 2, 4]));
''',
)],
spec=r'''
`A` and `B` are permutations of `1 … n`. Return the array `C` in which `C[i]` is the number of values that occur in both `A[0..i]` and `B[0..i]`.

**Example**
```
A = [1,3,2,4], B = [3,1,2,4] → [0,2,3,4]
A = [2,3,1], B = [3,1,2]     → [0,1,3]
```

**Constraints**
* `1 <= n <= 50`
''',
approach=r'''
**One marker array.** Every value occurs exactly once in each array. Mark `A[i]` and `B[i]`; if a value is already marked, its other copy came before, so the number of common values grows by 1.

* Time: **O(n)** — two values per index.
* Space: **O(n)** — the markers.
''',
tc="n", sc="n",
java=r'''
public class PrefixCommonArray {

    public int[] findThePrefixCommonArray(int[] A, int[] B) {
        boolean[] seen = new boolean[A.length + 1];
        int[] out = new int[A.length];
        int common = 0;
        for (int i = 0; i < A.length; i++) {
            for (int x : new int[]{A[i], B[i]}) {
                if (seen[x]) common++;
                seen[x] = true;
            }
            out[i] = common;
        }
        return out;
    }
}
''',
test=r'''
class PrefixCommonArrayTest {

    private final PrefixCommonArray solution = new PrefixCommonArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 2, 3, 4}, solution.findThePrefixCommonArray(new int[]{1, 3, 2, 4}, new int[]{3, 1, 2, 4}));
        assertArrayEquals(new int[]{0, 1, 3}, solution.findThePrefixCommonArray(new int[]{2, 3, 1}, new int[]{3, 1, 2}));
        assertArrayEquals(new int[]{1}, solution.findThePrefixCommonArray(new int[]{1}, new int[]{1}));
    }
}
''',
trace=r'''
function run(a, b) {
  const S = {}, o = a.map(() => ''); let c = 0; A.step('Count how often each value was seen.', A.arr('A', a), A.arr('B', b)); a.forEach((x, i) => { const t = []; for (const y of [x, b[i]]) { S[y] = (S[y] || 0) + 1; if (S[y] === 2) { c++; t.push(y); } } o[i] = c; A.step(`Values ${x} and ${b[i]}: ${t.length ? `${t.join(' and ')} now seen twice` : 'nothing is complete'}.`, A.arr('A', a, { hl: { [i]: 'cur' } }), A.arr('B', b, { hl: { [i]: 'cur' } }), A.map('times seen', S), A.arr('C', o, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Four numbers', 'n = 4', () => run([1, 3, 2, 4], [3, 1, 2, 4]));
A.scenario('Opposite order', 'n = 5', () => run([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]));
'''),
]
