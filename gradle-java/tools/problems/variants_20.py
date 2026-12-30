"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
113: {"variants": [dict(
name="Queue with whole paths",
idea="Go level by level and keep the path of each node.",
approach=r'''
**Breadth-first search.** Each queue entry holds a node, its remaining sum and the path so far. Nothing has to be taken back, but every entry needs its own copy of the path. Children are added from left to right, so paths of equal length keep their order.

* Time: **O(n · h)** — one copy of a path per node; `h` is the height.
* Space: **O(n · h)** — the paths in the queue.
''',
tc="n2", sc="n2",
java=r'''
public class PathSumII {

    private record Way(TreeNode node, int left, List<Integer> values) { }

    public List<List<Integer>> pathSum(TreeNode root, int targetSum) {
        List<List<Integer>> out = new ArrayList<>();
        Deque<Way> queue = new ArrayDeque<>();
        add(queue, root, targetSum, List.of());
        while (!queue.isEmpty()) {
            Way way = queue.poll();
            TreeNode node = way.node();
            if (node.left == null && node.right == null && way.left() == 0) out.add(way.values());
            add(queue, node.left, way.left(), way.values());
            add(queue, node.right, way.left(), way.values());
        }
        return out;
    }

    private void add(Deque<Way> queue, TreeNode node, int left, List<Integer> before) {
        if (node == null) return;
        List<Integer> values = new ArrayList<>(before);
        values.add(node.val);
        queue.add(new Way(node, left - node.val, values));
    }
}
''',
trace=r'''
function run(V, t) {
  const R = A.mkTree(V), Q = [[R, t - R.val, [R]]], O = []; A.step(`Search paths from the root to a leaf with the sum ${t}.`, A.tree('tree', R)); while (Q.length) { const [x, l, P] = Q.shift(), leaf = !x.left && !x.right, o = leaf && !l; for (const c of [x.left, x.right]) if (c) Q.push([c, l - c.val, [...P, c]]); if (o) O.push(P.map(n => n.val).join('→')); A.step(leaf ? `Leaf ${x.val}: ${o ? 'nothing is left, a hit' : `${l} is left, no hit`}.` : `Node ${x.val}: ${l} is left.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(n => [n.id, o ? 'ok' : 'sel'])), [x.id]: o ? 'ok' : leaf ? 'bad' : 'cur' } }), A.arr('paths in the queue', Q.map(q => q[2].map(n => n.val).join('→')), { noIdx: true }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} path${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two paths', 'sum 22', () => run([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, 5, 1], 22));
''',
)], },
714: {"variants": [dict(
name="Table over sale days",
idea="For each day, try all earlier days as the last purchase.",
approach=r'''
**DP over days.** `best[i]` is the largest profit in the first `i` days. Either the last day brings no sale, or a share from day `j` is sold; then the profit is `best[j]` plus the difference minus the fee.

* Time: **O(n²)** — all pairs of purchase and sale.
* Space: **O(n)** — one value per day.
''',
tc="n2", sc="n",
java=r'''
public class StockWithFee {

    public int maxProfit(int[] prices, int fee) {
        int n = prices.length;
        int[] best = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            best[i] = best[i - 1];
            for (int j = 0; j < i; j++) best[i] = Math.max(best[i], best[j] + prices[i - 1] - prices[j] - fee);
        }
        return best[n];
    }
}
''',
trace=r'''
function run(P, f) {
  const n = P.length, B = [0]; A.step(`Each sale costs ${f}.`, A.arr('prices', P), A.arr('best before each day', B)); for (let i = 1; i <= n; i++) { let v = B[i - 1], q = -1; for (let j = 0; j < i; j++) { const s = B[j] + P[i - 1] - P[j] - f; if (s > v) { v = s; q = j; } } B.push(v); A.step(q < 0 ? `Day ${i - 1}: no sale is better, the profit stays ${v}.` : `Day ${i - 1}: buy on day ${q} and sell now, ${B[q]} + ${P[i - 1]} - ${P[q]} - ${f} = ${v}.`, A.arr('prices', P, { hl: { [i - 1]: 'cur', ...(q >= 0 ? { [q]: 'sel' } : {}) } }), A.arr('best before each day', B, { hl: { [i]: q < 0 ? 'cur' : 'ok' } })); } A.step(`Largest profit ${B[n]}.`, A.text('Result', B[n], 'ok'));
}
A.scenario('Two trades', '[1,3,2,8,4,9], fee 2', () => run([1, 3, 2, 8, 4, 9], 2));
A.scenario('Fee is too high', '[4,5,6], fee 3', () => run([4, 5, 6], 3));
''',
)], },
743: {"variants": [dict(
name="Improve in rounds",
idea="Bellman–Ford: go through all connections until no arrival gets earlier.",
approach=r'''
**Relaxation.** All arrival times are unknown at first, except for the start. A connection improves its target if the way over it is shorter. After at most `V - 1` rounds, all times are final.

* Time: **O(V · E)** — `V - 1` rounds over `E` connections in the worst case.
* Space: **O(V)** — the arrival times.
''',
tc="n2", sc="n",
java=r'''
public class NetworkDelayTime {

    public int networkDelayTime(int[][] times, int n, int k) {
        int unknown = Integer.MAX_VALUE / 2;
        int[] arrival = new int[n + 1];
        Arrays.fill(arrival, unknown);
        arrival[0] = arrival[k] = 0;
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int[] t : times) {
                if (arrival[t[0]] + t[2] >= arrival[t[1]]) continue;
                arrival[t[1]] = arrival[t[0]] + t[2];
                changed = true;
            }
        }
        int last = Arrays.stream(arrival).max().getAsInt();
        return last >= unknown ? -1 : last;
    }
}
''',
trace=r'''
function run(E, n, k, P) {
  const D = new Array(n + 1).fill(Infinity); D[k] = 0; const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), V = (e, c, r) => [A.graph('network', N, E.map((x, i) => [x[0], x[1], String(x[2]), i === e ? c : '']), { directed: true, hl: { [k]: 'cur', ...(e >= 0 ? { [E[e][1]]: c } : {}) } }), A.map('arrival', Object.fromEntries(N.map(x => [x.id, D[x.id] === Infinity ? '?' : D[x.id]])), {}), A.vars({ round: r })]; A.step(`The signal starts at ${k}.`, V(-1, '', 0)); for (let r = 1; ; r++) { let ch = false; E.forEach(([a, b, w], i) => { const o = D[a] + w < D[b]; if (o) { D[b] = D[a] + w; ch = true; } A.step(D[a] === Infinity ? `${a} → ${b}: ${a} is not reached yet.` : o ? `${a} → ${b}: arrive at ${D[b]}.` : `${a} → ${b}: ${D[a] + w} is not earlier than ${D[b]}.`, V(i, o ? 'ok' : 'bad', r)); }); if (!ch) break; } const m = Math.max(...D.slice(1)); A.step(m === Infinity ? 'Some node is never reached.' : `The last node gets it at ${m}.`, A.text('Result', m === Infinity ? -1 : m, m === Infinity ? 'bad' : 'ok'));
}
const P = [[60, 100], [180, 40], [180, 160], [300, 100]];
A.scenario('Indirect way is shorter', 'start 1', () => run([[1, 2, 5], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 4, 1, P));
A.scenario('Node out of reach', 'start 2', () => run([[1, 2, 5], [2, 3, 1], [2, 4, 4]], 4, 2, P));
''',
)], },
703: {"variants": [dict(
name="Sorted list",
idea="Insert each number at its place and read the k-th from the end.",
approach=r'''
**Keep everything sorted.** The place is found by binary search, but inserting moves all larger numbers. All numbers are kept, although only the largest `k` matter.

* Time: **O(n)** — for `add`, because of moving; the start costs O(n log n) for sorting.
* Space: **O(n)** — all numbers.
''',
tc="n", sc="n",
java=r'''
public class KthLargestInStream {

    private final int k;
    private final List<Integer> sorted = new ArrayList<>();

    public KthLargestInStream(int k, int[] nums) {
        this.k = k;
        for (int x : nums) sorted.add(x);
        Collections.sort(sorted);
    }

    public int add(int val) {
        int i = Collections.binarySearch(sorted, val);
        sorted.add(i < 0 ? -i - 1 : i, val);
        return sorted.get(sorted.size() - k);
    }
}
''',
trace=r'''
function run(k, a, X) {
  const S = a.slice().sort((x, y) => x - y); A.step('Sort the first numbers.', A.arr('sorted', S)); for (const x of X) { let i = S.findIndex(y => y >= x); if (i < 0) i = S.length; S.splice(i, 0, x); A.step(`add ${x}: insert it at ${i}.`, A.arr('sorted', S, { hl: { [i]: 'cur' } })); const j = S.length - k; A.step(`Number ${k} from the end is ${S[j]}.`, A.arr('sorted', S, { hl: { [j]: 'ok' }, range: [j, S.length - 1] }), A.text('Returned', S[j], 'ok')); }
}
A.scenario('Third largest', 'start 4, 5, 8, 2', () => run(3, [4, 5, 8, 2], [3, 5, 10, 9, 4]));
''',
)], },
1768: {"after": [dict(
name="One index for both",
idea="Take from each word as long as the index is inside.",
approach=r'''
**Common index.** Run up to the longer length. In each round, both words contribute their letter if they still have one. No separate loops for the rest are needed.

* Time: **O(m + n)** — each letter is appended once.
* Space: **O(m + n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class MergeStringsAlternately {

    public String mergeAlternately(String word1, String word2) {
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < Math.max(word1.length(), word2.length()); i++) {
            if (i < word1.length()) out.append(word1.charAt(i));
            if (i < word2.length()) out.append(word2.charAt(i));
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(a, b) {
  let o = ''; A.step('One index runs over both words.', A.chars('word1', a), A.chars('word2', b)); for (let i = 0; i < Math.max(a.length, b.length); i++) { const x = a[i] || '', y = b[i] || ''; o += x + y; A.step(`Index ${i}: ${x && y ? `append ${x} and ${y}` : `only ${x || y} is there`}.`, A.chars('word1', a, { hl: x ? { [i]: 'cur' } : {} }), A.chars('word2', b, { hl: y ? { [i]: 'cur' } : {} }), A.chars('merged', o)); } A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Second word is longer', '"ab" and "pqrs"', () => run('ab', 'pqrs'));
A.scenario('Equal lengths', '"abc" and "pqr"', () => run('abc', 'pqr'));
''',
)], },
437: {"variants": [dict(
name="Start at every node",
idea="Follow all ways down from each node and count matching sums.",
approach=r'''
**Two recursions.** The outer one chooses the first node of the path, the inner one extends the path downwards. A hit does not end the search, because negative values can lead to the sum again. The sums need `long`.

* Time: **O(n · h)** — each node is visited once for each ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth.
''',
tc="n2", sc="n",
java=r'''
public class PathSumIII {

    public int pathSum(TreeNode root, int targetSum) {
        if (root == null) return 0;
        return from(root, targetSum) + pathSum(root.left, targetSum) + pathSum(root.right, targetSum);
    }

    private int from(TreeNode node, long left) {
        if (node == null) return 0;
        left -= node.val;
        return (left == 0 ? 1 : 0) + from(node.left, left) + from(node.right, left);
    }
}
''',
trace=r'''
function run(V, t) {
  const R = A.mkTree(V); let c = 0, w = 0; A.step(`Every node can be the start of a path with the sum ${t}.`, A.tree('tree', R)); const g = x => { if (!x) return; const S = [], F = []; const f = (y, s, P) => { if (!y) return; w++; s += y.val; P = [...P, y]; S.push(y.id); if (s === t) { c++; F.push(P); } f(y.left, s, P); f(y.right, s, P); }; f(x, 0, []); A.step(`Start ${x.val}: ${F.length ? F.map(P => P.map(n => n.val).join('→')).join(' and ') : 'no hit'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(S.map(i => [i, 'sel'])), ...Object.fromEntries(F.flat().map(n => [n.id, 'ok'])), ...(F.length ? {} : { [x.id]: 'bad' }) } }), A.vars({ found: c, 'nodes visited': w })); g(x.left); g(x.right); }; g(R); A.step(`${c} path${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Three paths', 'sum 8', () => run([10, 5, -3, 3, 2, null, 11, 3, -2, null, 1], 8));
''',
)], },
547: {"variants": [dict(
name="Depth-first search",
idea="Start at an unvisited city and visit everything connected with it.",
approach=r'''
**Count the starts.** Each search marks one whole province. The number of searches that begin at an unvisited city is the answer.

* Time: **O(n²)** — the row of each city is read once.
* Space: **O(n)** — marks and recursion depth.
''',
tc="n2", sc="n",
java=r'''
public class NumberOfProvinces {

    public int findCircleNum(int[][] isConnected) {
        boolean[] seen = new boolean[isConnected.length];
        int provinces = 0;
        for (int city = 0; city < seen.length; city++) {
            if (seen[city]) continue;
            provinces++;
            visit(isConnected, city, seen);
        }
        return provinces;
    }

    private void visit(int[][] isConnected, int city, boolean[] seen) {
        seen[city] = true;
        for (int next = 0; next < seen.length; next++) if (isConnected[city][next] == 1 && !seen[next]) visit(isConnected, next, seen);
    }
}
''',
trace=r'''
function run(M) {
  const n = M.length, C = {}, N = M.map((_, i) => ({ id: i, label: String(i) })), E = [], K = ['ok', 'alt', 'sel', 'bad']; M.forEach((r, i) => r.forEach((x, j) => x && i < j && E.push([i, j]))); let p = 0; const V = (h, r) => [A.graph('cities', N, E, { hl: { ...C, ...h } }), A.grid('isConnected', M, { hl: r >= 0 ? Object.fromEntries(M.map((_, j) => [`${r},${j}`, 'sel'])) : {} }), A.vars({ provinces: p })]; A.step('No city is visited.', V({}, -1)); const f = i => { C[i] = K[(p - 1) % 4]; A.step(`Visit city ${i} and read its row.`, V({ [i]: 'cur' }, i)); for (let j = 0; j < n; j++) if (M[i][j] && !(j in C)) f(j); }; for (let i = 0; i < n; i++) if (!(i in C)) { p++; A.step(`City ${i} is new: province ${p}.`, V({ [i]: 'cur' }, -1)); f(i); } A.step(`${p} provinces.`, A.text('Result', p, 'ok'));
}
A.scenario('Two provinces', 'five cities', () => run([[1, 1, 0, 0, 0], [1, 1, 0, 0, 1], [0, 0, 1, 1, 0], [0, 0, 1, 1, 0], [0, 1, 0, 0, 1]]));
''',
)], },
350: {"variants": [dict(
name="Strike out matches",
idea="Search each number in the other array and mark the place as used.",
approach=r'''
**Brute force.** Every place of `nums2` can be used only once, so a number appears as often as it occurs in both arrays.

* Time: **O(m · n)** — one search per number.
* Space: **O(n)** — marks for `nums2`, besides the result.
''',
tc="n2", sc="n",
java=r'''
public class IntersectionOfTwoArraysII {

    public int[] intersect(int[] nums1, int[] nums2) {
        boolean[] used = new boolean[nums2.length];
        int[] out = new int[Math.min(nums1.length, nums2.length)];
        int size = 0;
        for (int x : nums1) {
            for (int j = 0; j < nums2.length; j++) {
                if (used[j] || nums2[j] != x) continue;
                used[j] = true;
                out[size++] = x;
                break;
            }
        }
        return Arrays.copyOf(out, size);
    }
}
''',
trace=r'''
function run(a, b) {
  const O = [], U = {}; A.step('Search each number of nums1 in nums2.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const j = b.findIndex((y, k) => y === x && !U[k]), o = j >= 0; if (o) { U[j] = 'sel'; O.push(x); } A.step(o ? `${x} found at ${j}: use this place.` : `No unused ${x} is left.`, A.arr('nums1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('nums2', b, { hl: { ...U, ...(o ? { [j]: 'ok' } : {}) } }), A.arr('result', O, { noIdx: true })); }); A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two equal numbers', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
A.scenario('One place each', '[2,2,3] and [3,2]', () => run([2, 2, 3], [3, 2]));
''',
), dict(
name="Sort and walk together",
idea="Two pointers move through both sorted arrays.",
approach=r'''
**Merge pattern.** Equal numbers form a pair, and both pointers move on. Otherwise, the pointer at the smaller number moves. This also fits if the arrays are already sorted or too large for the memory.

* Time: **O(m log m + n log n)** — sorting; the walk is linear.
* Space: **O(m + n)** — sorted copies.
''',
tc="nlogn", sc="n",
java=r'''
public class IntersectionOfTwoArraysII {

    public int[] intersect(int[] nums1, int[] nums2) {
        int[] a = nums1.clone(), b = nums2.clone(), out = new int[Math.min(a.length, b.length)];
        Arrays.sort(a);
        Arrays.sort(b);
        int size = 0;
        for (int i = 0, j = 0; i < a.length && j < b.length; ) {
            if (a[i] == b[j]) out[size++] = a[i];
            int difference = Integer.compare(a[i], b[j]);
            if (difference <= 0) i++;
            if (difference >= 0) j++;
        }
        return Arrays.copyOf(out, size);
    }
}
''',
trace=r'''
function run(a, b) {
  a = a.slice().sort((x, y) => x - y); b = b.slice().sort((x, y) => x - y); const O = []; let i = 0, j = 0; A.step('Sort both arrays.', A.arr('nums1', a), A.arr('nums2', b)); while (i < a.length && j < b.length) { const x = a[i], y = b[j]; if (x === y) O.push(x); A.step(x === y ? `${x} on both sides: a pair.` : `${Math.min(x, y)} is smaller: move this pointer.`, A.arr('nums1', a, { hl: { [i]: x === y ? 'ok' : x < y ? 'bad' : 'cur' } }), A.arr('nums2', b, { hl: { [j]: x === y ? 'ok' : y < x ? 'bad' : 'cur' } }), A.arr('result', O, { noIdx: true })); if (x <= y) i++; if (y <= x) j++; } A.step('One array is finished.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Pair of equal numbers', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
A.scenario('Different counts', '[4,9,5] and [9,4,9,8,4]', () => run([4, 9, 5], [9, 4, 9, 8, 4]));
''',
)], },
556: {"variants": [dict(
name="Try all orders of the digits",
idea="Build every permutation and keep the smallest number above n.",
approach=r'''
**Brute force.** At most ten digits lead to many orders, and most of them are far away from `n`. Equal digits at the same place are tried only once. The result can exceed 32 bits, so a `long` is used.

* Time: **O(d! · d)** — all orders of `d` digits.
* Space: **O(d)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class NextGreaterElementIII {

    private long best;

    public int nextGreaterElement(int n) {
        best = Long.MAX_VALUE;
        build(String.valueOf(n), 0, n);
        return best > Integer.MAX_VALUE ? -1 : (int) best;
    }

    private void build(String rest, long number, int n) {
        if (rest.isEmpty()) {
            if (number > n) best = Math.min(best, number);
            return;
        }
        for (int i = 0; i < rest.length(); i++)
            if (rest.indexOf(rest.charAt(i)) == i)
                build(rest.substring(0, i) + rest.substring(i + 1), 10 * number + rest.charAt(i) - '0', n);
    }
}
''',
trace=r'''
function run(n) {
  let b = Infinity, c = 0; A.step(`Search the smallest number above ${n} with the same digits.`, A.chars('n', String(n))); const f = (r, x) => { if (!r) { const v = +x, g = v > n, o = g && v < b; if (o) b = v; c++; A.step(`${x}: ${!g ? (v === n ? 'the number itself' : 'too small') : o ? 'larger than n and the best so far' : 'larger than the best'}.`, A.chars('order', x, { hl: Object.fromEntries([...x].map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ best: b === Infinity ? 'none' : b, tested: c })); return; } for (let i = 0; i < r.length; i++) if (r.indexOf(r[i]) === i) f(r.slice(0, i) + r.slice(i + 1), x + r[i]); }; f(String(n), ''); const r = b > 2147483647 ? -1 : b; A.step(r < 0 ? 'No larger order exists.' : `${r}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Four digits', '2341', () => run(2341));
A.scenario('Equal digits', '1313', () => run(1313));
A.scenario('Falling digits', '321', () => run(321));
''',
)], },
628: {"variants": [dict(
name="Test all triples",
idea="Multiply each group of three numbers.",
approach=r'''
**Brute force.** No special thought about negative numbers is needed.

* Time: **O(n³)** — all groups of three.
* Space: **O(1)**
''',
tc="n3", sc="1",
java=r'''
public class MaximumProductOfThree {

    public int maximumProduct(int[] nums) {
        int n = nums.length, best = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++) best = Math.max(best, nums[i] * nums[j] * nums[k]);
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = -Infinity; const n = a.length; A.step('Multiply all groups of three.', A.arr('nums', a)); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) { const p = a[i] * a[j] * a[k], o = p > b; b = Math.max(b, p); const c = o ? 'ok' : 'sel'; A.step(`${a[i]} · ${a[j]} · ${a[k]} = ${p}${o ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { [i]: c, [j]: c, [k]: c } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two negative numbers help', '[-10,-10,1,3,2]', () => run([-10, -10, 1, 3, 2]));
A.scenario('Four numbers', '[1,2,3,4]', () => run([1, 2, 3, 4]));
''',
), dict(
name="Sort and compare two candidates",
idea="The answer uses the three largest numbers, or the two smallest and the largest.",
approach=r'''
**Ends of the sorted array.** Two negative numbers give a positive product, so the two smallest can be useful together with the largest one. Everything else is worse than one of the two candidates.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
''',
tc="nlogn", sc="1",
java=r'''
public class MaximumProductOfThree {

    public int maximumProduct(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        return Math.max(nums[n - 1] * nums[n - 2] * nums[n - 3], nums[0] * nums[1] * nums[n - 1]);
    }
}
''',
trace=r'''
function run(a) {
  A.step('Sort the numbers.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); const n = a.length; A.step('Only the ends matter.', A.arr('nums', a)); const p = a[n - 1] * a[n - 2] * a[n - 3], q = a[0] * a[1] * a[n - 1]; A.step(`The three largest: ${a[n - 3]} · ${a[n - 2]} · ${a[n - 1]} = ${p}.`, A.arr('nums', a, { hl: { [n - 1]: 'ok', [n - 2]: 'ok', [n - 3]: 'ok' } })); A.step(`The two smallest and the largest: ${a[0]} · ${a[1]} · ${a[n - 1]} = ${q}.`, A.arr('nums', a, { hl: { 0: 'alt', 1: 'alt', [n - 1]: 'ok' } })); A.step(`The larger one is ${Math.max(p, q)}.`, A.text('Result', Math.max(p, q), 'ok'));
}
A.scenario('Two negative numbers help', '[-10,-10,1,3,2]', () => run([-10, -10, 1, 3, 2]));
A.scenario('Only negative numbers', '[-1,-2,-3,-4]', () => run([-1, -2, -3, -4]));
''',
)], },
223: {"variants": [dict(
name="Cut the plane into stripes",
idea="Sort all borders and add the area of each covered field.",
approach=r'''
**Compressed coordinates.** The two rectangles have at most four different borders in each direction, which gives nine fields. Each field lies completely inside or outside of a rectangle, so testing its lower left corner is enough. With `n` rectangles, the same idea costs O(n³).

* Time: **O(1)** — nine fields.
* Space: **O(1)** — eight borders.
''',
tc="1", sc="1",
java=r'''
public class RectangleArea {

    public int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int[] xs = {ax1, ax2, bx1, bx2}, ys = {ay1, ay2, by1, by2};
        Arrays.sort(xs);
        Arrays.sort(ys);
        int area = 0;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                boolean inA = ax1 <= xs[i] && xs[i] < ax2 && ay1 <= ys[j] && ys[j] < ay2;
                boolean inB = bx1 <= xs[i] && xs[i] < bx2 && by1 <= ys[j] && ys[j] < by2;
                if (inA || inB) area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]);
            }
        }
        return area;
    }
}
''',
trace=r'''
function run(a, b) {
  const X = [a[0], a[2], b[0], b[2]].sort((x, y) => x - y), Y = [a[1], a[3], b[1], b[3]].sort((x, y) => x - y), G = [0, 1, 2].map(() => ['', '', '']), H = {}; let s = 0; A.step('Sort all borders.', A.arr('x borders', X), A.arr('y borders', Y)); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { const I = r => r[0] <= X[i] && X[i] < r[2] && r[1] <= Y[j] && Y[j] < r[3], p = I(a), q = I(b), f = (X[i + 1] - X[i]) * (Y[j + 1] - Y[j]), k = `${2 - j},${i}`; if (p || q) s += f; G[2 - j][i] = f; H[k] = p && q ? 'alt' : p ? 'ok' : q ? 'sel' : 'bad'; A.step(`x ${X[i]} to ${X[i + 1]}, y ${Y[j]} to ${Y[j + 1]}: area ${f}, ${!f ? 'no field' : p && q ? 'in both' : p ? 'only in A' : q ? 'only in B' : 'outside'}.`, A.grid('fields', G, { hl: H }), A.vars({ area: s })); } A.step(`Total area ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Partial overlap', 'A(-3,0,3,4), B(0,-1,9,2)', () => run([-3, 0, 3, 4], [0, -1, 9, 2]));
A.scenario('Separate', 'A(0,0,1,1), B(2,2,3,3)', () => run([0, 0, 1, 1], [2, 2, 3, 3]));
''',
)], },
319: {"variants": [dict(
name="Count the squares one by one",
idea="A bulb stays on only if its number is a square, so go from square to square.",
approach=r'''
**Why squares?** Bulb `b` is toggled once for each divisor of `b`. Divisors come in pairs such as 2 · 6 = 12, so their number is even, except for squares, where one divisor is paired with itself. Simulating all rounds would take O(n log n) steps, which is too slow for `n` up to 10⁹. The next square after `r²` is `2r + 1` further.

* Time: **O(√n)** — one step per square; the chart shows the next larger class.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BulbSwitcher {

    public int bulbSwitch(int n) {
        int count = 0;
        for (long square = 1; square <= n; square += 2L * count + 1) count++;
        return count;
    }
}
''',
trace=r'''
function run(n) {
  const D = b => [...Array(b).keys()].map(i => i + 1).filter(d => b % d === 0), L = [...Array(n + 1).keys()]; A.step('A bulb is toggled once per divisor.', A.arr('bulbs', L)); for (const b of [n % 2 ? n - 1 : n, 4]) A.step(`Bulb ${b}: divisors ${D(b).join(', ')}, so ${D(b).length} toggles. It ends ${D(b).length % 2 ? 'on' : 'off'}.`, A.arr('bulbs', L, { hl: { [b]: D(b).length % 2 ? 'ok' : 'bad' } })); let c = 0; const H = {}; for (let s = 1; s <= n; s += 2 * c + 1) { c++; H[s] = 'ok'; A.step(`${c} · ${c} = ${s}: this bulb stays on. The next square is ${2 * c + 1} further.`, A.arr('bulbs', L, { hl: { ...H } }), A.vars({ count: c })); } A.step(`${c} bulbs are on.`, A.text('Result', c, 'ok'));
}
A.scenario('Ten bulbs', 'n = 10', () => run(10));
A.scenario('Twenty bulbs', 'n = 20', () => run(20));
''',
)], },
384: {"variants": [dict(
name="Draw from a list",
idea="Take a random number out of the remaining ones each time.",
approach=r'''
**Drawing lots.** Each remaining number has the same chance, so all orders are equally likely. Removing from the middle of a list moves the numbers behind it.

* Time: **O(n²)** — for `shuffle`, up to `n` moves per draw; `reset` takes O(n).
* Space: **O(n)** — list and result.
''',
tc="n2", sc="n",
java=r'''
public class ShuffleArray {

    private final int[] original;
    private final Random rnd;

    public ShuffleArray(int[] nums) {
        this(nums, new Random());
    }

    ShuffleArray(int[] nums, Random rnd) {
        original = nums.clone();
        this.rnd = rnd;
    }

    public int[] reset() {
        return original.clone();
    }

    public int[] shuffle() {
        List<Integer> rest = new ArrayList<>();
        for (int x : original) rest.add(x);
        int[] out = new int[original.length];
        for (int i = 0; i < out.length; i++) out[i] = rest.remove(rnd.nextInt(rest.size()));
        return out;
    }
}
''',
trace=r'''
function run(a, D) {
  const R = a.slice(), O = []; A.step('All numbers are still in the list.', A.arr('rest', R)); D.forEach(d => { const x = R[d]; A.step(`Draw one of ${R.length}: index ${d}, the number ${x}.`, A.arr('rest', R, { hl: { [d]: 'cur' } }), A.arr('result', O)); R.splice(d, 1); O.push(x); A.step(`Remove ${x} from the list.`, A.arr('rest', R), A.arr('result', O, { hl: { [O.length - 1]: 'ok' } })); }); A.step('Every order had the same chance.', A.arr('Result', O));
}
A.scenario('Five numbers', 'drawn indices 3, 0, 2, 1, 0', () => run([1, 2, 3, 4, 5], [3, 0, 2, 1, 0]));
''',
)], },
463: {"variants": [dict(
name="Look at all four sides",
idea="Count each side of a land cell that borders on water or the edge.",
approach=r'''
**Direct counting.** For every land cell, test its four neighbours. A side belongs to the perimeter if there is no land behind it.

* Time: **O(m · n)** — four tests per cell.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class IslandPerimeter {

    public int islandPerimeter(int[][] grid) {
        int perimeter = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 0) continue;
                perimeter += water(grid, r - 1, c) + water(grid, r + 1, c) + water(grid, r, c - 1) + water(grid, r, c + 1);
            }
        }
        return perimeter;
    }

    private int water(int[][] grid, int r, int c) {
        return r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] == 0 ? 1 : 0;
    }
}
''',
trace=r'''
function run(G) {
  let p = 0; A.step('Test the four sides of each land cell.', A.grid('grid', G)); G.forEach((q, r) => q.forEach((x, c) => { if (!x) return; const W = [['top', r - 1, c], ['bottom', r + 1, c], ['left', r, c - 1], ['right', r, c + 1]].filter(([, a, b]) => !G[a]?.[b]); p += W.length; A.step(`(${r}, ${c}): ${W.length ? `open at ${W.map(w => w[0]).join(', ')}` : 'land on all sides'}, ${W.length} side${W.length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(W.filter(([, a, b]) => G[a]?.[b] === 0).map(([, a, b]) => [`${a},${b}`, 'alt'])), [`${r},${c}`]: 'cur' } }), A.vars({ perimeter: p })); })); A.step(`Perimeter ${p}.`, A.text('Result', p, 'ok'));
}
A.scenario('Island with seven cells', '4 × 4', () => run([[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]));
''',
)], },
1283: {"variants": [dict(
name="Try one divisor after another",
idea="Begin at 1 and raise the divisor until the sum is small enough.",
approach=r'''
**Linear search.** The sum gets smaller with larger divisors, so the first divisor that fits is the smallest one. Large numbers with a small threshold need many attempts.

* Time: **O(n · M)** — up to `M` divisors, `M` is the largest number.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SmallestDivisor {

    public int smallestDivisor(int[] nums, int threshold) {
        int divisor = 1;
        while (sum(nums, divisor) > threshold) divisor++;
        return divisor;
    }

    private long sum(int[] nums, int divisor) {
        long sum = 0;
        for (int x : nums) sum += (x + divisor - 1) / divisor;
        return sum;
    }
}
''',
trace=r'''
function run(a, t) {
  A.step(`The sum may be at most ${t}.`, A.arr('nums', a)); for (let d = 1; ; d++) { const Q = a.map(x => Math.ceil(x / d)), s = Q.reduce((x, y) => x + y), o = s <= t; A.step(`Divisor ${d}: ${Q.join(' + ')} = ${s}${o ? ', small enough' : ', too large'}.`, A.arr('nums', a), A.arr('rounded up', Q, { hl: Object.fromEntries(Q.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ sum: s, threshold: t })); if (o) { A.step(`Smallest divisor ${d}.`, A.text('Result', d, 'ok')); return; } }
}
A.scenario('Threshold 6', '[1,2,5,9]', () => run([1, 2, 5, 9], 6));
A.scenario('Threshold 4', '[7,3,8]', () => run([7, 3, 8], 4));
''',
)], },
1539: {"variants": [dict(
name="Push the answer up",
idea="Every number that is not larger than k moves the answer by one.",
approach=r'''
**One pass.** Without the array, the answer would be `k`. Each array number up to the current answer occupies a place, so the answer grows by 1. At the first larger number, the search is over.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class KthMissingPositive {

    public int findKthPositive(int[] arr, int k) {
        for (int x : arr) {
            if (x > k) break;
            k++;
        }
        return k;
    }
}
''',
trace=r'''
function run(a, k) {
  A.step(`Without the array, the answer would be ${k}.`, A.arr('arr', a), A.vars({ answer: k })); for (let i = 0; i < a.length; i++) { const o = a[i] <= k; if (o) k++; A.step(o ? `${a[i]} occupies a place: the answer moves to ${k}.` : `${a[i]} is larger than ${k}: it changes nothing any more.`, A.arr('arr', a, { hl: { [i]: o ? 'cur' : 'bad' } }), A.vars({ answer: k })); if (!o) break; } A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Inside of the array', '[2,3,4,7,11], k = 5', () => run([2, 3, 4, 7, 11], 5));
A.scenario('Behind the array', '[1,2,3,4], k = 2', () => run([1, 2, 3, 4], 2));
''',
)], },
1631: {"variants": [dict(
name="Binary search with a flood",
idea="Guess the largest allowed step and test whether the goal can be reached.",
approach=r'''
**Yes or no question.** With a higher limit, more cells can be reached, so the smallest working limit is found by binary search. Each test is a simple search that only takes steps up to the limit.

* Time: **O(m · n · log H)** — `H` is the largest height; each test visits every cell at most once.
* Space: **O(m · n)** — marks and stack.
''',
tc="nlogn", sc="n2",
java=r'''
public class PathWithMinimumEffort {

    public int minimumEffortPath(int[][] heights) {
        int low = 0, high = 1_000_000;
        while (low < high) {
            int limit = (low + high) >>> 1;
            if (reaches(heights, limit)) high = limit;
            else low = limit + 1;
        }
        return low;
    }

    private boolean reaches(int[][] h, int limit) {
        int m = h.length, n = h[0].length;
        boolean[] seen = new boolean[m * n];
        Deque<Integer> stack = new ArrayDeque<>(List.of(0));
        seen[0] = true;
        while (!stack.isEmpty()) {
            int cell = stack.pop();
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r * n + c]) continue;
                if (Math.abs(h[r][c] - h[cell / n][cell % n]) > limit) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return seen[m * n - 1];
    }
}
''',
trace=r'''
function run(H) {
  const m = H.length, n = H[0].length; let l = 0, h = Math.max(...H.flat()) - Math.min(...H.flat()); A.step(`The answer is between 0 and ${h}, the largest difference here.`, A.grid('heights', H), A.vars({ low: l, high: h })); while (l < h) { const k = (l + h) >> 1, S = new Set(['0,0']), Q = [[0, 0]]; while (Q.length) { const [r, c] = Q.pop(); for (const [a, b] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (H[a]?.[b] !== undefined && !S.has(`${a},${b}`) && Math.abs(H[a][b] - H[r][c]) <= k) { S.add(`${a},${b}`); Q.push([a, b]); } } const o = S.has(`${m - 1},${n - 1}`); A.step(`Limit ${k}: ${S.size} cells are reached, the goal is ${o ? '' : 'not '}among them.`, A.grid('heights', H, { hl: Object.fromEntries([...S].map(x => [x, o ? 'ok' : 'bad'])) }), A.vars({ low: l, high: h, limit: k })); if (o) h = k; else l = k + 1; A.step(o ? 'Try a smaller limit.' : 'A larger limit is needed.', A.vars({ low: l, high: h })); } A.step(`Smallest effort ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Effort 2', '3 × 3', () => run([[1, 2, 2], [3, 8, 2], [5, 3, 5]]));
A.scenario('Effort 1', '3 × 3', () => run([[1, 2, 3], [3, 8, 4], [5, 3, 5]]));
''',
)], },
80: {"variants": [dict(
name="Count the values",
idea="Count how often each number was already kept in a map.",
approach=r'''
**Counter per value.** Keep a number only if it was kept fewer than two times. This also works for unsorted arrays, but it needs extra memory that the sorted order makes unnecessary.

* Time: **O(n)** — one map access per number.
* Space: **O(n)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class RemoveDuplicatesII {

    public int removeDuplicates(int[] nums) {
        MyHashMap<Integer, Integer> kept = new MyHashMap<>();
        int size = 0;
        for (int x : nums) {
            if (kept.getOrDefault(x, 0) == 2) continue;
            kept.merge(x, 1, Integer::sum);
            nums[size++] = x;
        }
        return size;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const C = new Map(); let k = 0; A.step('Keep each value at most twice.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const x = a[i], c = C.get(x) || 0, o = c < 2; if (o) { C.set(x, c + 1); a[k++] = x; } A.step(o ? `${x} at ${i}: copy ${c + 1}, write it to ${k - 1}.` : `${x} at ${i}: already kept twice, skip it.`, A.arr('nums', a, { hl: { [i]: o ? 'cur' : 'bad', ...(o ? { [k - 1]: 'ok' } : {}) } }), A.hashTable('kept', C, { hl: x }), A.vars({ size: k })); } A.step(`${k} numbers stay.`, A.arr('nums', a, { range: [0, k - 1] }), A.text('Result', k, 'ok'));
}
A.scenario('Triples', '[1,1,1,2,2,2,3]', () => run([1, 1, 1, 2, 2, 2, 3]));
A.scenario('Nothing to remove', '[1,1,2]', () => run([1, 1, 2]));
''',
)], },
228: {"after": [dict(
name="Jump to the end of each run",
idea="In a run, number and index grow together, which a binary search can use.",
approach=r'''
**Exponential and binary search.** In a run from `start`, `nums[i] - nums[start]` equals `i - start`. This is true up to the end of the run and false afterwards, so the end can be searched in doubling steps. Long runs are skipped quickly; for many short runs, it is not better than one pass.

* Time: **O(r · log n)** — `r` runs; at most O(n), since a run of length `l` needs O(log l) steps.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class SummaryRanges {

    public List<String> summaryRanges(int[] nums) {
        List<String> out = new ArrayList<>();
        int start = 0;
        while (start < nums.length) {
            int step = 1;
            while (inRun(nums, start, start + step)) step *= 2;
            int end = start + step / 2;
            for (; step > 0; step /= 2) if (inRun(nums, start, end + step)) end += step;
            out.add(start == end ? String.valueOf(nums[start]) : nums[start] + "->" + nums[end]);
            start = end + 1;
        }
        return out;
    }

    private boolean inRun(int[] nums, int start, int i) {
        return i < nums.length && (long) nums[i] - nums[start] == i - start;
    }
}
''',
trace=r'''
function run(a) {
  const O = []; let s = 0; A.step('Inside a run, number minus index stays the same.', A.arr('nums', a), A.arr('number - index', a.map((x, i) => x - i))); const I = i => i < a.length && a[i] - a[s] === i - s; while (s < a.length) { let k = 1; const H = {}; while (I(s + k)) { H[s + k] = 'sel'; k *= 2; } if (s + k < a.length) H[s + k] = 'bad'; let e = s + (k >> 1); A.step(`From ${a[s]}: double the step up to ${k}.`, A.arr('nums', a, { hl: { ...H, [s]: 'cur' } }), A.vars({ start: s, step: k })); for (; k > 0; k >>= 1) if (I(e + k)) e += k; O.push(s === e ? `${a[s]}` : `${a[s]}->${a[e]}`); A.step(`The run ends at ${a[e]}: ${O.at(-1)}.`, A.arr('nums', a, { range: [s, e], hl: { [e]: 'ok' } }), A.arr('ranges', O, { noIdx: true })); s = e + 1; } A.step(`${O.length} ranges.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('One long run', '[0,1,2,3,4,5,6,9]', () => run([0, 1, 2, 3, 4, 5, 6, 9]));
A.scenario('Short runs', '[0,2,3,4,6,8,9]', () => run([0, 2, 3, 4, 6, 8, 9]));
''',
)], },
82: {"variants": [dict(
name="Count first",
idea="Count each value, then build a list of those that occur once.",
approach=r'''
**Two passes with a map.** The first pass counts, the second keeps only nodes with count 1. The sorted order is not needed.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class RemoveDuplicatesListII {

    public ListNode deleteDuplicates(ListNode head) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (ListNode node = head; node != null; node = node.next) count.merge(node.val, 1, Integer::sum);
        ListNode dummy = new ListNode(0), tail = dummy;
        for (ListNode node = head; node != null; node = node.next) {
            if (count.get(node.val) > 1) continue;
            tail.next = node;
            tail = node;
        }
        tail.next = null;
        return dummy.next;
    }
}
''',
trace=r'''
function run(L) {
  const C = new Map(), O = []; A.step('First count the values.', A.list('list', L)); L.forEach((x, i) => { C.set(x, (C.get(x) || 0) + 1); A.step(`${x}: ${C.get(x)}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.hashTable('count', C, { hl: x })); }); L.forEach((x, i) => { const o = C.get(x) === 1; if (o) O.push(x); A.step(o ? `${x} occurs once: keep it.` : `${x} occurs ${C.get(x)} times: skip it.`, A.list('list', L, { hl: { [i]: o ? 'ok' : 'bad' } }), A.list('result', O)); }); A.step('Done.', A.list('Result', O));
}
A.scenario('Repeats in the middle', '1→2→3→3→4→4→5', () => run([1, 2, 3, 3, 4, 4, 5]));
A.scenario('Repeats at the start', '1→1→1→2→3', () => run([1, 1, 1, 2, 3]));
''',
)], },
}
