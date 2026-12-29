PROBLEMS = [
P(num=2035, slug="partition-array-into-two-arrays-to-minimize-sum-difference", title="Partition Array Into Two Arrays to Minimize Sum Difference", diff="Hard", topic="Two Pointers", cls="MinimumPartitionDifference",
idea="Split the input into two halves, list the subset sums of each by size, and pair them up.",
vname="Meet in the middle",
variants=[dict(
name="Choose n numbers directly",
idea="Go through the numbers and put each one in the first or the second array.",
approach=r'''
**Brute force.** Give each number a plus or minus sign, with exactly `n` of each. The difference is the absolute value of the signed sum.

* Time: **O(4^n)** — nearly all ways to choose half of 2n numbers.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MinimumPartitionDifference {

    public int minimumDifference(int[] nums) {
        return choose(nums, 0, nums.length / 2, nums.length / 2, 0);
    }

    private int choose(int[] nums, int i, int plus, int minus, int diff) {
        if (i == nums.length) return Math.abs(diff);
        int best = Integer.MAX_VALUE;
        if (plus > 0) best = choose(nums, i + 1, plus - 1, minus, diff + nums[i]);
        if (minus > 0) best = Math.min(best, choose(nums, i + 1, plus, minus - 1, diff - nums[i]));
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length / 2; let best = Infinity; A.step(`Put ${n} numbers in each array, in every possible way.`, A.arr('nums', a));
  (function f(i, s, d) { if (i === a.length) { best = Math.min(best, Math.abs(d)); A.step(`{${a.filter((_, k) => s[k] > 0)}} and {${a.filter((_, k) => s[k] < 0)}}: difference ${Math.abs(d)}.`, A.arr('nums', a, { hl: Object.fromEntries(s.map((x, k) => [k, x > 0 ? 'sel' : 'alt'])) }), A.vars({ best })); return; } if (s.filter(x => x > 0).length < n) f(i + 1, [...s, 1], d + a[i]); if (s.filter(x => x < 0).length < n) f(i + 1, [...s, -1], d - a[i]); })(0, [], 0);
  A.step(`Smallest difference: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Four numbers', '[3,9,7,3]', () => run([3, 9, 7, 3]));
''',
)],
spec=r'''
Divide the `2n` integers of `nums` into two arrays of length `n` so that the absolute difference of their sums is as small as possible. Return that difference.

**Example**
```
[3,9,7,3]        → 2
[-36,36]         → 72
[2,-1,0,4,-2,-9] → 0
```

**Constraints**
* `1 <= n <= 15`, `-10^7 <= nums[i] <= 10^7`
''',
approach=r'''
**Half and half.** Choosing `k` numbers from the left half means choosing `n - k` from the right half. For each `k`, list the sums of both kinds. The chosen total should be as close as possible to half of everything: sort both lists and move two pointers
towards each other.

* Time: **O(n · 2^n)** — subset sums and sorting of 2^n values per half.
* Space: **O(2^n)** — the sums.
''',
tc="exp", sc="exp",
java=r'''
public class MinimumPartitionDifference {

    public int minimumDifference(int[] nums) {
        int n = nums.length / 2, total = 0;
        for (int x : nums) total += x;
        List<List<Integer>> left = sums(nums, 0, n), right = sums(nums, n, n);
        int best = Integer.MAX_VALUE;
        for (int k = 0; k <= n; k++) {
            List<Integer> a = left.get(k), b = right.get(n - k);
            Collections.sort(a);
            Collections.sort(b);
            for (int i = 0, j = b.size() - 1; i < a.size() && j >= 0; ) {
                int diff = 2 * (a.get(i) + b.get(j)) - total;
                best = Math.min(best, Math.abs(diff));
                if (diff < 0) i++;
                else j--;
            }
        }
        return best;
    }

    private List<List<Integer>> sums(int[] nums, int from, int n) {
        List<List<Integer>> bySize = new ArrayList<>();
        for (int k = 0; k <= n; k++) bySize.add(new ArrayList<>());
        int[] sum = new int[1 << n];
        bySize.getFirst().add(0);
        for (int mask = 1; mask < 1 << n; mask++) {
            sum[mask] = sum[mask & (mask - 1)] + nums[from + Integer.numberOfTrailingZeros(mask)];
            bySize.get(Integer.bitCount(mask)).add(sum[mask]);
        }
        return bySize;
    }
}
''',
test=r'''
class MinimumPartitionDifferenceTest {

    private final MinimumPartitionDifference solution = new MinimumPartitionDifference();

    @Test
    void examples() {
        assertEquals(2, solution.minimumDifference(new int[]{3, 9, 7, 3}));
        assertEquals(72, solution.minimumDifference(new int[]{-36, 36}));
        assertEquals(0, solution.minimumDifference(new int[]{2, -1, 0, 4, -2, -9}));
        assertEquals(1, solution.minimumDifference(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length / 2, T = a.reduce((x, y) => x + y), S = h => { const r = Array.from({ length: n + 1 }, () => []); for (let m = 0; m < 1 << n; m++) { let s = 0, c = 0; h.forEach((x, i) => { if (m >> i & 1) { s += x; c++; } }); r[c].push(s); } return r.map(x => x.sort((p, q) => p - q)); }, L = S(a.slice(0, n)), R = S(a.slice(n)); let best = Infinity;
  A.step(`Total ${T}. One array should come close to ${T / 2}.`, A.arr('nums', a, { range: [0, n - 1] })); A.step('Subset sums of each half, grouped by how many numbers are used.', A.map('left half', Object.fromEntries(L.map((x, i) => [`${i} numbers`, x]))), A.map('right half', Object.fromEntries(R.map((x, i) => [`${i} numbers`, x]))));
  for (let k = 0; k <= n; k++) for (let i = 0, j = R[n - k].length - 1; i < L[k].length && j >= 0;) { const d = 2 * (L[k][i] + R[n - k][j]) - T; best = Math.min(best, Math.abs(d)); A.step(`${k} from the left, ${n - k} from the right: ${L[k][i]} + ${R[n - k][j]} gives difference ${Math.abs(d)}. ${d < 0 ? 'Too small: next larger on the left.' : 'Large enough: next smaller on the right.'}`, A.arr(`left sums of ${k}`, L[k], { hl: { [i]: 'cur' } }), A.arr(`right sums of ${n - k}`, R[n - k], { hl: { [j]: 'cur' } }), A.vars({ best })); if (d < 0) i++; else j--; }
  A.step(`Smallest difference: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Four numbers', '[3,9,7,3]', () => run([3, 9, 7, 3]));
A.scenario('Perfect split', '[2,-1,0,4,-2,-9]', () => run([2, -1, 0, 4, -2, -9]));
'''),

P(num=2858, slug="minimum-edge-reversals-so-every-node-is-reachable", title="Minimum Edge Reversals So Every Node Is Reachable", diff="Hard", topic="Graph DFS", cls="MinEdgeReversals",
idea="Count reversals for one root; moving the root over an edge changes the count by exactly one.",
vname="Reroot the tree",
variants=[dict(
name="One search per node",
idea="Walk the whole tree from each node and count the edges that point the wrong way.",
approach=r'''
**Brute force.** A depth-first search from every node adds 1 for each edge used against its direction.

* Time: **O(n²)** — `n` walks over `n - 1` edges.
* Space: **O(n)** — adjacency and recursion.
''',
tc="n2", sc="n",
java=r'''
public class MinEdgeReversals {

    private List<List<int[]>> adj;

    public int[] minEdgeReversals(int n, int[][] edges) {
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[]{e[1], 0});
            adj.get(e[1]).add(new int[]{e[0], 1});
        }
        int[] answer = new int[n];
        for (int i = 0; i < n; i++) answer[i] = walk(i, -1);
        return answer;
    }

    private int walk(int u, int parent) {
        int cost = 0;
        for (int[] e : adj.get(u)) if (e[0] != parent) cost += e[1] + walk(e[0], u);
        return cost;
    }
}
''',
trace=r'''
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), ans = []; A.step('Start a walk at every node.', A.graph('graph', N, E, { directed: true }));
  for (let r = 0; r < n; r++) { const bad = []; (function f(u, p) { E.forEach(([a, b]) => { if (a === u && b !== p) f(b, u); if (b === u && a !== p) { bad.push(`${a}→${b}`); f(a, u); } }); })(r, -1); ans.push(bad.length); A.step(`From ${r}: ${bad.length ? `reverse ${bad.join(', ')}` : 'every edge already points away'}.`, A.graph('graph', N, E, { directed: true, hl: { [r]: 'cur' } }), A.arr('answer', ans)); }
  A.step(`Answers: [${ans}].`, A.arr('Result', ans));
}
A.scenario('Four nodes', '2→0, 2→1, 1→3', () => run(4, [[2, 0], [2, 1], [1, 3]], [[80, 150], [260, 150], [170, 50], [260, 250]]));
''',
)],
spec=r'''
A directed graph with `n` nodes would be a tree if its edges had no direction. For every node `i` on its own, return the minimum number of edges to reverse so that all nodes can be reached from `i`.

**Example**
```
n = 4, [[2,0],[2,1],[1,3]] → [1,1,0,2]
n = 3, [[1,2],[2,0]]       → [2,0,1]
```

**Constraints**
* `2 <= n <= 10^5`
''',
approach=r'''
**Rerooting.** With root 0, every edge must point away from the root; those that do not cost 1. If the root moves from `u` to its neighbour `v`, only the edge between them changes its role: if it is `u → v` it now points the wrong way (+1), otherwise it is
now right (−1).

* Time: **O(n)** — two walks over the tree.
* Space: **O(n)** — adjacency and queue.
''',
tc="n", sc="n",
java=r'''
public class MinEdgeReversals {

    public int[] minEdgeReversals(int n, int[][] edges) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[]{e[1], 0});
            adj.get(e[1]).add(new int[]{e[0], 1}); // going against the edge costs one reversal
        }
        int[] order = new int[n], parent = new int[n], answer = new int[n], cost = new int[n];
        Arrays.fill(parent, -1);
        for (int i = 0, size = 1; i < size; i++) {
            int u = order[i];
            for (int[] e : adj.get(u)) {
                if (e[0] == parent[u]) continue;
                parent[e[0]] = u;
                cost[e[0]] = e[1];
                answer[0] += e[1];
                order[size++] = e[0];
            }
        }
        for (int i = 1; i < n; i++) {
            int v = order[i];
            answer[v] = answer[parent[v]] + (cost[v] == 0 ? 1 : -1);
        }
        return answer;
    }
}
''',
test=r'''
class MinEdgeReversalsTest {

    private final MinEdgeReversals solution = new MinEdgeReversals();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 1, 0, 2}, solution.minEdgeReversals(4, new int[][]{{2, 0}, {2, 1}, {1, 3}}));
        assertArrayEquals(new int[]{2, 0, 1}, solution.minEdgeReversals(3, new int[][]{{1, 2}, {2, 0}}));
        assertArrayEquals(new int[]{0, 1}, solution.minEdgeReversals(2, new int[][]{{0, 1}}));
    }
}
''',
trace=r'''
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), ans = new Array(n).fill('·'), adj = i => E.flatMap(([a, b]) => (a === i ? [[b, 0]] : b === i ? [[a, 1]] : [])), par = { 0: -1 }, cost = {}, ord = [0]; let s = 0; const V = hl => [A.graph('graph', N, E, { directed: true, hl }), A.arr('answer', ans)];
  A.step('First solve it for root 0: every edge must point away from it.', V({ 0: 'cur' })); for (let i = 0; i < ord.length; i++) for (const [v, c] of adj(ord[i])) if (v !== par[ord[i]]) { par[v] = ord[i]; cost[v] = c; s += c; ord.push(v); A.step(`Edge between ${ord[i]} and ${v} points ${c ? 'towards the root: one reversal' : 'away from the root: fine'}.`, V({ [ord[i]]: 'sel', [v]: c ? 'bad' : 'ok' }), A.vars({ reversals: s })); }
  ans[0] = s; A.step(`Root 0 needs ${s}.`, V({ 0: 'ok' })); for (const v of ord.slice(1)) { ans[v] = ans[par[v]] + (cost[v] ? -1 : 1); A.step(`Move the root from ${par[v]} to ${v}: only their edge changes, ${cost[v] ? 'and it is right now (−1)' : 'and it is wrong now (+1)'}.`, V({ [par[v]]: 'sel', [v]: 'cur' })); }
  A.step(`Answers: [${ans}].`, A.arr('Result', ans));
}
A.scenario('Four nodes', '2→0, 2→1, 1→3', () => run(4, [[2, 0], [2, 1], [1, 3]], [[80, 150], [260, 150], [170, 50], [260, 250]]));
A.scenario('A chain', '1→2→0', () => run(3, [[1, 2], [2, 0]], [[340, 90], [60, 90], [200, 90]]));
'''),

P(num=2385, slug="amount-of-time-for-binary-tree-to-be-infected", title="Amount of Time for Binary Tree to Be Infected", diff="Medium", topic="Binary Tree DFS", cls="TreeInfectionTime",
idea="Each node either knows how far below it the start lies, or how deep its clean subtree is; combine both on the way up.",
vname="One DFS with depth and distance", helpers=["TreeNode"],
variants=[dict(
name="Turn the tree into a graph and run BFS",
idea="Add the link to the parent, then spread minute by minute.",
approach=r'''
**Simulate.** A first walk builds neighbour lists that include parents. BFS from the start then infects one layer per minute.

* Time: **O(n)** — two walks.
* Space: **O(n)** — neighbour lists and queue.
''',
tc="n", sc="n",
java=r'''
public class TreeInfectionTime {

    public int amountOfTime(TreeNode root, int start) {
        MyHashMap<Integer, List<Integer>> next = new MyHashMap<>();
        build(root, null, next);
        MyHashSet<Integer> sick = new MyHashSet<>();
        List<Integer> layer = List.of(start);
        sick.add(start);
        int minutes = -1;
        while (!layer.isEmpty()) {
            minutes++;
            List<Integer> spread = new ArrayList<>();
            for (int x : layer) for (int y : next.get(x)) if (sick.add(y)) spread.add(y);
            layer = spread;
        }
        return minutes;
    }

    private void build(TreeNode n, TreeNode parent, MyHashMap<Integer, List<Integer>> next) {
        if (n == null) return;
        next.put(n.val, new ArrayList<>());
        if (parent != null) {
            next.get(n.val).add(parent.val);
            next.get(parent.val).add(n.val);
        }
        build(n.left, n, next);
        build(n.right, n, next);
    }
}
''',
trace=r'''
function run(arr, s) {
  const root = A.mkTree(arr), nb = new Map(); let st; (function f(n, p) { if (!n) return; nb.set(n, []); if (p) { nb.get(n).push(p); nb.get(p).push(n); } if (n.val === s) st = n; f(n.left, n); f(n.right, n); })(root, null);
  A.step('Every node can infect its children and its parent.', A.tree('tree', root)); const seen = new Set([st]); let L = [st], m = 0; const V = () => A.tree('tree', root, { hl: { ...Object.fromEntries([...seen].map(n => [n.id, 'bad'])), ...Object.fromEntries(L.map(n => [n.id, 'cur'])) } }); A.step(`Minute 0: node ${s} is infected.`, V(), A.vars({ minute: 0 }));
  for (; ;) { const N = []; L.forEach(x => nb.get(x).forEach(y => { if (!seen.has(y)) { seen.add(y); N.push(y); } })); if (!N.length) break; L = N; m++; A.step(`Minute ${m}: ${N.map(n => n.val).join(', ')}.`, V(), A.vars({ minute: m })); }
  A.step(`Everything is infected after ${m} minutes.`, A.text('Result', m, 'ok'));
}
A.scenario('Start in the middle', 'start = 3', () => run([1, 5, 3, null, 4, 10, 6, 9, 2], 3));
''',
)],
spec=r'''
In a binary tree with unique values an infection starts at the node `start`. Every minute it spreads to all neighbours (children and parent). Return the minutes until the whole tree is infected.

**Example**
```
[1,5,3,null,4,10,6,9,2], start = 3 → 4
[1], start = 1                     → 0
```

**Constraints**
* up to `10^5` nodes
''',
approach=r'''
**Depth or negative distance.** The function returns the depth of a subtree without the start, and a negative number `-(d + 1)` if the start is `d` edges below. At an ancestor of the start, the other subtree of depth `h` is fully infected after `d + 1 + h`
minutes, with `d` measured from the child. At the start itself, the time is its own depth.

* Time: **O(n)** — every node once.
* Space: **O(h)** — recursion depth, the height of the tree.
''',
tc="n", sc="n",
java=r'''
public class TreeInfectionTime {

    private int minutes;

    public int amountOfTime(TreeNode root, int start) {
        minutes = 0;
        walk(root, start);
        return minutes;
    }

    /** Depth of a subtree without the start (0 for null); otherwise -(distance to the start + 1). */
    private int walk(TreeNode node, int start) {
        if (node == null) return 0;
        int l = walk(node.left, start), r = walk(node.right, start);
        if (node.val == start) {
            minutes = Math.max(l, r);
            return -1;
        }
        if (l >= 0 && r >= 0) return Math.max(l, r) + 1;
        int distance = -Math.min(l, r), other = Math.max(l, r);
        minutes = Math.max(minutes, distance + other);
        return -(distance + 1);
    }
}
''',
test=r'''
class TreeInfectionTimeTest {

    private final TreeInfectionTime solution = new TreeInfectionTime();

    @Test
    void examples() {
        assertEquals(4, solution.amountOfTime(TreeNode.of(1, 5, 3, null, 4, 10, 6, 9, 2), 3));
        assertEquals(0, solution.amountOfTime(TreeNode.of(1), 1));
        assertEquals(3, solution.amountOfTime(TreeNode.of(1, 2, null, 3, null, 4), 4));
        assertEquals(2, solution.amountOfTime(TreeNode.of(1, 2, 3), 2));
    }
}
''',
trace=r'''
function run(arr, s) {
  const root = A.mkTree(arr), hl = {}; let ans = 0; A.step(`The infection starts at ${s}. Collect depths and distances from the bottom up.`, A.tree('tree', root));
  const f = n => { if (!n) return 0; const l = f(n.left), r = f(n.right); let o, say; if (n.val === s) { ans = Math.max(l, r); o = -1; say = `The start: everything below it takes ${ans} minutes.`; } else if (l >= 0 && r >= 0) { o = Math.max(l, r) + 1; say = `No infection below ${n.val}: depth ${o}.`; } else { const d = -Math.min(l, r), h = Math.max(l, r); ans = Math.max(ans, d + h); o = -(d + 1); say = `${n.val} is infected after ${d} minute${d > 1 ? 's' : ''}; its other side of depth ${h} is done at ${d + h}.`; } hl[n.id] = 'cur'; A.step(say, A.tree('tree', root, { hl }), A.vars({ minutes: ans })); hl[n.id] = o < 0 ? 'bad' : 'sel'; return o; };
  f(root); A.step(`All infected after ${ans} minutes.`, A.text('Result', ans, 'ok'));
}
A.scenario('Start in the middle', 'start = 3', () => run([1, 5, 3, null, 4, 10, 6, 9, 2], 3));
A.scenario('Start at a leaf', 'start = 9', () => run([1, 5, 3, null, 4, 10, 6, 9, 2], 9));
'''),

P(num=546, slug="remove-boxes", title="Remove Boxes", diff="Hard", topic="Multidimensional DP", cls="RemoveBoxes",
idea="Remember how many boxes of the same colour wait to the left of the interval, ready to be removed with its first box.",
vname="Interval DP with a carried group",
variants=[dict(
name="Try every removal",
idea="Remove each group in turn and solve what is left.",
approach=r'''
**Brute force.** Every maximal group of equal boxes can go next. Recurse on the remaining boxes and take the best total.

* Time: **O(n!)** — the order of up to n groups.
* Space: **O(n²)** — one copy of the boxes per level.
''',
tc="exp", sc="n2",
java=r'''
public class RemoveBoxes {

    public int removeBoxes(int[] boxes) {
        int best = 0;
        for (int i = 0, j; i < boxes.length; i = j) {
            j = i;
            while (j < boxes.length && boxes[j] == boxes[i]) j++;
            int[] rest = new int[boxes.length - (j - i)];
            System.arraycopy(boxes, 0, rest, 0, i);
            System.arraycopy(boxes, j, rest, i, boxes.length - j);
            best = Math.max(best, (j - i) * (j - i) + removeBoxes(rest));
        }
        return best;
    }
}
''',
trace=r'''
function run(b) {
  let calls = 0; A.step('Try each group as the next one to remove.', A.arr('boxes', b));
  const f = (x, d) => { calls++; if (!x.length) return 0; const o = []; for (let i = 0, j; i < x.length; i = j) { j = i; while (j < x.length && x[j] === x[i]) j++; o.push([i, j, (j - i) ** 2 + f([...x.slice(0, i), ...x.slice(j)], d + 1)]); } const m = o.reduce((p, q) => q[2] > p[2] ? q : p); if (x.length > 1) A.step(`With [${x}]: best is to remove [${x.slice(m[0], m[1])}] first, total ${m[2]}.`, A.arr('remaining', x, { hl: Object.fromEntries(x.map((_, i) => [i, i >= m[0] && i < m[1] ? 'ok' : ''])) }), A.vars({ calls })); return m[2]; };
  const r = f(b, 0); A.step(`Maximum: ${r}, after ${calls} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Clear the middle first', '[1,2,1,3]', () => run([1, 2, 1, 3]));
''',
)],
spec=r'''
In each round remove `k >= 1` neighbouring boxes of one colour for `k * k` points. Return the maximum total for removing all boxes.

**Example**
```
[1,3,2,2,2,3,4,3,1] → 23
[1,1,1]             → 9
```

**Constraints**
* `1 <= boxes.length <= 100`
''',
approach=r'''
**State (l, r, k).** `best(l, r, k)` is the most points for `boxes[l..r]` when `k` boxes of colour `boxes[l]` are attached to the left. Either remove these `k + 1` boxes now, or first clear the boxes between `l` and a later box `m` of the same colour, so that the group grows to `k + 1`
and joins `m`.

* Time: **O(n⁴)** — n³ states with up to n choices for `m`.
* Space: **O(n³)** — the memo.
''',
tc="exp", sc="n3",
java=r'''
public class RemoveBoxes {

    private int[] boxes;
    private int[][][] memo;

    public int removeBoxes(int[] boxes) {
        int n = boxes.length;
        this.boxes = boxes;
        memo = new int[n][n][n];
        return best(0, n - 1, 0);
    }

    private int best(int l, int r, int k) {
        if (l > r) return 0;
        if (memo[l][r][k] > 0) return memo[l][r][k];
        int start = l, group = k;
        while (l < r && boxes[l + 1] == boxes[l]) { // equal neighbours always go together
            l++;
            k++;
        }
        int points = (k + 1) * (k + 1) + best(l + 1, r, 0);
        for (int m = l + 1; m <= r; m++)
            if (boxes[m] == boxes[l]) points = Math.max(points, best(l + 1, m - 1, 0) + best(m, r, k + 1));
        return memo[start][r][group] = points;
    }
}
''',
test=r'''
class RemoveBoxesTest {

    private final RemoveBoxes solution = new RemoveBoxes();

    @Test
    void examples() {
        assertEquals(23, solution.removeBoxes(new int[]{1, 3, 2, 2, 2, 3, 4, 3, 1}));
        assertEquals(9, solution.removeBoxes(new int[]{1, 1, 1}));
        assertEquals(1, solution.removeBoxes(new int[]{1}));
        assertEquals(5, solution.removeBoxes(new int[]{1, 2, 1}));
        assertEquals(11, solution.removeBoxes(new int[]{1, 2, 1, 3, 1}));
    }
}
''',
trace=r'''
function run(b) {
  const memo = {}; const f = (l, r, k) => { if (l > r) return { p: 0, d: [] }; const key = `${l},${r},${k}`; if (memo[key]) return memo[key]; const idx = [l]; const x = f(l + 1, r, 0); let B = { p: (k + 1) ** 2 + x.p, m: -1, x }; for (let m = l + 1; m <= r; m++) if (b[m] === b[l]) { const y = f(l + 1, m - 1, 0), z = f(m, r, k + 1); if (y.p + z.p > B.p) B = { p: y.p + z.p, m, y, z }; } return (memo[key] = B); };
  const T = f(0, b.length - 1, 0); A.step('Should a box go now, or wait for more of its colour?', A.arr('boxes', b)); const left = new Set(b.map((_, i) => i)); let sum = 0;
  const play = (l, r, g) => { if (l > r) return; const s = f(l, r, g.length); if (s.m < 0) { const G = [...g, l]; sum += G.length ** 2; A.step(`Remove ${G.length} box${G.length > 1 ? 'es' : ''} of colour ${b[l]}: ${G.length}² = ${G.length ** 2} points.`, A.arr('boxes', b.map((x, i) => left.has(i) ? x : ''), { hl: Object.fromEntries(G.map(i => [i, 'ok'])) }), A.vars({ points: sum })); G.forEach(i => left.delete(i)); play(l + 1, r, []); } else { A.step(`Box ${l} (colour ${b[l]}) waits for box ${s.m}: clear what is between them first.`, A.arr('boxes', b.map((x, i) => left.has(i) ? x : ''), { range: [l, s.m], hl: { [l]: 'cur', [s.m]: 'cur' } }), A.vars({ points: sum })); play(l + 1, s.m - 1, []); play(s.m, r, [...g, l]); } };
  play(0, b.length - 1, []); A.step(`Maximum: ${T.p} points, from ${Object.keys(memo).length} solved states.`, A.text('Result', T.p, 'ok'));
}
A.scenario('LeetCode example', '[1,3,2,2,2,3,4,3,1]', () => run([1, 3, 2, 2, 2, 3, 4, 3, 1]));
A.scenario('Clear the middle first', '[1,2,1,3,1]', () => run([1, 2, 1, 3, 1]));
'''),

P(num=632, slug="smallest-range-covering-elements-from-k-lists", title="Smallest Range Covering Elements from K Lists", diff="Hard", topic="Heap", cls="SmallestRangeKLists",
idea="Hold one element of every list; the only way to shrink the range is to advance the smallest.",
vname="Heap with one element per list",
variants=[dict(
name="Merge and slide a window",
idea="Sort all numbers with their list number and find the shortest window that has every list.",
approach=r'''
**Minimum window.** After sorting, the answer is the shortest stretch that contains all `k` list numbers. Extend it to the right; while it is complete, record it and shrink from the left.

* Time: **O(N log N)** — sorting everything.
* Space: **O(N)** — the merged list.
''',
tc="nlogn", sc="n",
java=r'''
public class SmallestRangeKLists {

    public int[] smallestRange(List<List<Integer>> nums) {
        List<int[]> all = new ArrayList<>();
        for (int i = 0; i < nums.size(); i++) for (int x : nums.get(i)) all.add(new int[]{x, i});
        all.sort(Comparator.comparingInt(a -> a[0]));
        int[] count = new int[nums.size()], best = null;
        int left = 0, missing = nums.size();
        for (int[] e : all) {
            if (count[e[1]]++ == 0) missing--;
            while (missing == 0) {
                int[] f = all.get(left++);
                if (best == null || e[0] - f[0] < best[1] - best[0]) best = new int[]{f[0], e[0]};
                if (--count[f[1]] == 0) missing++;
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(L) {
  const a = L.flatMap((l, i) => l.map(x => [x, i])).sort((x, y) => x[0] - y[0]), c = L.map(() => 0); let l = 0, best = null; const V = (r, x) => [A.arr('numbers', a.map(e => e[0]), { ...(l <= r ? { range: [l, r] } : {}), hl: x }), A.arr('from list', a.map(e => e[1]), { noIdx: true })]; A.step('Merge all numbers and remember their list.', V(-1, {}));
  a.forEach((e, r) => { c[e[1]]++; if (c.every(Boolean)) { const s = l; while (c.every(Boolean)) { if (!best || e[0] - a[l][0] < best[1] - best[0]) best = [a[l][0], e[0]]; c[a[l][1]]--; l++; } A.step(`${e[0]} completes the window. Shrinking from the left gives [${a[l - 1][0]}, ${e[0]}].`, V(r, { [r]: 'cur', [l - 1]: 'ok' }), A.vars({ best: `[${best}]` })); } else A.step(`Add ${e[0]}. List${c.filter(x => !x).length > 1 ? 's' : ''} ${c.flatMap((x, i) => (x ? [] : [i])).join(', ')} still missing.`, V(r, { [r]: 'cur' })); });
  A.step(`Smallest range: [${best}].`, A.text('Result', `[${best}]`, 'ok'));
}
A.scenario('Three lists', '5, 4 and 4 numbers', () => run([[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]));
''',
)],
spec=r'''
Given `k` sorted lists, return the smallest range `[a, b]` containing at least one number of each. A range is smaller if it is shorter, or equally long with a smaller start.

**Example**
```
[[4,10,15,24,26],[0,9,12,20],[5,18,22,30]] → [20,24]
[[1,2,3],[1,2,3],[1,2,3]]                  → [1,1]
```

**Constraints**
* `1 <= k <= 3500`, lists of up to 50 numbers
''',
approach=r'''
**Move the minimum.** A min-heap holds the current element of each list, and a variable the largest of them. Together they give a valid range. Raising the maximum never helps, so replace the minimum by the next element of its list. When a list ends, no further
range can include it.

* Time: **O(N log k)** — `N` numbers in total.
* Space: **O(k)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class SmallestRangeKLists {

    public int[] smallestRange(List<List<Integer>> nums) {
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(a -> a[0])); // value, list, index
        int max = Integer.MIN_VALUE;
        for (int i = 0; i < nums.size(); i++) {
            int x = nums.get(i).getFirst();
            heap.add(new int[]{x, i, 0});
            max = Math.max(max, x);
        }
        int[] best = {heap.peek()[0], max};
        while (true) {
            int[] min = heap.poll();
            if (max - min[0] < best[1] - best[0]) best = new int[]{min[0], max};
            List<Integer> list = nums.get(min[1]);
            if (min[2] + 1 == list.size()) return best;
            int x = list.get(min[2] + 1);
            max = Math.max(max, x);
            heap.add(new int[]{x, min[1], min[2] + 1});
        }
    }
}
''',
test=r'''
class SmallestRangeKListsTest {

    private final SmallestRangeKLists solution = new SmallestRangeKLists();

    @Test
    void examples() {
        assertArrayEquals(new int[]{20, 24}, solution.smallestRange(List.of(List.of(4, 10, 15, 24, 26), List.of(0, 9, 12, 20), List.of(5, 18, 22, 30))));
        assertArrayEquals(new int[]{1, 1}, solution.smallestRange(List.of(List.of(1, 2, 3), List.of(1, 2, 3), List.of(1, 2, 3))));
        assertArrayEquals(new int[]{7, 7}, solution.smallestRange(List.of(List.of(7))));
        assertArrayEquals(new int[]{3, 10}, solution.smallestRange(List.of(List.of(1, 3), List.of(10, 20))));
    }
}
''',
trace=r'''
function run(L) {
  const p = L.map(() => 0); let best = null; A.step('Point at the first element of every list.', L.map((l, i) => A.arr(`list ${i}`, l, { hl: { 0: 'cur' } })));
  for (; ;) { const v = L.map((l, i) => l[p[i]]), mn = Math.min(...v), mx = Math.max(...v), i = v.indexOf(mn), w = !best || mx - mn < best[1] - best[0]; if (w) best = [mn, mx]; const end = p[i] + 1 === L[i].length; A.step(`Range [${mn}, ${mx}], length ${mx - mn}${w ? ': new best' : ''}. ${end ? `List ${i} has no more numbers: stop.` : `Advance the minimum in list ${i}.`}`, L.map((l, k) => A.arr(`list ${k}`, l, { hl: { [p[k]]: v[k] === mn ? 'ok' : v[k] === mx ? 'alt' : 'cur' } })), A.vars({ best: `[${best}]` })); if (end) break; p[i]++; }
  A.step(`Smallest range: [${best}].`, A.text('Result', `[${best}]`, 'ok'));
}
A.scenario('Three lists', '5, 4 and 4 numbers', () => run([[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]));
A.scenario('Equal lists', '[1,2,3] three times', () => run([[1, 2, 3], [1, 2, 3], [1, 2, 3]]));
'''),

P(num=1192, slug="critical-connections-in-a-network", title="Critical Connections in a Network", diff="Hard", topic="Graph DFS", cls="CriticalConnections",
idea="A tree edge is a bridge if nothing below it has a second way back up.",
vname="Tarjan's bridges",
variants=[dict(
name="Remove each connection",
idea="Leave out one edge at a time and check whether the network is still connected.",
approach=r'''
**Direct test.** For each edge, run a graph search without it. If not every server is reached, the edge is critical.

* Time: **O(e · (n + e))** — one search per edge.
* Space: **O(n + e)** — adjacency lists.
''',
tc="n2", sc="n",
java=r'''
public class CriticalConnections {

    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> c : connections) {
            adj.get(c.get(0)).add(c.get(1));
            adj.get(c.get(1)).add(c.get(0));
        }
        List<List<Integer>> critical = new ArrayList<>();
        for (List<Integer> c : connections) {
            boolean[] seen = new boolean[n];
            Deque<Integer> stack = new ArrayDeque<>(List.of(0));
            seen[0] = true;
            int reached = 1;
            while (!stack.isEmpty()) {
                int u = stack.pop();
                for (int v : adj.get(u)) {
                    boolean removed = u == c.get(0) && v == c.get(1) || u == c.get(1) && v == c.get(0);
                    if (removed || seen[v]) continue;
                    seen[v] = true;
                    reached++;
                    stack.push(v);
                }
            }
            if (reached < n) critical.add(c);
        }
        return critical;
    }
}
''',
trace=r'''
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), B = []; A.step('Remove each connection in turn.', A.graph('network', N, E));
  E.forEach((e, k) => { const R = E.filter((_, i) => i !== k), s = new Set([0]), q = [0]; while (q.length) { const u = q.pop(); R.forEach(([a, b]) => { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && !s.has(v)) { s.add(v); q.push(v); } }); } const c = s.size < n; if (c) B.push(e); A.step(`Without ${e.join('–')}: ${s.size} of ${n} servers are reached from 0. ${c ? 'Critical.' : 'Not critical.'}`, A.graph('network', N, R, { hl: Object.fromEntries([...Array(n).keys()].map(i => [i, s.has(i) ? 'ok' : 'bad'])) })); });
  A.step(`Critical: ${B.map(b => b.join('–')).join(', ')}.`, A.text('Result', JSON.stringify(B), 'ok'));
}
A.scenario('A loop and a tail', '4 servers', () => run(4, [[0, 1], [1, 2], [2, 0], [1, 3]], [[60, 60], [200, 60], [130, 170], [330, 60]]));
''',
)],
spec=r'''
`n` servers form a connected network. A connection is critical if removing it cuts some server off from another. Return all critical connections in any order.

**Example**
```
n = 4, [[0,1],[1,2],[2,0],[1,3]] → [[1,3]]
n = 2, [[0,1]]                   → [[0,1]]
```

**Constraints**
* `2 <= n <= 10^5`, up to `10^5` connections
''',
approach=r'''
**Discovery time and lowest reach.** Number the nodes in DFS order. `low[u]` is the smallest number reachable from the subtree of `u` using at most one edge that is not in the DFS tree. For a tree edge `u → v`, `low[v] > order[u]` means the subtree of `v` cannot get back
to `u` or above without this edge: it is a bridge.

* Time: **O(n + e)** — one depth-first search.
* Space: **O(n + e)** — adjacency lists and recursion.
''',
tc="n", sc="n",
java=r'''
public class CriticalConnections {

    private List<List<Integer>> adj;
    private int[] order, low;
    private int time;
    private List<List<Integer>> bridges;

    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> c : connections) {
            adj.get(c.get(0)).add(c.get(1));
            adj.get(c.get(1)).add(c.get(0));
        }
        order = new int[n];
        low = new int[n];
        time = 0;
        bridges = new ArrayList<>();
        dfs(0, -1);
        return bridges;
    }

    private void dfs(int u, int parent) {
        order[u] = low[u] = ++time;
        for (int v : adj.get(u)) {
            if (v == parent) continue;
            if (order[v] == 0) dfs(v, u);
            low[u] = Math.min(low[u], low[v]);
            if (low[v] > order[u]) bridges.add(List.of(u, v));
        }
    }
}
''',
test=r'''
class CriticalConnectionsTest {

    private final CriticalConnections solution = new CriticalConnections();

    private void check(String expected, int n, int[][] edges) {
        List<List<Integer>> in = new ArrayList<>();
        for (int[] e : edges) in.add(List.of(e[0], e[1]));
        List<String> got = new ArrayList<>();
        for (List<Integer> e : solution.criticalConnections(n, in)) got.add(Math.min(e.get(0), e.get(1)) + "-" + Math.max(e.get(0), e.get(1)));
        Collections.sort(got);
        assertEquals(expected, String.join(" ", got));
    }

    @Test
    void examples() {
        check("1-3", 4, new int[][]{{0, 1}, {1, 2}, {2, 0}, {1, 3}});
        check("0-1", 2, new int[][]{{0, 1}});
        check("", 3, new int[][]{{0, 1}, {1, 2}, {2, 0}});
        check("2-3", 6, new int[][]{{0, 1}, {1, 2}, {2, 0}, {2, 3}, {3, 4}, {4, 5}, {5, 3}});
    }
}
''',
trace=r'''
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), o = {}, low = {}, B = []; let t = 0; const V = hl => [A.graph('network', N, E.map(e => [...e, '', B.some(b => b.includes(e[0]) && b.includes(e[1])) ? 'bad' : '']), { hl }), A.map('order / low', Object.fromEntries(Object.keys(o).map(k => [k, `${o[k]} / ${low[k]}`])))]; A.step('Number the servers in the order of a depth-first search.', V({}));
  const f = (u, p) => { o[u] = low[u] = ++t; A.step(`Visit ${u} as number ${t}.`, V({ [u]: 'cur' })); for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v < 0 || v === p) continue; if (!o[v]) { f(v, u); low[u] = Math.min(low[u], low[v]); if (low[v] > o[u]) { B.push([u, v]); A.step(`${v} reaches nothing earlier than ${low[v]}, which is after ${u} (${o[u]}): ${u}–${v} is critical.`, V({ [u]: 'cur', [v]: 'bad' })); } else A.step(`${v} can get back to number ${low[v]}: the edge ${u}–${v} is not critical.`, V({ [u]: 'cur', [v]: 'ok' })); } else if (o[v] < o[u]) { low[u] = Math.min(low[u], o[v]); A.step(`${u} has another way back to ${v}: low becomes ${low[u]}.`, V({ [u]: 'cur', [v]: 'alt' })); } } }; f(0, -1);
  A.step(`Critical: ${B.map(b => b.join('–')).join(', ') || 'none'}.`, V({}), A.text('Result', JSON.stringify(B), 'ok'));
}
A.scenario('A loop and a tail', '4 servers', () => run(4, [[0, 1], [1, 2], [2, 0], [1, 3]], [[60, 60], [200, 60], [130, 170], [330, 60]]));
A.scenario('Two loops joined by a bridge', '6 servers', () => run(6, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4], [4, 5], [5, 3]], [[50, 50], [50, 190], [150, 120], [270, 120], [370, 50], [370, 190]]));
'''),

P(num=1910, slug="remove-all-occurrences-of-a-substring", title="Remove All Occurrences of a Substring", diff="Medium", topic="Stack", cls="RemoveOccurrences",
idea="Keep the matched length for every character kept; after a removal, matching continues where it was before.",
vname="KMP state on a stack",
variants=[dict(
name="Search and cut",
idea="Find the leftmost occurrence again and again and delete it.",
approach=r'''
**Follow the description.** `indexOf` finds the leftmost occurrence, `delete` removes it. Stop when none is left.

* Time: **O(n² / m)** — up to n / m removals, each with a search and a shift; in the worst case the search compares O(n · m) characters.
* Space: **O(n)** — the changing string.
''',
tc="n2", sc="n",
java=r'''
public class RemoveOccurrences {

    public String removeOccurrences(String s, String part) {
        StringBuilder text = new StringBuilder(s);
        for (int i = text.indexOf(part); i >= 0; i = text.indexOf(part)) text.delete(i, i + part.length());
        return text.toString();
    }
}
''',
trace=r'''
function run(s, p) {
  A.step(`Look for "${p}".`, A.chars('s', s)); for (let i; (i = s.indexOf(p)) >= 0;) { A.step(`Leftmost occurrence at ${i}.`, A.chars('s', s, { hl: Object.fromEntries([...p].map((_, j) => [i + j, 'bad'])) })); s = s.slice(0, i) + s.slice(i + p.length); A.step('Remove it and search again from the start.', A.chars('s', s)); }
  A.step(`No occurrence is left: "${s}".`, A.text('Result', s, 'ok'));
}
A.scenario('Removals join new pieces', '"axxxyyyb", part "xy"', () => run('axxxyyyb', 'xy'));
''',
)],
spec=r'''
While `s` contains `part`, remove its leftmost occurrence. Return the result.

**Example**
```
s = "daabcbaabcbc", part = "abc" → "dab"
s = "axxxxyyyyb",   part = "xy"  → "ab"
```

**Constraints**
* `1 <= s.length, part.length <= 1000`
''',
approach=r'''
**Matching that can be undone.** Append characters to a result and store after each one how much of `part` is matched there (as in KMP). When the whole `part` is matched, cut it off; the stored value at the new end tells exactly how much is matched now, so nothing is read twice.

* Time: **O(n + m)** — KMP over the text, plus the failure table.
* Space: **O(n + m)** — result, stored states and table.
''',
tc="n", sc="n",
java=r'''
public class RemoveOccurrences {

    public String removeOccurrences(String s, String part) {
        int m = part.length();
        int[] fail = new int[m], matched = new int[s.length() + 1];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && part.charAt(i) != part.charAt(k)) k = fail[k - 1];
            if (part.charAt(i) == part.charAt(k)) k++;
            fail[i] = k;
        }
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) {
            int k = matched[out.length()];
            while (k > 0 && c != part.charAt(k)) k = fail[k - 1];
            if (c == part.charAt(k)) k++;
            out.append(c);
            if (k == m) out.setLength(out.length() - m);
            else matched[out.length()] = k;
        }
        return out.toString();
    }
}
''',
test=r'''
class RemoveOccurrencesTest {

    private final RemoveOccurrences solution = new RemoveOccurrences();

    @Test
    void examples() {
        assertEquals("dab", solution.removeOccurrences("daabcbaabcbc", "abc"));
        assertEquals("ab", solution.removeOccurrences("axxxxyyyyb", "xy"));
        assertEquals("", solution.removeOccurrences("aaaa", "a"));
        assertEquals("ab", solution.removeOccurrences("ab", "abc"));
    }
}
''',
trace=r'''
function run(s, p) {
  const f = [0]; for (let i = 1, k = 0; i < p.length; i++) { while (k && p[i] !== p[k]) k = f[k - 1]; if (p[i] === p[k]) k++; f[i] = k; } let o = [], M = [0]; A.step(`Build the result and note how much of "${p}" is matched at its end.`, A.chars('s', s));
  [...s].forEach((c, i) => { let k = M.at(-1); while (k && c !== p[k]) k = f[k - 1]; if (c === p[k]) k++; o.push(c); M.push(k); const full = k === p.length; const V = hl => [A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('result', o, { hl }), A.arr('matched', M.slice(1), { noIdx: true })]; A.step(full ? `'${c}' completes "${p}": remove it.` : `'${c}': ${k} matched.`, V(full ? Object.fromEntries(p.split('').map((_, j) => [o.length - 1 - j, 'bad'])) : { [o.length - 1]: k ? 'ok' : 'cur' })); if (full) { o = o.slice(0, -p.length); M = M.slice(0, -p.length); } });
  A.step(`Result: "${o.join('')}".`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Removals join new pieces', '"axxxyyyb", part "xy"', () => run('axxxyyyb', 'xy'));
A.scenario('LeetCode example', '"daabcbaabcbc", part "abc"', () => run('daabcbaabcbc', 'abc'));
'''),

P(num=1319, slug="number-of-operations-to-make-network-connected", title="Number of Operations to Make Network Connected", diff="Medium", topic="Union Find", cls="ConnectNetwork",
idea="With at least n − 1 cables, every move joins two separate parts.",
vname="Count components",
variants=[dict(
name="Count components with DFS",
idea="Start a search at every computer not visited yet; each start is one component.",
approach=r'''
**Graph search.** Build neighbour lists, visit everything reachable from an unvisited computer, and count the starts.

* Time: **O(n + e)** — every computer and cable once.
* Space: **O(n + e)** — neighbour lists.
''',
tc="n", sc="n",
java=r'''
public class ConnectNetwork {

    public int makeConnected(int n, int[][] connections) {
        if (connections.length < n - 1) return -1;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] c : connections) {
            adj.get(c[0]).add(c[1]);
            adj.get(c[1]).add(c[0]);
        }
        boolean[] seen = new boolean[n];
        int parts = 0;
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (seen[i]) continue;
            parts++;
            seen[i] = true;
            stack.push(i);
            while (!stack.isEmpty()) {
                for (int y : adj.get(stack.pop())) {
                    if (seen[y]) continue;
                    seen[y] = true;
                    stack.push(y);
                }
            }
        }
        return parts - 1;
    }
}
''',
trace=r'''
function run(n, E) {
  const N = [...Array(n).keys()].map(i => ({ id: i })), s = {}; let c = 0; A.step(`${E.length} cables are enough for ${n} computers. Count the parts.`, A.graph('network', N, E));
  for (let i = 0; i < n; i++) { if (s[i]) continue; c++; const q = [i], g = [i]; s[i] = 'cur'; while (q.length) { const x = q.pop(); E.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y >= 0 && !s[y]) { s[y] = 'cur'; q.push(y); g.push(y); } }); } A.step(`Search from ${i} reaches {${g}}: part number ${c}.`, A.graph('network', N, E, { hl: s }), A.vars({ parts: c })); g.forEach(x => (s[x] = 'sel')); }
  A.step(`Answer: ${c - 1}.`, A.text('Result', c - 1, 'ok'));
}
A.scenario('Two computers without a cable', 'n = 6', () => run(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]));
''',
)],
spec=r'''
`n` computers are linked by cables. You may unplug a cable and use it between any two computers. Return the minimum number of moves to connect all, or -1 if it is impossible.

**Example**
```
n = 4, [[0,1],[0,2],[1,2]]             → 1
n = 6, [[0,1],[0,2],[0,3],[1,2],[1,3]] → 2
n = 6, [[0,1],[0,2],[0,3],[1,2]]       → -1
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Enough cables is all that matters.** `n` computers need `n - 1` cables. If there are that many, every cable missing between components exists as a spare inside one. So the answer is the number of components minus 1. Union–find counts components: each successful union
reduces them by one.

* Time: **O(n + e · α(n))** — nearly linear.
* Space: **O(n)** — the parents.
''',
tc="n", sc="n",
java=r'''
public class ConnectNetwork {

    public int makeConnected(int n, int[][] connections) {
        if (connections.length < n - 1) return -1;
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int parts = n;
        for (int[] c : connections) {
            int a = find(parent, c[0]), b = find(parent, c[1]);
            if (a == b) continue;
            parent[a] = b;
            parts--;
        }
        return parts - 1;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class ConnectNetworkTest {

    private final ConnectNetwork solution = new ConnectNetwork();

    @Test
    void examples() {
        assertEquals(1, solution.makeConnected(4, new int[][]{{0, 1}, {0, 2}, {1, 2}}));
        assertEquals(2, solution.makeConnected(6, new int[][]{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}}));
        assertEquals(-1, solution.makeConnected(6, new int[][]{{0, 1}, {0, 2}, {0, 3}, {1, 2}}));
        assertEquals(0, solution.makeConnected(1, new int[][]{}));
    }
}
''',
trace=r'''
function run(n, E) {
  const N = [...Array(n).keys()].map(i => ({ id: i })), p = [...Array(n).keys()], f = x => { while (p[x] !== x) x = p[x]; return x; }; let c = n, sp = 0; A.step(`${n} computers need at least ${n - 1} cables; there are ${E.length}.`, A.graph('network', N, E)); if (E.length < n - 1) { A.step('Too few cables, wherever they are plugged in.', A.graph('network', N, E, { hl: Object.fromEntries(N.map(x => [x.id, 'bad'])) })); A.step('Impossible.', A.vars({ cables: E.length, needed: n - 1 })); A.step('Return -1.', A.text('Result', -1, 'bad')); return; }
  E.forEach(([a, b], i) => { const x = f(a), y = f(b), j = x !== y; if (j) { p[x] = y; c--; } else sp++; A.step(j ? `${a}–${b} joins two parts: ${c} left.` : `${a}–${b} is inside one part: a spare cable.`, A.graph('network', N, E.slice(0, i + 1), { hl: { [a]: j ? 'ok' : 'alt', [b]: j ? 'ok' : 'alt' } }), A.vars({ parts: c, 'spare cables': sp })); });
  A.step(`${c} parts need ${c - 1} move${c === 2 ? '' : 's'}.`, A.text('Result', c - 1, 'ok'));
}
A.scenario('Two computers without a cable', 'n = 6', () => run(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]));
A.scenario('Too few cables', 'n = 6', () => run(6, [[0, 1], [0, 2], [0, 3], [1, 2]]));
'''),

P(num=2444, slug="count-subarrays-with-fixed-bounds", title="Count Subarrays With Fixed Bounds", diff="Hard", topic="Sliding Window", cls="FixedBoundSubarrays",
idea="A start works if it is after the last forbidden value and not after the last minK or the last maxK.",
vname="Three last positions",
variants=[dict(
name="Running minimum and maximum",
idea="Extend every start and compare minimum and maximum with the bounds.",
approach=r'''
**Brute force.** For each start, update the minimum and maximum while moving the end, and stop at a value out of bounds.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FixedBoundSubarrays {

    public long countSubarrays(int[] nums, int minK, int maxK) {
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            int min = nums[i], max = nums[i];
            for (int j = i; j < nums.length; j++) {
                min = Math.min(min, nums[j]);
                max = Math.max(max, nums[j]);
                if (min < minK || max > maxK) break;
                if (min == minK && max == maxK) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(a, lo, hi) {
  let t = 0; A.step('Extend each start until a value is out of bounds.', A.arr('nums', a));
  a.forEach((_, i) => { let m = Infinity, M = -Infinity, j = i, c = 0; for (; j < a.length; j++) { m = Math.min(m, a[j]); M = Math.max(M, a[j]); if (m < lo || M > hi) break; if (m === lo && M === hi) c++; } t += c; A.step(`Start ${i}: ${c} match${c === 1 ? '' : 'es'}${j < a.length ? `, stopped by ${a[j]}` : ''}.`, A.arr('nums', a, { ...(j > i ? { range: [i, j - 1] } : {}), hl: { [i]: c ? 'ok' : 'cur', ...(j < a.length ? { [j]: 'bad' } : {}) } }), A.vars({ total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One forbidden value', '[1,3,5,2,7,5]', () => run([1, 3, 5, 2, 7, 5], 1, 5));
''',
)],
spec=r'''
Return the number of contiguous subarrays of `nums` whose minimum is `minK` and whose maximum is `maxK`.

**Example**
```
[1,3,5,2,7,5], minK = 1, maxK = 5 → 2
[1,1,1,1],     minK = 1, maxK = 1 → 10
```

**Constraints**
* `2 <= nums.length <= 10^5`
''',
approach=r'''
**Count the starts.** For every end, remember the last positions of `minK`, of `maxK`, and of a value outside the bounds. A start must include both bounds, so it is at most the smaller of the first two, and it must lie after the forbidden value.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three positions.
''',
tc="n", sc="1",
java=r'''
public class FixedBoundSubarrays {

    public long countSubarrays(int[] nums, int minK, int maxK) {
        long total = 0;
        int lastMin = -1, lastMax = -1, lastBad = -1;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == minK) lastMin = i;
            if (nums[i] == maxK) lastMax = i;
            if (nums[i] < minK || nums[i] > maxK) lastBad = i;
            total += Math.max(0, Math.min(lastMin, lastMax) - lastBad);
        }
        return total;
    }
}
''',
test=r'''
class FixedBoundSubarraysTest {

    private final FixedBoundSubarrays solution = new FixedBoundSubarrays();

    @Test
    void examples() {
        assertEquals(2L, solution.countSubarrays(new int[]{1, 3, 5, 2, 7, 5}, 1, 5));
        assertEquals(10L, solution.countSubarrays(new int[]{1, 1, 1, 1}, 1, 1));
        assertEquals(0L, solution.countSubarrays(new int[]{4, 3}, 3, 5));
        assertEquals(4L, solution.countSubarrays(new int[]{2, 1, 5, 3}, 1, 5));
    }
}
''',
trace=r'''
function run(a, lo, hi) {
  let m = -1, M = -1, b = -1, t = 0; A.step(`Look for subarrays with minimum ${lo} and maximum ${hi}.`, A.arr('nums', a));
  a.forEach((x, i) => { if (x === lo) m = i; if (x === hi) M = i; const bad = x < lo || x > hi; if (bad) b = i; const c = Math.max(0, Math.min(m, M) - b); t += c; A.step(bad ? `${x} is out of bounds: every subarray must start after it.` : c ? `Ending at ${i}, starts ${b + 1} to ${Math.min(m, M)} work: add ${c}.` : `Ending at ${i}: ${lo} or ${hi} is still missing.`, A.arr('nums', a, { ...(c ? { range: [b + 1, i] } : {}), hl: { ...(b >= 0 ? { [b]: 'bad' } : {}), ...(m > b ? { [m]: 'alt' } : {}), ...(M > b ? { [M]: 'sel' } : {}), ...(bad ? {} : { [i]: c ? 'ok' : 'cur' }) } }), A.vars({ lastMin: m, lastMax: M, lastBad: b, total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One forbidden value', '[1,3,5,2,7,5]', () => run([1, 3, 5, 2, 7, 5], 1, 5));
A.scenario('Equal bounds', '[1,1,1,1]', () => run([1, 1, 1, 1], 1, 1));
'''),

P(num=843, slug="guess-the-word", title="Guess the Word", diff="Hard", topic="Strings", cls="GuessTheWord",
idea="Guess the word whose worst answer leaves the fewest candidates, then keep only the words that fit the answer.",
vname="Minimax guess",
variants=[dict(
name="Guess the first candidate",
idea="Take any remaining word and filter by the answer.",
approach=r'''
**Filter only.** Every guess still removes all words that contradict the answer, but the guess is not chosen carefully, so an unlucky list can need more calls.

* Time: **O(g · n)** — one filter per guess.
* Space: **O(n)** — the candidates.
''',
tc="n", sc="n",
java=r'''
public class GuessTheWord {

    public interface Master {
        int guess(String word);
    }

    public void findSecretWord(String[] words, Master master) {
        List<String> left = new ArrayList<>(List.of(words));
        while (!left.isEmpty()) {
            String guess = left.getFirst();
            int answer = master.guess(guess);
            if (answer == 6) return;
            left.removeIf(w -> matches(w, guess) != answer);
        }
    }

    private int matches(String a, String b) {
        int m = 0;
        for (int i = 0; i < 6; i++) if (a.charAt(i) == b.charAt(i)) m++;
        return m;
    }
}
''',
trace=r'''
function run(W, secret) {
  const M = (a, b) => [...a].filter((c, i) => c === b[i]).length; let L = W.slice(), n = 0; A.step('Guess the first word that is still possible.', A.arr('candidates', L, { noIdx: true }));
  while (L.length) { const g = L[0], a = M(g, secret); n++; if (a === 6) { A.step(`"${g}" has 6 matches: found.`, A.arr('candidates', L, { noIdx: true, hl: { 0: 'ok' } })); break; } const k = L.filter(w => M(w, g) === a && w !== g); A.step(`"${g}" has ${a} match${a === 1 ? '' : 'es'}: ${k.length} word${k.length === 1 ? '' : 's'} fit${k.length === 1 ? 's' : ''} this answer.`, A.arr('candidates', L, { noIdx: true, hl: { ...Object.fromEntries(L.map((w, i) => [i, k.includes(w) ? 'ok' : 'bad'])), 0: 'cur' } })); L = k; }
  A.step(`Found with ${n} guesses.`, A.text('Result', secret, 'ok'));
}
A.scenario('Six words', 'secret "cobalt"', () => run(['planet', 'basalt', 'cabins', 'planer', 'comets', 'cobalt'], 'cobalt'));
''',
)],
spec=r'''
`words` holds unique six-letter words, one of them secret. `Master.guess(word)` returns the number of positions that match the secret, or -1 if the word is not in the list. Find the secret with at most `allowedGuesses` (10 to 30) calls.

**Example**
```
secret "acckzz", words ["acckzz","ccbazz","eiowzz","abcczz"] → found
secret "hamada", words ["hamada","khaled"]                    → found
```

**Constraints**
* `1 <= words.length <= 100`
''',
approach=r'''
**Use every answer.** After a guess with answer `m`, the secret matches the guess in exactly `m` positions, so drop all other words. To shrink the list quickly, pick the guess whose largest group of words with the same answer is as small as possible.

* Time: **O(g · n²)** — comparing all pairs for each of the `g` guesses.
* Space: **O(n)** — the candidates.
''',
tc="n2", sc="n",
java=r'''
public class GuessTheWord {

    /** Given by LeetCode; here an interface so that tests can supply it. */
    public interface Master {
        int guess(String word);
    }

    public void findSecretWord(String[] words, Master master) {
        List<String> left = new ArrayList<>(List.of(words));
        while (!left.isEmpty()) {
            String guess = best(left);
            int answer = master.guess(guess);
            if (answer == 6) return;
            left.removeIf(w -> matches(w, guess) != answer);
        }
    }

    private String best(List<String> left) {
        String best = null;
        int smallest = Integer.MAX_VALUE;
        for (String g : left) {
            int[] group = new int[7];
            int worst = 0;
            for (String w : left) worst = Math.max(worst, ++group[matches(g, w)]);
            if (worst < smallest) {
                smallest = worst;
                best = g;
            }
        }
        return best;
    }

    private int matches(String a, String b) {
        int m = 0;
        for (int i = 0; i < 6; i++) if (a.charAt(i) == b.charAt(i)) m++;
        return m;
    }
}
''',
test=r'''
class GuessTheWordTest {

    private final GuessTheWord solution = new GuessTheWord();

    private void check(String secret, String... words) {
        boolean[] found = {false};
        int[] calls = {0};
        solution.findSecretWord(words, w -> {
            calls[0]++;
            int m = 0;
            for (int i = 0; i < 6; i++) if (w.charAt(i) == secret.charAt(i)) m++;
            if (m == 6) found[0] = true;
            return m;
        });
        assertTrue(found[0]);
        assertTrue(calls[0] <= 10);
    }

    @Test
    void examples() {
        check("acckzz", "acckzz", "ccbazz", "eiowzz", "abcczz");
        check("hamada", "hamada", "khaled");
        check("eiowzz", "acckzz", "ccbazz", "eiowzz", "abcczz");
        check("zzzzzz", "zzzzzz");
    }
}
''',
trace=r'''
function run(W, secret) {
  const M = (a, b) => [...a].filter((c, i) => c === b[i]).length; let L = W.slice(), n = 0; A.step('Any of these words can be the secret.', A.arr('candidates', L, { noIdx: true }));
  while (L.length) { const worst = L.map(g => { const c = {}; L.forEach(w => { const m = M(g, w); c[m] = (c[m] || 0) + 1; }); return Math.max(...Object.values(c)); }), k = worst.indexOf(Math.min(...worst)), g = L[k]; A.step(`Worst case left over for each guess. "${g}" is safest with ${worst[k]}.`, A.arr('candidates', L, { noIdx: true, hl: { [k]: 'cur' } }), A.arr('worst group', worst, { noIdx: true })); const a = M(g, secret); n++; if (a === 6) { A.step(`Guess ${g}: 6 matches. Found with ${n} guess${n > 1 ? 'es' : ''}.`, A.text('Result', g, 'ok')); return; } const keep = L.filter(w => M(w, g) === a && w !== g); A.step(`Guess ${g}: ${a} match${a === 1 ? '' : 'es'}. Keep the words that also share ${a} with it: ${keep.length}.`, A.arr('candidates', L, { noIdx: true, hl: Object.fromEntries(L.map((w, i) => [i, keep.includes(w) ? 'ok' : 'bad'])) })); L = keep; }
}
A.scenario('Six words', 'secret "cobalt"', () => run(['planet', 'cobalt', 'basalt', 'planer', 'comets', 'cabins'], 'cobalt'));
A.scenario('Four words', 'secret "abcczz"', () => run(['acckzz', 'ccbazz', 'eiowzz', 'abcczz'], 'abcczz'));
'''),

P(num=947, slug="most-stones-removed-with-same-row-or-column", title="Most Stones Removed with Same Row or Column", diff="Medium", topic="Union Find", cls="MostStonesRemoved",
idea="All stones of a connected group but one can be removed, so count the groups.",
vname="Union rows and columns",
variants=[dict(
name="DFS over stones",
idea="Search from every unvisited stone to all stones in its row or column.",
approach=r'''
**Connected stones.** Two stones are neighbours if they share a row or a column. Count the groups with a depth-first search that compares each stone with all others.

* Time: **O(n²)** — every pair of stones.
* Space: **O(n)** — visited marks and recursion.
''',
tc="n2", sc="n",
java=r'''
public class MostStonesRemoved {

    public int removeStones(int[][] stones) {
        boolean[] seen = new boolean[stones.length];
        int groups = 0;
        for (int i = 0; i < stones.length; i++) {
            if (seen[i]) continue;
            groups++;
            visit(stones, i, seen);
        }
        return stones.length - groups;
    }

    private void visit(int[][] stones, int i, boolean[] seen) {
        seen[i] = true;
        for (int j = 0; j < stones.length; j++)
            if (!seen[j] && (stones[i][0] == stones[j][0] || stones[i][1] == stones[j][1])) visit(stones, j, seen);
    }
}
''',
trace=r'''
function run(S) {
  const G = Array.from({ length: 3 }, (_, r) => Array.from({ length: 3 }, (_, c) => S.some(s => s[0] === r && s[1] === c) ? '●' : '')), hl = {}, seen = new Set(); let g = 0; A.step('Stones in the same row or column belong together.', A.grid('stones', G));
  const f = i => { seen.add(i); hl[S[i]] = g % 2 ? 'cur' : 'alt'; A.step(`Visit (${S[i].join(', ')}) in group ${g}.`, A.grid('stones', G, { hl }), A.vars({ groups: g })); S.forEach((s, j) => { if (!seen.has(j) && (s[0] === S[i][0] || s[1] === S[i][1])) f(j); }); }; S.forEach((_, i) => { if (!seen.has(i)) { g++; f(i); } });
  A.step(`${S.length} − ${g} = ${S.length - g} stones can be removed.`, A.text('Result', S.length - g, 'ok'));
}
A.scenario('A lonely stone', '5 stones', () => run([[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]));
''',
)],
spec=r'''
A stone can be removed if another remaining stone is in the same row or column. Return the largest number of stones that can be removed.

**Example**
```
[[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]] → 5
[[0,0],[0,2],[1,1],[2,0],[2,2]]       → 3
[[0,0]]                               → 0
```

**Constraints**
* `1 <= stones.length <= 1000`, coordinates up to `10^4`
''',
approach=r'''
**A stone joins its row with its column.** Treat every row and every column as a node, and each stone as a link between the two. In each connected group, stones can be removed from the outside in until one is left. The answer is stones minus groups.

* Time: **O(n · α(n))** — one union per stone.
* Space: **O(n)** — rows and columns that occur.
''',
tc="n", sc="n",
java=r'''
public class MostStonesRemoved {

    private final MyHashMap<Integer, Integer> parent = new MyHashMap<>();
    private int groups;

    public int removeStones(int[][] stones) {
        parent.clear();
        groups = 0;
        for (int[] s : stones) {
            int a = find(s[0]), b = find(~s[1]); // ~column never equals a row
            if (a == b) continue;
            parent.put(a, b);
            groups--;
        }
        return stones.length - groups;
    }

    private int find(int x) {
        if (parent.putIfAbsent(x, x) == null) groups++;
        while (parent.get(x) != x) {
            parent.put(x, parent.get(parent.get(x)));
            x = parent.get(x);
        }
        return x;
    }
}
''',
test=r'''
class MostStonesRemovedTest {

    private final MostStonesRemoved solution = new MostStonesRemoved();

    @Test
    void examples() {
        assertEquals(5, solution.removeStones(new int[][]{{0, 0}, {0, 1}, {1, 0}, {1, 2}, {2, 1}, {2, 2}}));
        assertEquals(3, solution.removeStones(new int[][]{{0, 0}, {0, 2}, {1, 1}, {2, 0}, {2, 2}}));
        assertEquals(0, solution.removeStones(new int[][]{{0, 0}}));
        assertEquals(1, solution.removeStones(new int[][]{{5000, 1}, {5000, 9999}}));
    }
}
''',
trace=r'''
function run(S) {
  const p = {}, f = x => { p[x] ??= x; while (p[x] !== x) x = p[x]; return x; }, R = Math.max(...S.map(s => s[0])) + 1, C = Math.max(...S.map(s => s[1])) + 1, G = Array.from({ length: R }, (_, r) => Array.from({ length: C }, (_, c) => S.some(s => s[0] === r && s[1] === c) ? '●' : '')); const V = (hl) => { const g = {}; Object.keys(p).forEach(k => (g[f(k)] ||= []).push(k)); return [A.grid('stones', G, { hl }), A.map('linked rows and columns', Object.fromEntries(Object.values(g).map((x, i) => [`group ${i + 1}`, x])))]; };
  A.step('Each stone links its row (r) with its column (c).', A.grid('stones', G)); for (const [r, c] of S) { const a = f(`r${r}`), b = f(`c${c}`); if (a !== b) p[a] = b; A.step(a !== b ? `Stone (${r}, ${c}) links row ${r} and column ${c}.` : `Row ${r} and column ${c} are linked already.`, V({ [`${r},${c}`]: a !== b ? 'ok' : 'alt' })); }
  const n = new Set(Object.keys(p).map(f)).size; A.step(`${S.length} stones in ${n} group${n > 1 ? 's' : ''}: one stone stays in each, so ${S.length - n} can go.`, V({}), A.text('Result', S.length - n, 'ok'));
}
A.scenario('One group', '6 stones', () => run([[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]));
A.scenario('A lonely stone', '5 stones', () => run([[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]));
'''),

P(num=174, slug="dungeon-game", title="Dungeon Game", diff="Hard", topic="Multidimensional DP", cls="DungeonGame",
idea="Ask how much health is needed on entering a room, working backwards from the princess.",
vname="DP from the end",
variants=[dict(
name="Binary search the starting health",
idea="Guess a starting health and check with a forward pass whether some path survives.",
approach=r'''
**Check a guess.** With a fixed start, the most health possible in each room can be computed forwards; a room is dead if that is below 1. More starting health never hurts, so binary search finds the smallest that works.

* Time: **O(m · n · log V)** — `V` is the largest possible need, about 400,000.
* Space: **O(n)** — one row per check.
''',
tc="nlogn", sc="n",
java=r'''
public class DungeonGame {

    public int calculateMinimumHP(int[][] dungeon) {
        int lo = 1, hi = 1000 * (dungeon.length + dungeon[0].length) + 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (survives(dungeon, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean survives(int[][] d, int start) {
        int n = d[0].length;
        int[] health = new int[n]; // 0 means no living path
        for (int r = 0; r < d.length; r++) {
            for (int c = 0; c < n; c++) {
                int before = r == 0 && c == 0 ? start : Math.max(health[c], c > 0 ? health[c - 1] : 0);
                health[c] = before > 0 ? Math.max(0, before + d[r][c]) : 0;
            }
        }
        return health[n - 1] > 0;
    }
}
''',
trace=r'''
function run(g, hi) {
  let lo = 1; A.step(`Search the starting health between 1 and ${hi}.`, A.grid('dungeon', g));
  while (lo < hi) { const s = (lo + hi) >> 1, h = g.map(r => r.map(() => 0)); g.forEach((r, i) => r.forEach((x, j) => { const b = i + j ? Math.max(h[i - 1]?.[j] || 0, h[i][j - 1] || 0) : s; h[i][j] = b > 0 ? Math.max(0, b + x) : 0; })); const ok = h.at(-1).at(-1) > 0; A.step(`Start with ${s}: ${ok ? `arrive with ${h.at(-1).at(-1)}. Try less.` : 'nobody arrives alive. More is needed.'}`, A.grid('best health in each room (0 = dead)', h, { hl: Object.fromEntries(h.flatMap((r, i) => r.map((x, j) => [`${i},${j}`, x ? 'ok' : 'bad']))) }), A.vars({ low: lo, high: hi })); if (ok) hi = s; else lo = s + 1; }
  A.step(`Smallest starting health: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]], 16));
''',
)],
spec=r'''
A knight walks from the top-left to the bottom-right room, only right or down. Each room changes his health by `dungeon[r][c]`. His health must always stay at 1 or more. Return the smallest starting health that is enough.

**Example**
```
[[-2,-3,3],[-5,-10,1],[10,30,-5]] → 7
[[0]]                             → 1
```

**Constraints**
* `1 <= m, n <= 200`, `-1000 <= dungeon[r][c] <= 1000`
''',
approach=r'''
**Backwards.** Going forwards, both the sum and the lowest point matter. Backwards one number is enough: `need` in a room is the smaller need of the two next rooms minus the room's value, but at least 1. A single row is enough to store it.

* Time: **O(m · n)** — each room once.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class DungeonGame {

    public int calculateMinimumHP(int[][] dungeon) {
        int n = dungeon[0].length;
        int[] need = new int[n + 1];
        Arrays.fill(need, Integer.MAX_VALUE);
        need[n - 1] = 1;
        for (int r = dungeon.length - 1; r >= 0; r--)
            for (int c = n - 1; c >= 0; c--)
                need[c] = Math.max(1, Math.min(need[c], need[c + 1]) - dungeon[r][c]);
        return need[0];
    }
}
''',
test=r'''
class DungeonGameTest {

    private final DungeonGame solution = new DungeonGame();

    @Test
    void examples() {
        assertEquals(7, solution.calculateMinimumHP(new int[][]{{-2, -3, 3}, {-5, -10, 1}, {10, 30, -5}}));
        assertEquals(1, solution.calculateMinimumHP(new int[][]{{0}}));
        assertEquals(1, solution.calculateMinimumHP(new int[][]{{100}}));
        assertEquals(4, solution.calculateMinimumHP(new int[][]{{-1, -2}}));
    }
}
''',
trace=r'''
function run(g) {
  const m = g.length, n = g[0].length, d = g.map(r => r.map(() => '')); A.step('Start at the last room: after it, at least 1 health must be left.', A.grid('dungeon', g), A.grid('health needed on entering', d));
  for (let r = m - 1; r >= 0; r--) for (let c = n - 1; c >= 0; c--) { const x = d[r + 1]?.[c] ?? Infinity, y = d[r]?.[c + 1] ?? Infinity, b = r === m - 1 && c === n - 1 ? 1 : Math.min(x, y); d[r][c] = Math.max(1, b - g[r][c]); A.step(`Room (${r}, ${c}): afterwards ${b} is needed, and the room gives ${g[r][c]}: ${b} − (${g[r][c]}) = ${b - g[r][c]}${b - g[r][c] < 1 ? ', but at least 1' : ''}.`, A.grid('dungeon', g, { hl: { [`${r},${c}`]: 'cur' } }), A.grid('health needed on entering', d, { hl: { [`${r},${c}`]: 'ok', ...(b === 1 && r === m - 1 && c === n - 1 ? {} : x <= y ? { [`${r + 1},${c}`]: 'sel' } : { [`${r},${c + 1}`]: 'sel' }) } })); }
  A.step(`Starting health: ${d[0][0]}.`, A.text('Result', d[0][0], 'ok'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]));
A.scenario('Two ways', '2 × 2', () => run([[-1, -4], [-2, 3]]));
'''),

P(num=1482, slug="minimum-number-of-days-to-make-m-bouquets", title="Minimum Number of Days to Make m Bouquets", diff="Medium", topic="Binary Search", cls="DaysForBouquets",
idea="If some day is enough, every later day is too, so search for the first one.",
vname="Binary search on the day",
variants=[dict(
name="Try the bloom days in order",
idea="Only bloom days matter: sort them and test one after another.",
approach=r'''
**Linear search.** The number of bouquets changes only on a day when something blooms. Test these days from the earliest on.

* Time: **O(n²)** — up to n days, each checked in O(n).
* Space: **O(n)** — the sorted days.
''',
tc="n2", sc="n",
java=r'''
public class DaysForBouquets {

    public int minDays(int[] bloomDay, int m, int k) {
        int[] days = bloomDay.clone();
        Arrays.sort(days);
        for (int day : days) {
            int made = 0, row = 0;
            for (int d : bloomDay) {
                row = d <= day ? row + 1 : 0;
                if (row == k) {
                    made++;
                    row = 0;
                }
            }
            if (made >= m) return day;
        }
        return -1;
    }
}
''',
trace=r'''
function run(b, m, k) {
  const D = [...new Set(b)].sort((x, y) => x - y); A.step(`Days on which something blooms: ${D.join(', ')}.`, A.arr('bloomDay', b));
  for (const d of D) { let n = 0, r = 0; b.forEach(x => { r = x <= d ? r + 1 : 0; if (r === k) { n++; r = 0; } }); A.step(`Day ${d}: ${n} bouquet${n === 1 ? '' : 's'}.`, A.arr('bloomDay', b, { hl: Object.fromEntries(b.map((x, i) => [i, x <= d ? 'ok' : 'bad'])) })); if (n >= m) { A.step(`Day ${d} is the first that is enough.`, A.text('Result', d, 'ok')); return; } }
}
A.scenario('Single flowers', 'm = 3, k = 1', () => run([1, 10, 3, 10, 2], 3, 1));
''',
)],
spec=r'''
Flower `i` blooms on day `bloomDay[i]`. A bouquet needs `k` neighbouring flowers. Return the first day on which `m` bouquets can be made, or -1 if that is impossible.

**Example**
```
[1,10,3,10,2], m = 3, k = 1      → 3
[1,10,3,10,2], m = 3, k = 2      → -1
[7,7,7,7,12,7,7], m = 2, k = 3   → 12
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= bloomDay[i] <= 10^9`
''',
approach=r'''
**Check one day.** Count neighbouring open flowers; at `k` in a row make a bouquet and start again at 0; a closed flower also resets the count. Search the days between the smallest and largest bloom day. If `m · k > n` there are not enough flowers at all.

* Time: **O(n log D)** — `D` is the largest bloom day.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class DaysForBouquets {

    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int d : bloomDay) {
            lo = Math.min(lo, d);
            hi = Math.max(hi, d);
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (bouquets(bloomDay, mid, k) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int bouquets(int[] bloomDay, int day, int k) {
        int made = 0, row = 0;
        for (int d : bloomDay) {
            row = d <= day ? row + 1 : 0;
            if (row == k) {
                made++;
                row = 0;
            }
        }
        return made;
    }
}
''',
test=r'''
class DaysForBouquetsTest {

    private final DaysForBouquets solution = new DaysForBouquets();

    @Test
    void examples() {
        assertEquals(3, solution.minDays(new int[]{1, 10, 3, 10, 2}, 3, 1));
        assertEquals(-1, solution.minDays(new int[]{1, 10, 3, 10, 2}, 3, 2));
        assertEquals(12, solution.minDays(new int[]{7, 7, 7, 7, 12, 7, 7}, 2, 3));
        assertEquals(1000000000, solution.minDays(new int[]{1000000000, 1000000000}, 1, 1));
    }
}
''',
trace=r'''
function run(b, m, k) {
  let lo = Math.min(...b), hi = Math.max(...b); A.step(`${m} bouquets of ${k} need ${m * k} flowers; there are ${b.length}.`, A.arr('bloomDay', b)); if (m * k > b.length) { A.step('Not enough flowers, no matter how long we wait.', A.arr('bloomDay', b, { hl: Object.fromEntries(b.map((_, i) => [i, 'bad'])) })); A.step('This is checked first, before any search.', A.vars({ needed: m * k, flowers: b.length })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; }
  while (lo < hi) { const d = (lo + hi) >> 1; let n = 0, r = []; const hl = {}; b.forEach((x, i) => { hl[i] = x <= d ? 'sel' : 'bad'; if (x <= d) r.push(i); else r = []; if (r.length === k) { r.forEach(j => (hl[j] = 'ok')); n++; r = []; } }); A.step(`Day ${d}: ${n} bouquet${n === 1 ? '' : 's'}. ${n >= m ? 'Enough: try earlier.' : 'Too few: wait longer.'}`, A.arr('bloomDay', b, { hl }), A.vars({ from: lo, to: hi, day: d })); if (n >= m) hi = d; else lo = d + 1; }
  A.step(`First possible day: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Neighbours needed', 'm = 2, k = 3', () => run([7, 7, 7, 7, 12, 7, 7], 2, 3));
A.scenario('Single flowers', 'm = 3, k = 1', () => run([1, 10, 3, 10, 2], 3, 1));
A.scenario('Not enough flowers', 'm = 3, k = 2', () => run([1, 10, 3, 10, 2], 3, 2));
'''),

P(num=453, slug="minimum-moves-to-equal-array-elements", title="Minimum Moves to Equal Array Elements", diff="Medium", topic="Math", cls="MinMovesEqual",
idea="Raising all but one by 1 looks, relatively, the same as lowering that one by 1.",
vname="Lower one instead of raising the rest",
variants=[dict(
name="Play the moves",
idea="Raise everything but the current maximum until all are equal.",
approach=r'''
**Simulation.** In the best strategy the left-out element is always a largest one. Repeat until minimum and maximum agree.

* Time: **O(n · M)** — `M` moves, up to n · (max − min).
* Space: **O(1)**
''',
tc="exp", sc="1",
java=r'''
public class MinMovesEqual {

    public int minMoves(int[] nums) {
        for (int moves = 0; ; moves++) {
            int max = 0;
            boolean equal = true;
            for (int i = 1; i < nums.length; i++) {
                equal &= nums[i] == nums[0];
                if (nums[i] > nums[max]) max = i;
            }
            if (equal) return moves;
            for (int i = 0; i < nums.length; i++) if (i != max) nums[i]++;
        }
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); A.step('Leave out a largest element in every move.', A.arr('nums', a)); let n = 0; while (Math.min(...a) !== Math.max(...a)) { const m = a.indexOf(Math.max(...a)); a = a.map((x, i) => (i === m ? x : x + 1)); n++; A.step(`Move ${n}: raise all but index ${m}.`, A.arr('nums', a, { hl: { [m]: 'bad' } }), A.vars({ moves: n })); } A.step(`All equal after ${n} moves.`, A.text('Result', n, 'ok'));
}
A.scenario('Three numbers', '[1,2,3]', () => run([1, 2, 3]));
''',
), dict(
name="Sort and add differences",
idea="After sorting, count how far each element is above the smallest.",
approach=r'''
**Difference to the first.** Sort; the first element is the minimum. Add the distance of every other element to it.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MinMovesEqual {

    public int minMoves(int[] nums) {
        Arrays.sort(nums);
        int moves = 0;
        for (int i = nums.length - 1; i > 0; i--) moves += nums[i] - nums[0];
        return moves;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Unsorted.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort: the first element is the smallest.', A.arr('nums', a, { hl: { 0: 'ok' } })); for (let i = a.length - 1; i; i--) { t += a[i] - a[0]; A.step(`${a[i]} − ${a[0]} = ${a[i] - a[0]}.`, A.arr('nums', a, { hl: { 0: 'ok', [i]: 'cur' } }), A.vars({ moves: t })); } A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Four numbers', '[1,2,5,3]', () => run([1, 2, 5, 3]));
''',
)],
spec=r'''
In one move, increase `n - 1` elements of `nums` by 1. Return the minimum number of moves until all elements are equal.

**Example**
```
[1,2,3] → 3
[1,1,1] → 0
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`
''',
approach=r'''
**Only differences matter.** The move changes the differences exactly as if the left-out element were decreased by 1. Then everything must come down to the minimum, which takes `sum - n · min` moves.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinMovesEqual {

    public int minMoves(int[] nums) {
        long sum = 0;
        int min = Integer.MAX_VALUE;
        for (int x : nums) {
            sum += x;
            min = Math.min(min, x);
        }
        return (int) (sum - (long) min * nums.length);
    }
}
''',
test=r'''
class MinMovesEqualTest {

    private final MinMovesEqual solution = new MinMovesEqual();

    @Test
    void examples() {
        assertEquals(3, solution.minMoves(new int[]{1, 2, 3}));
        assertEquals(0, solution.minMoves(new int[]{1, 1, 1}));
        assertEquals(5, solution.minMoves(new int[]{-2, 3}));
        assertEquals(7, solution.minMoves(new int[]{1, 2, 5, 3}));
    }
}
''',
trace=r'''
function run(a) {
  const m = Math.min(...a); let t = 0; A.step('Raising all others by 1 changes the differences like lowering one element by 1.', A.arr('nums', a)); A.step(`So bring everything down to the minimum, ${m}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'ok' } }));
  a.forEach((x, i) => { t += x - m; A.step(`${x} needs ${x - m}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ moves: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three numbers', '[1,2,3]', () => run([1, 2, 3]));
A.scenario('Four numbers', '[1,2,5,3]', () => run([1, 2, 5, 3]));
'''),

P(num=1081, slug="smallest-subsequence-of-distinct-characters", title="Smallest Subsequence of Distinct Characters", diff="Medium", topic="Monotonic Stack", cls="SmallestDistinctSubsequence",
idea="Keep the result rising; a larger letter may leave only if another copy of it is still to come.",
vname="Greedy stack",
variants=[dict(
name="Try all subsequences",
idea="Build every subsequence without repeated letters and keep the smallest complete one.",
approach=r'''
**Take or skip.** At each position, skip the letter, or take it if it is not used yet. At the end compare the complete results.

* Time: **O(n · 2^n)** — two choices per position, and comparing results.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class SmallestDistinctSubsequence {

    private String best;

    public String smallestSubsequence(String s) {
        best = null;
        choose(s, 0, "", (int) s.chars().distinct().count());
        return best;
    }

    private void choose(String s, int i, String taken, int need) {
        if (taken.length() == need) {
            if (best == null || taken.compareTo(best) < 0) best = taken;
            return;
        }
        if (i == s.length()) return;
        if (taken.indexOf(s.charAt(i)) < 0) choose(s, i + 1, taken + s.charAt(i), need);
        choose(s, i + 1, taken, need);
    }
}
''',
trace=r'''
function run(s) {
  const need = new Set(s).size; let best = null; A.step(`Collect subsequences with all ${need} letters.`, A.chars('s', s));
  (function f(i, t) { if (t.length === need) { const w = t.map(k => s[k]).join(''), b = best === null || w < best; if (b) best = w; A.step(`"${w}"${b ? ' is the smallest so far' : ''}.`, A.chars('s', s, { hl: Object.fromEntries(t.map(k => [k, b ? 'ok' : 'sel'])) }), A.vars({ best })); return; } if (i === s.length) return; if (!t.some(k => s[k] === s[i])) f(i + 1, [...t, i]); f(i + 1, t); })(0, []);
  A.step(`Smallest: "${best}".`, A.text('Result', best, 'ok'));
}
A.scenario('Short word', '"bcabc"', () => run('bcabc'));
''',
)],
spec=r'''
Return the smallest subsequence of `s` (alphabetically) that contains every distinct character of `s` exactly once.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 1000`, lowercase letters
''',
approach=r'''
**Count what is left.** Go through `s` with the number of copies still ahead for each letter. Skip letters already in the result. Before adding a letter, remove larger ones from the end of the result as long as they appear again later.

* Time: **O(n)** — each letter is added and removed at most once per copy.
* Space: **O(1)** — 26 counters and at most 26 letters.
''',
tc="n", sc="1",
java=r'''
public class SmallestDistinctSubsequence {

    public String smallestSubsequence(String s) {
        int[] ahead = new int[26];
        for (char c : s.toCharArray()) ahead[c - 'a']++;
        char[] stack = new char[26];
        int size = 0, used = 0;
        for (char c : s.toCharArray()) {
            ahead[c - 'a']--;
            if ((used >> c - 'a' & 1) == 1) continue;
            while (size > 0 && stack[size - 1] > c && ahead[stack[size - 1] - 'a'] > 0) used ^= 1 << stack[--size] - 'a';
            stack[size++] = c;
            used |= 1 << c - 'a';
        }
        return new String(stack, 0, size);
    }
}
''',
test=r'''
class SmallestDistinctSubsequenceTest {

    private final SmallestDistinctSubsequence solution = new SmallestDistinctSubsequence();

    @Test
    void examples() {
        assertEquals("abc", solution.smallestSubsequence("bcabc"));
        assertEquals("acdb", solution.smallestSubsequence("cbacdcbc"));
        assertEquals("letcod", solution.smallestSubsequence("leetcode"));
        assertEquals("z", solution.smallestSubsequence("zzz"));
    }
}
''',
trace=r'''
function run(s) {
  const c = {}; [...s].forEach(x => (c[x] = (c[x] || 0) + 1)); const st = []; A.step('Count the copies of each letter.', A.chars('s', s), A.map('still ahead', c));
  [...s].forEach((x, i) => { c[x]--; if (st.includes(x)) { A.step(`'${x}' is in the result already.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.map('still ahead', c), A.stack('result', st)); return; } const p = []; while (st.length && st.at(-1) > x && c[st.at(-1)] > 0) p.push(st.pop()); const k = st.length && st.at(-1) > x; st.push(x); A.step(`${p.length ? `Remove ${p.join(', ')}: larger and still ahead. ` : k ? `'${st.at(-2)}' is larger but has no copy left, so it stays. ` : ''}Add '${x}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('still ahead', c), A.stack('result', st)); });
  A.step(`Result: "${st.join('')}".`, A.text('Result', st.join(''), 'ok'));
}
A.scenario('LeetCode example', '"cbacdcbc"', () => run('cbacdcbc'));
A.scenario('Word with few repeats', '"leetcode"', () => run('leetcode'));
'''),

P(num=664, slug="strange-printer", title="Strange Printer", diff="Hard", topic="Multidimensional DP", cls="StrangePrinter",
idea="Print the first letter together with a later equal letter, and it costs nothing extra.",
vname="Interval DP",
variants=[dict(
name="Recursion without a table",
idea="The same choice, solved again for every interval that comes up.",
approach=r'''
**Plain recursion.** The cost of an interval is the best over printing the first letter alone or sharing with any equal letter. The same intervals are computed many times.

* Time: **O(3^n)** — two smaller intervals for every split point.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class StrangePrinter {

    public int strangePrinter(String s) {
        if (s.isEmpty()) return 0;
        int best = 1 + strangePrinter(s.substring(1));
        for (int k = 1; k < s.length(); k++)
            if (s.charAt(k) == s.charAt(0)) best = Math.min(best, strangePrinter(s.substring(0, k)) + strangePrinter(s.substring(k + 1)));
        return best;
    }
}
''',
trace=r'''
function run(s) {
  let c = 0; A.step('Solve the whole word from its parts.', A.chars('s', s)); const f = t => { c++; if (!t) return 0; let b = 1 + f(t.slice(1)); for (let k = 1; k < t.length; k++) if (t[k] === t[0]) b = Math.min(b, f(t.slice(0, k)) + f(t.slice(k + 1))); A.step(`"${t}" takes ${b}.`, A.chars('part', t, { hl: { 0: 'cur' } }), A.vars({ calls: c })); return b; };
  const r = f(s); A.step(`${r} turns, after ${c} calls. Several parts were solved more than once.`, A.text('Result', r, 'ok'));
}
A.scenario('Print over the middle', '"abab"', () => run('abab'));
''',
)],
spec=r'''
A printer can print a run of one character per turn, anywhere, over what is already there. Return the minimum number of turns to print `s`.

**Example**
```
"aaabbb" → 2
"aba"    → 2
```

**Constraints**
* `1 <= s.length <= 100`
''',
approach=r'''
**Share a turn.** `dp[i][j]` is the fewest turns for `s[i..j]`. Printing `s[i]` on its own costs `1 + dp[i+1][j]`. If `s[k] == s[i]`, the turn that prints `s[k]` can start at `i`, so the cost is `dp[i][k-1] + dp[k+1][j]`: position `k` comes for free with the turn of `i`.

* Time: **O(n³)** — all intervals and split points.
* Space: **O(n²)** — the table.
''',
tc="n3", sc="n2",
java=r'''
public class StrangePrinter {

    public int strangePrinter(String s) {
        int n = s.length();
        int[][] dp = new int[n + 1][n + 1]; // dp[i][j]: turns for s[i, j)
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i + 1; j <= n; j++) {
                dp[i][j] = 1 + dp[i + 1][j];
                for (int k = i + 1; k < j; k++)
                    if (s.charAt(k) == s.charAt(i)) dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k + 1][j]);
            }
        }
        return dp[0][n];
    }
}
''',
test=r'''
class StrangePrinterTest {

    private final StrangePrinter solution = new StrangePrinter();

    @Test
    void examples() {
        assertEquals(2, solution.strangePrinter("aaabbb"));
        assertEquals(2, solution.strangePrinter("aba"));
        assertEquals(3, solution.strangePrinter("abcba"));
        assertEquals(1, solution.strangePrinter("zzzz"));
        assertEquals(5, solution.strangePrinter("abcabc"));
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, d = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0)), V = () => A.grid('turns for i..j', d.slice(0, n).map((r, i) => r.slice(1).map((x, j) => (j >= i ? x || '' : '')))); A.step('Solve short pieces first.', A.chars('s', s), V());
  for (let i = n - 1; i >= 0; i--) for (let j = i + 1; j <= n; j++) { d[i][j] = 1 + d[i + 1][j]; let w = -1; for (let k = i + 1; k < j; k++) if (s[k] === s[i] && d[i][k] + d[k + 1][j] < d[i][j]) { d[i][j] = d[i][k] + d[k + 1][j]; w = k; } A.step(`"${s.slice(i, j)}": ${w >= 0 ? `'${s[i]}' shares its turn with position ${w}: ${d[i][w]} + ${d[w + 1][j]} = ${d[i][j]}` : `print '${s[i]}' on its own: ${d[i][j]}`}.`, A.chars('s', s, { range: [i, j - 1], hl: { [i]: 'cur', ...(w >= 0 ? { [w]: 'ok' } : {}) } }), V()); }
  A.step(`"${s}" takes ${d[0][n]} turns.`, A.text('Result', d[0][n], 'ok'));
}
A.scenario('Print over the middle', '"abcba"', () => run('abcba'));
A.scenario('Two blocks', '"aabb"', () => run('aabb'));
'''),

P(num=1752, slug="check-if-array-is-sorted-and-rotated", title="Check if Array Is Sorted and Rotated", diff="Easy", topic="Array", cls="SortedAndRotated",
idea="A rotated sorted array, read as a circle, goes down at most once.",
vname="Count the drops",
variants=[dict(
name="Try every rotation",
idea="Check for each starting position whether the array is sorted from there.",
approach=r'''
**Brute force.** For every start, compare `n - 1` neighbours going around the circle.

* Time: **O(n²)** — `n` starts.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SortedAndRotated {

    public boolean check(int[] nums) {
        int n = nums.length;
        for (int start = 0; start < n; start++) {
            int i = 1;
            while (i < n && nums[(start + i - 1) % n] <= nums[(start + i) % n]) i++;
            if (i == n) return true;
        }
        return false;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Read the array from every start.', A.arr('nums', a)); for (let s = 0; s < a.length; s++) { const b = [...a.slice(s), ...a.slice(0, s)], i = b.findIndex((x, k) => k && b[k - 1] > x); A.step(i < 0 ? `From ${s}: sorted.` : `From ${s}: ${b[i - 1]} is before ${b[i]}.`, A.arr('nums', a, { hl: { [s]: 'cur' } }), A.arr('read from there', b, { hl: i < 0 ? {} : { [i - 1]: 'bad', [i]: 'bad' } })); if (i < 0) { A.step('A sorted order was found.', A.text('Result', 'true', 'ok')); return; } }
  A.step('No start gives a sorted order.', A.text('Result', 'false', 'bad'));
}
A.scenario('Rotated', '[3,4,5,1,2]', () => run([3, 4, 5, 1, 2]));
A.scenario('Two drops', '[2,1,3,4]', () => run([2, 1, 3, 4]));
''',
)],
spec=r'''
Return `true` if `nums` is a non-decreasing array rotated by any number of positions (also zero).

**Example**
```
[3,4,5,1,2] → true
[2,1,3,4]   → false
[1,2,3]     → true
```

**Constraints**
* `1 <= nums.length <= 100`
''',
approach=r'''
**One place to fall.** In a circle, a sorted array drops only between its largest and its smallest element. Count positions where an element is larger than the next one, including from the last to the first. More than one means it was not sorted.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SortedAndRotated {

    public boolean check(int[] nums) {
        int drops = 0;
        for (int i = 0; i < nums.length; i++) if (nums[i] > nums[(i + 1) % nums.length]) drops++;
        return drops <= 1;
    }
}
''',
test=r'''
class SortedAndRotatedTest {

    private final SortedAndRotated solution = new SortedAndRotated();

    @Test
    void examples() {
        assertTrue(solution.check(new int[]{3, 4, 5, 1, 2}));
        assertFalse(solution.check(new int[]{2, 1, 3, 4}));
        assertTrue(solution.check(new int[]{1, 2, 3}));
        assertTrue(solution.check(new int[]{1, 1, 1}));
        assertFalse(solution.check(new int[]{1, 3, 2, 4}));
    }
}
''',
trace=r'''
function run(a) {
  let d = 0; A.step('Compare each element with the next one, in a circle.', A.arr('nums', a)); a.forEach((x, i) => { const j = (i + 1) % a.length, y = a[j]; if (x > y) d++; A.step(`${x} ${x > y ? '>' : '≤'} ${y}${x > y ? ': a drop' : ''}.`, A.arr('nums', a, { hl: { [i]: x > y ? 'bad' : 'ok', [j]: 'sel' } }), A.vars({ drops: d })); });
  A.step(`${d} drop${d === 1 ? '' : 's'}: ${d <= 1 ? 'sorted and rotated' : 'not a rotated sorted array'}.`, A.text('Result', d <= 1, d <= 1 ? 'ok' : 'bad'));
}
A.scenario('Rotated', '[3,4,5,1,2]', () => run([3, 4, 5, 1, 2]));
A.scenario('Two drops', '[2,1,3,4]', () => run([2, 1, 3, 4]));
'''),

P(num=1206, slug="design-skiplist", title="Design Skiplist", diff="Hard", topic="Design", cls="Skiplist",
idea="Stack sorted linked lists with fewer and fewer nodes, and move down a level whenever the next node is too large.",
vname="Skip list",
variants=[dict(
name="Sorted linked list",
idea="One sorted list, always searched from the start.",
approach=r'''
**Only the bottom level.** Without the upper levels, every call walks past all smaller values.

* Time: **O(n)** — per call.
* Space: **O(n)** — one link per node.
''',
tc="n", sc="n",
java=r'''
public class Skiplist {

    private static class Node {
        final int val;
        Node next;

        Node(int val, Node next) {
            this.val = val;
            this.next = next;
        }
    }

    private final Node head = new Node(-1, null);

    public Skiplist() {
    }

    private Node before(int num) {
        Node at = head;
        while (at.next != null && at.next.val < num) at = at.next;
        return at;
    }

    public boolean search(int target) {
        Node p = before(target);
        return p.next != null && p.next.val == target;
    }

    public void add(int num) {
        Node p = before(num);
        p.next = new Node(num, p.next);
    }

    public boolean erase(int num) {
        Node p = before(num);
        if (p.next == null || p.next.val != num) return false;
        p.next = p.next.next;
        return true;
    }
}
''',
trace=r'''
function run(ops) {
  const L = []; A.step('A sorted linked list.', A.list('list', L)); for (const [op, x] of ops) { let i = L.findIndex(v => v >= x); if (i < 0) i = L.length; const hit = L[i] === x; if (op === 'add') { L.splice(i, 0, x); A.step(`add(${x}): walk past ${i} node${i === 1 ? '' : 's'} and insert.`, A.list('list', L, { hl: { [i]: 'ok' } })); } else { A.step(`${op}(${x}): walk past ${i} node${i === 1 ? '' : 's'}: ${hit ? 'found' : 'not there'}.`, A.list('list', L, { hl: { ...Object.fromEntries([...Array(i).keys()].map(k => [k, 'sel'])), ...(hit ? { [i]: 'ok' } : {}) } })); if (op === 'erase' && hit) { L.splice(i, 1); A.step(`Unlink ${x}.`, A.list('list', L)); } } }
}
A.scenario('Add, search and erase', 'seven calls', () => run([['add', 1], ['add', 3], ['add', 2], ['search', 0], ['add', 4], ['search', 3], ['erase', 1]]));
''',
)],
spec=r'''
Design a skip list without built-in libraries: `search(target)`, `add(num)` (duplicates allowed) and `erase(num)` (removes one copy, false if there is none), each in O(log n) on average.

**Example**
```
add(1), add(2), add(3), search(0) → false
add(4), search(1) → true
erase(0) → false, erase(1) → true, search(1) → false
```

**Constraints**
* up to `5 * 10^4` calls, values up to `2 * 10^4`
''',
approach=r'''
**Express lanes.** Every node gets a random height: 1, and one more with probability 1/2 each. Level 0 links all nodes, higher levels fewer. A search starts at the top and goes right while the next value is smaller, then down. The last node visited per level is where links must change for
adding and erasing.

* Time: **O(log n)** — on average, per call.
* Space: **O(n)** — two links per node on average.
''',
tc="log", sc="n",
java=r'''
public class Skiplist {

    private static final int LEVELS = 16;

    private static class Node {
        final int val;
        final Node[] next;

        Node(int val, int height) {
            this.val = val;
            next = new Node[height];
        }
    }

    private final Node head = new Node(-1, LEVELS);
    private final Random random = new Random();

    public Skiplist() {
    }

    /** On every level, the last node with a value smaller than num. */
    private Node[] before(int num) {
        Node[] path = new Node[LEVELS];
        Node at = head;
        for (int l = LEVELS - 1; l >= 0; l--) {
            while (at.next[l] != null && at.next[l].val < num) at = at.next[l];
            path[l] = at;
        }
        return path;
    }

    public boolean search(int target) {
        Node n = before(target)[0].next[0];
        return n != null && n.val == target;
    }

    public void add(int num) {
        Node[] path = before(num);
        int height = 1;
        while (height < LEVELS && random.nextBoolean()) height++;
        Node n = new Node(num, height);
        for (int l = 0; l < height; l++) {
            n.next[l] = path[l].next[l];
            path[l].next[l] = n;
        }
    }

    public boolean erase(int num) {
        Node[] path = before(num);
        Node n = path[0].next[0];
        if (n == null || n.val != num) return false;
        for (int l = 0; l < n.next.length; l++) path[l].next[l] = n.next[l];
        return true;
    }
}
''',
test=r'''
class SkiplistTest {

    @Test
    void examples() {
        Skiplist s = new Skiplist();
        s.add(1);
        s.add(2);
        s.add(3);
        assertFalse(s.search(0));
        s.add(4);
        assertTrue(s.search(1));
        assertFalse(s.erase(0));
        assertTrue(s.erase(1));
        assertFalse(s.search(1));
        s.add(3);
        assertTrue(s.erase(3));
        assertTrue(s.search(3));
        assertTrue(s.erase(3));
        assertFalse(s.search(3));
        Random r = new Random(5);
        int[] count = new int[50];
        for (int i = 0; i < 2000; i++) {
            int x = r.nextInt(50);
            if (r.nextBoolean()) {
                s.add(x);
                count[x]++;
            } else if (s.erase(x)) count[x]--;
        }
        for (int x = 5; x < 50; x++) {
            assertEquals(count[x] > 0, s.search(x));
        }
    }
}
''',
trace=r'''
function run(H, ops) {
  let N = Object.entries(H).map(([v, h]) => ({ v: +v, h })).sort((a, b) => a.v - b.v); const top = 3; const V = hl => A.grid('levels (top to bottom)', [3, 2, 1].map(l => ['start', ...N.map(n => (n.h >= l ? n.v : '·'))]), { hl }); A.step('Every node is on the bottom level; some are also on higher ones.', V({}));
  const find = x => { let at = -1; const hl = {}, path = []; for (let l = top; l >= 1; l--) { hl[`${top - l},${at + 1}`] = 'sel'; for (let j = at + 1; j < N.length; j++) { if (N[j].h < l) continue; if (N[j].v < x) { at = j; hl[`${top - l},${j + 1}`] = 'sel'; } else { hl[`${top - l},${j + 1}`] = 'alt'; break; } } path.push(at < 0 ? 'start' : N[at].v); } return { at, hl, path }; };
  for (const [op, x, h] of ops) { const { at, hl, path } = find(x), hit = N[at + 1]?.v === x; A.step(`${op}(${x}): go right while the next value is smaller, else down. Turning points: ${path.join(', ')}.`, V(hl)); if (op === 'search') A.step(`The next node on the bottom level is ${N[at + 1]?.v ?? 'the end'}: ${hit ? 'found' : 'not found'}.`, V({ [`2,${at + 2}`]: hit ? 'ok' : 'bad' })); else if (op === 'add') { N.splice(at + 1, 0, { v: x, h }); A.step(`Coin tosses give ${x} height ${h}: link it into ${h} level${h > 1 ? 's' : ''}.`, V(Object.fromEntries([...Array(h).keys()].map(k => [`${2 - k},${at + 2}`, 'ok'])))); } else { if (hit) N.splice(at + 1, 1); A.step(hit ? `Unlink ${x} from all its levels.` : `${x} is not there.`, V({})); } }
}
A.scenario('Search and add', '30 to 90', () => run({ 30: 3, 40: 1, 50: 2, 60: 1, 70: 3, 90: 2 }, [['search', 60], ['add', 80, 2], ['add', 45, 1]]));
A.scenario('Erase', '30 to 90', () => run({ 30: 2, 40: 1, 50: 3, 60: 1, 70: 2, 90: 1 }, [['erase', 50], ['search', 50], ['erase', 55]]));
'''),

P(num=1010, slug="pairs-of-songs-with-total-durations-divisible-by-60", title="Pairs of Songs With Total Durations Divisible by 60", diff="Medium", topic="Counting", cls="PairsDivisibleBy60",
idea="Two durations fit if their remainders modulo 60 add up to 0 or 60.",
vname="Count remainders",
variants=[dict(
name="Check all pairs",
idea="Add every two durations and test the sum.",
approach=r'''
**Brute force.** Two nested loops over `i < j`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class PairsDivisibleBy60 {

    public int numPairsDivisibleBy60(int[] time) {
        int pairs = 0;
        for (int i = 0; i < time.length; i++)
            for (int j = i + 1; j < time.length; j++) if ((time[i] + time[j]) % 60 == 0) pairs++;
        return pairs;
    }
}
''',
trace=r'''
function run(a) {
  let p = 0; A.step('Test every pair.', A.arr('time', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const ok = (x + y) % 60 === 0; if (ok) p++; A.step(`${x} + ${y} = ${x + y}: ${ok ? 'divisible' : `remainder ${(x + y) % 60}`}.`, A.arr('time', a, { hl: { [i]: ok ? 'ok' : 'cur', [j]: ok ? 'ok' : 'bad' } }), A.vars({ pairs: p })); })); A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Different remainders', '[30,20,150,100,40]', () => run([30, 20, 150, 100, 40]));
''',
)],
spec=r'''
Return the number of pairs `i < j` for which `time[i] + time[j]` is divisible by 60.

**Example**
```
[30,20,150,100,40] → 3
[60,60,60]         → 3
```

**Constraints**
* `1 <= time.length <= 6 * 10^4`, `1 <= time[i] <= 500`
''',
approach=r'''
**Partner remainder.** A song with remainder `r` needs an earlier song with remainder `(60 - r) % 60`. Keep a counter per remainder of the songs seen so far; add the partner count, then count the song itself.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 60 counters.
''',
tc="n", sc="1",
java=r'''
public class PairsDivisibleBy60 {

    public int numPairsDivisibleBy60(int[] time) {
        int[] count = new int[60];
        int pairs = 0;
        for (int t : time) {
            pairs += count[(60 - t % 60) % 60];
            count[t % 60]++;
        }
        return pairs;
    }
}
''',
test=r'''
class PairsDivisibleBy60Test {

    private final PairsDivisibleBy60 solution = new PairsDivisibleBy60();

    @Test
    void examples() {
        assertEquals(3, solution.numPairsDivisibleBy60(new int[]{30, 20, 150, 100, 40}));
        assertEquals(3, solution.numPairsDivisibleBy60(new int[]{60, 60, 60}));
        assertEquals(0, solution.numPairsDivisibleBy60(new int[]{1}));
        assertEquals(1, solution.numPairsDivisibleBy60(new int[]{418, 204, 77, 278, 239, 457, 284, 263, 372, 279, 476, 416, 360, 18}));
    }
}
''',
trace=r'''
function run(a) {
  const c = {}; let p = 0; A.step('Only the remainder modulo 60 matters.', A.arr('time', a), A.arr('remainder', a.map(x => x % 60))); a.forEach((t, i) => { const r = t % 60, q = (60 - r) % 60, n = c[q] || 0; p += n; c[r] = (c[r] || 0) + 1; A.step(`${t} has remainder ${r} and needs ${q}: ${n} earlier song${n === 1 ? '' : 's'}.`, A.arr('time', a, { hl: { [i]: 'cur', ...Object.fromEntries(a.slice(0, i).flatMap((x, k) => (x % 60 === q ? [[k, 'ok']] : []))) } }), A.map('songs per remainder', c), A.vars({ pairs: p })); });
  A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Different remainders', '[30,20,150,100,40]', () => run([30, 20, 150, 100, 40]));
A.scenario('Full minutes', '[60,60,60]', () => run([60, 60, 60]));
'''),

P(num=1347, slug="minimum-number-of-steps-to-make-two-strings-anagram", title="Minimum Number of Steps to Make Two Strings Anagram", diff="Medium", topic="Counting", cls="MinStepsAnagram",
idea="Every letter that s has more often than t must be written once per missing copy.",
vname="Count the surplus",
variants=[dict(
name="Cross out matching letters",
idea="For each letter of s, find and remove one copy in t; what is left must be replaced.",
approach=r'''
**Pair up.** Search every letter of `s` in what remains of `t` and delete it there. Letters without a partner need a step.

* Time: **O(n²)** — a search and deletion per letter.
* Space: **O(n)** — a copy of `t`.
''',
tc="n2", sc="n",
java=r'''
public class MinStepsAnagram {

    public int minSteps(String s, String t) {
        StringBuilder left = new StringBuilder(t);
        for (char c : s.toCharArray()) {
            int i = left.indexOf(String.valueOf(c));
            if (i >= 0) left.deleteCharAt(i);
        }
        return left.length();
    }
}
''',
trace=r'''
function run(s, t) {
  let l = t, n = 0; A.step('Pair each letter of s with one in t.', A.chars('s', s), A.chars('left in t', l)); [...s].forEach((c, i) => { const k = l.indexOf(c); if (k < 0) n++; A.step(k < 0 ? `'${c}' is not left in t: one replacement.` : `'${c}' found: cross it out.`, A.chars('s', s, { hl: { [i]: k < 0 ? 'bad' : 'ok' } }), A.chars('left in t', l || ' ', { hl: k < 0 ? {} : { [k]: 'ok' } }), A.vars({ steps: n })); if (k >= 0) l = l.slice(0, k) + l.slice(k + 1); }); A.step(`"${l}" is left over: ${n} steps.`, A.text('Result', n, 'ok'));
}
A.scenario('Five replacements', 'leetcode and practice', () => run('leetcode', 'practice'));
''',
)],
spec=r'''
In one step you may replace any character of `t`. `s` and `t` have the same length. Return the minimum number of steps to make `t` an anagram of `s`.

**Example**
```
s = "bab", t = "aba"            → 1
s = "leetcode", t = "practice"  → 5
s = "anagram", t = "mangaar"    → 0
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`, lowercase letters
''',
approach=r'''
**Difference of counts.** Count up for `s` and down for `t`. A positive value means so many copies are missing in `t`. Each step fixes exactly one missing letter by replacing one that is in surplus, so the sum of positive values is the answer.

* Time: **O(n)** — two scans.
* Space: **O(1)** — 26 counters.
''',
tc="n", sc="1",
java=r'''
public class MinStepsAnagram {

    public int minSteps(String s, String t) {
        int[] diff = new int[26];
        for (int i = 0; i < s.length(); i++) {
            diff[s.charAt(i) - 'a']++;
            diff[t.charAt(i) - 'a']--;
        }
        int steps = 0;
        for (int d : diff) steps += Math.max(0, d);
        return steps;
    }
}
''',
test=r'''
class MinStepsAnagramTest {

    private final MinStepsAnagram solution = new MinStepsAnagram();

    @Test
    void examples() {
        assertEquals(1, solution.minSteps("bab", "aba"));
        assertEquals(5, solution.minSteps("leetcode", "practice"));
        assertEquals(0, solution.minSteps("anagram", "mangaar"));
        assertEquals(2, solution.minSteps("aa", "bb"));
    }
}
''',
trace=r'''
function run(s, t) {
  const d = {}; A.step('Count letters of s up and letters of t down.', A.chars('s', s), A.chars('t', t)); [...s].forEach((c, i) => { d[c] = (d[c] || 0) + 1; d[t[i]] = (d[t[i]] || 0) - 1; A.step(`'${c}' from s: +1. '${t[i]}' from t: −1.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('t', t, { hl: { [i]: 'alt' } }), A.map('difference', d)); });
  const m = Object.entries(d).filter(e => e[1] > 0), r = m.reduce((a, e) => a + e[1], 0); A.step(r ? `Missing in t: ${m.map(e => `${e[1]} × '${e[0]}'`).join(', ')}.` : 'Nothing is missing.', A.map('difference', d)); A.step(`${r} step${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five replacements', 'leetcode and practice', () => run('leetcode', 'practice'));
A.scenario('One replacement', 'bab and aba', () => run('bab', 'aba'));
'''),
]
