"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
112: {"variants": [dict(
name="Stack with sums",
idea="Walk through the tree without recursion and store the sum for each node.",
approach=r'''
**Iterative.** Two stacks run in parallel: one holds nodes, the other the sum from the root to this node. The order does not matter, since only the leaves are tested. Very deep trees cannot overflow the call stack.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — both stacks, about the height in practice.
''',
tc="n", sc="n",
java=r'''
public class PathSum {

    public boolean hasPathSum(TreeNode root, int targetSum) {
        if (root == null) return false;
        Deque<TreeNode> nodes = new ArrayDeque<>(List.of(root));
        Deque<Integer> sums = new ArrayDeque<>(List.of(root.val));
        while (!nodes.isEmpty()) {
            TreeNode node = nodes.pop();
            int sum = sums.pop();
            if (node.left == null && node.right == null && sum == targetSum) return true;
            for (TreeNode child : new TreeNode[]{node.right, node.left}) {
                if (child == null) continue;
                nodes.push(child);
                sums.push(sum + child.val);
            }
        }
        return false;
    }
}
''',
trace=r'''
function run(V, t) {
  const R = A.mkTree(V), S = [[R, R.val]]; const W = () => A.stack('node: sum', S.map(([x, s]) => `${x.val}: ${s}`)); A.step(`Search a leaf with the sum ${t}.`, A.tree('tree', R), W()); while (S.length) { const [x, s] = S.pop(), leaf = !x.left && !x.right, o = leaf && s === t; for (const c of [x.right, x.left]) if (c) S.push([c, s + c.val]); A.step(leaf ? `Leaf ${x.val} with sum ${s}: ${o ? 'a hit' : 'no hit'}.` : `Node ${x.val} with sum ${s}: push its children.`, A.tree('tree', R, { hl: { [x.id]: o ? 'ok' : leaf ? 'bad' : 'cur' } }), W()); if (o) { A.step('A path exists.', A.text('Result', true, 'ok')); return; } } A.step('No leaf fits.', A.text('Result', false, 'bad'));
}
A.scenario('Path exists', 'sum 22', () => run([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 22));
A.scenario('No path', '[1,2,3], sum 5', () => run([1, 2, 3], 5));
''',
)], },
129: {"variants": [dict(
name="Collect all numbers as text",
idea="Write down the digits of each path and add the numbers at the end.",
approach=r'''
**Direct translation.** Each call extends the text of its path by one digit. At a leaf, the text is a complete number. Every node creates a new text, although a single number would be enough.

* Time: **O(n · h)** — one text of length up to `h` per node.
* Space: **O(n · h)** — the texts of all leaves.
''',
tc="n2", sc="n2",
java=r'''
public class SumRootToLeaf {

    public int sumNumbers(TreeNode root) {
        List<String> numbers = new ArrayList<>();
        collect(root, "", numbers);
        int sum = 0;
        for (String number : numbers) sum += Integer.parseInt(number);
        return sum;
    }

    private void collect(TreeNode node, String before, List<String> numbers) {
        if (node == null) return;
        String text = before + node.val;
        if (node.left == null && node.right == null) numbers.add(text);
        collect(node.left, text, numbers);
        collect(node.right, text, numbers);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), N = []; A.step('Write down the digits on each way.', A.tree('tree', R)); const f = (x, t, P) => { if (!x) return; t += x.val; P = [...P, x.id]; const l = !x.left && !x.right; if (l) N.push(t); A.step(l ? `Leaf ${x.val}: the number ${t} is complete.` : `Node ${x.val}: the text is "${t}".`, A.tree('tree', R, { hl: Object.fromEntries(P.map(i => [i, l ? 'ok' : 'cur'])) }), A.arr('numbers', N, { noIdx: true })); f(x.left, t, P); f(x.right, t, P); }; f(R, '', []); const s = N.reduce((a, b) => a + +b, 0); A.step(`${N.join(' + ')} = ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Three paths', '[4,9,0,5,1]', () => run([4, 9, 0, 5, 1]));
A.scenario('Two paths', '[1,2,3]', () => run([1, 2, 3]));
''',
)], },
502: {"variants": [dict(
name="Search the best project each time",
idea="Go through all projects for every round and take the best affordable one.",
approach=r'''
**Direct greedy search.** The capital only grows, so taking the largest profit now is never wrong. Each round scans all projects again.

* Time: **O(n · k)** — one pass per round.
* Space: **O(n)** — marks for finished projects.
''',
tc="n2", sc="n",
java=r'''
public class IPO {

    public int findMaximizedCapital(int k, int w, int[] profits, int[] capital) {
        boolean[] done = new boolean[profits.length];
        for (int round = 0; round < k; round++) {
            int best = -1;
            for (int i = 0; i < profits.length; i++)
                if (!done[i] && capital[i] <= w && (best < 0 || profits[i] > profits[best])) best = i;
            if (best < 0) break;
            done[best] = true;
            w += profits[best];
        }
        return w;
    }
}
''',
trace=r'''
function run(k, w, P, C) {
  const D = {}; const V = h => [A.arr('capital needed', C, { hl: { ...D, ...h } }), A.arr('profits', P, { hl: { ...D, ...h } }), A.vars({ capital: w })]; A.step(`At most ${k} projects.`, V({})); for (let r = 1; r <= k; r++) { const F = P.map((_, i) => i).filter(i => !D[i] && C[i] <= w); if (!F.length) { A.step(`Round ${r}: nothing is affordable.`, V({})); break; } const b = F.reduce((x, y) => (P[y] > P[x] ? y : x)); A.step(`Round ${r}: ${F.length} project${F.length > 1 ? 's are' : ' is'} affordable, the best profit is ${P[b]}.`, V({ ...Object.fromEntries(F.map(i => [i, 'sel'])), [b]: 'ok' })); w += P[b]; D[b] = 'bad'; A.step(`The capital grows to ${w}.`, V({})); } A.step(`${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Two projects', 'capital 0', () => run(2, 0, [1, 2, 3], [0, 1, 1]));
A.scenario('Larger projects open later', 'capital 1', () => run(3, 1, [2, 5, 3, 10], [0, 3, 1, 6]));
''',
)], },
90: {"variants": [dict(
name="All selections and a set",
idea="Build every subset as bits and drop repeated ones.",
approach=r'''
**Subsets with deduplication.** After sorting, equal subsets look the same, so a hash set recognizes them. The found subsets are sorted at the end, which gives the usual order: shorter ones before their extensions.

* Time: **O(n · 2ⁿ · n)** — all subsets, plus sorting them.
* Space: **O(n · 2ⁿ)** — the set with all subsets.
''',
tc="exp", sc="exp",
java=r'''
public class SubsetsII {

    public List<List<Integer>> subsetsWithDup(int[] nums) {
        int[] a = nums.clone();
        Arrays.sort(a);
        MyHashSet<List<Integer>> seen = new MyHashSet<>();
        List<List<Integer>> out = new ArrayList<>();
        for (int mask = 0; mask < 1 << a.length; mask++) {
            List<Integer> subset = new ArrayList<>();
            for (int i = 0; i < a.length; i++) if ((mask >> i & 1) == 1) subset.add(a[i]);
            if (seen.add(subset)) out.add(subset);
        }
        out.sort((x, y) -> {
            for (int i = 0; i < Math.min(x.size(), y.size()); i++)
                if (!x.get(i).equals(y.get(i))) return x.get(i) - y.get(i);
            return x.size() - y.size();
        });
        return out;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); const n = a.length, O = []; A.step(`Sorted: ${2 ** n} selections.`, A.arr('nums', a)); for (let m = 0; m < 2 ** n; m++) { const I = [...Array(n).keys()].filter(i => (m >> i) & 1), s = `[${I.map(i => a[i])}]`, o = !O.includes(s); if (o) O.push(s); A.step(`${s}: ${o ? 'new' : 'already in the set'}.`, A.arr('nums', a, { hl: Object.fromEntries(I.map(i => [i, o ? 'ok' : 'bad'])) }), A.arr('set', O, { noIdx: true })); } const K = O.map(s => JSON.parse(s)).sort((x, y) => { for (let i = 0; i < Math.min(x.length, y.length); i++) if (x[i] !== y[i]) return x[i] - y[i]; return x.length - y.length; }); A.step('Sort the subsets.', A.arr('Result', K.map(s => `[${s}]`), { noIdx: true }));
}
A.scenario('One repeated number', '[1,2,2]', () => run([1, 2, 2]));
A.scenario('Two repeated numbers', '[1,1,2,2]', () => run([1, 1, 2, 2]));
''',
)], },
47: {"after": [dict(
name="Next permutation",
idea="Begin with the sorted order and step to the next larger one.",
approach=r'''
**No recursion, no marks.** The next permutation raises the last possible place as little as possible and reverses the rest. Equal numbers are handled automatically, because only strictly larger orders follow.

* Time: **O(n · r)** — `r` different orders with a copy each; at most O(n · n!).
* Space: **O(1)** — one array, besides the result.
''',
tc="exp", sc="1",
java=r'''
public class PermutationsII {

    public List<List<Integer>> permuteUnique(int[] nums) {
        int[] a = nums.clone();
        Arrays.sort(a);
        List<List<Integer>> out = new ArrayList<>();
        do {
            List<Integer> copy = new ArrayList<>();
            for (int x : a) copy.add(x);
            out.add(copy);
        } while (next(a));
        return out;
    }

    private boolean next(int[] a) {
        int i = a.length - 2;
        while (i >= 0 && a[i] >= a[i + 1]) i--;
        if (i < 0) return false;
        int j = a.length - 1;
        while (a[j] <= a[i]) j--;
        swap(a, i, j);
        for (int l = i + 1, r = a.length - 1; l < r; l++, r--) swap(a, l, r);
        return true;
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); const O = [[...a]], n = a.length; const F = () => A.arr('found', O.map(o => o.join('')), { noIdx: true }); A.step('Begin with the smallest order.', A.arr('nums', a), F()); for (;;) { let i = n - 2; while (i >= 0 && a[i] >= a[i + 1]) i--; if (i < 0) break; let j = n - 1; while (a[j] <= a[i]) j--; A.step(`${a[i]} at ${i} can be raised: swap it with ${a[j]} and reverse the rest.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: 'sel' } }), F()); [a[i], a[j]] = [a[j], a[i]]; a = [...a.slice(0, i + 1), ...a.slice(i + 1).reverse()]; O.push([...a]); A.step(`Next order: ${a.join(', ')}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, k) => [k, 'ok'])) }), F()); } A.step('All numbers fall: this was the last order.', A.arr('Result', O.map(o => `[${o}]`), { noIdx: true }));
}
A.scenario('One repeated number', '[1,1,2]', () => run([1, 1, 2]));
A.scenario('Two repeated numbers', '[1,2,2,1]', () => run([1, 2, 2, 1]));
''',
)], },
338: {"variants": [dict(
name="Count each number alone",
idea="Delete the lowest set bit until nothing is left.",
approach=r'''
**Kernighan's trick.** `x & (x - 1)` removes the lowest one, so the loop runs once per set bit. Results of smaller numbers are not used.

* Time: **O(n log n)** — up to `log n` ones per number.
* Space: **O(1)** — besides the result.
''',
tc="nlogn", sc="1",
java=r'''
public class CountingBits {

    public int[] countBits(int n) {
        int[] count = new int[n + 1];
        for (int i = 0; i <= n; i++) for (int x = i; x != 0; x &= x - 1) count[i]++;
        return count;
    }
}
''',
trace=r'''
function run(n) {
  const C = [], w = n.toString(2).length; A.step('Remove ones until 0 is left.', A.vars({ n })); for (let i = 0; i <= n; i++) { const S = [i.toString(2).padStart(w, '0')]; let x = i, c = 0; while (x) { x &= x - 1; c++; S.push(x.toString(2).padStart(w, '0')); } C.push(c); A.step(`${i}: ${c} step${c === 1 ? '' : 's'} to 0.`, A.arr('bits', S, { noIdx: true }), A.arr('count', C, { hl: { [i]: 'ok' } })); } A.step('Done.', A.arr('Result', C));
}
A.scenario('Up to eight', 'n = 8', () => run(8));
''',
)], },
778: {"variants": [dict(
name="Try every water level",
idea="Raise the water step by step and test each time whether the goal can be reached.",
approach=r'''
**Repeated search.** At time `t`, all cells with height up to `t` can be used. The first level with a way to the goal is the answer. Each level searches from the beginning.

* Time: **O(n⁴)** — up to `n²` levels with a search over `n²` cells.
* Space: **O(n²)** — marks and stack.
''',
tc="n3", sc="n2",
java=r'''
public class SwimInRisingWater {

    public int swimInWater(int[][] grid) {
        int time = Math.max(grid[0][0], grid[grid.length - 1][grid.length - 1]);
        while (!reaches(grid, time)) time++;
        return time;
    }

    private boolean reaches(int[][] grid, int time) {
        int n = grid.length;
        boolean[] seen = new boolean[n * n];
        Deque<Integer> stack = new ArrayDeque<>(List.of(0));
        seen[0] = true;
        while (!stack.isEmpty()) {
            int cell = stack.pop();
            if (cell == n * n - 1) return true;
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == n || c == n || grid[r][c] > time || seen[r * n + c]) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return false;
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length; let t = Math.max(G[0][0], G[n - 1][n - 1]); A.step(`Start and goal need at least the level ${t}.`, A.grid('grid', G)); for (; ; t++) { const S = new Set(['0,0']), Q = [[0, 0]]; while (Q.length) { const [r, c] = Q.pop(); for (const [a, b] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (G[a]?.[b] <= t && !S.has(`${a},${b}`)) { S.add(`${a},${b}`); Q.push([a, b]); } } const o = S.has(`${n - 1},${n - 1}`); A.step(`Level ${t}: ${S.size} cell${S.size > 1 ? 's' : ''} reached, ${o ? 'the goal is among them' : 'the goal is not'}.`, A.grid('grid', G, { hl: Object.fromEntries([...S].map(k => [k, o ? 'ok' : 'sel'])) }), A.vars({ level: t })); if (o) { A.step(`${t}.`, A.text('Result', t, 'ok')); return; } }
}
A.scenario('Three rows', '3 × 3 grid', () => run([[0, 3, 5], [1, 8, 7], [2, 6, 4]]));
A.scenario('Four rows', '4 × 4 grid', () => run([[3, 0, 9, 1], [4, 13, 2, 8], [5, 6, 14, 15], [7, 12, 11, 10]]));
''',
), dict(
name="Join cells as the water rises",
idea="Each time step floods exactly one cell; union-find joins it with wet neighbours.",
approach=r'''
**Union-find.** All heights from 0 to `n² - 1` occur once, so the cell for each time is known. After flooding a cell, join it with its wet neighbours. As soon as start and goal are in one group, the time is found.

* Time: **O(n² · α(n))** — four joins per cell; `α` is practically constant.
* Space: **O(n²)** — positions and parents.
''',
tc="n2", sc="n2",
java=r'''
public class SwimInRisingWater {

    public int swimInWater(int[][] grid) {
        int n = grid.length;
        int[] cellAt = new int[n * n], parent = new int[n * n];
        for (int i = 0; i < n * n; i++) {
            cellAt[grid[i / n][i % n]] = i;
            parent[i] = i;
        }
        for (int time = 0; time < n * n; time++) {
            int r = cellAt[time] / n, c = cellAt[time] % n;
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int a = r + d[0], b = c + d[1];
                if (a < 0 || b < 0 || a == n || b == n || grid[a][b] > time) continue;
                parent[find(parent, a * n + b)] = find(parent, r * n + c);
            }
            if (find(parent, 0) == find(parent, n * n - 1)) return time;
        }
        return -1;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length, P = [...Array(n * n).keys()], f = x => (P[x] === x ? x : f(P[x])), at = []; G.forEach((q, r) => q.forEach((x, c) => (at[x] = [r, c]))); A.step('The water rises by one per step.', A.grid('grid', G)); for (let t = 0; t < n * n; t++) { const [r, c] = at[t]; let j = 0; for (const [a, b] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (G[a]?.[b] <= t) { P[f(a * n + b)] = f(r * n + c); j++; } const H = {}; for (let u = 0; u <= t; u++) { const [a, b] = at[u], k = f(a * n + b); H[`${a},${b}`] = k === f(0) && G[0][0] <= t ? 'ok' : k === f(n * n - 1) ? 'alt' : 'sel'; } const o = f(0) === f(n * n - 1); H[`${r},${c}`] = 'cur'; A.step(`Time ${t}: cell (${r}, ${c}) is flooded${j ? ` and joined with ${j} neighbour${j > 1 ? 's' : ''}` : ''}.`, A.grid('grid', G, { hl: H })); if (o) { A.step(`Start and goal are connected at time ${t}.`, A.text('Result', t, 'ok')); return; } }
}
A.scenario('Three rows', '3 × 3 grid', () => run([[0, 3, 5], [1, 8, 4], [2, 6, 7]]));
A.scenario('Four rows', '4 × 4 grid', () => run([[3, 0, 9, 1], [4, 13, 2, 8], [5, 6, 12, 14], [15, 7, 10, 11]]));
''',
)], },
763: {"variants": [dict(
name="Merge the areas of the letters",
idea="Each letter covers an area; overlapping areas belong together.",
approach=r'''
**Intervals.** For every letter, take the area from its first to its last occurrence. This is "Merge Intervals": sort by start and join overlapping areas. There are at most 26 of them.

* Time: **O(26 · n)** — a search per letter; sorting 26 areas costs nothing in comparison.
* Space: **O(1)** — at most 26 areas.
''',
tc="nlogn", sc="1",
java=r'''
public class PartitionLabels {

    public List<Integer> partitionLabels(String s) {
        List<int[]> areas = new ArrayList<>();
        for (char c = 'a'; c <= 'z'; c++) if (s.indexOf(c) >= 0) areas.add(new int[]{s.indexOf(c), s.lastIndexOf(c)});
        areas.sort(Comparator.comparingInt(a -> a[0]));
        List<Integer> sizes = new ArrayList<>();
        int start = 0, end = areas.getFirst()[1];
        for (int[] area : areas) {
            if (area[0] > end) {
                sizes.add(end - start + 1);
                start = area[0];
            }
            end = Math.max(end, area[1]);
        }
        sizes.add(end - start + 1);
        return sizes;
    }
}
''',
trace=r'''
function run(s) {
  const L = [...new Set(s)].map(c => [c, s.indexOf(c), s.lastIndexOf(c)]).sort((a, b) => a[1] - b[1]), N = L.map(a => `${a[0]}: ${a[1]}–${a[2]}`), O = []; A.step('Find the area of each letter.', A.chars('s', s), A.arr('areas', N)); let b = 0, e = L[0][2]; L.forEach(([c, f, l], i) => { const n = f > e; if (n) { O.push(e - b + 1); b = f; } e = Math.max(e, l); A.step(n ? `${c} begins after ${b - 1}: the last part had ${O.at(-1)} letters.` : `${c} lies in the current part, which now reaches ${e}.`, A.chars('s', s, { range: [b, e] }), A.arr('areas', N, { hl: { [i]: n ? 'alt' : 'ok' } }), A.arr('sizes', O, { noIdx: true })); }); O.push(e - b + 1); A.step(`The last part has ${O.at(-1)} letters.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three parts', '"ababcbacadefegdehijhklij"', () => run('ababcbacadefegdehijhklij'));
A.scenario('One part', '"eccbbbbdec"', () => run('eccbbbbdec'));
''',
)], },
225: {"variants": [dict(
name="Two queues",
idea="Move all but the last element to a second queue when removing.",
approach=r'''
**Expensive removal.** `push` simply appends and remembers the top. For `pop`, the last element must become the first: move all others to the helper queue, the last one moved becomes the new top, and both queues change roles.

* Time: **O(n)** — for `pop`; the other methods take O(1).
* Space: **O(n)** — both queues.
''',
tc="n", sc="n",
java=r'''
public class MyStack {

    private Queue<Integer> queue = new ArrayDeque<>(), helper = new ArrayDeque<>();
    private int top;

    public void push(int x) {
        queue.add(x);
        top = x;
    }

    public int pop() {
        while (queue.size() > 1) {
            top = queue.remove();
            helper.add(top);
        }
        int last = queue.remove();
        Queue<Integer> t = queue;
        queue = helper;
        helper = t;
        return last;
    }

    public int top() {
        return top;
    }

    public boolean empty() {
        return queue.isEmpty();
    }
}
''',
trace=r'''
function run(O) {
  let Q = [], H = [], t = '–'; const V = h => [A.arr('queue, front first', Q, { noIdx: true, hl: h }), A.arr('helper', H, { noIdx: true }), A.vars({ top: t })]; A.step('push only appends.', V({})); for (const [o, x] of O) { if (o === 'push') { Q.push(x); t = x; A.step(`push ${x}.`, V({ [Q.length - 1]: 'ok' })); } else if (o === 'pop') { const n = Q.length - 1; while (Q.length > 1) { t = Q.shift(); H.push(t); } if (n) A.step(`pop: move ${n} element${n > 1 ? 's' : ''} to the helper.`, V({ 0: 'cur' })); const l = Q.shift(); [Q, H] = [H, Q]; if (!Q.length) t = '–'; A.step(`pop: return ${l}; both queues change roles.`, V({})); } else A.step(`top: ${t}.`, V({ [Q.length - 1]: 'cur' })); }
}
A.scenario('Push and pop', 'push 1, 2, 3 · pop · top · push 4 · pop · pop', () => run([['push', 1], ['push', 2], ['push', 3], ['pop'], ['top'], ['push', 4], ['pop'], ['pop']]));
''',
)], },
1493: {"variants": [dict(
name="Ones on both sides",
idea="Store the length of the run ending before and starting behind each index.",
approach=r'''
**Delete each number once.** If index `i` is deleted, the run ending at `i - 1` joins the run starting at `i + 1`. Both lengths come from one pass in each direction. This also covers an array of ones only, since one number must always be deleted.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
''',
tc="n", sc="n",
java=r'''
public class LongestSubarrayAfterDeleting {

    public int longestSubarray(int[] nums) {
        int n = nums.length, best = 0;
        int[] before = new int[n + 1], behind = new int[n + 1];
        for (int i = 0; i < n; i++) before[i + 1] = nums[i] == 1 ? before[i] + 1 : 0;
        for (int i = n - 1; i >= 0; i--) behind[i] = nums[i] == 1 ? behind[i + 1] + 1 : 0;
        for (int i = 0; i < n; i++) best = Math.max(best, before[i] + behind[i + 1]);
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, L = [0], R = new Array(n + 1).fill(0); a.forEach((x, i) => (L[i + 1] = x ? L[i] + 1 : 0)); for (let i = n - 1; i >= 0; i--) R[i] = a[i] ? R[i + 1] + 1 : 0; let b = 0; A.step('Count the ones in a row from the left.', A.arr('nums', a), A.arr('before each index', L.slice(0, n))); A.step('Count the ones in a row from the right.', A.arr('nums', a), A.arr('behind each index', R.slice(1))); for (let i = 0; i < n; i++) { const s = L[i] + R[i + 1], m = s > b; b = Math.max(b, s); A.step(`Delete index ${i}: ${L[i]} + ${R[i + 1]} = ${s}${m ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(L[i]).keys()].map(k => [i - 1 - k, m ? 'ok' : 'sel'])), ...Object.fromEntries([...Array(R[i + 1]).keys()].map(k => [i + 1 + k, m ? 'ok' : 'sel'])), [i]: 'bad' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs join', '[0,1,1,1,0,1,1,0,1]', () => run([0, 1, 1, 1, 0, 1, 1, 0, 1]));
A.scenario('Only ones', '[1,1,1]', () => run([1, 1, 1]));
''',
)], },
933: {"variants": [dict(
name="List and binary search",
idea="Store all times and search the first one that still counts.",
approach=r'''
**Nothing is deleted.** The times arrive in ascending order, so the list is sorted. Search the first time that is at least `t - 3000`; all from there on count. The list grows with every call.

* Time: **O(log n)** — one binary search per call.
* Space: **O(n)** — all calls so far.
''',
tc="logn", sc="n",
java=r'''
public class RecentCounter {

    private final List<Integer> times = new ArrayList<>();

    public int ping(int t) {
        times.add(t);
        int i = Collections.binarySearch(times, t - 3000);
        return times.size() - (i < 0 ? -i - 1 : i);
    }
}
''',
trace=r'''
function run(P) {
  const T = []; A.step('A call counts for 3000 milliseconds.', A.arr('times', T)); for (const t of P) { T.push(t); const i = T.findIndex(x => x >= t - 3000); A.step(`ping ${t}: append it.`, A.arr('times', T, { hl: { [T.length - 1]: 'cur' } })); A.step(`The first time from ${t - 3000} on is at ${i}: ${T.length - i} call${T.length - i > 1 ? 's' : ''}.`, A.arr('times', T, { range: [i, T.length - 1], hl: { [i]: 'ok' } }), A.text('Returned', T.length - i, 'ok')); }
}
A.scenario('Four calls', '1, 100, 3001, 3002', () => run([1, 100, 3001, 3002]));
A.scenario('Long pause', '10, 20, 9000', () => run([10, 20, 9000]));
''',
)], },
662: {"after": [dict(
name="First position of each level",
idea="A depth-first search compares each node with the leftmost node of its level.",
approach=r'''
**Recursion with positions.** Children of position `p` get `2p` and `2p + 1`. The left child is visited first, so the first node seen on a level is its leftmost one. Subtracting this first position on each level keeps the numbers small.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — recursion depth and one entry per level; up to `n` for a chain.
''',
tc="n", sc="n",
java=r'''
public class MaximumWidth {

    private List<Long> first;
    private long widest;

    public int widthOfBinaryTree(TreeNode root) {
        first = new ArrayList<>();
        widest = 0;
        visit(root, 0, 0);
        return (int) widest;
    }

    private void visit(TreeNode node, int depth, long position) {
        if (node == null) return;
        if (depth == first.size()) first.add(position);
        long offset = position - first.get(depth);
        widest = Math.max(widest, offset + 1);
        visit(node.left, depth + 1, 2 * position);
        visit(node.right, depth + 1, 2 * position + 1);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), F = [], D = {}; let w = 0; A.step('The root has position 0.', A.tree('tree', R)); const f = (x, d, p) => { if (!x) return; const n = d === F.length; if (n) F.push(p); const c = p - F[d] + 1, m = c > w; w = Math.max(w, c); D[x.id] = 'sel'; A.step(`${x.val}: level ${d}, position ${p}${n ? ', the leftmost here' : `, width ${c}`}${m && !n ? '. A new maximum' : ''}.`, A.tree('tree', R, { hl: { ...D, [x.id]: m ? 'ok' : 'cur' } }), A.arr('first position by level', F), A.vars({ widest: w })); f(x.left, d + 1, 2 * p); f(x.right, d + 1, 2 * p + 1); }; f(R, 0, 0); A.step(`Width ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Gaps count', '[1,3,2,5,null,null,9,6,null,7]', () => run([1, 3, 2, 5, null, null, 9, 6, null, 7]));
''',
)], },
852: {"variants": [dict(
name="Walk up the mountain",
idea="Go right until the next number is smaller.",
approach=r'''
**Linear search.** The first number with a smaller successor is the top.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PeakIndexInMountain {

    public int peakIndexInMountainArray(int[] arr) {
        int i = 0;
        while (arr[i] < arr[i + 1]) i++;
        return i;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Walk up as long as it rises.', A.arr('arr', a)); let i = 0; while (a[i] < a[i + 1]) { A.step(`${a[i]} to ${a[i + 1]}: still rising.`, A.arr('arr', a, { hl: { [i]: 'sel', [i + 1]: 'cur' } })); i++; } A.step(`${a[i + 1]} is smaller than ${a[i]}: the top is at ${i}.`, A.arr('arr', a, { hl: { [i]: 'ok', [i + 1]: 'bad' } })); A.step(`Index ${i}.`, A.text('Result', i, 'ok'));
}
A.scenario('Long way up', '[1,3,5,7,9,4,2]', () => run([1, 3, 5, 7, 9, 4, 2]));
A.scenario('Short way up', '[0,2,1,0]', () => run([0, 2, 1, 0]));
''',
)], },
60: {"variants": [dict(
name="Step from one order to the next",
idea="Begin with the sorted digits and go to the next permutation k - 1 times.",
approach=r'''
**Counting through.** Every step produces the next larger order. For large `k`, almost all `n!` orders are built, although only the last one is needed.

* Time: **O(n · k)** — with `k` up to `n!`.
* Space: **O(n)** — the digits.
''',
tc="exp", sc="n",
java=r'''
public class PermutationSequence {

    public String getPermutation(int n, int k) {
        char[] digits = "123456789".substring(0, n).toCharArray();
        for (int step = 1; step < k; step++) next(digits);
        return new String(digits);
    }

    private void next(char[] a) {
        int i = a.length - 2;
        while (a[i] > a[i + 1]) i--;
        int j = a.length - 1;
        while (a[j] < a[i]) j--;
        swap(a, i, j);
        for (int l = i + 1, r = a.length - 1; l < r; l++, r--) swap(a, l, r);
    }

    private void swap(char[] a, int i, int j) {
        char t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
''',
trace=r'''
function run(n, k) {
  let a = [...'123456789'.slice(0, n)]; A.step(`Order 1 of ${[...Array(n).keys()].reduce((x, y) => x * (y + 1), 1)}.`, A.chars('digits', a), A.vars({ order: 1, k })); for (let s = 2; s <= k; s++) { let i = n - 2; while (a[i] > a[i + 1]) i--; let j = n - 1; while (a[j] < a[i]) j--; const x = a[i], y = a[j]; [a[i], a[j]] = [a[j], a[i]]; a = [...a.slice(0, i + 1), ...a.slice(i + 1).reverse()]; A.step(`Order ${s}: ${y} replaces ${x} at place ${i}, the rest is as small as possible.`, A.chars('digits', a, { hl: { [i]: 'cur' } }), A.vars({ order: s, k })); } A.step(`${a.join('')}.`, A.text('Result', a.join(''), 'ok'));
}
A.scenario('Four digits', 'n = 4, k = 9', () => run(4, 9));
A.scenario('Last order', 'n = 3, k = 6', () => run(3, 6));
''',
)], },
65: {"after": [dict(
name="State machine",
idea="A table says which state follows for each kind of character.",
approach=r'''
**Automaton.** The states describe what has been read: nothing, a sign, digits, a point with or without digits before, digits behind the point, `e`, a sign behind `e`, digits behind `e`. A missing transition means an invalid text. At the end, the state must be one where a number may stop.

* Time: **O(n)** — one lookup per character.
* Space: **O(1)** — a table with 8 rows.
''',
tc="n", sc="1",
java=r'''
public class ValidNumber {

    private static final int[][] NEXT = {
            {1, 2, 3, -1},
            {-1, 2, 3, -1},
            {-1, 2, 4, 5},
            {-1, 4, -1, -1},
            {-1, 4, -1, 5},
            {6, 7, -1, -1},
            {-1, 7, -1, -1},
            {-1, 7, -1, -1}};

    public boolean isNumber(String s) {
        int state = 0;
        for (char c : s.toCharArray()) {
            int kind;
            if (c == '+' || c == '-') kind = 0;
            else if (c >= '0' && c <= '9') kind = 1;
            else if (c == '.') kind = 2;
            else if (c == 'e' || c == 'E') kind = 3;
            else return false;
            state = NEXT[state][kind];
            if (state < 0) return false;
        }
        return state == 2 || state == 4 || state == 7;
    }
}
''',
trace=r'''
function run(s) {
  const N = [[1, 2, 3, -1], [-1, 2, 3, -1], [-1, 2, 4, 5], [-1, 4, -1, -1], [-1, 4, -1, 5], [6, 7, -1, -1], [-1, 7, -1, -1], [-1, 7, -1, -1]], W = ['start', 'sign', 'digits', 'point without digits', 'decimal', 'e', 'sign behind e', 'exponent'], G = [['', 'sign', 'digit', 'point', 'e'], ...N.map((r, i) => [W[i], ...r.map(x => (x < 0 ? '–' : W[x]))])]; let t = 0; A.step('Begin in the state start.', A.chars('s', s), A.grid('next state', G)); for (let i = 0; i < s.length; i++) { const c = s[i], k = '+-'.includes(c) ? 0 : c >= '0' && c <= '9' ? 1 : c === '.' ? 2 : 'eE'.includes(c) ? 3 : 4, n = k > 3 ? -1 : N[t][k]; A.step(n < 0 ? `${c} is not allowed after "${W[t]}".` : `${c}: from "${W[t]}" to "${W[n]}".`, A.chars('s', s, { hl: { [i]: n < 0 ? 'bad' : 'cur' } }), A.grid('next state', G, { hl: k > 3 ? {} : { [`${t + 1},${k + 1}`]: n < 0 ? 'bad' : 'ok' } })); if (n < 0) { A.step('Not a number.', A.text('Result', false, 'bad')); return; } t = n; } const o = [2, 4, 7].includes(t); A.step(`The text ends in "${W[t]}": ${o ? 'allowed' : 'not allowed'}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Valid', '-12.5e+3', () => run('-12.5e+3'));
A.scenario('Point behind e', '99e2.5', () => run('99e2.5'));
A.scenario('Exponent is missing', '1e', () => run('1e'));
''',
)], },
81: {"variants": [dict(
name="Linear search",
idea="Look at every number.",
approach=r'''
**One pass.** With many equal numbers, even the binary search needs linear time in the worst case, so this simple search is not worse there.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SearchRotatedArrayII {

    public boolean search(int[] nums, int target) {
        for (int x : nums) if (x == target) return true;
        return false;
    }
}
''',
trace=r'''
function run(a, t) {
  A.step(`Search ${t}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const o = a[i] === t; A.step(o ? `${t} found at ${i}.` : `${a[i]} is not ${t}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step('Present.', A.text('Result', true, 'ok')); return; } } A.step('Absent.', A.text('Result', false, 'bad'));
}
A.scenario('Present', '[1,0,1,1,1], target 0', () => run([1, 0, 1, 1, 1], 0));
A.scenario('Absent', '[2,5,6,0,0,1,2], target 3', () => run([2, 5, 6, 0, 0, 1, 2], 3));
''',
)], },
99: {"variants": [dict(
name="Sort the values",
idea="Collect all nodes in order and write the sorted values back.",
approach=r'''
**Two lists.** An in-order walk of a correct search tree returns sorted values. So sort the collected values and assign them to the nodes in the same order. Only two nodes really change.

* Time: **O(n log n)** — sorting; the walk takes O(n).
* Space: **O(n)** — nodes and values.
''',
tc="nlogn", sc="n",
java=r'''
public class RecoverBST {

    public void recoverTree(TreeNode root) {
        List<TreeNode> nodes = new ArrayList<>();
        collect(root, nodes);
        int[] values = nodes.stream().mapToInt(node -> node.val).sorted().toArray();
        for (int i = 0; i < values.length; i++) nodes.get(i).val = values[i];
    }

    private void collect(TreeNode node, List<TreeNode> nodes) {
        if (node == null) return;
        collect(node.left, nodes);
        nodes.add(node);
        collect(node.right, nodes);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), N = []; A.step('Two values are at the wrong place.', A.tree('tree', R)); const f = x => { if (!x) return; f(x.left); N.push(x); A.step(`Collect ${x.val}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.arr('values in order', N.map(n => n.val))); f(x.right); }; f(R); const S = N.map(n => n.val).sort((a, b) => a - b), D = N.map((_, i) => i).filter(i => N[i].val !== S[i]); A.step('Sort the values.', A.arr('values in order', N.map(n => n.val), { hl: Object.fromEntries(D.map(i => [i, 'bad'])) }), A.arr('sorted', S, { hl: Object.fromEntries(D.map(i => [i, 'ok'])) })); N.forEach((n, i) => (n.val = S[i])); A.step('Write them back.', A.tree('Result', R, { hl: Object.fromEntries(D.map(i => [N[i].id, 'ok'])) }));
}
A.scenario('Far apart', '[3,1,4,null,null,2]', () => run([3, 1, 4, null, null, 2]));
A.scenario('Parent and grandchild', '[1,3,null,null,2]', () => run([1, 3, null, null, 2]));
''',
)], },
116: {"variants": [dict(
name="Queue by levels",
idea="Link each node to its successor in the queue as long as the level continues.",
approach=r'''
**Breadth-first search.** The size of the queue at the beginning of a level tells how many nodes belong to it. The last node of the level keeps `null`. This works for every tree, not only for perfect ones.

* Time: **O(n)** — each node enters the queue once.
* Space: **O(n)** — the last level holds half of the nodes.
''',
tc="n", sc="n",
java=r'''
public class PopulatingNextRightPerfect {

    public static class Node {
        public int val;
        public Node left, right, next;

        public Node(int val, Node left, Node right) {
            this.val = val;
            this.left = left;
            this.right = right;
        }
    }

    public Node connect(Node root) {
        if (root == null) return null;
        Deque<Node> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            for (int left = queue.size(); left > 0; left--) {
                Node node = queue.poll();
                if (left > 1) node.next = queue.peek();
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return root;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = {}; let Q = [R], d = 0; const W = h => [A.tree('tree', R, { hl: h }), A.arr('queue', Q.map(x => x.val), { noIdx: true }), A.map('next', L)]; A.step('The root is alone on its level.', W({})); while (Q.length) { let n = Q.length; d++; for (; n > 0; n--) { const x = Q.shift(); L[x.val] = n > 1 ? Q[0].val : 'null'; const h = { [x.id]: 'cur', ...(n > 1 ? { [Q[0].id]: 'ok' } : {}) }; if (x.left) Q.push(x.left); if (x.right) Q.push(x.right); A.step(n > 1 ? `${x.val} points to ${L[x.val]}.` : `${x.val} is the last one on level ${d}: null.`, W(h)); } } A.step('All levels are linked.', A.map('Result', L));
}
A.scenario('Perfect tree', '[1,2,3,4,5,6,7]', () => run([1, 2, 3, 4, 5, 6, 7]));
''',
)], },
166: {"variants": [dict(
name="Search repeated remainders in a list",
idea="Store all remainders in order and compare each new one with them.",
approach=r'''
**Without a map.** The division repeats as soon as a remainder occurs again. The index of the first occurrence is the place of the opening bracket. The search in the list takes longer with every digit.

* Time: **O(d²)** — `d` digits before the repetition, up to the size of the denominator.
* Space: **O(d)** — remainders and digits.
''',
tc="n2", sc="n",
java=r'''
public class FractionToDecimal {

    public String fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        long a = Math.abs((long) numerator), b = Math.abs((long) denominator);
        String whole = (numerator < 0 != denominator < 0 ? "-" : "") + a / b;
        List<Long> remainders = new ArrayList<>();
        StringBuilder digits = new StringBuilder();
        long rest = a % b;
        while (rest != 0 && !remainders.contains(rest)) {
            remainders.add(rest);
            digits.append(10 * rest / b);
            rest = 10 * rest % b;
        }
        if (rest != 0) digits.insert(remainders.indexOf(rest), '(').append(')');
        return digits.isEmpty() ? whole : whole + "." + digits;
    }
}
''',
trace=r'''
function run(n, d) {
  const a = Math.abs(n), b = Math.abs(d), w = (n < 0 !== d < 0 && n ? '-' : '') + Math.floor(a / b), R = [], D = []; let r = a % b; A.step(`${a} / ${b} = ${Math.floor(a / b)}, remainder ${r}.`, A.text('whole part', w)); while (r && !R.includes(r)) { R.push(r); const q = Math.floor(10 * r / b); D.push(q); A.step(`${10 * r} / ${b} = ${q}, remainder ${10 * r % b}.`, A.arr('remainders', R, { hl: { [R.length - 1]: 'cur' } }), A.arr('digits', D, { hl: { [D.length - 1]: 'ok' } })); r = 10 * r % b; } let t = D.join(''); if (r) { const i = R.indexOf(r); A.step(`Remainder ${r} is already at ${i}: the digits from there on repeat.`, A.arr('remainders', R, { hl: { [i]: 'bad' } }), A.arr('digits', D, { range: [i, D.length - 1] })); t = `${t.slice(0, i)}(${t.slice(i)})`; } else A.step('The remainder is 0: the division is finished.', A.arr('digits', D)); A.step('Done.', A.text('Result', t ? `${w}.${t}` : w, 'ok'));
}
A.scenario('Repeating end', '1 / 6', () => run(1, 6));
A.scenario('Everything repeats', '4 / 333', () => run(4, 333));
A.scenario('Finite', '-50 / 8', () => run(-50, 8));
''',
)], },
237: {"variants": [dict(
name="Move all following values",
idea="Shift every later value one node forward and cut off the last node.",
approach=r'''
**Like in an array.** The node before is unknown, so the node itself must take over the next value. Repeating this up to the end is correct, but unnecessary: after the first copy, the next node could simply be skipped.

* Time: **O(n)** — all nodes behind the given one.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DeleteNode {

    public void deleteNode(ListNode node) {
        while (true) {
            node.val = node.next.val;
            if (node.next.next == null) break;
            node = node.next;
        }
        node.next = null;
    }
}
''',
trace=r'''
function run(L, k) {
  L = L.slice(); A.step(`Delete ${L[k]}; the node before it is unknown.`, A.list('list', L, { hl: { [k]: 'bad' } })); let i = k; for (; i + 1 < L.length; i++) { L[i] = L[i + 1]; A.step(`Copy ${L[i]} one node forward.`, A.list('list', L, { hl: { [i]: 'ok', [i + 1]: 'cur' } })); } A.step('Cut off the last node.', A.list('list', L, { hl: { [i]: 'bad' } })); L.pop(); A.step('Done.', A.list('Result', L));
}
A.scenario('Near the front', 'delete 5', () => run([4, 5, 1, 9], 1));
A.scenario('Before the end', 'delete 1', () => run([4, 5, 1, 9], 2));
''',
)], },
}
