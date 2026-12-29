"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
257: {"variants": [dict(
name="Stack with texts",
idea="Keep each waiting node together with the text of its path.",
approach=r'''
**Iterative.** A stack holds nodes, a second one the text up to each node. The right child is pushed first, so that the left side is finished first. Each entry carries its whole text.

* Time: **O(n · h)** — one text of length up to `h` per node.
* Space: **O(n · h)** — the texts on the stack.
''',
tc="n2", sc="n2",
java=r'''
public class BinaryTreePaths {

    public List<String> binaryTreePaths(TreeNode root) {
        List<String> out = new ArrayList<>();
        Deque<TreeNode> nodes = new ArrayDeque<>(List.of(root));
        Deque<String> texts = new ArrayDeque<>(List.of("" + root.val));
        while (!nodes.isEmpty()) {
            TreeNode node = nodes.pop();
            String text = texts.pop();
            if (node.left == null && node.right == null) out.add(text);
            for (TreeNode child : new TreeNode[]{node.right, node.left}) {
                if (child == null) continue;
                nodes.push(child);
                texts.push(text + "->" + child.val);
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), S = [[R, String(R.val)]], O = []; const W = () => [A.stack('waiting paths', S.map(s => s[1])), A.arr('found', O, { noIdx: true })]; A.step('Begin with the root.', A.tree('tree', R), W()); while (S.length) { const [x, t] = S.pop(), l = !x.left && !x.right; if (l) O.push(t); for (const c of [x.right, x.left]) if (c) S.push([c, `${t}->${c.val}`]); A.step(l ? `${x.val} is a leaf: the path ${t} is complete.` : `${x.val}: extend ${t} by each child.`, A.tree('tree', R, { hl: { [x.id]: l ? 'ok' : 'cur' } }), W()); } A.step(`${O.length} path${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two paths', '[1,2,3,null,5]', () => run([1, 2, 3, null, 5]));
A.scenario('Four levels', '[4,2,6,1,3,null,7]', () => run([4, 2, 6, 1, 3, null, 7]));
''',
)], },
304: {"variants": [dict(
name="Add the cells directly",
idea="Go through the whole region for each question.",
approach=r'''
**No preparation.** Good if there are only a few questions about small regions.

* Time: **O(m · n)** — for `sumRegion` in the worst case.
* Space: **O(1)** — only a reference to the matrix.
''',
tc="n2", sc="1",
java=r'''
public class NumMatrix {

    private final int[][] matrix;

    public NumMatrix(int[][] matrix) {
        this.matrix = matrix;
    }

    public int sumRegion(int row1, int col1, int row2, int col2) {
        int sum = 0;
        for (int r = row1; r <= row2; r++) for (int c = col1; c <= col2; c++) sum += matrix[r][c];
        return sum;
    }
}
''',
trace=r'''
function run(M, [a, b, c, d]) {
  let s = 0; const D = {}; A.step(`Rows ${a} to ${c}, columns ${b} to ${d}.`, A.grid('matrix', M)); for (let r = a; r <= c; r++) for (let k = b; k <= d; k++) { s += M[r][k]; A.step(`Add ${M[r][k]}: ${s}.`, A.grid('matrix', M, { hl: { ...D, [`${r},${k}`]: 'cur' } }), A.vars({ sum: s })); D[`${r},${k}`] = 'ok'; } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Nine cells', 'sumRegion(2, 1, 4, 3)', () => run([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]], [2, 1, 4, 3]));
''',
), dict(
name="Prefix sums per row",
idea="Every row of the region is a difference of two values.",
approach=r'''
**One dimension prepared.** `sums[r][c]` is the sum of the first `c` numbers in row `r`. A region with `h` rows needs `h` subtractions.

* Time: **O(m)** — for `sumRegion`; the preparation takes O(m · n).
* Space: **O(m · n)** — the sums.
''',
tc="n", sc="n2",
java=r'''
public class NumMatrix {

    private final int[][] sums;

    public NumMatrix(int[][] matrix) {
        sums = new int[matrix.length][matrix[0].length + 1];
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++) sums[r][c + 1] = sums[r][c] + matrix[r][c];
    }

    public int sumRegion(int row1, int col1, int row2, int col2) {
        int sum = 0;
        for (int r = row1; r <= row2; r++) sum += sums[r][col2 + 1] - sums[r][col1];
        return sum;
    }
}
''',
trace=r'''
function run(M, [a, b, c, d]) {
  const S = M.map(r => { const s = [0]; r.forEach((x, i) => s.push(s[i] + x)); return s; }), H = {}; for (let r = a; r <= c; r++) for (let k = b; k <= d; k++) H[`${r},${k}`] = 'sel'; A.step('The region of the question.', A.grid('matrix', M, { hl: H })); S.forEach((s, r) => A.step(`Running sums of row ${r}.`, A.grid('matrix', M, { hl: Object.fromEntries(M[r].map((_, k) => [`${r},${k}`, 'cur'])) }), A.grid('sums', S.map((x, i) => (i <= r ? x : x.map(() => '')))))); let t = 0; for (let r = a; r <= c; r++) { const v = S[r][d + 1] - S[r][b]; t += v; A.step(`Row ${r}: ${S[r][d + 1]} - ${S[r][b]} = ${v}.`, A.grid('sums', S, { hl: { [`${r},${d + 1}`]: 'ok', [`${r},${b}`]: 'bad' } }), A.vars({ sum: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three rows', 'sumRegion(2, 1, 4, 3)', () => run([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]], [2, 1, 4, 3]));
''',
)], },
367: {"variants": [dict(
name="Subtract odd numbers",
idea="Squares are sums of consecutive odd numbers: 1, 1 + 3, 1 + 3 + 5, …",
approach=r'''
**Growing steps.** The difference between `r²` and `(r+1)²` is `2r + 1`. Subtract 1, 3, 5, … until nothing or less than nothing is left. No multiplication is needed, so nothing overflows.

* Time: **O(√n)** — one step per square; the chart shows the next larger class.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ValidPerfectSquare {

    public boolean isPerfectSquare(int num) {
        for (int odd = 1; num > 0; odd += 2) num -= odd;
        return num == 0;
    }
}
''',
trace=r'''
function run(n) {
  const S = []; A.step(`Subtract odd numbers from ${n}.`, A.vars({ rest: n })); let r = n; for (let o = 1; r > 0; o += 2) { r -= o; S.push(o); A.step(`Subtract ${o}: ${r} ${r < 0 ? 'is negative' : 'is left'}.`, A.arr('subtracted', S, { noIdx: true, hl: { [S.length - 1]: r < 0 ? 'bad' : 'cur' } }), A.vars({ rest: r, squares: S.length })); } A.step(r === 0 ? `Exactly 0: ${n} = ${S.length}².` : `0 was skipped: ${n} is no square.`, A.text('Result', r === 0, r === 0 ? 'ok' : 'bad'));
}
A.scenario('Square', 'num = 49', () => run(49));
A.scenario('No square', 'num = 14', () => run(14));
''',
)], },
931: {"variants": [dict(
name="Recursion",
idea="From each cell, go to the three cells below.",
approach=r'''
**Direct translation.** The best path from a cell is its value plus the smallest path from below. Cells in the middle are reached by many paths and are computed again each time.

* Time: **O(n · 3ⁿ)** — `n` starts with up to three choices per row.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MinimumFallingPathSum {

    public int minFallingPathSum(int[][] matrix) {
        int best = Integer.MAX_VALUE;
        for (int c = 0; c < matrix.length; c++) best = Math.min(best, fall(matrix, 0, c));
        return best;
    }

    private int fall(int[][] m, int r, int c) {
        if (r == m.length) return 0;
        int below = Integer.MAX_VALUE;
        for (int next = Math.max(0, c - 1); next <= Math.min(m.length - 1, c + 1); next++) below = Math.min(below, fall(m, r + 1, next));
        return m[r][c] + below;
    }
}
''',
trace=r'''
function run(M) {
  const n = M.length; let b = Infinity, B = null, k = 0; A.step('Try all ways down.', A.grid('matrix', M)); const f = (r, c, s, P) => { s += M[r][c]; P = [...P, `${r},${c}`]; if (r === n - 1) { k++; const o = s < b; if (o) { b = s; B = P; } A.step(`${P.map(p => { const [x, y] = p.split(','); return M[x][y]; }).join(' + ')} = ${s}${o ? ', the best so far' : ''}.`, A.grid('matrix', M, { hl: Object.fromEntries(P.map(p => [p, o ? 'ok' : 'sel'])) }), A.vars({ ways: k, best: b })); return; } for (let d = Math.max(0, c - 1); d <= Math.min(n - 1, c + 1); d++) f(r + 1, d, s, P); }; for (let c = 0; c < n; c++) f(0, c, 0, []); A.step(`Smallest sum ${b}.`, A.grid('matrix', M, { hl: Object.fromEntries(B.map(p => [p, 'ok'])) }), A.text('Result', b, 'ok'));
}
A.scenario('Three rows', '3 × 3', () => run([[2, 1, 3], [6, 5, 4], [7, 8, 9]]));
''',
)], },
1929: {"after": [dict(
name="Copy whole blocks",
idea="Let the library copy the array twice.",
approach=r'''
**Block copies.** `Arrays.copyOf` creates the longer array with the first copy, `System.arraycopy` writes the second one behind it. Both copy blocks of memory, which is faster than a loop over the elements.

* Time: **O(n)** — `2n` numbers are copied.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class ConcatenationOfArray {

    public int[] getConcatenation(int[] nums) {
        int[] out = Arrays.copyOf(nums, 2 * nums.length);
        System.arraycopy(nums, 0, out, nums.length, nums.length);
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, O = [...a, ...a.map(() => 0)], H = (f, c) => Object.fromEntries(a.map((_, i) => [f + i, c])); A.step(`${n} numbers, so the result needs ${2 * n} places.`, A.arr('nums', a)); A.step('copyOf: a longer array that begins with nums.', A.arr('nums', a, { hl: H(0, 'cur') }), A.arr('out', O, { hl: H(0, 'ok') })); a.forEach((x, i) => (O[n + i] = x)); A.step(`arraycopy: the same block again from index ${n} on.`, A.arr('nums', a, { hl: H(0, 'cur') }), A.arr('out', O, { hl: H(n, 'ok') })); A.step('Done.', A.arr('Result', O));
}
A.scenario('Three numbers', '[1,2,1]', () => run([1, 2, 1]));
A.scenario('Five numbers', '[1,3,2,1,5]', () => run([1, 3, 2, 1, 5]));
''',
)], },
1249: {"after": [dict(
name="Two passes with counters",
idea="Drop unpaired closing brackets from the left, and unpaired opening ones from the right.",
approach=r'''
**The same pass twice.** Going to the right, a closing bracket without an earlier partner is dropped. Going back to the left, the roles are swapped: an opening bracket without a later partner is dropped. The first pass builds the text in reverse order, the second one turns it around again, so one method is enough.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the text.
''',
tc="n", sc="n",
java=r'''
public class MinRemoveToMakeValid {

    public String minRemoveToMakeValid(String s) {
        return pass(pass(s, '(', ')'), ')', '(');
    }

    private String pass(String text, char partner, char bracket) {
        StringBuilder out = new StringBuilder();
        int open = 0;
        for (char c : text.toCharArray()) {
            if (c == bracket && open == 0) continue;
            if (c == partner) open++;
            if (c == bracket) open--;
            out.append(c);
        }
        return out.reverse().toString();
    }
}
''',
trace=r'''
function run(s) {
  let t = [...s]; A.step('First from left to right.', A.chars('s', t)); for (const [p, b, w] of [['(', ')', 'opening'], [')', '(', 'closing']]) { let o = 0; const D = {}, I = t.map((_, i) => i); if (p === ')') { I.reverse(); A.step('Now from right to left.', A.chars('text', t)); } for (const i of I) { const c = t[i]; if (c !== p && c !== b) continue; const d = c === b && !o; if (d) D[i] = 'bad'; else o += c === p ? 1 : -1; A.step(d ? `The ${c} at ${i} has no partner: drop it.` : `${c} at ${i}: ${o} ${w} bracket${o === 1 ? '' : 's'} waiting.`, A.chars('text', t, { hl: { ...D, [i]: d ? 'bad' : 'cur' } }), A.vars({ waiting: o })); } t = t.filter((_, i) => !D[i]); } A.step(`"${t.join('')}".`, A.text('Result', `"${t.join('')}"`, 'ok'));
}
A.scenario('Closing bracket too many', '"lee(t(c)o)de)"', () => run('lee(t(c)o)de)'));
A.scenario('Opening bracket too many', '"(a(b(c)d)"', () => run('(a(b(c)d)'));
''',
)], },
58: {"variants": [dict(
name="Split into words",
idea="Let the library separate the words and take the last one.",
approach=r'''
**Library functions.** `trim` removes the spaces at both ends. The last word begins behind the last space; without a space, `split` returns the whole text.

* Time: **O(n)** — the whole text is read, although only the end matters.
* Space: **O(n)** — all words.
''',
tc="n", sc="n",
java=r'''
public class LengthOfLastWord {

    public int lengthOfLastWord(String s) {
        String[] words = s.trim().split(" +");
        return words[words.length - 1].length();
    }
}
''',
trace=r'''
function run(s) {
  const W = s.trim().split(/ +/); A.step('The text may have spaces at the ends.', A.chars('s', s)); A.step('Remove them.', A.chars('trimmed', s.trim())); A.step(`Split into ${W.length} word${W.length > 1 ? 's' : ''}.`, A.arr('words', W)); A.step(`The last word is ${W.at(-1)}.`, A.arr('words', W, { hl: { [W.length - 1]: 'ok' } })); A.step(`Length ${W.at(-1).length}.`, A.text('Result', W.at(-1).length, 'ok'));
}
A.scenario('Spaces at the end', '"fly to the moon  "', () => run('fly to the moon  '));
A.scenario('One word', '"luffy"', () => run('luffy'));
''',
)], },
106: {"variants": [dict(
name="Cut the arrays",
idea="Find the root in the inorder array and build both sides from copies.",
approach=r'''
**Direct translation.** The last value in postorder is the root. In inorder, it separates the left from the right side. The size of the left side also tells where to cut the postorder array.

* Time: **O(n²)** — a search and copies for each node of a chain; O(n log n) for a balanced tree.
* Space: **O(n²)** — the copies on all levels of a chain.
''',
tc="n2", sc="n2",
java=r'''
public class BuildTreeInPost {

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        int n = inorder.length;
        if (n == 0) return null;
        TreeNode root = new TreeNode(postorder[n - 1]);
        int i = 0;
        while (inorder[i] != root.val) i++;
        root.left = buildTree(Arrays.copyOfRange(inorder, 0, i), Arrays.copyOfRange(postorder, 0, i));
        root.right = buildTree(Arrays.copyOfRange(inorder, i + 1, n), Arrays.copyOfRange(postorder, i, n - 1));
        return root;
    }
}
''',
trace=r'''
function run(I, P) {
  const N = { r: null }; A.step('The last value in postorder is the root.', A.arr('inorder', I), A.arr('postorder', P)); const f = (a, b, set) => { const n = a.length; if (!n) return; const x = A.node(b[n - 1]), i = a.indexOf(b[n - 1]); set(x); A.step(`Root ${x.val}: ${i} value${i === 1 ? '' : 's'} on the left, ${n - 1 - i} on the right.`, A.arr('inorder', a, { hl: { ...Object.fromEntries(a.map((_, k) => [k, k < i ? 'sel' : 'alt'])), [i]: 'cur' } }), A.arr('postorder', b, { hl: { ...Object.fromEntries(b.map((_, k) => [k, k < i ? 'sel' : 'alt'])), [n - 1]: 'cur' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } })); f(a.slice(0, i), b.slice(0, i), y => (x.left = y)); f(a.slice(i + 1), b.slice(i, n - 1), y => (x.right = y)); }; f(I, P, x => (N.r = x)); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Five nodes', '[9,3,15,20,7] and [9,15,7,20,3]', () => run([9, 3, 15, 20, 7], [9, 15, 7, 20, 3]));
A.scenario('Chain', '[1,2,3] and [3,2,1]', () => run([1, 2, 3], [3, 2, 1]));
''',
)], },
77: {"variants": [dict(
name="Filter all bit patterns",
idea="Go through all subsets and keep those with k numbers.",
approach=r'''
**Subsets as numbers.** Each bit stands for one number, the highest bit for 1. Counting down produces the usual order. Patterns with a different number of ones are skipped.

* Time: **O(2ⁿ · n)** — all patterns are tested.
* Space: **O(k)** — one combination, besides the result.
''',
tc="exp", sc="n",
java=r'''
public class Combinations {

    public List<List<Integer>> combine(int n, int k) {
        List<List<Integer>> out = new ArrayList<>();
        for (int mask = (1 << n) - 1; mask >= 0; mask--) {
            if (Integer.bitCount(mask) != k) continue;
            List<Integer> chosen = new ArrayList<>();
            for (int x = 1; x <= n; x++) if ((mask >> (n - x) & 1) == 1) chosen.add(x);
            out.add(chosen);
        }
        return out;
    }
}
''',
trace=r'''
function run(n, k) {
  const O = []; A.step(`${2 ** n} patterns; keep those with ${k} ones.`, A.vars({ n, k })); for (let m = 2 ** n - 1; m >= 0; m--) { const b = m.toString(2).padStart(n, '0'), I = [...b].map((c, i) => (c === '1' ? i : -1)).filter(i => i >= 0), o = I.length === k; if (o) O.push(`[${I.map(i => i + 1)}]`); A.step(o ? `${b}: the numbers ${I.map(i => i + 1).join(', ')}.` : `${b}: ${I.length} one${I.length === 1 ? '' : 's'}, skip.`, A.chars('pattern', b, { hl: Object.fromEntries(I.map(i => [i, o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} combinations.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two of four', 'n = 4, k = 2', () => run(4, 2));
A.scenario('Two of three', 'n = 3, k = 2', () => run(3, 2));
''',
)], },
427: {"variants": [dict(
name="Test each square first",
idea="Read the whole square; divide it only if it contains both values.",
approach=r'''
**From large to small.** A square with equal cells becomes a leaf at once. Otherwise, split it into four quarters. The cells of a mixed square are read again on each deeper level.

* Time: **O(n² log n)** — each of the `log n` levels reads up to `n²` cells.
* Space: **O(log n)** — recursion depth, besides the tree.
''',
tc="n2", sc="logn",
java=r'''
public class ConstructQuadTree {

    public static class Node {
        public boolean val, isLeaf;
        public Node topLeft, topRight, bottomLeft, bottomRight;

        public Node(boolean val, boolean isLeaf) {
            this.val = val;
            this.isLeaf = isLeaf;
        }

        public Node(boolean val, boolean isLeaf, Node topLeft, Node topRight, Node bottomLeft, Node bottomRight) {
            this(val, isLeaf);
            this.topLeft = topLeft;
            this.topRight = topRight;
            this.bottomLeft = bottomLeft;
            this.bottomRight = bottomRight;
        }
    }

    public Node construct(int[][] grid) {
        return build(grid, 0, 0, grid.length);
    }

    private Node build(int[][] grid, int r, int c, int size) {
        if (uniform(grid, r, c, size)) return new Node(grid[r][c] == 1, true);
        int h = size / 2;
        return new Node(true, false, build(grid, r, c, h), build(grid, r, c + h, h),
                build(grid, r + h, c, h), build(grid, r + h, c + h, h));
    }

    private boolean uniform(int[][] grid, int r, int c, int size) {
        for (int i = r; i < r + size; i++) for (int j = c; j < c + size; j++) if (grid[i][j] != grid[r][c]) return false;
        return true;
    }
}
''',
trace=r'''
function run(G) {
  const R = { t: null }; let l = 0; A.step('Begin with the whole grid.', A.grid('grid', G)); const D = {}; const f = (r, c, s, w) => { const H = {}; let u = true; for (let i = r; i < r + s; i++) for (let j = c; j < c + s; j++) { H[`${i},${j}`] = 'cur'; if (G[i][j] !== G[r][c]) u = false; } if (u) { l++; Object.keys(H).forEach(k => (D[k] = G[r][c] ? 'ok' : 'alt')); } A.step(`${w}, ${s} × ${s}: ${u ? `only ${G[r][c]}, a leaf` : 'both values, divide it'}.`, A.grid('grid', G, { hl: u ? { ...D } : { ...D, ...H } }), A.vars({ leaves: l })); if (u) return; const h = s / 2; f(r, c, h, 'Top left'); f(r, c + h, h, 'Top right'); f(r + h, c, h, 'Bottom left'); f(r + h, c + h, h, 'Bottom right'); }; f(0, 0, G.length, 'Whole grid'); A.step(`${l} leaves.`, A.grid('Result', G, { hl: D }));
}
A.scenario('One mixed quarter', '4 × 4 grid', () => run([[1, 1, 0, 1], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
''',
)], },
229: {"variants": [dict(
name="Count all numbers",
idea="A map of counters shows which numbers occur more than n / 3 times.",
approach=r'''
**Hash map.** At most two numbers can occur that often. When a counter passes the limit for the first time, add the number to the result.

* Time: **O(n)** — one map access per number.
* Space: **O(n)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class MajorityElementII {

    public List<Integer> majorityElement(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        List<Integer> out = new ArrayList<>();
        for (int x : nums) if (count.merge(x, 1, Integer::sum) == nums.length / 3 + 1) out.add(x);
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const C = new Map(), O = [], k = Math.floor(a.length / 3); A.step(`More than ${a.length} / 3 means at least ${k + 1} times.`, A.arr('nums', a)); a.forEach((x, i) => { C.set(x, (C.get(x) || 0) + 1); const o = C.get(x) === k + 1; if (o) O.push(x); A.step(`${x}: ${C.get(x)}${o ? ', enough' : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur' } }), A.hashTable('count', C, { hl: x }), A.arr('result', O, { noIdx: true })); }); A.step(`${O.length} number${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two numbers', '[1,1,1,3,3,2,2,2]', () => run([1, 1, 1, 3, 3, 2, 2, 2]));
A.scenario('One number', '[3,2,3]', () => run([3, 2, 3]));
''',
)], },
371: {"variants": [dict(
name="Add bit by bit",
idea="A full adder handles the 32 places from the right.",
approach=r'''
**Like in hardware.** For two bits and the carry, the sum bit is their XOR. The new carry is 1 if at least two of the three are 1. The mask moves to the left by a shift. Negative numbers work by themselves because of the two's complement.

* Time: **O(1)** — always 32 steps.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class SumOfTwoIntegers {

    public int getSum(int a, int b) {
        int sum = 0, carry = 0;
        for (int mask = 1; mask != 0; mask <<= 1) {
            int x = a & mask, y = b & mask;
            sum |= x ^ y ^ carry;
            carry = (x & y | x & carry | y & carry) << 1;
        }
        return sum;
    }
}
''',
trace=r'''
function run(a, b, w) {
  const B = v => (v >>> 0).toString(2).padStart(32, '0').slice(-w), S = new Array(w).fill(' '); let c = 0; A.step(`The last ${w} places of both numbers.`, A.chars(`a = ${a}`, B(a)), A.chars(`b = ${b}`, B(b))); for (let i = 0; i < w; i++) { const x = (a >> i) & 1, y = (b >> i) & 1, s = x ^ y ^ c, n = (x & y) | (x & c) | (y & c), k = w - 1 - i; S[k] = String(s); A.step(`Place ${i}: ${x}, ${y} and carry ${c} give ${s}, new carry ${n}.`, A.chars(`a = ${a}`, B(a), { hl: { [k]: 'cur' } }), A.chars(`b = ${b}`, B(b), { hl: { [k]: 'cur' } }), A.chars('sum', S, { hl: { [k]: 'ok' } }), A.vars({ carry: n })); c = n; } A.step(`The other places continue in the same way: ${(a + b) | 0}.`, A.text('Result', (a + b) | 0, 'ok'));
}
A.scenario('Positive numbers', '7 + 9', () => run(7, 9, 6));
A.scenario('Negative number', '-3 + 5', () => run(-3, 5, 6));
''',
)], },
494: {"variants": [dict(
name="Try both signs",
idea="Put a plus or a minus before every number.",
approach=r'''
**Brute force.** After the last number, compare the sum with the target. Different signs often lead to the same partial sum, but each way is followed separately.

* Time: **O(2ⁿ)** — two choices per number.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class TargetSum {

    public int findTargetSumWays(int[] nums, int target) {
        return count(nums, 0, target);
    }

    private int count(int[] nums, int i, int left) {
        if (i == nums.length) return left == 0 ? 1 : 0;
        return count(nums, i + 1, left - nums[i]) + count(nums, i + 1, left + nums[i]);
    }
}
''',
trace=r'''
function run(a, t) {
  let c = 0, k = 0; A.step(`Reach ${t} with a sign before each number.`, A.arr('nums', a)); for (let m = 0; m < 2 ** a.length; m++) { const S = a.map((_, i) => ((m >> (a.length - 1 - i)) & 1 ? -1 : 1)), s = a.reduce((x, y, i) => x + y * S[i], 0), o = s === t; k++; if (o) c++; A.step(`${a.map((x, i) => (S[i] > 0 ? '+' : '-') + x).join(' ')} = ${s}${o ? ', a hit' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(S.map((x, i) => [i, x > 0 ? 'ok' : 'bad'])) }), A.vars({ hits: c, tested: k })); } A.step(`${c} way${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Four ones', 'target 2', () => run([1, 1, 1, 1], 2));
A.scenario('Zeros count twice', '[0,0,1], target 1', () => run([0, 0, 1], 1));
''',
), dict(
name="Map of reachable sums",
idea="Store for each sum in how many ways it can be reached.",
approach=r'''
**DP forward.** Each number moves every sum up and down. Equal sums are joined and their numbers of ways added. This follows the task directly, without the transformation to a subset sum.

* Time: **O(n · S)** — up to `2S + 1` different sums per number, `S` is the total.
* Space: **O(S)** — the map.
''',
tc="n2", sc="n",
java=r'''
public class TargetSum {

    public int findTargetSumWays(int[] nums, int target) {
        MyHashMap<Integer, Integer> ways = new MyHashMap<>();
        ways.put(0, 1);
        for (int x : nums) {
            MyHashMap<Integer, Integer> next = new MyHashMap<>();
            for (int sum : ways.keys()) {
                next.merge(sum + x, ways.get(sum), Integer::sum);
                next.merge(sum - x, ways.get(sum), Integer::sum);
            }
            ways = next;
        }
        return ways.getOrDefault(target, 0);
    }
}
''',
trace=r'''
function run(a, t) {
  let W = new Map([[0, 1]]); const M = (k) => A.map('sum: ways', Object.fromEntries([...W].sort((x, y) => x[0] - y[0]).map(([k, v]) => [`${k} `, v])), k === undefined ? {} : { hl: `${k} ` }); A.step('Nothing used: the sum 0 in one way.', A.arr('nums', a), M()); a.forEach((x, i) => { const N = new Map(); for (const [s, w] of W) for (const y of [s + x, s - x]) N.set(y, (N.get(y) || 0) + w); W = N; A.step(`Add and subtract ${x}: ${W.size} different sums.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), M()); }); const r = W.get(t) || 0; A.step(`Look up ${t}.`, M(t)); A.step(`${r} way${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five ones', 'target 3', () => run([1, 1, 1, 1, 1], 3));
A.scenario('Different numbers', '[1,2,3,4], target 2', () => run([1, 2, 3, 4], 2));
''',
)], },
572: {"after": [dict(
name="Search in the text of the tree",
idea="Write both trees as texts and search one inside the other.",
approach=r'''
**Serialization.** In preorder with markers for empty places, every subtree is a contiguous part of the text. A comma before each value prevents that `2` is found inside `12`. The library search is fast in practice; with a linear method such as KMP, the worst case would be O(n + m).

* Time: **O(n · m)** — worst case of the library search; the texts take O(n + m).
* Space: **O(n + m)** — both texts.
''',
tc="n2", sc="n",
java=r'''
public class SubtreeOfAnotherTree {

    public boolean isSubtree(TreeNode root, TreeNode subRoot) {
        return text(root).contains(text(subRoot));
    }

    private String text(TreeNode root) {
        StringBuilder out = new StringBuilder();
        write(root, out);
        return out.toString();
    }

    private void write(TreeNode node, StringBuilder out) {
        if (node == null) {
            out.append(",#");
            return;
        }
        out.append(',').append(node.val);
        write(node.left, out);
        write(node.right, out);
    }
}
''',
trace=r'''
function run(a, b) {
  const R = A.mkTree(a), S = A.mkTree(b), W = x => (x ? [String(x.val), ...W(x.left), ...W(x.right)] : ['#']), p = W(R), q = W(S); A.step('Write both trees in preorder, with # for empty places.', A.tree('root', R), A.tree('subRoot', S)); A.step(`The long text has ${p.length} entries.`, A.arr('text of root', p), A.arr('text of subRoot', q)); for (let i = 0; i + q.length <= p.length; i++) { const k = q.findIndex((x, j) => x !== p[i + j]), o = k < 0; A.step(o ? `From ${i}: all entries are equal.` : `From ${i}: ${p[i + k]} instead of ${q[k]}.`, A.arr('text of root', p, { range: [i, i + q.length - 1], hl: o ? Object.fromEntries(q.map((_, j) => [i + j, 'ok'])) : { [i + k]: 'bad' } }), A.arr('text of subRoot', q, { hl: o ? {} : { [k]: 'bad' } })); if (o) { A.step('Contained.', A.text('Result', true, 'ok')); return; } } A.step('Not contained.', A.text('Result', false, 'bad'));
}
A.scenario('Contained', '[4,1,2] in [3,4,5,1,2]', () => run([3, 4, 5, 1, 2], [4, 1, 2]));
A.scenario('One more node below', '[4,1,2] in [3,4,5,1,2,null,null,null,null,0]', () => run([3, 4, 5, 1, 2, null, null, null, null, 0], [4, 1, 2]));
''',
)], },
701: {"variants": [dict(
name="Recursion",
idea="Insert into the correct subtree and hang the result back.",
approach=r'''
**Short form.** An empty place becomes the new node. Otherwise, the call replaces the child by the result of the insertion, which is the same node in most cases.

* Time: **O(h)** — one way down; up to `n` for a chain.
* Space: **O(h)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class InsertIntoBST {

    public TreeNode insertIntoBST(TreeNode root, int val) {
        if (root == null) return new TreeNode(val);
        if (val < root.val) root.left = insertIntoBST(root.left, val);
        else root.right = insertIntoBST(root.right, val);
        return root;
    }
}
''',
trace=r'''
function run(V, v) {
  const R = A.mkTree(V), P = []; let x = R; A.step(`Insert ${v}.`, A.tree('tree', R)); for (;;) { const l = v < x.val; P.push(x); A.step(`${v} is ${l ? 'smaller' : 'larger'} than ${x.val}: call for the ${l ? 'left' : 'right'} child.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.stack('open calls', P.map(p => p.val))); const c = l ? x.left : x.right; if (!c) { const n = A.node(v); if (l) x.left = n; else x.right = n; A.step(`An empty place: create the node ${v}.`, A.tree('tree', R, { hl: { [n.id]: 'ok' } }), A.stack('open calls', P.map(p => p.val))); break; } x = c; } while (P.length > 1) { const c = P.pop(); A.step(`Return ${c.val} to ${P.at(-1).val}.`, A.tree('tree', R, { hl: { [c.id]: 'sel', [P.at(-1).id]: 'cur' } }), A.stack('open calls', P.map(p => p.val))); } A.step('Done.', A.tree('Result', R));
}
A.scenario('Insert 5', '[4,2,7,1,3]', () => run([4, 2, 7, 1, 3], 5));
A.scenario('Insert 0', '[4,2,7,1,3]', () => run([4, 2, 7, 1, 3], 0));
''',
)], },
684: {"variants": [dict(
name="Search a way before each edge",
idea="An edge is superfluous if its ends are already connected.",
approach=r'''
**Depth-first search per edge.** Before adding an edge, look for a way between its two ends in the graph so far. The first edge with such a way closes the only circle, and it is the last one of the circle in the input.

* Time: **O(n²)** — a search over up to `n` edges for each edge.
* Space: **O(n)** — neighbour lists and marks.
''',
tc="n2", sc="n",
java=r'''
public class RedundantConnection {

    public int[] findRedundantConnection(int[][] edges) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i <= edges.length; i++) graph.add(new ArrayList<>());
        for (int[] edge : edges) {
            if (connected(graph, edge[0], edge[1], new boolean[graph.size()])) return edge;
            graph.get(edge[0]).add(edge[1]);
            graph.get(edge[1]).add(edge[0]);
        }
        return new int[0];
    }

    private boolean connected(List<List<Integer>> graph, int node, int goal, boolean[] seen) {
        if (node == goal) return true;
        seen[node] = true;
        for (int next : graph.get(node)) if (!seen[next] && connected(graph, next, goal, seen)) return true;
        return false;
    }
}
''',
trace=r'''
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), G = {}, T = []; const V = (h, x) => A.graph('graph', N, [...T.map(e => [e[0], e[1]]), ...x], { hl: h }); A.step('Add the edges one after the other.', V({}, [])); for (const [a, b] of E) { const S = new Set(), f = (x, W) => { if (x === b) return [...W, x]; S.add(x); for (const y of G[x] || []) if (!S.has(y)) { const r = f(y, [...W, x]); if (r) return r; } return null; }, w = f(a, []); A.step(w ? `${a} and ${b} are already connected by ${w.join('–')}.` : `No way from ${a} to ${b}: add the edge.`, V(w ? Object.fromEntries(w.map(x => [x, 'bad'])) : { ...Object.fromEntries([...S].map(x => [x, 'sel'])), [a]: 'cur', [b]: 'cur' }, [[a, b, '', w ? 'bad' : 'ok']])); if (w) { A.step(`Remove ${a}–${b}.`, A.arr('Result', [a, b])); return; } (G[a] ??= []).push(b); (G[b] ??= []).push(a); T.push([a, b]); }
}
A.scenario('Circle of four', 'five edges', () => run([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [[140, 50], [260, 50], [260, 160], [140, 160], [40, 50]]));
''',
)], },
1679: {"variants": [dict(
name="Search a partner each time",
idea="For every unused number, look for a second one that completes the sum.",
approach=r'''
**Brute force.** Used numbers are marked. It does not matter which partner is taken, since all partners have the same value.

* Time: **O(n²)** — one search per number.
* Space: **O(n)** — the marks.
''',
tc="n2", sc="n",
java=r'''
public class MaxKSumPairs {

    public int maxOperations(int[] nums, int k) {
        boolean[] used = new boolean[nums.length];
        int pairs = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length && !used[i]; j++) {
                if (used[j] || nums[i] + nums[j] != k) continue;
                used[i] = used[j] = true;
                pairs++;
            }
        }
        return pairs;
    }
}
''',
trace=r'''
function run(a, k) {
  const U = {}; let p = 0; A.step(`Search pairs with the sum ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { if (U[i]) { A.step(`${a[i]} at ${i} is already used.`, A.arr('nums', a, { hl: { ...U, [i]: 'alt' } }), A.vars({ pairs: p })); continue; } let j = i + 1; while (j < a.length && (U[j] || a[i] + a[j] !== k)) j++; const o = j < a.length; if (o) p++; A.step(o ? `${a[i]} + ${a[j]} = ${k}: a pair.` : `${a[i]} finds no ${k - a[i]} behind it.`, A.arr('nums', a, { hl: { ...U, [i]: o ? 'ok' : 'bad', ...(o ? { [j]: 'ok' } : {}) } }), A.vars({ pairs: p })); if (o) U[i] = U[j] = 'sel'; } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[1,2,3,4], k = 5', () => run([1, 2, 3, 4], 5));
A.scenario('Repeated numbers', '[3,1,3,4,3], k = 6', () => run([3, 1, 3, 4, 3], 6));
''',
), dict(
name="Sort and close in",
idea="Two pointers from both ends find all pairs.",
approach=r'''
**Two pointers.** If the sum is too small, only a larger left number helps; if it is too large, only a smaller right one. A hit uses up both numbers.

* Time: **O(n log n)** — sorting; the walk is linear.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
''',
tc="nlogn", sc="1",
java=r'''
public class MaxKSumPairs {

    public int maxOperations(int[] nums, int k) {
        Arrays.sort(nums);
        int left = 0, right = nums.length - 1, pairs = 0;
        while (left < right) {
            int sum = nums[left] + nums[right];
            if (sum == k) pairs++;
            if (sum <= k) left++;
            if (sum >= k) right--;
        }
        return pairs;
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let l = 0, r = a.length - 1, p = 0; A.step(`Sort and search pairs with the sum ${k}.`, A.arr('nums', a)); while (l < r) { const s = a[l] + a[r], o = s === k; if (o) p++; A.step(`${a[l]} + ${a[r]} = ${s}: ${o ? 'a pair, move both' : s < k ? 'too small, move the left pointer' : 'too large, move the right pointer'}.`, A.arr('nums', a, { range: [l, r], hl: { [l]: o ? 'ok' : s < k ? 'bad' : 'cur', [r]: o ? 'ok' : s > k ? 'bad' : 'cur' } }), A.vars({ pairs: p })); if (s <= k) l++; if (s >= k) r--; } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[1,2,3,4], k = 5', () => run([1, 2, 3, 4], 5));
A.scenario('Repeated numbers', '[3,1,3,4,3], k = 6', () => run([3, 1, 3, 4, 3], 6));
''',
)], },
1456: {"variants": [dict(
name="Count each part again",
idea="For every start, count the vowels among the next k letters.",
approach=r'''
**Brute force.** Neighbouring parts share `k - 1` letters, but nothing is reused.

* Time: **O(n · k)** — `k` letters per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaxVowels {

    public int maxVowels(String s, int k) {
        int best = 0;
        for (int start = 0; start + k <= s.length(); start++) {
            int count = 0;
            for (int i = start; i < start + k; i++) if ("aeiou".indexOf(s.charAt(i)) >= 0) count++;
            best = Math.max(best, count);
        }
        return best;
    }
}
''',
trace=r'''
function run(s, k) {
  let b = 0; A.step(`Test all parts of length ${k}.`, A.chars('s', s)); for (let i = 0; i + k <= s.length; i++) { const V = [...Array(k).keys()].map(j => i + j).filter(j => 'aeiou'.includes(s[j])), n = V.length > b; b = Math.max(b, V.length); A.step(`${s.slice(i, i + k)}: ${V.length} vowel${V.length === 1 ? '' : 's'}${n ? ', a new maximum' : ''}.`, A.chars('s', s, { range: [i, i + k - 1], hl: Object.fromEntries(V.map(j => [j, n ? 'ok' : 'sel'])) }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three letters', '"abciiidef", k = 3', () => run('abciiidef', 3));
A.scenario('No vowel', '"rhythms", k = 4', () => run('rhythms', 4));
''',
)], },
1732: {"variants": [dict(
name="Store all altitudes",
idea="Compute the altitude of each point first, then search the largest one.",
approach=r'''
**Two steps.** The altitudes are the prefix sums, starting with 0. Only the largest is needed, so the array could be avoided.

* Time: **O(n)** — two passes.
* Space: **O(n)** — all altitudes.
''',
tc="n", sc="n",
java=r'''
public class HighestAltitude {

    public int largestAltitude(int[] gain) {
        int[] altitude = new int[gain.length + 1];
        for (int i = 0; i < gain.length; i++) altitude[i + 1] = altitude[i] + gain[i];
        return Arrays.stream(altitude).max().getAsInt();
    }
}
''',
trace=r'''
function run(g) {
  const H = [0]; A.step('The tour begins at altitude 0.', A.arr('gain', g), A.arr('altitude', H)); g.forEach((x, i) => { H.push(H[i] + x); A.step(`${H[i]} ${x < 0 ? '-' : '+'} ${Math.abs(x)} = ${H[i + 1]}.`, A.arr('gain', g, { hl: { [i]: 'cur' } }), A.arr('altitude', H, { hl: { [i + 1]: 'ok' } })); }); const m = Math.max(...H); A.step(`The largest value is ${m}.`, A.arr('altitude', H, { hl: { [H.indexOf(m)]: 'ok' } })); A.step(`${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Up and down', '[-5,1,5,0,-7]', () => run([-5, 1, 5, 0, -7]));
A.scenario('Never above the start', '[-4,-3,2,1]', () => run([-4, -3, 2, 1]));
''',
)], },
2095: {"variants": [dict(
name="Count first",
idea="Count the nodes and walk to the one before the middle.",
approach=r'''
**Two passes.** The middle is at index `n / 2`, so `n / 2 - 1` steps lead to its predecessor. A list with one node becomes empty.

* Time: **O(n)** — one and a half passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DeleteMiddleNode {

    public ListNode deleteMiddle(ListNode head) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        if (n == 1) return null;
        ListNode before = head;
        for (int i = 1; i < n / 2; i++) before = before.next;
        before.next = before.next.next;
        return head;
    }
}
''',
trace=r'''
function run(L) {
  const n = L.length, m = n >> 1; A.step('Count the nodes.', A.list('list', L)); A.step(`${n} nodes: the middle is at index ${m}.`, A.list('list', L, { hl: { [m]: 'bad' } })); for (let i = 0; i < m; i++) A.step(i ? `Step ${i}.` : 'Begin at the head.', A.list('list', L, { hl: { [i]: i === m - 1 ? 'ok' : 'cur', [m]: 'bad' } })); A.step(`${L[m - 1]} now points ${m + 1 < n ? `to ${L[m + 1]}` : 'to nothing'}.`, A.list('Result', L.filter((_, i) => i !== m)));
}
A.scenario('Seven nodes', '1→3→4→7→1→2→6', () => run([1, 3, 4, 7, 1, 2, 6]));
A.scenario('Two nodes', '2→1', () => run([2, 1]));
''',
)], },
}
