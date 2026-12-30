PROBLEMS = [
P(num=1108, slug="defanging-an-ip-address", title="Defanging an IP Address", diff="Easy", topic="Strings", cls="DefangIpAddress",
idea="Copy all characters and write [.] for each dot.",
vname="Copy with replacement",
variants=[dict(
name="Library replace",
idea="Let String.replace do the work.",
approach=r'''
**One call.** `replace` works with plain text; `replaceAll` would treat the dot as a regular expression.

* Time: **O(n)** — one pass inside the library.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class DefangIpAddress {

    public String defangIPaddr(String address) {
        return address.replace(".", "[.]");
    }
}
''',
trace=r'''
function run(s) {
  const p = s.split('.'); A.step('Find all dots.', A.chars('address', s, { hl: Object.fromEntries([...s].map((c, i) => [i, c === '.' ? 'cur' : ''])) })); A.step('The parts between them stay unchanged.', A.arr('parts', p, { noIdx: true })); let o = p[0]; for (let i = 1; i < p.length; i++) { o += '[.]' + p[i]; A.step(`Join with [.]: "${o}".`, A.arr('parts', p, { noIdx: true, hl: { [i]: 'ok' } }), A.chars('result', o)); } A.step('Done.', A.text('Result', o, 'ok'));
}
A.scenario('Short address', '"1.1.1.1"', () => run('1.1.1.1'));
''',
)],
spec=r'''
Return the IP address with every `.` replaced by `[.]`.

**Example**
```
"1.1.1.1" → "1[.]1[.]1[.]1"
```

**Constraints**
* a valid IPv4 address
''',
approach=r'''
**One pass.** Append each character to a builder; a dot is appended together with its brackets.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class DefangIpAddress {

    public String defangIPaddr(String address) {
        StringBuilder out = new StringBuilder();
        for (char c : address.toCharArray()) {
            if (c == '.') out.append("[.]");
            else out.append(c);
        }
        return out.toString();
    }
}
''',
test=r'''
class DefangIpAddressTest {

    private final DefangIpAddress solution = new DefangIpAddress();

    @Test
    void examples() {
        assertEquals("1[.]1[.]1[.]1", solution.defangIPaddr("1.1.1.1"));
        assertEquals("255[.]100[.]50[.]0", solution.defangIPaddr("255.100.50.0"));
    }
}
''',
trace=r'''
function run(s) {
  let o = ''; A.step('Copy character by character.', A.chars('address', s)); [...s].forEach((c, i) => { o += c === '.' ? '[.]' : c; A.step(c === '.' ? 'A dot becomes [.].' : `Copy ${c}.`, A.chars('address', s, { hl: { [i]: c === '.' ? 'ok' : 'cur' } }), A.chars('result', o)); }); A.step('Done.', A.text('Result', o, 'ok'));
}
A.scenario('Short address', '"1.1.1.1"', () => run('1.1.1.1'));
A.scenario('Longer numbers', '"10.0.25.7"', () => run('10.0.25.7'));
'''),

P(num=2096, slug="step-by-step-directions-from-a-binary-tree-node-to-another", title="Step-By-Step Directions From a Binary Tree Node to Another", diff="Medium", topic="Binary Tree DFS", cls="TreeDirections",
idea="Find the ways from the root to both nodes, drop their common part, and go up for the rest of the first.",
vname="Cut the common beginning", helpers=["TreeNode"],
variants=[dict(
name="Search with parent links",
idea="Store each node's parent and run a breadth-first search in all three directions.",
approach=r'''
**Tree as a graph.** From the start node one can move to the left child, the right child, or the parent. The search remembers for every reached node the previous one and the letter, and the way is read backwards.

* Time: **O(n)** — one pass for the parents, one search.
* Space: **O(n)** — parents, marks and queue.
''',
tc="n", sc="n",
java=r'''
public class TreeDirections {

    public String getDirections(TreeNode root, int startValue, int destValue) {
        MyHashMap<TreeNode, TreeNode> parent = new MyHashMap<>();
        TreeNode start = link(root, null, parent, startValue);
        MyHashMap<TreeNode, TreeNode> from = new MyHashMap<>();
        MyHashMap<TreeNode, Character> letter = new MyHashMap<>();
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(start));
        from.put(start, start);
        while (true) {
            TreeNode n = queue.poll();
            if (n.val == destValue) {
                StringBuilder way = new StringBuilder();
                for (; n != start; n = from.get(n)) way.append(letter.get(n));
                return way.reverse().toString();
            }
            TreeNode[] next = {n.left, n.right, parent.get(n)};
            for (int i = 0; i < 3; i++) {
                if (next[i] == null || from.containsKey(next[i])) continue;
                from.put(next[i], n);
                letter.put(next[i], "LRU".charAt(i));
                queue.add(next[i]);
            }
        }
    }

    private TreeNode link(TreeNode node, TreeNode up, MyHashMap<TreeNode, TreeNode> parent, int value) {
        if (node == null) return null;
        parent.put(node, up);
        TreeNode l = link(node.left, node, parent, value), r = link(node.right, node, parent, value);
        return node.val == value ? node : l != null ? l : r;
    }
}
''',
trace=r'''
function run(v, s, d) {
  const r = A.mkTree(v), P = {}; let S; (function f(n, p) { if (!n) return; P[n.id] = p; if (n.val === s) S = n; f(n.left, n); f(n.right, n); })(r, null); const W = { [S.id]: '' }; let Q = [S]; const hl = { [S.id]: 'cur' }; A.step(`Search from ${s} in all directions, also upwards.`, A.tree('tree', r, { hl })); while (Q.length) { const N = []; for (const n of Q) for (const [m, c] of [[n.left, 'L'], [n.right, 'R'], [P[n.id], 'U']]) if (m && W[m.id] === undefined) { W[m.id] = W[n.id] + c; N.push(m); } Object.keys(hl).forEach(k => (hl[k] = 'sel')); N.forEach(n => (hl[n.id] = n.val === d ? 'ok' : 'cur')); if (!N.length) break; A.step(`Next nodes: ${N.map(n => `${n.val} by "${W[n.id]}"`).join(', ')}.`, A.tree('tree', r, { hl })); const e = N.find(n => n.val === d); if (e) { A.step(`${d} is reached.`, A.text('Result', W[e.id], 'ok')); return; } Q = N; }
}
A.scenario('Different sides', 'from 3 to 6', () => run([5, 1, 2, 3, null, 6, 4], 3, 6));
''',
)],
spec=r'''
Return the shortest way from the node `startValue` to the node `destValue` as a string of `L` (left child), `R` (right child) and `U` (parent). All values are different.

**Example**
```
[5,1,2,3,null,6,4], 3 → 6 : "UURL"
[2,1], 2 → 1              : "L"
```

**Constraints**
* `2 <= n <= 10^5`
''',
approach=r'''
**Paths from the root.** A search records the letters on the way down to each node. As long as both paths agree, they share the same ancestors; the first difference is right below the lowest common ancestor. Replace the rest of the start path by `U`s and append the rest of the other.

* Time: **O(n)** — two searches.
* Space: **O(n)** — paths and recursion.
''',
tc="n", sc="n",
java=r'''
public class TreeDirections {

    public String getDirections(TreeNode root, int startValue, int destValue) {
        StringBuilder start = new StringBuilder(), dest = new StringBuilder();
        find(root, startValue, start);
        find(root, destValue, dest);
        int common = 0;
        while (common < start.length() && common < dest.length() && start.charAt(common) == dest.charAt(common)) common++;
        return "U".repeat(start.length() - common) + dest.substring(common);
    }

    private boolean find(TreeNode node, int value, StringBuilder path) {
        if (node == null) return false;
        if (node.val == value) return true;
        path.append('L');
        if (find(node.left, value, path)) return true;
        path.setCharAt(path.length() - 1, 'R');
        if (find(node.right, value, path)) return true;
        path.setLength(path.length() - 1);
        return false;
    }
}
''',
test=r'''
class TreeDirectionsTest {

    private final TreeDirections solution = new TreeDirections();

    @Test
    void examples() {
        assertEquals("UURL", solution.getDirections(TreeNode.of(5, 1, 2, 3, null, 6, 4), 3, 6));
        assertEquals("L", solution.getDirections(TreeNode.of(2, 1), 2, 1));
        assertEquals("U", solution.getDirections(TreeNode.of(2, 1), 1, 2));
        assertEquals("UR", solution.getDirections(TreeNode.of(1, 2, 3), 2, 3));
    }
}
''',
trace=r'''
function run(v, s, d) {
  const r = A.mkTree(v), F = (n, x) => { if (!n) return null; if (n.val === x) return [[n], '']; for (const [k, c] of [['left', 'L'], ['right', 'R']]) { const q = F(n[k], x); if (q) return [[n, ...q[0]], c + q[1]]; } return null; }; const a = F(r, s), b = F(r, d), H = (p, c) => Object.fromEntries(p.map(n => [n.id, c])); A.step(`Go from ${s} to ${d}.`, A.tree('tree', r, { hl: { [a[0].at(-1).id]: 'cur', [b[0].at(-1).id]: 'ok' } })); A.step(`From the root to ${s}: "${a[1]}".`, A.tree('tree', r, { hl: H(a[0], 'cur') })); A.step(`From the root to ${d}: "${b[1]}".`, A.tree('tree', r, { hl: H(b[0], 'ok') })); let c = 0; while (c < a[1].length && c < b[1].length && a[1][c] === b[1][c]) c++; A.step(`The first ${c} letter${c === 1 ? ' is' : 's are'} equal: the ways part at ${a[0][c].val}.`, A.chars('to start', a[1] || '–', { hl: Object.fromEntries([...Array(c).keys()].map(i => [i, 'sel'])) }), A.chars('to destination', b[1] || '–', { hl: Object.fromEntries([...Array(c).keys()].map(i => [i, 'sel'])) }), A.tree('tree', r, { hl: { [a[0][c].id]: 'alt' } })); const u = 'U'.repeat(a[1].length - c), o = u + b[1].slice(c); A.step(`Go up ${u.length} time${u.length === 1 ? '' : 's'}, then "${b[1].slice(c)}".`, A.tree('tree', r, { hl: { ...H(a[0].slice(c), 'cur'), ...H(b[0].slice(c), 'ok') } })); A.step(`Way: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Different sides', 'from 3 to 6', () => run([5, 1, 2, 3, null, 6, 4], 3, 6));
A.scenario('Same side', 'from 7 to 5', () => run([1, 2, 3, 4, 5, null, null, 6, 7], 7, 5));
'''),

P(num=1931, slug="painting-a-grid-with-three-different-colors", title="Painting a Grid With Three Different Colors", diff="Hard", topic="Multidimensional DP", cls="PaintGridThreeColors",
idea="Only the colours of the previous column matter; there are at most 48 valid columns.",
vname="One column at a time",
variants=[dict(
name="Cell by cell with a profile",
idea="Fill the grid in reading order and remember only the last m colours.",
approach=r'''
**Broken profile.** Going down each column, a new cell must differ from the cell above (the last colour) and from the one to its left (the colour `m` cells ago). A map from the last `m` colours to the number of ways is enough.

* Time: **O(m · n · 3^m)** — up to three extensions for each profile and cell.
* Space: **O(3^m)** — the profiles.
''',
tc="exp", sc="exp",
java=r'''
public class PaintGridThreeColors {

    public int colorTheGrid(int m, int n) {
        int size = (int) Math.pow(3, m), mod = 1_000_000_007;
        long[] ways = new long[size]; // index: last m colours in base 3, newest digit last
        ways[0] = 1;
        for (int cell = 0; cell < m * n; cell++) {
            long[] next = new long[size];
            for (int p = 0; p < size; p++) {
                if (ways[p] == 0) continue;
                int above = p % 3, left = p / (size / 3);
                for (int color = 0; color < 3; color++) {
                    if (cell % m > 0 && color == above || cell >= m && color == left) continue;
                    int q = p % (size / 3) * 3 + color;
                    next[q] = (next[q] + ways[p]) % mod;
                }
            }
            ways = next;
        }
        long total = 0;
        for (long w : ways) total += w;
        return (int) (total % mod);
    }
}
''',
trace=r'''
function run(m, n) {
  let W = { '': 1 }; A.step('Fill the cells column by column. Remember the last colours only.', A.vars({ cells: m * n })); for (let c = 0; c < m * n; c++) { const N = {}; for (const [p, w] of Object.entries(W)) for (const x of 'RGB') { if (c % m && p.at(-1) === x) continue; if (c >= m && p[0] === x) continue; const q = (p + x).slice(-m); N[q] = (N[q] || 0) + w; } W = N; const g = [...Array(m)].map((_, r) => [...Array(n)].map((_, k) => (k * m + r < c ? '✓' : k * m + r === c ? '?' : ''))); A.step(`Cell (${c % m}, ${Math.floor(c / m)}): it must differ from ${[c % m ? 'the one above' : '', c >= m ? 'the one on the left' : ''].filter(Boolean).join(' and ') || 'nothing yet'}.`, A.grid('grid', g, { hl: { [`${c % m},${Math.floor(c / m)}`]: 'cur' } }), A.map('ways by last colours', W)); } const t = Object.values(W).reduce((a, b) => a + b); A.step(`${t} ways.`, A.text('Result', t, 'ok'));
}
A.scenario('Two rows', '2 × 3', () => run(2, 3));
''',
)],
spec=r'''
Colour every cell of an `m × n` grid red, green or blue so that neighbouring cells differ. Return the number of ways modulo `10^9 + 7`.

**Example**
```
m = 1, n = 1 → 3
m = 1, n = 2 → 6
m = 5, n = 5 → 580986
```

**Constraints**
* `1 <= m <= 5`, `1 <= n <= 1000`
''',
approach=r'''
**Column states.** Write a column as a number with `m` digits in base 3 and keep those without equal neighbours: `3 · 2^(m-1)`. Find once which pairs of columns differ in every row. `ways[s]` counts the grids that end with column `s`; the next column adds up all compatible states.

* Time: **O(n · C²)** — `C` is the number of valid columns, at most 48.
* Space: **O(C²)** — the compatible pairs.
''',
tc="exp", sc="exp",
java=r'''
public class PaintGridThreeColors {

    public int colorTheGrid(int m, int n) {
        List<int[]> columns = new ArrayList<>();
        build(new int[m], 0, columns);
        int c = columns.size();
        boolean[][] fits = new boolean[c][c];
        for (int a = 0; a < c; a++) {
            for (int b = 0; b < c; b++) {
                fits[a][b] = true;
                for (int r = 0; r < m; r++) fits[a][b] &= columns.get(a)[r] != columns.get(b)[r];
            }
        }
        long[] ways = new long[c];
        Arrays.fill(ways, 1);
        for (int column = 1; column < n; column++) {
            long[] next = new long[c];
            for (int a = 0; a < c; a++) {
                for (int b = 0; b < c; b++) if (fits[a][b]) next[a] += ways[b];
                next[a] %= 1_000_000_007;
            }
            ways = next;
        }
        long total = 0;
        for (long w : ways) total += w;
        return (int) (total % 1_000_000_007);
    }

    private void build(int[] column, int r, List<int[]> out) {
        if (r == column.length) {
            out.add(column.clone());
            return;
        }
        for (int color = 0; color < 3; color++) {
            if (r > 0 && column[r - 1] == color) continue;
            column[r] = color;
            build(column, r + 1, out);
        }
    }
}
''',
test=r'''
class PaintGridThreeColorsTest {

    private final PaintGridThreeColors solution = new PaintGridThreeColors();

    @Test
    void examples() {
        assertEquals(3, solution.colorTheGrid(1, 1));
        assertEquals(6, solution.colorTheGrid(1, 2));
        assertEquals(580986, solution.colorTheGrid(5, 5));
        assertEquals(18, solution.colorTheGrid(2, 2));
        assertEquals(246, solution.colorTheGrid(3, 3));
    }
}
''',
trace=r'''
function run(m, n) {
  const S = []; (function f(c) { if (c.length === m) { S.push(c.join('')); return; } for (const x of 'RGB') if (c.at(-1) !== x) f([...c, x]); })([]); const ok = (a, b) => [...a].every((x, i) => x !== b[i]); A.step(`${S.length} columns of height ${m} have no equal neighbours (read from top to bottom).`, A.arr('columns', S, { noIdx: true })); const x = S.map((_, i) => i).filter(i => ok(S[0], S[i])); A.step(`Next to ${S[0]}, only ${x.map(i => S[i]).join(', ')} can stand.`, A.arr('columns', S, { noIdx: true, hl: { 0: 'cur', ...Object.fromEntries(x.map(i => [i, 'ok'])) } })); let w = S.map(() => 1); A.step('One column: each state has one way.', A.arr('columns', S, { noIdx: true }), A.arr('ways', w, { noIdx: true })); for (let k = 2; k <= n; k++) { w = S.map(a => S.reduce((t, b, j) => t + (ok(a, b) ? w[j] : 0), 0)); A.step(`${k} columns: add up the ways of all fitting columns.`, A.arr('columns', S, { noIdx: true }), A.arr('ways', w, { noIdx: true }), A.vars({ total: w.reduce((a, b) => a + b) })); } const t = w.reduce((a, b) => a + b); A.step(`${t} ways.`, A.text('Result', t, 'ok'));
}
A.scenario('Two rows', '2 × 4', () => run(2, 4));
A.scenario('Three rows', '3 × 3', () => run(3, 3));
'''),

P(num=1343, slug="number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold", title="Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold", diff="Medium", topic="Sliding Window", cls="SubarraysAboveAverage",
idea="An average of at least the threshold means a sum of at least k times the threshold.",
vname="Compare sums, not averages",
variants=[dict(
name="Add up each window",
idea="Compute every sum from scratch.",
approach=r'''
**Brute force.** `k` additions for each start.

* Time: **O(n · k)** — each window is added up.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SubarraysAboveAverage {

    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int count = 0;
        for (int i = 0; i + k <= arr.length; i++) {
            int sum = 0;
            for (int j = i; j < i + k; j++) sum += arr[j];
            if (sum >= k * threshold) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(a, k, t) {
  let c = 0; A.step(`Add up ${k} elements from each start.`, A.arr('arr', a)); for (let i = 0; i + k <= a.length; i++) { const w = a.slice(i, i + k), s = w.reduce((x, y) => x + y), o = s >= k * t; if (o) c++; A.step(`${w.join(' + ')} = ${s}, average ${(s / k).toFixed(2)}.`, A.arr('arr', a, { hl: Object.fromEntries(w.map((_, j) => [i + j, o ? 'ok' : 'bad'])) }), A.vars({ count: c })); } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Falling values', 'k = 2, threshold 6', () => run([9, 7, 6, 5, 7, 2], 2, 6));
''',
), dict(
name="Prefix sums",
idea="Compute each window sum as a difference of two prefix sums.",
approach=r'''
**Differences.** With `prefix[i]` as the sum of the first `i` elements, a window ending before `i` has the sum `prefix[i] - prefix[i - k]`.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the prefix sums.
''',
tc="n", sc="n",
java=r'''
public class SubarraysAboveAverage {

    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int[] prefix = new int[arr.length + 1];
        for (int i = 0; i < arr.length; i++) prefix[i + 1] = prefix[i] + arr[i];
        int count = 0;
        for (int i = k; i <= arr.length; i++) if (prefix[i] - prefix[i - k] >= k * threshold) count++;
        return count;
    }
}
''',
trace=r'''
function run(a, k, t) {
  const p = [0]; a.forEach(x => p.push(p.at(-1) + x)); let c = 0; A.step('Compute the prefix sums.', A.arr('arr', a), A.arr('prefix', p)); for (let i = k; i <= a.length; i++) { const s = p[i] - p[i - k], o = s >= k * t; if (o) c++; A.step(`${p[i]} − ${p[i - k]} = ${s}: ${o ? 'at least' : 'less than'} ${k * t}.`, A.arr('arr', a, { range: [i - k, i - 1] }), A.arr('prefix', p, { hl: { [i]: o ? 'ok' : 'bad', [i - k]: 'alt' } }), A.vars({ count: c })); } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Falling values', 'k = 2, threshold 6', () => run([9, 7, 6, 5, 7, 2], 2, 6));
''',
)],
spec=r'''
Return the number of subarrays of length `k` whose average is at least `threshold`.

**Example**
```
[2,2,2,2,5,5,5,8], k = 3, threshold = 4          → 3
[11,13,17,23,29,31,7,5,2,3], k = 3, threshold = 5 → 6
```

**Constraints**
* `1 <= k <= arr.length <= 10^5`
''',
approach=r'''
**Fixed window.** Start with the sum lowered by `k · threshold`; a window counts if this value is not negative. Moving the window adds one element and removes one.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SubarraysAboveAverage {

    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int sum = -k * threshold, count = 0;
        for (int i = 0; i < arr.length; i++) {
            sum += arr[i];
            if (i >= k) sum -= arr[i - k];
            if (i >= k - 1 && sum >= 0) count++;
        }
        return count;
    }
}
''',
test=r'''
class SubarraysAboveAverageTest {

    private final SubarraysAboveAverage solution = new SubarraysAboveAverage();

    @Test
    void examples() {
        assertEquals(3, solution.numOfSubarrays(new int[]{2, 2, 2, 2, 5, 5, 5, 8}, 3, 4));
        assertEquals(6, solution.numOfSubarrays(new int[]{11, 13, 17, 23, 29, 31, 7, 5, 2, 3}, 3, 5));
        assertEquals(1, solution.numOfSubarrays(new int[]{7}, 1, 7));
    }
}
''',
trace=r'''
function run(a, k, t) {
  let s = 0, c = 0; A.step(`The sum of ${k} elements must be at least ${k} × ${t} = ${k * t}.`, A.arr('arr', a)); a.forEach((x, i) => { s += x; if (i >= k) s -= a[i - k]; if (i < k - 1) return; const o = s >= k * t; if (o) c++; A.step(`Sum ${s}: ${o ? 'enough' : 'too small'}.`, A.arr('arr', a, { range: [i - k + 1, i], hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ sum: s, count: c })); }); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Large values at the end', 'k = 3, threshold 4', () => run([2, 2, 2, 2, 5, 5, 5, 8], 3, 4));
A.scenario('Falling values', 'k = 2, threshold 6', () => run([9, 7, 6, 5, 7, 2], 2, 6));
'''),

P(num=2333, slug="minimum-sum-of-squared-difference", title="Minimum Sum of Squared Difference", diff="Medium", topic="Greedy", cls="MinSumSquaredDifference",
idea="Both budgets act on the differences; always lower the largest ones, a whole level at a time.",
vname="Lower the largest differences in buckets",
variants=[dict(
name="Sort and lower in levels",
idea="Sort the differences and lower the whole group at the top to the next value.",
approach=r'''
**Water level.** The `w` largest differences have the same height. Lowering all of them to the next value costs `w` times the gap. If the budget is not enough, they end at two neighbouring heights.

* Time: **O(n log n)** — sorting; one step per element afterwards.
* Space: **O(n)** — the differences.
''',
tc="nlogn", sc="n",
java=r'''
public class MinSumSquaredDifference {

    public long minSumSquareDiff(int[] nums1, int[] nums2, int k1, int k2) {
        int n = nums1.length;
        int[] d = new int[n];
        for (int i = 0; i < n; i++) d[i] = Math.abs(nums1[i] - nums2[i]);
        Arrays.sort(d);
        long steps = (long) k1 + k2, sum = 0;
        int i = n - 1;
        long height = d[i];
        while (height > 0) {
            while (i > 0 && d[i - 1] >= height) i--;
            long width = n - i, next = i > 0 ? d[i - 1] : 0, cost = width * (height - next);
            if (cost > steps) {
                height -= steps / width;
                long lower = steps % width;
                sum = lower * (height - 1) * (height - 1) + (width - lower) * height * height;
                break;
            }
            steps -= cost;
            height = next;
        }
        for (int j = 0; j < i && height > 0; j++) sum += (long) d[j] * d[j];
        return sum;
    }
}
''',
trace=r'''
function run(a, b, k) {
  const d = a.map((x, i) => Math.abs(x - b[i])).sort((x, y) => x - y), n = d.length; A.step('Sort the differences.', A.arr('difference', d), A.vars({ steps: k })); let i = n - 1, h = d[i]; while (h > 0) { while (i > 0 && d[i - 1] >= h) i--; const w = n - i, x = i ? d[i - 1] : 0, c = w * (h - x), H = Object.fromEntries([...Array(w).keys()].map(j => [i + j, 'ok'])); if (c > k) { const q = Math.floor(k / w), l = k % w; for (let j = i; j < n; j++) d[j] = h - q - (j - i < l ? 1 : 0); A.step(`${k} step${k === 1 ? '' : 's'} for ${w} differences of ${h}: not enough for the level ${x}. ${l} end at ${h - q - 1}, ${w - l} at ${h - q}.`, A.arr('difference', d, { hl: H }), A.vars({ steps: 0 })); break; } k -= c; h = x; for (let j = i; j < n; j++) d[j] = h; A.step(`Lower ${w} difference${w > 1 ? 's' : ''} to ${x} for ${c} step${c === 1 ? '' : 's'}.`, A.arr('difference', d, { hl: H }), A.vars({ steps: k })); } const s = d.reduce((x, y) => x + y * y, 0); A.step(`Sum of squares: ${d.map(x => `${x}²`).join(' + ')}.`, A.arr('difference', d)); A.step(`Result ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Many steps', '9 steps', () => run([1, 2, 9, 4], [7, 3, 4, 9], 9));
''',
)],
spec=r'''
Change elements of `nums1` by ±1 at most `k1` times and elements of `nums2` at most `k2` times. Return the smallest possible sum of `(nums1[i] - nums2[i])²`.

**Example**
```
[1,2,3,4], [2,10,20,19], k1 = 0, k2 = 0 → 579
[1,4,10,12], [5,8,6,9], k1 = 1, k2 = 1  → 43
```

**Constraints**
* `n <= 10^5`, values up to `10^5`, `k1, k2 <= 10^9`
''',
approach=r'''
**Only differences count.** One step in either array changes one difference by 1, so there are `k1 + k2` steps. Lowering `d` to `d - 1` saves `2d - 1`: the largest first. Count how many differences have each size. From the top, move as many as the budget allows from size `d` to `d - 1`.

* Time: **O(n + V)** — `V` is the largest difference.
* Space: **O(V)** — the buckets.
''',
tc="n", sc="n",
java=r'''
public class MinSumSquaredDifference {

    public long minSumSquareDiff(int[] nums1, int[] nums2, int k1, int k2) {
        long steps = (long) k1 + k2, sum = 0;
        long[] count = new long[100_001];
        for (int i = 0; i < nums1.length; i++) count[Math.abs(nums1[i] - nums2[i])]++;
        for (int d = 100_000; d > 0; d--) {
            long lowered = Math.min(steps, count[d]);
            steps -= lowered;
            count[d - 1] += lowered;
            sum += (count[d] - lowered) * d * d;
        }
        return sum;
    }
}
''',
test=r'''
class MinSumSquaredDifferenceTest {

    private final MinSumSquaredDifference solution = new MinSumSquaredDifference();

    @Test
    void examples() {
        assertEquals(579L, solution.minSumSquareDiff(new int[]{1, 2, 3, 4}, new int[]{2, 10, 20, 19}, 0, 0));
        assertEquals(43L, solution.minSumSquareDiff(new int[]{1, 4, 10, 12}, new int[]{5, 8, 6, 9}, 1, 1));
        assertEquals(0L, solution.minSumSquareDiff(new int[]{1, 2}, new int[]{5, 5}, 1000000000, 1000000000));
        assertEquals(9999800001L, solution.minSumSquareDiff(new int[]{100000}, new int[]{0}, 1, 0));
    }
}
''',
trace=r'''
function run(a, b, k) {
  const D = a.map((x, i) => Math.abs(x - b[i])), c = new Array(Math.max(...D) + 1).fill(0); D.forEach(d => c[d]++); A.step('Compute the differences.', A.arr('nums1', a), A.arr('nums2', b), A.arr('difference', D)); A.step(`Count them by size. ${k} step${k === 1 ? '' : 's'} may be used.`, A.arr('how many have each size', c)); let s = 0; for (let d = c.length - 1; d > 0; d--) { if (!c[d]) continue; const l = Math.min(k, c[d]); k -= l; c[d - 1] += l; c[d] -= l; s += c[d] * d * d; A.step(l ? `Lower ${l} difference${l > 1 ? 's' : ''} from ${d} to ${d - 1}.${c[d] ? ` ${c[d]} stay at ${d}.` : ''}` : `No steps are left: ${c[d]} × ${d}² = ${c[d] * d * d}.`, A.arr('how many have each size', c, { hl: { [d]: 'cur', ...(l ? { [d - 1]: 'ok' } : {}) } }), A.vars({ 'steps left': k, sum: s })); } A.step(`Sum of squares: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Two steps', 'k1 = 1, k2 = 1', () => run([1, 4, 10, 12], [5, 8, 6, 9], 2));
A.scenario('Many steps', '9 steps', () => run([1, 2, 9, 4], [7, 3, 4, 9], 9));
'''),

P(num=769, slug="max-chunks-to-make-sorted", title="Max Chunks To Make Sorted", diff="Medium", topic="Array", cls="MaxChunksToSorted",
idea="A chunk can end where the largest value so far equals the index.",
vname="Maximum equals index",
variants=[dict(
name="Monotonic stack of chunk maxima",
idea="Keep the maximum of each chunk; a smaller value merges chunks.",
approach=r'''
**General method.** A new value starts its own chunk. If earlier chunks have a larger maximum, the value must move in front of them, so all these chunks are merged into one with the largest maximum. This also works for arbitrary numbers with duplicates.

* Time: **O(n)** — each chunk is pushed and removed once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class MaxChunksToSorted {

    public int maxChunksToSorted(int[] arr) {
        Deque<Integer> maxima = new ArrayDeque<>();
        for (int x : arr) {
            int max = x;
            while (!maxima.isEmpty() && maxima.peek() > x) max = Math.max(max, maxima.pop());
            maxima.push(max);
        }
        return maxima.size();
    }
}
''',
trace=r'''
function run(a) {
  const s = []; A.step('The stack holds the maximum of each chunk.', A.arr('arr', a)); a.forEach((x, i) => { let m = x, n = 0; while (s.length && s.at(-1) > x) { m = Math.max(m, s.pop()); n++; } s.push(m); A.step(n ? `${x} is smaller than ${n} chunk maxim${n > 1 ? 'a' : 'um'}: merge into one chunk with maximum ${m}.` : `${x} starts a new chunk.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.stack('chunk maxima', s)); }); A.step(`${s.length} chunks.`, A.text('Result', s.length, 'ok'));
}
A.scenario('Two chunks', '[2,0,1,4,3]', () => run([2, 0, 1, 4, 3]));
''',
)],
spec=r'''
`arr` is a permutation of `0 … n - 1`. Divide it into as many chunks as possible so that sorting each chunk separately sorts the whole array. Return their number.

**Example**
```
[4,3,2,1,0] → 1
[1,0,2,3,4] → 4
```

**Constraints**
* `1 <= n <= 10`
''',
approach=r'''
**All needed values are there.** Up to index `i`, the first `i + 1` values are `0..i` exactly if their maximum is `i`. Then the rest can be handled separately, so a chunk ends here.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaxChunksToSorted {

    public int maxChunksToSorted(int[] arr) {
        int max = 0, chunks = 0;
        for (int i = 0; i < arr.length; i++) {
            max = Math.max(max, arr[i]);
            if (max == i) chunks++;
        }
        return chunks;
    }
}
''',
test=r'''
class MaxChunksToSortedTest {

    private final MaxChunksToSorted solution = new MaxChunksToSorted();

    @Test
    void examples() {
        assertEquals(1, solution.maxChunksToSorted(new int[]{4, 3, 2, 1, 0}));
        assertEquals(4, solution.maxChunksToSorted(new int[]{1, 0, 2, 3, 4}));
        assertEquals(2, solution.maxChunksToSorted(new int[]{2, 0, 1, 4, 3}));
    }
}
''',
trace=r'''
function run(a) {
  let m = 0, c = 0, f = 0; A.step('Watch the largest value so far.', A.arr('arr', a)); a.forEach((x, i) => { m = Math.max(m, x); const e = m === i; if (e) c++; A.step(e ? `The maximum ${m} equals the index: positions ${f} to ${i} form a chunk.` : `The maximum is ${m}, but the index is ${i}: value ${m} belongs further right.`, A.arr('arr', a, { range: [f, i], hl: { [i]: e ? 'ok' : 'cur' } }), A.vars({ max: m, chunks: c })); if (e) f = i + 1; }); A.step(`${c} chunks.`, A.text('Result', c, 'ok'));
}
A.scenario('Four chunks', '[1,0,2,3,4]', () => run([1, 0, 2, 3, 4]));
A.scenario('Two chunks', '[2,0,1,4,3]', () => run([2, 0, 1, 4, 3]));
'''),

P(num=726, slug="number-of-atoms", title="Number of Atoms", diff="Hard", topic="Stack", cls="NumberOfAtoms",
idea="Going backwards, the number comes before the element or bracket it belongs to.",
vname="Read from right to left",
variants=[dict(
name="Recursive descent",
idea="Parse a group with a recursive call that returns its counts.",
approach=r'''
**Grammar.** A formula is a sequence of units; a unit is an element or a group in brackets, followed by an optional number. The call for a group returns a map, whose counts are multiplied and merged into the outer map.

* Time: **O(n²)** — with deep nesting, counts are merged once per level.
* Space: **O(n)** — recursion and maps.
''',
tc="n2", sc="n",
java=r'''
public class NumberOfAtoms {

    private String formula;
    private int at;

    public String countOfAtoms(String formula) {
        this.formula = formula;
        at = 0;
        StringBuilder out = new StringBuilder();
        parse().forEach((name, n) -> out.append(name).append(n > 1 ? n : ""));
        return out.toString();
    }

    private TreeMap<String, Integer> parse() {
        TreeMap<String, Integer> count = new TreeMap<>();
        while (at < formula.length() && formula.charAt(at) != ')') {
            if (formula.charAt(at) == '(') {
                at++;
                TreeMap<String, Integer> inner = parse();
                at++; // the closing bracket
                int times = number();
                inner.forEach((name, n) -> count.merge(name, n * times, Integer::sum));
            } else {
                int from = at++;
                while (at < formula.length() && Character.isLowerCase(formula.charAt(at))) at++;
                count.merge(formula.substring(from, at), number(), Integer::sum);
            }
        }
        return count;
    }

    private int number() {
        int n = 0;
        while (at < formula.length() && Character.isDigit(formula.charAt(at))) n = 10 * n + formula.charAt(at++) - '0';
        return Math.max(1, n);
    }
}
''',
trace=r'''
function run(f) {
  let i = 0; const S = []; const V = (a, b) => [A.chars('formula', f, { range: [a, b - 1] }), S.map((m, k) => A.map(k ? `group at depth ${k}` : 'whole formula', m))]; const num = () => { let n = ''; while (/\d/.test(f[i] || '')) n += f[i++]; return +n || 1; }; A.step('Read from left to right; each bracket starts a new map.', A.chars('formula', f)); const P = () => { const m = {}; S.push(m); while (i < f.length && f[i] !== ')') { const a = i; if (f[i] === '(') { i++; A.step('An opening bracket: start a new group.', V(a, i)); const x = P(); S.pop(); const z = i; i++; const t = num(); for (const k in x) m[k] = (m[k] || 0) + x[k] * t; A.step(`The group ends: multiply by ${t} and add to the outer map.`, V(z, i)); } else { i++; while (/[a-z]/.test(f[i] || '')) i++; const e = f.slice(a, i), t = num(); m[e] = (m[e] || 0) + t; A.step(`${t} × ${e}.`, V(a, i)); } } return m; }; const C = P(); const o = Object.keys(C).sort().map(k => k + (C[k] > 1 ? C[k] : '')).join(''); A.step('Write the elements in alphabetical order.', A.text('Result', o, 'ok'));
}
A.scenario('Nested groups', '"K4(ON(SO3)2)2"', () => run('K4(ON(SO3)2)2'));
''',
)],
spec=r'''
Count the atoms in a chemical formula with element names (capital letter plus small letters), numbers and nested parentheses. Return the names in alphabetical order, each followed by its count if it is above 1.

**Example**
```
"H2O"           → "H2O"
"Mg(OH)2"       → "H2MgO2"
"K4(ON(SO3)2)2" → "K4N2O14S4"
```

**Constraints**
* `1 <= formula.length <= 1000`
''',
approach=r'''
**Multiplier stack.** Read from the right. Digits form the next number (1 if there are none). A `)` pushes the current multiplier times this number, a `(` removes it. An element name ends (backwards) with its capital letter; add number times multiplier to its count. A `TreeMap` keeps the names sorted.

* Time: **O(n log n)** — one pass; map operations on the names.
* Space: **O(n)** — stack and counts.
''',
tc="nlogn", sc="n",
java=r'''
public class NumberOfAtoms {

    public String countOfAtoms(String formula) {
        TreeMap<String, Integer> count = new TreeMap<>();
        Deque<Integer> multipliers = new ArrayDeque<>(List.of(1));
        int number = 0, place = 1, end = formula.length();
        for (int i = formula.length() - 1; i >= 0; i--) {
            char c = formula.charAt(i);
            if (Character.isLowerCase(c)) continue;
            if (Character.isDigit(c)) {
                number += (c - '0') * place;
                place *= 10;
                end = i;
                continue;
            }
            int times = Math.max(1, number) * multipliers.peek();
            if (c == ')') multipliers.push(times);
            else if (c == '(') multipliers.pop();
            else count.merge(formula.substring(i, end), times, Integer::sum);
            number = 0;
            place = 1;
            end = i;
        }
        StringBuilder out = new StringBuilder();
        count.forEach((name, n) -> out.append(name).append(n > 1 ? n : ""));
        return out.toString();
    }
}
''',
test=r'''
class NumberOfAtomsTest {

    private final NumberOfAtoms solution = new NumberOfAtoms();

    @Test
    void examples() {
        assertEquals("H2O", solution.countOfAtoms("H2O"));
        assertEquals("H2MgO2", solution.countOfAtoms("Mg(OH)2"));
        assertEquals("K4N2O14S4", solution.countOfAtoms("K4(ON(SO3)2)2"));
        assertEquals("Be32", solution.countOfAtoms("Be32"));
        assertEquals("HO", solution.countOfAtoms("(OH)"));
    }
}
''',
trace=r'''
function run(f) {
  const C = {}, M = [1]; let n = 0, p = 1, e = f.length; A.step('Read the formula from right to left.', A.chars('formula', f), A.stack('multipliers', M)); for (let i = f.length - 1; i >= 0; i--) { const c = f[i]; if (/[a-z]/.test(c)) continue; if (/\d/.test(c)) { n += +c * p; p *= 10; e = i; A.step(`Number ${n}.`, A.chars('formula', f, { hl: { [i]: 'cur' } }), A.stack('multipliers', M), A.map('atoms', C)); continue; } const t = Math.max(1, n) * M.at(-1); let s; const h = {}; if (c === ')') { M.push(t); s = `A group begins (backwards): everything inside counts ${t} times.`; h[i] = 'alt'; } else if (c === '(') { M.pop(); s = 'The group ends: remove its multiplier.'; h[i] = 'alt'; } else { const a = f.slice(i, e); C[a] = (C[a] || 0) + t; s = `Element ${a}: add ${Math.max(1, n)} × ${M.at(-1)} = ${t}.`; for (let k = i; k < e; k++) h[k] = 'ok'; } A.step(s, A.chars('formula', f, { hl: h }), A.stack('multipliers', M), A.map('atoms', C)); n = 0; p = 1; e = i; } const o = Object.keys(C).sort().map(k => k + (C[k] > 1 ? C[k] : '')).join(''); A.step('Write the elements in alphabetical order.', A.text('Result', o, 'ok'));
}
A.scenario('One group', '"Mg(OH)2"', () => run('Mg(OH)2'));
A.scenario('Nested groups', '"K4(ON(SO3)2)2"', () => run('K4(ON(SO3)2)2'));
'''),

P(num=495, slug="teemo-attacking", title="Teemo Attacking", diff="Easy", topic="Array", cls="PoisonedDuration",
idea="Each attack poisons for the full duration or until the next attack, whichever is shorter.",
vname="Add the time until the next attack",
variants=[dict(
name="Merge intervals",
idea="Keep the end of the current poisoning and count only new seconds.",
approach=r'''
**Interval view.** An attack adds the seconds from `max(end, t)` to `t + duration`. This also works when durations differ between attacks.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PoisonedDuration {

    public int findPoisonedDuration(int[] timeSeries, int duration) {
        int total = 0, end = 0;
        for (int t : timeSeries) {
            total += t + duration - Math.max(end, t);
            end = t + duration;
        }
        return total;
    }
}
''',
trace=r'''
function run(t, d) {
  let e = 0, s = 0; A.step('Remember until when the poison lasts.', A.arr('attacks', t)); t.forEach((x, i) => { const f = Math.max(e, x), n = x + d - f; s += n; A.step(`Attack at ${x}: poison until ${x + d}. ${e > x ? `Up to ${e} was counted already` : 'All of it is new'}: add ${n}.`, A.arr('attacks', t, { hl: { [i]: 'cur' } }), A.vars({ end: x + d, total: s })); e = x + d; }); A.step(`${s} seconds.`, A.text('Result', s, 'ok'));
}
A.scenario('Overlap and gap', 'duration 3', () => run([1, 3, 8], 3));
''',
)],
spec=r'''
An attack at second `t` poisons during `[t, t + duration - 1]`; a new attack restarts the timer. `timeSeries` is sorted. Return the total number of poisoned seconds.

**Example**
```
[1,4], duration = 2 → 4
[1,2], duration = 2 → 3
```

**Constraints**
* `1 <= timeSeries.length <= 10^4`, values up to `10^7`
''',
approach=r'''
**Gaps.** Between two attacks, `min(gap, duration)` seconds are poisoned. The last attack always counts completely.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PoisonedDuration {

    public int findPoisonedDuration(int[] timeSeries, int duration) {
        int total = duration;
        for (int i = 1; i < timeSeries.length; i++) total += Math.min(duration, timeSeries[i] - timeSeries[i - 1]);
        return total;
    }
}
''',
test=r'''
class PoisonedDurationTest {

    private final PoisonedDuration solution = new PoisonedDuration();

    @Test
    void examples() {
        assertEquals(4, solution.findPoisonedDuration(new int[]{1, 4}, 2));
        assertEquals(3, solution.findPoisonedDuration(new int[]{1, 2}, 2));
        assertEquals(0, solution.findPoisonedDuration(new int[]{1, 2}, 0));
        assertEquals(5, solution.findPoisonedDuration(new int[]{3}, 5));
    }
}
''',
trace=r'''
function run(t, d) {
  const E = t.at(-1) + d, L = new Array(E).fill(''); let s = 0; t.forEach(x => (L[x] = '⚔')); const P = {}; const V = () => A.arr('seconds (⚔ attack)', L, { hl: { ...P } }); A.step(`Each attack poisons for ${d} seconds.`, V()); t.forEach((x, i) => { const n = i + 1 < t.length ? Math.min(d, t[i + 1] - x) : d; s += n; for (let k = 0; k < n; k++) P[x + k] = 'ok'; A.step(i + 1 < t.length ? `Attack at ${x}: the next one comes after ${t[i + 1] - x} s, so add ${n}.` : `Last attack at ${x}: add the full ${d}.`, V(), A.vars({ total: s })); }); A.step(`${s} seconds.`, A.text('Result', s, 'ok'));
}
A.scenario('Overlap and gap', 'duration 3', () => run([1, 3, 8], 3));
A.scenario('Two separate attacks', 'duration 2', () => run([1, 4], 2));
'''),

P(num=991, slug="broken-calculator", title="Broken Calculator", diff="Medium", topic="Greedy", cls="BrokenCalculator",
idea="Backwards, halving is only possible for even numbers, so there is almost no choice.",
vname="Work backwards from the target",
variants=[dict(
name="Breadth-first search",
idea="Explore all numbers reachable with one, two, three … operations.",
approach=r'''
**Forward search.** Each number leads to its double and to itself minus 1. Numbers above twice the target (or the start) are never useful, since only subtraction would bring them back.

* Time: **O(target + startValue)** — each number is visited once.
* Space: **O(target + startValue)** — visited marks and queue.
''',
tc="n", sc="n",
java=r'''
public class BrokenCalculator {

    public int brokenCalc(int startValue, int target) {
        int limit = Math.max(startValue, 2 * target);
        boolean[] seen = new boolean[limit + 1];
        Deque<Integer> queue = new ArrayDeque<>(List.of(startValue));
        seen[startValue] = true;
        for (int steps = 0; ; steps++) {
            for (int left = queue.size(); left > 0; left--) {
                int x = queue.poll();
                if (x == target) return steps;
                for (int y : new int[]{2 * x, x - 1}) {
                    if (y < 1 || y > limit || seen[y]) continue;
                    seen[y] = true;
                    queue.add(y);
                }
            }
        }
    }
}
''',
trace=r'''
function run(s, t) {
  const S = new Set([s]); let L = [s]; A.step(`Start at ${s} and look for ${t}.`, A.arr('reached', L, { noIdx: true })); for (let k = 1; ; k++) { const N = []; for (const x of L) for (const y of [2 * x, x - 1]) if (y > 0 && y <= 2 * t && !S.has(y)) { S.add(y); N.push(y); } L = N; A.step(`After ${k} operation${k > 1 ? 's' : ''}: ${N.join(', ')}.`, A.arr('new numbers', N, { noIdx: true, hl: { [N.indexOf(t)]: 'ok' } })); if (N.includes(t)) { A.step(`${k} operations.`, A.text('Result', k, 'ok')); return; } }
}
A.scenario('Three operations', 'from 3 to 10', () => run(3, 10));
''',
)],
spec=r'''
A calculator shows `startValue`. It can only double the number or subtract 1. Return the fewest operations to reach `target`.

**Example**
```
2 → 3 : 2   (2, 4, 3)
5 → 8 : 2   (5, 4, 8)
3 → 10: 3   (3, 6, 5, 10)
```

**Constraints**
* `1 <= startValue, target <= 10^9`
''',
approach=r'''
**Reverse the operations.** From the target, one can add 1 or halve an even number. While it is larger than the start: an odd number must be increased; an even one should be halved at once, because adding twice before halving is never better than halving and adding once. When it is not larger any more, only adding 1 helps.

* Time: **O(log target)** — a halving at least every second step.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class BrokenCalculator {

    public int brokenCalc(int startValue, int target) {
        int operations = 0;
        while (target > startValue) {
            target = target % 2 == 0 ? target / 2 : target + 1;
            operations++;
        }
        return operations + startValue - target;
    }
}
''',
test=r'''
class BrokenCalculatorTest {

    private final BrokenCalculator solution = new BrokenCalculator();

    @Test
    void examples() {
        assertEquals(2, solution.brokenCalc(2, 3));
        assertEquals(2, solution.brokenCalc(5, 8));
        assertEquals(3, solution.brokenCalc(3, 10));
        assertEquals(7, solution.brokenCalc(10, 3));
    }
}
''',
trace=r'''
function run(s, t) {
  const P = [t]; let n = 0; A.step(`Go backwards from ${t} to ${s}.`, A.arr('way', P)); while (t > s) { const e = t % 2 === 0; t = e ? t / 2 : t + 1; n++; P.push(t); A.step(e ? `Even: halve it to ${t}.` : `Odd: add 1 to get ${t}.`, A.arr('way', P, { hl: { [P.length - 1]: 'cur' } }), A.vars({ operations: n })); } A.step(s === t ? 'The start value is reached exactly.' : `${t} is below ${s}: ${s - t} times add 1.`, A.arr('way', P), A.vars({ operations: n + s - t })); n += s - t; A.step(`${n} operations.`, A.text('Result', n, 'ok'));
}
A.scenario('Odd steps in between', 'from 3 to 21', () => run(3, 21));
A.scenario('Overshoot at the end', 'from 5 to 16', () => run(5, 16));
'''),

P(num=430, slug="flatten-a-multilevel-doubly-linked-list", title="Flatten a Multilevel Doubly Linked List", diff="Medium", topic="Linked List", cls="FlattenMultilevelList",
idea="At a node with a child, put the child list between the node and its successor, then simply go on.",
vname="Insert child lists on the way",
variants=[dict(
name="Depth-first with a stack",
idea="Remember the successor on a stack while visiting the child list first.",
approach=r'''
**Preorder.** The wanted order is the preorder of a tree in which `child` comes before `next`. Push `next` first, then `child`, so that the child is taken first, and link every popped node behind the previous one.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class FlattenMultilevelList {

    static class Node {
        int val;
        Node prev, next, child;

        Node(int val) {
            this.val = val;
        }
    }

    public Node flatten(Node head) {
        Deque<Node> stack = new ArrayDeque<>();
        if (head != null) stack.push(head);
        Node last = null;
        while (!stack.isEmpty()) {
            Node n = stack.pop();
            if (n.next != null) stack.push(n.next);
            if (n.child != null) stack.push(n.child);
            n.child = null;
            n.prev = last;
            if (last != null) last.next = n;
            last = n;
        }
        return head;
    }
}
''',
trace=r'''
function run(L, C) {
  const nx = {}; L.forEach(l => l.forEach((x, i) => (nx[x] = l[i + 1]))); const s = [L[0][0]], o = []; A.step('The stack holds nodes that still have to be visited.', L.map((l, i) => A.list(i ? `child of ${Object.keys(C).find(k => C[k] === i)}` : 'main list', l)), A.stack('stack', s)); while (s.length) { const x = s.pop(), p = []; if (nx[x]) { s.push(nx[x]); p.push(`next ${nx[x]}`); } if (C[x] !== undefined) { s.push(L[C[x]][0]); p.push(`child ${L[C[x]][0]}`); } o.push(x); A.step(`Take ${x}${p.length ? ` and push ${p.join(', then ')}` : ''}.`, A.stack('stack', s), A.list('flat list', o, { hl: { [o.length - 1]: 'ok' } })); } A.step('The stack is empty.', A.list('Result', o));
}
A.scenario('Two levels deep', '12 nodes', () => run([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10], [11, 12]], { 3: 1, 8: 2 }));
''',
)],
spec=r'''
A doubly linked list may have child lists, which may have children too. Bring all nodes to one level: a child list follows directly after its parent node. Return the head; all child pointers must be null.

**Example**
```
1-2-3-4-5-6, child of 3: 7-8-9-10, child of 8: 11-12
→ 1-2-3-7-8-11-12-9-10-4-5-6
```

**Constraints**
* up to `1000` nodes
''',
approach=r'''
**In place.** Walk along the list. When a node has a child, find the tail of the child list, connect it with the node's successor, and connect the node with the child. The walk then passes through the inserted nodes and finds deeper children by itself.

* Time: **O(n)** — each node is passed once by the walk and at most once when looking for a tail.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FlattenMultilevelList {

    static class Node {
        int val;
        Node prev, next, child;

        Node(int val) {
            this.val = val;
        }
    }

    public Node flatten(Node head) {
        for (Node at = head; at != null; at = at.next) {
            if (at.child == null) continue;
            Node tail = at.child;
            while (tail.next != null) tail = tail.next;
            tail.next = at.next;
            if (at.next != null) at.next.prev = tail;
            at.next = at.child;
            at.child.prev = at;
            at.child = null;
        }
        return head;
    }
}
''',
test=r'''
class FlattenMultilevelListTest {

    private final FlattenMultilevelList solution = new FlattenMultilevelList();

    private FlattenMultilevelList.Node list(int... values) {
        FlattenMultilevelList.Node head = null, last = null;
        for (int v : values) {
            FlattenMultilevelList.Node n = new FlattenMultilevelList.Node(v);
            n.prev = last;
            if (last == null) head = n;
            else last.next = n;
            last = n;
        }
        return head;
    }

    private List<Integer> read(FlattenMultilevelList.Node n) {
        List<Integer> out = new ArrayList<>();
        for (; n != null; n = n.next) {
            assertNull(n.child);
            if (n.next != null) assertSame(n, n.next.prev);
            out.add(n.val);
        }
        return out;
    }

    @Test
    void examples() {
        FlattenMultilevelList.Node a = list(1, 2, 3, 4, 5, 6), b = list(7, 8, 9, 10), c = list(11, 12);
        a.next.next.child = b;
        b.next.child = c;
        assertEquals(List.of(1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6), read(solution.flatten(a)));
        FlattenMultilevelList.Node d = list(1, 2);
        d.child = list(3);
        assertEquals(List.of(1, 3, 2), read(solution.flatten(d)));
        assertNull(solution.flatten(null));
    }
}
''',
trace=r'''
function run(L, C) {
  let m = L[0].slice(); const ch = { ...C }; const V = h => [A.list('main list', m, { hl: h }), Object.entries(ch).map(([p, k]) => A.list(`child of ${p}`, L[k]))]; A.step('Walk along the list and look for children.', V({})); for (let i = 0; i < m.length; i++) { const x = m[i]; if (ch[x] === undefined) continue; const c = L[ch[x]]; A.step(`${x} has a child list with the tail ${c.at(-1)}.`, V({ [i]: 'cur' })); delete ch[x]; m = [...m.slice(0, i + 1), ...c, ...m.slice(i + 1)]; A.step(`Insert it between ${x} and ${m[i + c.length + 1] ?? 'the end'}.`, V(Object.fromEntries(c.map((_, k) => [i + 1 + k, 'ok'])))); } A.step('No child is left.', A.list('Result', m));
}
A.scenario('Two levels deep', '12 nodes', () => run([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10], [11, 12]], { 3: 1, 8: 2 }));
A.scenario('Two children', '7 nodes', () => run([[1, 2, 3], [4, 5], [6, 7]], { 1: 1, 3: 2 }));
'''),

P(num=2537, slug="count-the-number-of-good-subarrays", title="Count the Number of Good Subarrays", diff="Medium", topic="Sliding Window", cls="GoodSubarraysWithPairs",
idea="If a window has enough pairs, every longer one that starts further left has them too.",
vname="Smallest window with k pairs",
variants=[dict(
name="Extend from every start",
idea="For each start, find the first end with enough pairs; all later ends count too.",
approach=r'''
**Brute force with a shortcut.** Extending never loses pairs, so after the first good end `j` there are `n - j` good subarrays for this start.

* Time: **O(n²)** — a scan per start.
* Space: **O(n)** — the counts.
''',
tc="n2", sc="n",
java=r'''
public class GoodSubarraysWithPairs {

    public long countGood(int[] nums, int k) {
        long good = 0;
        for (int i = 0; i < nums.length; i++) {
            MyHashMap<Integer, Integer> count = new MyHashMap<>();
            long pairs = 0;
            for (int j = i; j < nums.length; j++) {
                pairs += count.merge(nums[j], 1, Integer::sum) - 1;
                if (pairs < k) continue;
                good += nums.length - j;
                break;
            }
        }
        return good;
    }
}
''',
trace=r'''
function run(a, k) {
  let g = 0; const n = a.length; A.step(`For each start, extend until there are ${k} pairs.`, A.arr('nums', a)); for (let i = 0; i < n; i++) { const c = {}; let p = 0, j = i; for (; j < n; j++) { p += c[a[j]] || 0; c[a[j]] = (c[a[j]] || 0) + 1; if (p >= k) break; } if (j < n) g += n - j; A.step(j < n ? `From ${i}: ${k} pairs at end ${j}, so ${n - j} good subarray${n - j > 1 ? 's' : ''}.` : `From ${i}: only ${p} pair${p === 1 ? '' : 's'} up to the end.`, A.arr('nums', a, { range: [i, Math.min(j, n - 1)], hl: j < n ? { [j]: 'ok' } : {} }), A.vars({ good: g })); } A.step(`${g} good subarrays.`, A.text('Result', g, 'ok'));
}
A.scenario('Three different values', 'k = 2', () => run([3, 1, 4, 3, 2, 2, 4], 2));
''',
)],
spec=r'''
A subarray is good if it contains at least `k` pairs of equal elements at different indices. Return the number of good subarrays.

**Example**
```
[1,1,1,1,1], k = 10    → 1
[3,1,4,3,2,2,4], k = 2 → 4
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Count by the right end.** A new element `x` forms `count(x)` new pairs. While the window has at least `k` pairs, remove elements on the left. After that, all starts before `from` belong to good subarrays: add `from`.

* Time: **O(n)** — both ends move only forward.
* Space: **O(n)** — the counts.
''',
tc="n", sc="n",
java=r'''
public class GoodSubarraysWithPairs {

    public long countGood(int[] nums, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        long pairs = 0, good = 0;
        int from = 0;
        for (int x : nums) {
            pairs += count.merge(x, 1, Integer::sum) - 1;
            while (pairs >= k) pairs -= count.merge(nums[from++], -1, Integer::sum);
            good += from;
        }
        return good;
    }
}
''',
test=r'''
class GoodSubarraysWithPairsTest {

    private final GoodSubarraysWithPairs solution = new GoodSubarraysWithPairs();

    @Test
    void examples() {
        assertEquals(1L, solution.countGood(new int[]{1, 1, 1, 1, 1}, 10));
        assertEquals(4L, solution.countGood(new int[]{3, 1, 4, 3, 2, 2, 4}, 2));
        assertEquals(0L, solution.countGood(new int[]{1, 2, 3}, 1));
        assertEquals(3L, solution.countGood(new int[]{1, 1, 1}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  const c = {}; let p = 0, g = 0, f = 0; A.step(`Look for subarrays with at least ${k} pairs.`, A.arr('nums', a)); a.forEach((x, i) => { const n = c[x] || 0; c[x] = n + 1; p += n; const o = f, P = p; while (p >= k) { const y = a[f++]; c[y]--; p -= c[y]; } g += f; A.step(`Add ${x}: ${n} new pair${n === 1 ? '' : 's'}, ${P} in total. ${f > o ? `Remove ${f - o} on the left until fewer than ${k} remain. ` : ''}${f ? `${f} start${f > 1 ? 's' : ''} give${f > 1 ? '' : 's'} a good subarray.` : 'No good subarray ends here.'}`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(f).keys()].map(j => [j, 'ok'])), [i]: 'cur' }, range: f <= i ? [f, i] : undefined }), A.map('count in the window', Object.fromEntries(Object.entries(c).filter(e => e[1]))), A.vars({ pairs: p, good: g })); }); A.step(`${g} good subarrays.`, A.text('Result', g, 'ok'));
}
A.scenario('Three different values', 'k = 2', () => run([3, 1, 4, 3, 2, 2, 4], 2));
A.scenario('Equal numbers', 'k = 3', () => run([1, 1, 1, 1, 1], 3));
'''),

P(num=3484, slug="design-spreadsheet", title="Design Spreadsheet", diff="Medium", topic="Design", cls="Spreadsheet",
idea="Only cells with a value are stored; missing ones count as 0.",
vname="Map of set cells",
variants=[dict(
name="Two-dimensional array",
idea="Reserve all cells and compute the position from the name.",
approach=r'''
**Direct access.** The letter gives the column, the number the row. No hashing is needed, but all `26 · rows` cells take memory at once.

* Time: **O(1)** — per call; creating the sheet takes O(26 · rows).
* Space: **O(26 · rows)** — the whole sheet.
''',
tc="1", sc="n",
java=r'''
public class Spreadsheet {

    private final int[][] sheet;

    public Spreadsheet(int rows) {
        sheet = new int[rows + 1][26];
    }

    public void setCell(String cell, int value) {
        sheet[Integer.parseInt(cell.substring(1))][cell.charAt(0) - 'A'] = value;
    }

    public void resetCell(String cell) {
        setCell(cell, 0);
    }

    public int getValue(String formula) {
        int sum = 0;
        for (String s : formula.substring(1).split("\\+"))
            sum += Character.isLetter(s.charAt(0)) ? sheet[Integer.parseInt(s.substring(1))][s.charAt(0) - 'A'] : Integer.parseInt(s);
        return sum;
    }
}
''',
trace=r'''
function run(O) {
  const G = [...Array(3)].map(() => [0, 0, 0, 0]), P = x => [+x.slice(1) - 1, x.charCodeAt(0) - 65]; const V = h => A.grid('sheet (columns A to D, rows 1 to 3)', G, { hl: h }); A.step('All cells start with 0.', V({})); for (const [o, x, v] of O) { if (o !== 'get') { const [r, c] = P(x); G[r][c] = v || 0; A.step(o === 'set' ? `setCell(${x}, ${v}).` : `resetCell(${x}).`, V({ [`${r},${c}`]: 'cur' })); } else { const h = {}, q = x.slice(1).split('+').map(y => { if (!/[A-Z]/.test(y[0])) return +y; const [r, c] = P(y); h[`${r},${c}`] = 'ok'; return G[r][c]; }); A.step(`getValue("${x}") = ${q[0]} + ${q[1]} = ${q[0] + q[1]}.`, V(h), A.text('Result', q[0] + q[1], 'ok')); } }
}
A.scenario('Numbers and cells', '7 calls', () => run([['get', '=5+7'], ['set', 'A1', 10], ['get', '=A1+6'], ['set', 'B2', 15], ['get', '=A1+B2'], ['reset', 'A1'], ['get', '=A1+B2']]));
''',
)],
spec=r'''
A sheet has columns `A` to `Z` and rows `1` to `rows`. `setCell("B2", v)` stores a value, `resetCell("B2")` sets it to 0, and `getValue("=X+Y")` returns the sum of two operands, each a cell or a non-negative number.

**Example**
```
getValue("=5+7") → 12
setCell("A1", 10), getValue("=A1+6") → 16
setCell("B2", 15), getValue("=A1+B2") → 25
resetCell("A1"), getValue("=A1+B2") → 15
```

**Constraints**
* `1 <= rows <= 1000`, up to `10^4` calls
''',
approach=r'''
**Hash map by name.** The cell name is the key. For a formula, split at `+` and evaluate both operands: a capital letter at the start means a cell, otherwise parse the number.

* Time: **O(1)** — per call; the names and numbers are short.
* Space: **O(c)** — `c` cells that have been set.
''',
tc="1", sc="n",
java=r'''
public class Spreadsheet {

    private final MyHashMap<String, Integer> cells = new MyHashMap<>();

    public Spreadsheet(int rows) {
    }

    public void setCell(String cell, int value) {
        cells.put(cell, value);
    }

    public void resetCell(String cell) {
        cells.remove(cell);
    }

    public int getValue(String formula) {
        int plus = formula.indexOf('+');
        return operand(formula.substring(1, plus)) + operand(formula.substring(plus + 1));
    }

    private int operand(String s) {
        return Character.isLetter(s.charAt(0)) ? cells.getOrDefault(s, 0) : Integer.parseInt(s);
    }
}
''',
test=r'''
class SpreadsheetTest {

    @Test
    void examples() {
        Spreadsheet s = new Spreadsheet(3);
        assertEquals(12, s.getValue("=5+7"));
        s.setCell("A1", 10);
        assertEquals(16, s.getValue("=A1+6"));
        s.setCell("B2", 15);
        assertEquals(25, s.getValue("=A1+B2"));
        s.resetCell("A1");
        assertEquals(15, s.getValue("=A1+B2"));
        assertEquals(0, s.getValue("=C3+Z1"));
    }
}
''',
trace=r'''
function run(O) {
  const c = {}; A.step('No cell is set.', A.map('cells', c)); for (const [o, x, v] of O) { if (o === 'set') { c[x] = v; A.step(`setCell(${x}, ${v}).`, A.map('cells', c, { hl: x })); } else if (o === 'reset') { delete c[x]; A.step(`resetCell(${x}): remove it.`, A.map('cells', c)); } else { const p = x.slice(1).split('+'), q = p.map(y => (/[A-Z]/.test(y[0]) ? c[y] || 0 : +y)); A.step(`getValue("${x}"): ${p.map((y, i) => (y === String(q[i]) ? `${y} is a number` : `${y} is ${q[i]}`)).join(', ')}. Sum ${q[0] + q[1]}.`, A.map('cells', c, { hl: p.find(y => c[y] !== undefined) }), A.text('Result', q[0] + q[1], 'ok')); } }
}
A.scenario('Numbers and cells', '8 calls', () => run([['get', '=5+7'], ['set', 'A1', 10], ['get', '=A1+6'], ['set', 'B2', 15], ['get', '=A1+B2'], ['reset', 'A1'], ['get', '=A1+B2']]));
A.scenario('Cells that were never set', '4 calls', () => run([['get', '=C3+4'], ['set', 'C3', 9], ['get', '=C3+C3'], ['get', '=D1+C3']]));
'''),

P(num=1383, slug="maximum-performance-of-a-team", title="Maximum Performance of a Team", diff="Hard", topic="Heap", cls="MaxTeamPerformance",
idea="Take the engineers by falling efficiency and keep the k fastest so far.",
vname="Fix the lowest efficiency",
variants=[dict(
name="Collect candidates per minimum",
idea="For each engineer as the minimum, sort the speeds of all who are at least as efficient.",
approach=r'''
**Direct solution.** For the efficiency of engineer `i`, everybody with at least this value is allowed. Take the `k` highest speeds among them.

* Time: **O(n² log n)** — a sort per engineer.
* Space: **O(n)** — the candidates.
''',
tc="n2", sc="n",
java=r'''
public class MaxTeamPerformance {

    public int maxPerformance(int n, int[] speed, int[] efficiency, int k) {
        long best = 0;
        for (int i = 0; i < n; i++) {
            List<Integer> speeds = new ArrayList<>();
            for (int j = 0; j < n; j++) if (efficiency[j] >= efficiency[i]) speeds.add(speed[j]);
            speeds.sort(Comparator.reverseOrder());
            long sum = 0;
            for (int j = 0; j < Math.min(k, speeds.size()); j++) sum += speeds.get(j);
            best = Math.max(best, sum * efficiency[i]);
        }
        return (int) (best % 1_000_000_007);
    }
}
''',
trace=r'''
function run(s, e, k) {
  let b = 0; A.step('Let each engineer have the lowest efficiency.', A.arr('speed', s), A.arr('efficiency', e)); e.forEach((x, i) => { const c = s.map((_, j) => j).filter(j => e[j] >= x).sort((p, q) => s[q] - s[p]).slice(0, k), t = c.reduce((p, j) => p + s[j], 0); b = Math.max(b, t * x); A.step(`Efficiency ${x} or more: best speeds ${c.map(j => s[j]).join(', ')}, ${t} × ${x} = ${t * x}.`, A.arr('speed', s, { hl: Object.fromEntries(c.map(j => [j, 'ok'])) }), A.arr('efficiency', e, { hl: { ...Object.fromEntries(e.map((y, j) => [j, y >= x ? 'sel' : ''])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Best performance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Teams of two', 'k = 2', () => run([2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 2));
''',
)],
spec=r'''
Choose at most `k` of `n` engineers. The performance is the sum of their speeds times the lowest efficiency among them. Return the largest performance modulo `10^9 + 7`.

**Example**
```
speed = [2,10,3,1,5,8], efficiency = [5,4,3,9,7,2]
k = 2 → 60   (speeds 10 and 5, efficiency 4)
k = 3 → 68
```

**Constraints**
* `1 <= k <= n <= 10^5`
''',
approach=r'''
**Sort by efficiency.** Going down, the current engineer has the lowest efficiency of all seen so far. The best team with this minimum has the `k` largest speeds among them, kept in a min-heap whose smallest speed is dropped when it gets too large. Compare with full `long` values and reduce only at the end.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.
''',
tc="nlogn", sc="n",
java=r'''
public class MaxTeamPerformance {

    public int maxPerformance(int n, int[] speed, int[] efficiency, int k) {
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(efficiency[b], efficiency[a]));
        PriorityQueue<Integer> team = new PriorityQueue<>();
        long sum = 0, best = 0;
        for (int i : order) {
            team.add(speed[i]);
            sum += speed[i];
            if (team.size() > k) sum -= team.poll();
            best = Math.max(best, sum * efficiency[i]);
        }
        return (int) (best % 1_000_000_007);
    }
}
''',
test=r'''
class MaxTeamPerformanceTest {

    private final MaxTeamPerformance solution = new MaxTeamPerformance();

    @Test
    void examples() {
        assertEquals(60, solution.maxPerformance(6, new int[]{2, 10, 3, 1, 5, 8}, new int[]{5, 4, 3, 9, 7, 2}, 2));
        assertEquals(68, solution.maxPerformance(6, new int[]{2, 10, 3, 1, 5, 8}, new int[]{5, 4, 3, 9, 7, 2}, 3));
        assertEquals(72, solution.maxPerformance(6, new int[]{2, 10, 3, 1, 5, 8}, new int[]{5, 4, 3, 9, 7, 2}, 4));
    }
}
''',
trace=r'''
function run(s, e, k) {
  const o = s.map((_, i) => i).sort((a, b) => e[b] - e[a]), L = o.map(i => `speed ${s[i]}, eff. ${e[i]}`), h = []; let b = 0; A.step('Sort by falling efficiency.', A.arr('engineers', L, { noIdx: true })); o.forEach((i, p) => { h.push(s[i]); h.sort((x, y) => x - y); const d = h.length > k ? h.shift() : null, t = h.reduce((x, y) => x + y, 0), v = t * e[i], w = v > b; b = Math.max(b, v); A.step(`Lowest efficiency ${e[i]}: ${d !== null ? `drop speed ${d}. ` : ''}${t} × ${e[i]} = ${v}${w ? ', new best' : ''}.`, A.arr('engineers', L, { noIdx: true, hl: { [p]: 'cur' } }), A.arr('fastest speeds', h, { noIdx: true }), A.vars({ best: b })); }); A.step(`Best performance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Teams of two', 'k = 2', () => run([2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 2));
A.scenario('Teams of three', 'k = 3', () => run([2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 3));
'''),

P(num=1839, slug="longest-substring-of-all-vowels-in-order", title="Longest Substring Of All Vowels in Order", diff="Medium", topic="Sliding Window", cls="LongestVowelsInOrder",
idea="In a run that never falls, five different vowels mean that all are there in order.",
vname="Count length and kinds",
variants=[dict(
name="Expect the vowels one after another",
idea="From each a, read as many of every vowel as possible in the fixed order.",
approach=r'''
**Five loops.** At an `a`, skip all `a`, then all `e`, and so on. If every vowel occurred at least once, the length counts. Continue where the reading stopped, since nothing before it can start a longer one.

* Time: **O(n)** — the reader never goes back.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongestVowelsInOrder {

    public int longestBeautifulSubstring(String word) {
        int best = 0, n = word.length();
        for (int i = 0; i < n; ) {
            if (word.charAt(i) != 'a') {
                i++;
                continue;
            }
            int start = i, kinds = 0;
            for (char v : "aeiou".toCharArray()) {
                if (i == n || word.charAt(i) != v) break;
                kinds++;
                while (i < n && word.charAt(i) == v) i++;
            }
            if (kinds == 5) best = Math.max(best, i - start);
        }
        return best;
    }
}
''',
trace=r'''
function run(w) {
  let b = 0, i = 0; A.step('Look for an a, then read e, i, o, u in this order.', A.chars('word', w)); while (i < w.length) { if (w[i] !== 'a') { A.step(`${w[i]} cannot be the start.`, A.chars('word', w, { hl: { [i]: 'bad' } })); i++; continue; } const s = i; let k = 0, m = ''; for (const v of 'aeiou') { if (w[i] !== v) { m = v; break; } k++; while (w[i] === v) i++; } if (k === 5) b = Math.max(b, i - s); A.step(k === 5 ? `From ${s} to ${i - 1}: all vowels, length ${i - s}.` : `From ${s} to ${i - 1}: then ${m} is missing.`, A.chars('word', w, { range: [s, i - 1], hl: Object.fromEntries([...Array(i - s).keys()].map(q => [s + q, k === 5 ? 'ok' : 'cur'])) }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two candidates', '"aeiouuaaeiiou"', () => run('aeiouuaaeiiou'));
A.scenario('Wrong start', '"eiouaeioau"', () => run('eiouaeioau'));
''',
)],
spec=r'''
A string is beautiful if it contains all vowels `a e i o u` and they are in alphabetical order. Return the length of the longest beautiful substring of `word` (only vowels), or 0.

**Example**
```
"aeiaaioaaaaeiiiiouuuooaauuaeiu" → 13
"aeeeiiiioooauuuaeiou"           → 5
"a"                              → 0
```

**Constraints**
* `1 <= word.length <= 5 * 10^5`
''',
approach=r'''
**Compare with the previous letter.** While the letters do not fall, the run goes on; a larger letter is a new kind. A smaller letter starts a new run. With five kinds the run must begin with `a` and contain everything.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongestVowelsInOrder {

    public int longestBeautifulSubstring(String word) {
        int best = 0, length = 1, kinds = 1;
        for (int i = 1; i < word.length(); i++) {
            char last = word.charAt(i - 1), c = word.charAt(i);
            if (c < last) length = kinds = 0;
            length++;
            if (c != last) kinds++;
            if (kinds == 5) best = Math.max(best, length);
        }
        return best;
    }
}
''',
test=r'''
class LongestVowelsInOrderTest {

    private final LongestVowelsInOrder solution = new LongestVowelsInOrder();

    @Test
    void examples() {
        assertEquals(13, solution.longestBeautifulSubstring("aeiaaioaaaaeiiiiouuuooaauuaeiu"));
        assertEquals(5, solution.longestBeautifulSubstring("aeeeiiiioooauuuaeiou"));
        assertEquals(0, solution.longestBeautifulSubstring("a"));
        assertEquals(0, solution.longestBeautifulSubstring("eiou"));
    }
}
''',
trace=r'''
function run(w) {
  let b = 0, l = 1, k = 1; A.step('Start with the first letter.', A.chars('word', w, { hl: { 0: 'cur' } }), A.vars({ length: 1, kinds: 1 })); for (let i = 1; i < w.length; i++) { const r = w[i] < w[i - 1]; if (r) l = k = 0; l++; if (w[i] !== w[i - 1]) k++; if (k === 5) b = Math.max(b, l); A.step(r ? `${w[i]} comes before ${w[i - 1]}: start again.` : w[i] === w[i - 1] ? `Another ${w[i]}.` : `${w[i]} is a new kind.${k === 5 ? ' All five are there!' : ''}`, A.chars('word', w, { range: [i - l + 1, i], hl: { [i]: r ? 'bad' : k === 5 ? 'ok' : 'cur' } }), A.vars({ length: l, kinds: k, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two candidates', '"aeiouuaaeiiou"', () => run('aeiouuaaeiiou'));
A.scenario('Never complete', '"aeioaeiu"', () => run('aeioaeiu'));
'''),

P(num=1559, slug="detect-cycles-in-2d-grid", title="Detect Cycles in 2D Grid", diff="Medium", topic="Union Find", cls="CyclesInGrid",
idea="An edge between two cells that are already connected closes a cycle.",
vname="Union with right and lower neighbour",
variants=[dict(
name="Depth-first search with the previous cell",
idea="A visited cell that is not the one we came from proves a cycle.",
approach=r'''
**Search each region.** From each unvisited cell, visit all equal neighbours. Skip only the cell from which we came; any other visited neighbour is reached in a second way. An explicit stack avoids deep recursion.

* Time: **O(m · n)** — each cell once.
* Space: **O(m · n)** — marks and stack.
''',
tc="n2", sc="n2",
java=r'''
public class CyclesInGrid {

    public boolean containsCycle(char[][] grid) {
        int m = grid.length, n = grid[0].length;
        boolean[] seen = new boolean[m * n];
        int[][] directions = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
        for (int start = 0; start < m * n; start++) {
            if (seen[start]) continue;
            seen[start] = true;
            Deque<int[]> stack = new ArrayDeque<>(List.of(new int[]{start, -1}));
            while (!stack.isEmpty()) {
                int[] s = stack.pop();
                int r = s[0] / n, c = s[0] % n;
                for (int[] d : directions) {
                    int x = r + d[0], y = c + d[1], to = x * n + y;
                    if (x < 0 || y < 0 || x == m || y == n || grid[x][y] != grid[r][c] || to == s[1]) continue;
                    if (seen[to]) return true;
                    seen[to] = true;
                    stack.push(new int[]{to, s[0]});
                }
            }
        }
        return false;
    }
}
''',
trace=r'''
function run(R) {
  const m = R.length, n = R[0].length, G = R.map(r => [...r]), S = {}; A.step('Search every region of equal letters.', A.grid('grid', G)); for (let i = 0; i < m * n; i++) { const k0 = `${Math.floor(i / n)},${i % n}`; if (S[k0]) continue; S[k0] = 'sel'; const Q = [[Math.floor(i / n), i % n, -1, -1]]; while (Q.length) { const [r, c, a, b] = Q.pop(), h = {}; for (const [x, y] of [[r, c + 1], [r + 1, c], [r, c - 1], [r - 1, c]]) { if (x < 0 || y < 0 || x >= m || y >= n || R[x][y] !== R[r][c] || (x === a && y === b)) continue; if (S[`${x},${y}`]) { A.step(`From (${r}, ${c}), the neighbour (${x}, ${y}) was visited already: a cycle.`, A.grid('grid', G, { hl: { ...S, [`${r},${c}`]: 'cur', [`${x},${y}`]: 'ok' } }), A.text('Result', true, 'ok')); return; } S[`${x},${y}`] = 'sel'; h[`${x},${y}`] = 'alt'; Q.push([x, y, r, c]); } A.step(`Visit (${r}, ${c}): ${Object.keys(h).length} new neighbour${Object.keys(h).length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...S, ...h, [`${r},${c}`]: 'cur' } })); } } A.step('All cells are visited without a cycle.', A.text('Result', false, 'bad'));
}
A.scenario('Ring of a', '3 × 3', () => run(['aaa', 'aba', 'aaa']));
A.scenario('Almost a ring', '3 × 3', () => run(['abb', 'bzb', 'bba']));
''',
)],
spec=r'''
Return whether the grid contains a cycle of cells with the same letter: at least 4 cells, moving in four directions, without going straight back to the previous cell.

**Example**
```
[[a,a,a,a],[a,b,b,a],[a,b,b,a],[a,a,a,a]] → true
[[a,b,b],[b,z,b],[b,b,a]]                 → false
```

**Constraints**
* `1 <= m, n <= 500`
''',
approach=r'''
**Each edge once.** Connect every cell with its right and its lower neighbour if the letters are equal. If both already belong to the same group, there are now two different ways between them: a cycle. Cycles in a grid automatically have at least 4 cells.

* Time: **O(m · n)** — practically; two unions per cell with path halving.
* Space: **O(m · n)** — the parent array.
''',
tc="n2", sc="n2",
java=r'''
public class CyclesInGrid {

    public boolean containsCycle(char[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[] parent = new int[m * n];
        for (int i = 0; i < parent.length; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (c + 1 < n && grid[r][c] == grid[r][c + 1] && !union(parent, r * n + c, r * n + c + 1)) return true;
                if (r + 1 < m && grid[r][c] == grid[r + 1][c] && !union(parent, r * n + c, r * n + n + c)) return true;
            }
        }
        return false;
    }

    private boolean union(int[] parent, int a, int b) {
        a = find(parent, a);
        b = find(parent, b);
        parent[a] = b;
        return a != b;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class CyclesInGridTest {

    private final CyclesInGrid solution = new CyclesInGrid();

    private boolean solve(String... rows) {
        char[][] g = new char[rows.length][];
        for (int i = 0; i < g.length; i++) g[i] = rows[i].toCharArray();
        return solution.containsCycle(g);
    }

    @Test
    void examples() {
        assertTrue(solve("aaaa", "abba", "abba", "aaaa"));
        assertTrue(solve("ccca", "cdcc", "ccec", "fccc"));
        assertFalse(solve("abb", "bzb", "bba"));
        assertFalse(solve("aaa"));
    }
}
''',
trace=r'''
function run(R) {
  const m = R.length, n = R[0].length, p = [...Array(m * n).keys()], f = x => (p[x] === x ? x : f(p[x])), G = R.map(r => [...r]), K = i => `${Math.floor(i / n)},${i % n}`; A.step('Connect equal neighbours to the right and below.', A.grid('grid', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { const a = r * n + c, E = []; if (c + 1 < n && R[r][c] === R[r][c + 1]) E.push(a + 1); if (r + 1 < m && R[r][c] === R[r + 1][c]) E.push(a + n); for (const b of E) { if (f(a) === f(b)) { const g = f(a), hl = Object.fromEntries(p.map((_, i) => [K(i), f(i) === g ? 'sel' : ''])); A.step(`(${K(a)}) and (${K(b)}) are connected already: a cycle.`, A.grid('grid', G, { hl: { ...hl, [K(a)]: 'ok', [K(b)]: 'ok' } }), A.text('Result', true, 'ok')); return; } p[f(a)] = f(b); } if (E.length) A.step(`(${K(a)}): connect with ${E.map(b => `(${K(b)})`).join(' and ')}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(p.map((_, i) => [K(i), f(i) === f(a) ? 'sel' : ''])), [K(a)]: 'cur' } })); } A.step('No edge closed a cycle.', A.text('Result', false, 'bad'));
}
A.scenario('Ring of a', '3 × 3', () => run(['aaa', 'aba', 'aaa']));
A.scenario('Almost a ring', '3 × 3', () => run(['abb', 'bzb', 'bba']));
'''),

P(num=2616, slug="minimize-the-maximum-difference-of-pairs", title="Minimize the Maximum Difference of Pairs", diff="Medium", topic="Binary Search", cls="MinimizeMaxPairDifference",
idea="For a limit, pairing sorted neighbours from left to right gives the most pairs.",
vname="Search the difference, pair greedily",
variants=[dict(
name="DP over pairs",
idea="For each prefix and number of pairs, compute the smallest possible maximum.",
approach=r'''
**Pair or skip.** With the first `i` sorted numbers, either the last one stays alone, or it is paired with its neighbour: `max(difference, best with two fewer numbers and one pair fewer)`.

* Time: **O(n · p)** — each prefix and number of pairs.
* Space: **O(p)** — three rows.
''',
tc="n2", sc="n",
java=r'''
public class MinimizeMaxPairDifference {

    public int minimizeMax(int[] nums, int p) {
        Arrays.sort(nums);
        int none = Integer.MAX_VALUE;
        int[] before = new int[p + 1], last = new int[p + 1];
        Arrays.fill(before, 1, p + 1, none);
        Arrays.fill(last, 1, p + 1, none);
        for (int i = 1; i < nums.length; i++) {
            int[] now = new int[p + 1];
            for (int j = 1; j <= p; j++) now[j] = Math.min(last[j], Math.max(nums[i] - nums[i - 1], before[j - 1]));
            before = last;
            last = now;
        }
        return last[p];
    }
}
''',
trace=r'''
function run(a, p) {
  a = a.slice().sort((x, y) => x - y); const S = r => r.map(x => (x === Infinity ? '–' : x)); let b = [0, ...new Array(p).fill(Infinity)], l = b.slice(); A.step('Column j: smallest maximum with j pairs.', A.arr('nums', a), A.arr('best', S(l))); for (let i = 1; i < a.length; i++) { const n = [0]; for (let j = 1; j <= p; j++) n[j] = Math.min(l[j], Math.max(a[i] - a[i - 1], b[j - 1])); const h = Object.fromEntries(n.map((x, j) => [j, x !== l[j] ? 'ok' : ''])); A.step(`Pair ${a[i - 1]} and ${a[i]} (difference ${a[i] - a[i - 1]}), or leave ${a[i]} alone.`, A.arr('nums', a, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.arr('best', S(n), { hl: h })); b = l; l = n; } A.step(`Smallest possible maximum: ${l[p]}.`, A.text('Result', l[p], 'ok'));
}
A.scenario('Two pairs', 'p = 2', () => run([10, 1, 2, 7, 1, 3], 2));
''',
)],
spec=r'''
Form `p` pairs of indices, no index twice, so that the largest difference `|nums[i] - nums[j]|` of a pair is as small as possible. Return it (0 for `p = 0`).

**Example**
```
[10,1,2,7,1,3], p = 2 → 1
[4,2,1,2], p = 1      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= p <= n / 2`
''',
approach=r'''
**Binary search on the answer.** After sorting, good partners are neighbours. For a limit, go from left to right: if two neighbours differ by at most the limit, pair them and skip both, otherwise skip one. This greedy choice gives the largest number of pairs, and more limit never means fewer pairs.

* Time: **O(n log n + n log V)** — `V` is the range of values.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MinimizeMaxPairDifference {

    public int minimizeMax(int[] nums, int p) {
        Arrays.sort(nums);
        int lo = 0, hi = nums[nums.length - 1] - nums[0];
        while (lo < hi) {
            int limit = lo + (hi - lo) / 2, pairs = 0;
            for (int i = 1; i < nums.length; i++) {
                if (nums[i] - nums[i - 1] > limit) continue;
                pairs++;
                i++;
            }
            if (pairs >= p) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
}
''',
test=r'''
class MinimizeMaxPairDifferenceTest {

    private final MinimizeMaxPairDifference solution = new MinimizeMaxPairDifference();

    @Test
    void examples() {
        assertEquals(1, solution.minimizeMax(new int[]{10, 1, 2, 7, 1, 3}, 2));
        assertEquals(0, solution.minimizeMax(new int[]{4, 2, 1, 2}, 1));
        assertEquals(0, solution.minimizeMax(new int[]{1, 5}, 0));
        assertEquals(3, solution.minimizeMax(new int[]{10, 1, 2, 7, 1, 3}, 3));
    }
}
''',
trace=r'''
function run(a, p) {
  a = a.slice().sort((x, y) => x - y); let l = 0, h = a.at(-1) - a[0]; A.step('Sort the numbers.', A.arr('nums', a), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h) >> 1, hl = {}; let c = 0; for (let i = 1; i < a.length; i++) if (a[i] - a[i - 1] <= m) { hl[i] = hl[i - 1] = c % 2 ? 'alt' : 'ok'; c++; i++; } A.step(`Limit ${m}: ${c} pair${c === 1 ? '' : 's'}. ${c >= p ? 'Enough: try smaller.' : 'Too few: go larger.'}`, A.arr('nums', a, { hl }), A.vars({ low: l, high: h })); if (c >= p) h = m; else l = m + 1; } A.step(`Smallest possible maximum: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Two pairs', 'p = 2', () => run([10, 1, 2, 7, 1, 3], 2));
A.scenario('Everybody paired', 'p = 3', () => run([10, 1, 2, 7, 1, 3], 3));
'''),

P(num=1925, slug="count-square-sum-triples", title="Count Square Sum Triples", diff="Easy", topic="Math", cls="CountSquareTriples",
idea="For each pair of sides, check whether the root of the sum of squares is a whole number.",
vname="Compute c from a and b",
variants=[dict(
name="Two pointers for each c",
idea="For every c, find the pairs with the right sum like in a sorted array.",
approach=r'''
**Integers only.** For fixed `c`, start with `a = 1` and `b = c - 1`. If the sum of squares is too small, raise `a`; if too large, lower `b`; if equal, count two triples and move both.

* Time: **O(n²)** — a linear scan per `c`.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CountSquareTriples {

    public int countTriples(int n) {
        int count = 0;
        for (int c = 1; c <= n; c++) {
            for (int a = 1, b = c - 1; a < b; ) {
                int difference = a * a + b * b - c * c;
                if (difference == 0) count += 2;
                if (difference <= 0) a++;
                if (difference >= 0) b--;
            }
        }
        return count;
    }
}
''',
trace=r'''
function run(lo, n) {
  let k = 0; A.step('For each c, close in on a² + b² = c² from both sides.', A.vars({ n })); for (let c = lo; c <= n; c++) { let a = 1, b = c - 1; const L = [...Array(c - 1).keys()].map(i => i + 1); while (a < b) { const d = a * a + b * b - c * c; if (!d) k += 2; A.step(`c = ${c}: ${a}² + ${b}² = ${a * a + b * b}, ${d < 0 ? `less than ${c * c}: raise a` : d > 0 ? `more than ${c * c}: lower b` : 'exactly right, count two'}.`, A.arr('sides', L, { noIdx: true, hl: { [a - 1]: d ? 'cur' : 'ok', [b - 1]: d ? 'alt' : 'ok' } }), A.vars({ count: k })); if (d <= 0) a++; if (d >= 0) b--; } } A.step(`${k} triples with c from ${lo} to ${n}.`, A.text('Result', k, 'ok'));
}
A.scenario('Hypotenuse 5', 'c = 4 and 5', () => run(4, 5));
A.scenario('Hypotenuse 10', 'c = 10', () => run(10, 10));
''',
)],
spec=r'''
Return the number of triples `(a, b, c)` with `1 <= a, b, c <= n` and `a² + b² = c²`. `(3, 4, 5)` and `(4, 3, 5)` are different.

**Example**
```
n = 5  → 2
n = 10 → 4
```

**Constraints**
* `1 <= n <= 250`
''',
approach=r'''
**Two loops.** Take `a < b` only (equal sides are impossible, as √2 is irrational) and count each hit twice. The rounded root is checked by squaring it again.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CountSquareTriples {

    public int countTriples(int n) {
        int count = 0;
        for (int a = 1; a <= n; a++) {
            for (int b = a + 1; a * a + b * b <= n * n; b++) {
                int c = (int) Math.round(Math.sqrt(a * a + b * b));
                if (c * c == a * a + b * b) count += 2;
            }
        }
        return count;
    }
}
''',
test=r'''
class CountSquareTriplesTest {

    private final CountSquareTriples solution = new CountSquareTriples();

    @Test
    void examples() {
        assertEquals(2, solution.countTriples(5));
        assertEquals(4, solution.countTriples(10));
        assertEquals(0, solution.countTriples(4));
        assertEquals(8, solution.countTriples(15));
        assertEquals(330, solution.countTriples(250));
    }
}
''',
trace=r'''
function run(n) {
  let c = 0; const F = []; A.step(`Try all sides a < b with a² + b² ≤ ${n}².`, A.vars({ n })); for (let a = 1; a <= n; a++) { const B = []; let h = -1, z = 0; for (let b = a + 1; a * a + b * b <= n * n; b++) { B.push(b); const r = Math.round(Math.sqrt(a * a + b * b)); if (r * r === a * a + b * b) { h = b; z = r; c += 2; F.push(`${a}, ${b}, ${r}`); } } if (!B.length) break; A.step(h > 0 ? `a = ${a}: with b = ${h}, c = ${z} is a whole number. Count it twice.` : `a = ${a}: no b gives a whole number.`, A.arr('b', B, { noIdx: true, hl: { [B.indexOf(h)]: 'ok' } }), A.arr('found', F, { noIdx: true }), A.vars({ count: c })); } A.step(`${c} triples.`, A.text('Result', c, 'ok'));
}
A.scenario('Small limit', 'n = 10', () => run(10));
A.scenario('More triples', 'n = 15', () => run(15));
'''),

P(num=526, slug="beautiful-arrangement", title="Beautiful Arrangement", diff="Medium", topic="Backtracking", cls="BeautifulArrangement",
idea="Which numbers are used tells how many positions are filled, so the set alone is the state.",
vname="Bit mask DP",
variants=[dict(
name="Backtracking from the back",
idea="Fill the positions from the last one, where the fewest numbers fit.",
approach=r'''
**Swap in the array.** Position `i` tries every number still in the front part by swapping it there. High positions have few divisors and multiples, so wrong branches end early.

* Time: **O(k)** — `k` is the number of partial arrangements visited, far below n!.
* Space: **O(n)** — array and recursion.
''',
tc="exp", sc="n",
java=r'''
public class BeautifulArrangement {

    public int countArrangement(int n) {
        int[] numbers = new int[n + 1];
        for (int i = 1; i <= n; i++) numbers[i] = i;
        return fill(numbers, n);
    }

    private int fill(int[] a, int position) {
        if (position < 2) return 1;
        int ways = 0;
        for (int i = 1; i <= position; i++) {
            if (a[i] % position != 0 && position % a[i] != 0) continue;
            swap(a, i, position);
            ways += fill(a, position - 1);
            swap(a, i, position);
        }
        return ways;
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
''',
trace=r'''
function run(n) {
  const a = [...Array(n).keys()].map(i => i + 1); let k = 0; A.step('Fill the positions from the last to the first.', A.arr('numbers (position 1 first)', a, { noIdx: true })); (function f(p) { if (p < 2) { k++; A.step(`Position 1 takes anything: arrangement ${a.join(', ')}.`, A.arr('numbers (position 1 first)', a, { noIdx: true, hl: Object.fromEntries(a.map((_, i) => [i, 'ok'])) }), A.vars({ count: k })); return; } for (let i = 1; i <= p; i++) { const x = a[i - 1], o = x % p === 0 || p % x === 0; if (!o) continue; [a[i - 1], a[p - 1]] = [a[p - 1], a[i - 1]]; A.step(`Position ${p} takes ${x}.`, A.arr('numbers (position 1 first)', a, { noIdx: true, hl: { ...Object.fromEntries(a.map((_, j) => [j, j >= p ? 'sel' : ''])), [p - 1]: 'cur' } }), A.vars({ count: k })); f(p - 1); [a[i - 1], a[p - 1]] = [a[p - 1], a[i - 1]]; } })(n); A.step(`${k} arrangements.`, A.text('Result', k, 'ok'));
}
A.scenario('Four numbers', 'n = 4', () => run(4));
''',
)],
spec=r'''
Count the permutations of `1 … n` in which for every position `i` (from 1) either `perm[i]` is divisible by `i` or `i` is divisible by `perm[i]`.

**Example**
```
n = 2 → 2
n = 1 → 1
```

**Constraints**
* `1 <= n <= 15`
''',
approach=r'''
**Sets as numbers.** `ways[set]` is the number of ways to fill the first `|set|` positions with exactly these numbers. The next position is `|set| + 1`; add every unused number that fits there. Going through the sets in increasing order handles all smaller sets first.

* Time: **O(n · 2^n)** — each set with each number.
* Space: **O(2^n)** — one value per set.
''',
tc="exp", sc="exp",
java=r'''
public class BeautifulArrangement {

    public int countArrangement(int n) {
        int[] ways = new int[1 << n];
        ways[0] = 1;
        for (int set = 0; set < ways.length; set++) {
            if (ways[set] == 0) continue;
            int position = Integer.bitCount(set) + 1;
            for (int x = 1; x <= n; x++)
                if ((set >> x - 1 & 1) == 0 && (x % position == 0 || position % x == 0)) ways[set | 1 << x - 1] += ways[set];
        }
        return ways[ways.length - 1];
    }
}
''',
test=r'''
class BeautifulArrangementTest {

    private final BeautifulArrangement solution = new BeautifulArrangement();

    @Test
    void examples() {
        assertEquals(2, solution.countArrangement(2));
        assertEquals(1, solution.countArrangement(1));
        assertEquals(3, solution.countArrangement(3));
        assertEquals(8, solution.countArrangement(4));
        assertEquals(24679, solution.countArrangement(15));
    }
}
''',
trace=r'''
function run(n) {
  const w = new Array(1 << n).fill(0), N = s => [...Array(n).keys()].filter(i => s >> i & 1).map(i => i + 1).join(',') || '∅'; w[0] = 1; const V = hl => A.map('ways by set of used numbers', Object.fromEntries(w.map((x, s) => [N(s), x]).filter(e => e[1])), { hl }); A.step('Nothing is placed: one way.', V('∅')); for (let s = 0; s < w.length - 1; s++) { if (!w[s]) continue; const p = [...Array(n).keys()].filter(i => s >> i & 1).length + 1, f = []; for (let x = 1; x <= n; x++) if (!(s >> x - 1 & 1) && (x % p === 0 || p % x === 0)) { w[s | 1 << x - 1] += w[s]; f.push(x); } A.step(`Used {${N(s)}}: position ${p} can take ${f.join(', ') || 'nothing'}.`, V(N(s))); } A.step(`All numbers are placed in ${w.at(-1)} ways.`, A.text('Result', w.at(-1), 'ok'));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
A.scenario('Four numbers', 'n = 4', () => run(4));
'''),

P(num=1163, slug="last-substring-in-lexicographical-order", title="Last Substring in Lexicographical Order", diff="Hard", topic="Two Pointers", cls="LastSubstring",
idea="Keep the best start and a challenger; when they differ, whole blocks of starts can be skipped.",
vname="Compare two candidates",
variants=[dict(
name="Compare all suffixes",
idea="Keep the largest suffix while going through all starts.",
approach=r'''
**Direct comparison.** Compare the suffix at every start with the best one, without copying.

* Time: **O(n²)** — `n` comparisons that may take O(n), for example with equal letters.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class LastSubstring {

    public String lastSubstring(String s) {
        int best = 0;
        for (int i = 1; i < s.length(); i++) {
            int k = 0;
            while (i + k < s.length() && s.charAt(i + k) == s.charAt(best + k)) k++;
            if (i + k < s.length() && s.charAt(i + k) > s.charAt(best + k)) best = i;
        }
        return s.substring(best);
    }
}
''',
trace=r'''
function run(s) {
  let b = 0; A.step('Start with the whole string.', A.chars('s', s), A.vars({ best: s })); for (let i = 1; i < s.length; i++) { const w = s.slice(i) > s.slice(b); if (w) b = i; A.step(`"${s.slice(i)}" ${w ? 'is larger: the new best' : 'is not larger'}.`, A.chars('s', s, { range: [i, s.length - 1], hl: { [i]: w ? 'ok' : 'cur' } }), A.vars({ best: s.slice(b) })); } A.step(`Last substring: "${s.slice(b)}".`, A.text('Result', s.slice(b), 'ok'));
}
A.scenario('Repeating pattern', '"cacacb"', () => run('cacacb'));
''',
)],
spec=r'''
Return the substring of `s` that comes last in alphabetical order.

**Example**
```
"abab"     → "bab"
"leetcode" → "tcode"
```

**Constraints**
* `1 <= s.length <= 4 * 10^5`
''',
approach=r'''
**The answer is a suffix.** Extending a substring makes it larger, so only the start matters. Compare the suffixes at `best` and `next` letter by letter; they agree for `same` letters. If `best` has the larger letter, no start within `next … next + same` can win, so `next` jumps behind them. If `next` has the larger one, no start within `best … best + same` can win.

* Time: **O(n)** — every comparison moves one of the starts forward.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class LastSubstring {

    public String lastSubstring(String s) {
        int best = 0, next = 1, same = 0;
        while (next + same < s.length()) {
            char a = s.charAt(best + same), b = s.charAt(next + same);
            if (a == b) {
                same++;
                continue;
            }
            if (a > b) next += same + 1;
            else {
                best = Math.max(best + same + 1, next);
                next = best + 1;
            }
            same = 0;
        }
        return s.substring(best);
    }
}
''',
test=r'''
class LastSubstringTest {

    private final LastSubstring solution = new LastSubstring();

    @Test
    void examples() {
        assertEquals("bab", solution.lastSubstring("abab"));
        assertEquals("tcode", solution.lastSubstring("leetcode"));
        assertEquals("zz", solution.lastSubstring("azbzz"));
        assertEquals("aaaa", solution.lastSubstring("aaaa"));
        assertEquals("cb", solution.lastSubstring("cacacb"));
    }
}
''',
trace=r'''
function run(s) {
  let i = 0, j = 1, k = 0; const V = c => A.chars('s', s, { range: [i, Math.min(i + k, s.length - 1)], hl: { ...Object.fromEntries([...Array(k).keys()].flatMap(q => [[i + q, 'sel'], [j + q, 'alt']])), [i + k]: c, [j + k]: c } }); A.step('Compare the suffix from 0 with the one from 1.', V('cur')); while (j + k < s.length) { const a = s[i + k], b = s[j + k]; if (a === b) { A.step(`Both have ${a}: compare the next letters.`, V('cur'), A.vars({ best: i, next: j, same: k + 1 })); k++; continue; } const v = V(a > b ? 'ok' : 'bad'); let t; if (a > b) { t = `${a} beats ${b}: starts ${j} to ${j + k} cannot win.`; j += k + 1; } else { t = `${b} beats ${a}: starts ${i} to ${i + k} cannot win.`; i = Math.max(i + k + 1, j); j = i + 1; } k = 0; A.step(t, v, A.vars({ best: i, next: j })); } A.step(`Last substring: "${s.slice(i)}".`, A.text('Result', s.slice(i), 'ok'));
}
A.scenario('Repeating pattern', '"cacacb"', () => run('cacacb'));
A.scenario('A word', '"leetcode"', () => run('leetcode'));
'''),

P(num=2861, slug="maximum-number-of-alloys", title="Maximum Number of Alloys", diff="Medium", topic="Binary Search", cls="MaximumAlloys",
idea="The price for x alloys grows with x, so search the largest affordable number for each machine.",
vname="Search the number per machine",
variants=[dict(
name="Use up the stock, then divide",
idea="Sort the metals by when their stock runs out; between two such points the price per alloy is constant.",
approach=r'''
**Piecewise linear price.** Metal `j` is free for the first `stock / need` alloys. Sort the metals by this number. After a metal runs out, each further alloy costs `need · cost` more. Walk through the segments and see how far the budget reaches.

* Time: **O(k · n log n)** — sorting per machine.
* Space: **O(n)** — the sorted order.
''',
tc="nlogn", sc="n",
java=r'''
public class MaximumAlloys {

    public int maxNumberOfAlloys(int n, int k, int budget, List<List<Integer>> composition, List<Integer> stock, List<Integer> cost) {
        int best = 0;
        for (List<Integer> need : composition) {
            Integer[] order = new Integer[n];
            for (int j = 0; j < n; j++) order[j] = j;
            Arrays.sort(order, Comparator.comparingInt(j -> stock.get(j) / need.get(j)));
            long rate = 0, fixed = 0; // price for x alloys: rate * x - fixed
            long reachable = 0;
            for (int i = 0; i < n; i++) {
                int j = order[i];
                rate += (long) need.get(j) * cost.get(j);
                fixed += (long) stock.get(j) * cost.get(j);
                long x = (budget + fixed) / rate, runsOut = i + 1 < n ? stock.get(order[i + 1]) / need.get(order[i + 1]) : Long.MAX_VALUE;
                reachable = Math.max(stock.get(j) / need.get(j), Math.min(x, runsOut));
                if (x <= runsOut) break;
            }
            best = (int) Math.max(best, reachable);
        }
        return best;
    }
}
''',
trace=r'''
function run(B, C, S, K) {
  let b = 0; A.step('Each metal is free until its stock runs out.', C.map((c, i) => A.arr(`machine ${i} needs`, c)), A.arr('stock', S), A.arr('cost', K)); C.forEach((c, i) => { const f = c.map((q, j) => Math.floor(S[j] / q)), o = c.map((_, j) => j).sort((x, y) => f[x] - f[y]); let r = 0, F = 0, g = 0; A.step(`Machine ${i}: the stock is enough for ${f.join(', ')} alloys.`, A.arr('free alloys per metal', f)); for (let t = 0; t < o.length; t++) { const j = o[t]; r += c[j] * K[j]; F += S[j] * K[j]; const x = Math.floor((B + F) / r), e = t + 1 < o.length ? f[o[t + 1]] : Infinity; g = Math.max(f[j], Math.min(x, e)); A.step(`Metal ${j} has to be bought: x alloys cost ${r}x${F ? ` − ${F}` : ''}. The budget reaches ${x}${x > e ? `, but at ${e} the next metal runs out` : ''}.`, A.arr('free alloys per metal', f, { hl: { [j]: 'cur' } }), A.vars({ reachable: g })); if (x <= e) break; } b = Math.max(b, g); }); A.step(`${b} alloys.`, A.text('Result', b, 'ok'));
}
A.scenario('A large stock', 'budget 15', () => run(15, [[1, 1, 1], [1, 1, 10]], [0, 0, 100], [1, 2, 3]));
A.scenario('Some of everything', 'budget 10', () => run(10, [[2, 1], [1, 2]], [4, 3], [2, 1]));
''',
)],
spec=r'''
Machine `i` needs `composition[i][j]` units of metal `j` per alloy. `stock[j]` units are available, more cost `cost[j]` each. All alloys must come from a single machine. Return the largest number for a total price of at most `budget`.

**Example**
```
composition = [[1,1,1],[1,1,10]], stock = [0,0,0], cost = [1,2,3], budget = 15   → 2
composition = [[1,1,1],[1,1,10]], stock = [0,0,100], cost = [1,2,3], budget = 15 → 5
```

**Constraints**
* `1 <= n, k <= 100`, `budget, stock[j] <= 10^8`
''',
approach=r'''
**Binary search on the answer.** For `x` alloys, metal `j` costs `max(0, x · need - stock) · cost`. At most `stock + budget` alloys are possible, since each needs at least one unit of the first metal. Start the search for each machine at the best number so far.

* Time: **O(k · n · log V)** — `V` is at most 2 · 10^8.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MaximumAlloys {

    public int maxNumberOfAlloys(int n, int k, int budget, List<List<Integer>> composition, List<Integer> stock, List<Integer> cost) {
        int best = 0;
        for (List<Integer> machine : composition) {
            int lo = best, hi = stock.getFirst() + budget;
            while (lo < hi) {
                int alloys = lo + (hi - lo + 1) / 2;
                long price = 0;
                for (int j = 0; j < n && price <= budget; j++)
                    price += Math.max(0, (long) alloys * machine.get(j) - stock.get(j)) * cost.get(j);
                if (price <= budget) lo = alloys;
                else hi = alloys - 1;
            }
            best = lo;
        }
        return best;
    }
}
''',
test=r'''
class MaximumAlloysTest {

    private final MaximumAlloys solution = new MaximumAlloys();

    @Test
    void examples() {
        assertEquals(2, solution.maxNumberOfAlloys(3, 2, 15, List.of(List.of(1, 1, 1), List.of(1, 1, 10)), List.of(0, 0, 0), List.of(1, 2, 3)));
        assertEquals(5, solution.maxNumberOfAlloys(3, 2, 15, List.of(List.of(1, 1, 1), List.of(1, 1, 10)), List.of(0, 0, 100), List.of(1, 2, 3)));
        assertEquals(2, solution.maxNumberOfAlloys(2, 3, 10, List.of(List.of(2, 1), List.of(1, 2), List.of(1, 1)), List.of(1, 1), List.of(5, 5)));
        assertEquals(0, solution.maxNumberOfAlloys(1, 1, 0, List.of(List.of(1)), List.of(0), List.of(1)));
    }
}
''',
trace=r'''
function run(B, C, S, K) {
  let b = 0; A.step(`Budget ${B}. Find the best machine.`, C.map((c, i) => A.arr(`machine ${i} needs`, c)), A.arr('stock', S), A.arr('cost', K)); C.forEach((c, i) => { let l = b, h = S[0] + B; while (l < h) { const x = Math.floor((l + h + 1) / 2), y = c.map((q, j) => Math.max(0, q * x - S[j])), p = y.reduce((t, q, j) => t + q * K[j], 0), o = p <= B; A.step(`Machine ${i}, ${x} alloys: price ${p}. ${o ? 'Affordable.' : 'Too expensive.'}`, A.arr(`machine ${i} needs`, c), A.arr('units to buy', y, { hl: Object.fromEntries(y.map((q, j) => [j, q ? (o ? 'cur' : 'bad') : 'ok'])) }), A.vars({ low: l, high: h })); if (o) l = x; else h = x - 1; } A.step(l > b ? `Machine ${i} makes ${l} alloys: the best so far.` : `Machine ${i} is not better than ${b}.`, A.vars({ best: l })); b = l; }); A.step(`${b} alloys.`, A.text('Result', b, 'ok'));
}
A.scenario('Nothing in stock', 'budget 15', () => run(15, [[1, 1, 1], [1, 1, 10]], [0, 0, 0], [1, 2, 3]));
A.scenario('A large stock', 'budget 15', () => run(15, [[1, 1, 1], [1, 1, 10]], [0, 0, 100], [1, 2, 3]));
'''),
]
