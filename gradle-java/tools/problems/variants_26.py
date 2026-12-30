"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
419: {"variants": [dict(
name="Sink each ship",
idea="Find a ship, count it and mark all of its cells.",
approach=r'''
**Flood fill.** This also works for ships of any shape. Here, it needs more than necessary: a copy of the marks and a visit of every ship cell from its neighbours.

* Time: **O(m · n)** — each cell is marked at most once.
* Space: **O(m · n)** — the marks.
''',
tc="n2", sc="n2",
java=r'''
public class BattleshipsInBoard {

    public int countBattleships(char[][] board) {
        boolean[][] seen = new boolean[board.length][board[0].length];
        int ships = 0;
        for (int r = 0; r < board.length; r++)
            for (int c = 0; c < board[0].length; c++) if (mark(board, seen, r, c)) ships++;
        return ships;
    }

    private boolean mark(char[][] board, boolean[][] seen, int r, int c) {
        if (r < 0 || c < 0 || r == board.length || c == board[0].length || seen[r][c] || board[r][c] == '.') return false;
        seen[r][c] = true;
        mark(board, seen, r + 1, c);
        mark(board, seen, r - 1, c);
        mark(board, seen, r, c + 1);
        mark(board, seen, r, c - 1);
        return true;
    }
}
''',
trace=r'''
function run(B) {
  const G = B.map(r => [...r]), S = {}; let k = 0; A.step('Search ship cells that are not marked.', A.grid('board', G)); const f = (r, c, L) => { if (G[r]?.[c] !== 'X' || S[`${r},${c}`]) return; S[`${r},${c}`] = 'sel'; L.push(`${r},${c}`); f(r + 1, c, L); f(r - 1, c, L); f(r, c + 1, L); f(r, c - 1, L); }; G.forEach((q, r) => q.forEach((x, c) => { if (x !== 'X') return; if (S[`${r},${c}`]) { A.step(`(${r}, ${c}) is already marked.`, A.grid('board', G, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.vars({ ships: k })); return; } const L = []; f(r, c, L); k++; A.step(`New ship at (${r}, ${c}) with ${L.length} cell${L.length > 1 ? 's' : ''}.`, A.grid('board', G, { hl: { ...S, ...Object.fromEntries(L.map(p => [p, 'ok'])) } }), A.vars({ ships: k })); })); A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Two ships', '3 × 4 board', () => run(['X..X', '...X', '...X']));
A.scenario('Three ships', '3 × 4 board', () => run(['XX.X', '...X', 'X...']));
''',
)], },
513: {"after": [dict(
name="Depth-first search",
idea="The first node on a new depth is the leftmost one.",
approach=r'''
**Left side first.** The search always visits the left child before the right one. So the first node that is deeper than all before it is the leftmost of its row. The last such node is the result.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class BottomLeftValue {

    private int deepest, value;

    public int findBottomLeftValue(TreeNode root) {
        deepest = 0;
        visit(root, 1);
        return value;
    }

    private void visit(TreeNode node, int depth) {
        if (node == null) return;
        if (depth > deepest) {
            deepest = depth;
            value = node.val;
        }
        visit(node.left, depth + 1);
        visit(node.right, depth + 1);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let d = 0, v = null; A.step('Visit the left side first.', A.tree('tree', R)); const f = (x, k) => { if (!x) return; const n = k > d; if (n) { d = k; v = x; } A.step(n ? `${x.val} is the first node on depth ${k}.` : `${x.val} is on depth ${k}, which is already known.`, A.tree('tree', R, { hl: { [v.id]: 'ok', ...(n ? {} : { [x.id]: 'cur' }) } }), A.vars({ deepest: d, value: v.val })); f(x.left, k + 1); f(x.right, k + 1); }; f(R, 1); A.step(`${v.val}.`, A.text('Result', v.val, 'ok'));
}
A.scenario('Deep on the right', '[1,2,3,4,null,5,6,null,null,7]', () => run([1, 2, 3, 4, null, 5, 6, null, null, 7]));
A.scenario('Two levels', '[2,1,3]', () => run([2, 1, 3]));
''',
)], },
583: {"variants": [dict(
name="Table of deletions",
idea="Store the number of deletions for each pair of beginnings.",
approach=r'''
**Like the edit distance.** Equal last letters cost nothing. Otherwise, delete the last letter of one of the words, whichever is better. A beginning compared with the empty word loses all of its letters.

* Time: **O(m · n)** — one step per pair.
* Space: **O(m · n)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class DeleteOperationTwoStrings {

    public int minDistance(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        int[][] deletions = new int[m + 1][n + 1];
        for (int i = 0; i <= m; i++) {
            for (int j = 0; j <= n; j++) {
                if (i == 0 || j == 0) deletions[i][j] = i + j;
                else if (word1.charAt(i - 1) == word2.charAt(j - 1)) deletions[i][j] = deletions[i - 1][j - 1];
                else deletions[i][j] = 1 + Math.min(deletions[i - 1][j], deletions[i][j - 1]);
            }
        }
        return deletions[m][n];
    }
}
''',
trace=r'''
function run(a, b) {
  const D = [...Array(a.length + 1).keys()].map(i => [...Array(b.length + 1).keys()].map(j => (i && j ? '' : i + j))); A.step('Compared with the empty word, all letters are deleted.', A.chars('word1', a), A.chars('word2', b), A.grid('deletions', D)); for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) { const e = a[i - 1] === b[j - 1]; D[i][j] = e ? D[i - 1][j - 1] : 1 + Math.min(D[i - 1][j], D[i][j - 1]); A.step(e ? `${a[i - 1]} = ${b[j - 1]}: take ${D[i][j]} from the diagonal.` : `${a[i - 1]} and ${b[j - 1]}: delete one of them, ${D[i][j]}.`, A.chars('word1', a, { hl: { [i - 1]: 'cur' } }), A.chars('word2', b, { hl: { [j - 1]: 'cur' } }), A.grid('deletions', D, { hl: { ...(e ? { [`${i - 1},${j - 1}`]: 'sel' } : { [`${i - 1},${j}`]: 'sel', [`${i},${j - 1}`]: 'sel' }), [`${i},${j}`]: 'ok' } })); } const r = D[a.length][b.length]; A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Common part "ea"', '"sea" and "eat"', () => run('sea', 'eat'));
A.scenario('Letters inside', '"abcde" and "ace"', () => run('abcde', 'ace'));
''',
)], },
673: {"variants": [dict(
name="Try all subsequences",
idea="Extend each increasing subsequence and count the longest ones.",
approach=r'''
**Backtracking.** Every increasing subsequence is built once. A longer one resets the counter, an equally long one increases it.

* Time: **O(2ⁿ)** — for increasing numbers.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class NumberOfLIS {

    private int longest, count;

    public int findNumberOfLIS(int[] nums) {
        longest = count = 0;
        for (int i = 0; i < nums.length; i++) extend(nums, i, 1);
        return count;
    }

    private void extend(int[] nums, int last, int length) {
        if (length > longest) {
            longest = length;
            count = 0;
        }
        if (length == longest) count++;
        for (int i = last + 1; i < nums.length; i++) if (nums[i] > nums[last]) extend(nums, i, length + 1);
    }
}
''',
trace=r'''
function run(a) {
  let l = 0, c = 0; A.step('Build all increasing subsequences.', A.arr('nums', a)); const f = P => { const n = P.length > l; if (n) { l = P.length; c = 0; } const e = P.length === l; if (e) c++; A.step(`${P.map(i => a[i]).join(', ')}: ${n ? 'longer than all before' : e ? 'equally long' : 'shorter'}.`, A.arr('nums', a, { hl: Object.fromEntries(P.map(i => [i, e ? 'ok' : 'sel'])) }), A.vars({ longest: l, count: c })); for (let i = P.at(-1) + 1; i < a.length; i++) if (a[i] > a[P.at(-1)]) f([...P, i]); }; a.forEach((_, i) => f([i])); A.step(`${c} of length ${l}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two ways', '[1,3,5,4,7]', () => run([1, 3, 5, 4, 7]));
A.scenario('Equal numbers', '[2,2,2]', () => run([2, 2, 2]));
''',
)], },
1020: {"after": [dict(
name="Union-find with an outside node",
idea="Connect land cells with their neighbours and border cells with the outside.",
approach=r'''
**Groups instead of a search.** One extra node stands for everything beyond the border. After all connections, count the land cells that are not in the group of the outside.

* Time: **O(m · n)** — a constant number of connections per cell, each almost constant.
* Space: **O(m · n)** — the parents.
''',
tc="n2", sc="n2",
java=r'''
public class NumberOfEnclaves {

    public int numEnclaves(int[][] grid) {
        int m = grid.length, n = grid[0].length, outside = m * n, enclosed = 0;
        int[] parent = new int[m * n + 1];
        for (int i = 0; i <= outside; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) continue;
                int cell = r * n + c;
                if (r == 0 || c == 0 || r == m - 1 || c == n - 1) parent[find(parent, cell)] = find(parent, outside);
                if (r > 0 && grid[r - 1][c] == 1) parent[find(parent, cell)] = find(parent, cell - n);
                if (c > 0 && grid[r][c - 1] == 1) parent[find(parent, cell)] = find(parent, cell - 1);
            }
        }
        for (int i = 0; i < outside; i++) if (grid[i / n][i % n] == 1 && find(parent, i) != find(parent, outside)) enclosed++;
        return enclosed;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, P = [...Array(m * n + 1).keys()], f = x => { while (P[x] !== x) x = P[x]; return x; }, O = m * n; const V = (h = {}) => A.grid('groups, – is water', G.map((q, r) => q.map((x, c) => (x ? (f(r * n + c) === f(O) ? 'out' : f(r * n + c)) : '–'))), { hl: h }); A.step('Every land cell is its own group.', V()); G.forEach((q, r) => q.forEach((x, c) => { if (!x) return; const i = r * n + c, T = []; if (!r || !c || r === m - 1 || c === n - 1) { P[f(i)] = f(O); T.push('the outside'); } if (r && G[r - 1][c]) { P[f(i)] = f(i - n); T.push('the cell above'); } if (c && G[r][c - 1]) { P[f(i)] = f(i - 1); T.push('the cell on the left'); } A.step(`(${r}, ${c}): ${T.length ? `connect with ${T.join(' and ')}` : 'nothing to connect yet'}.`, V({ [`${r},${c}`]: 'cur' })); })); const E = {}; G.forEach((q, r) => q.forEach((x, c) => { if (x && f(r * n + c) !== f(O)) E[`${r},${c}`] = 'ok'; })); const k = Object.keys(E).length; A.step(`${k} land cell${k === 1 ? ' is' : 's are'} not connected with the outside.`, V(E), A.text('Result', k, 'ok'));
}
A.scenario('Three enclosed cells', '4 × 4 grid', () => run([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]));
A.scenario('Way to the border', '4 × 4 grid', () => run([[0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]]));
''',
)], },
1254: {"after": [dict(
name="Ask each island once",
idea="The search of an island also reports whether it reached the border.",
approach=r'''
**One pass.** The search returns false if it leaves the grid. All four directions must be searched in any case, so that the whole island is marked; therefore, use `&` instead of `&&`.

* Time: **O(m · n)** — each cell is marked once.
* Space: **O(m · n)** — recursion depth in the worst case; the grid is used for the marks.
''',
tc="n2", sc="n2",
java=r'''
public class NumberOfClosedIslands {

    public int closedIsland(int[][] grid) {
        int closed = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++) if (grid[r][c] == 0 && enclosed(grid, r, c)) closed++;
        return closed;
    }

    private boolean enclosed(int[][] grid, int r, int c) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length) return false;
        if (grid[r][c] != 0) return true;
        grid[r][c] = 2;
        return enclosed(grid, r + 1, c) & enclosed(grid, r - 1, c) & enclosed(grid, r, c + 1) & enclosed(grid, r, c - 1);
    }
}
''',
trace=r'''
function run(G) {
  G = G.map(r => r.slice()); const D = {}; let k = 0; const f = (r, c, L) => { if (G[r]?.[c] === undefined) return false; if (G[r][c]) return true; G[r][c] = 2; L.push(`${r},${c}`); let o = true; for (const [x, y] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) o = f(x, y, L) && o; return o; }; A.step('0 is land, 1 is water.', A.grid('grid', G)); for (let r = 0; r < G.length; r++) for (let c = 0; c < G[0].length; c++) if (!G[r][c]) { A.step(`Island found at (${r}, ${c}).`, A.grid('grid', G, { hl: { ...D, [`${r},${c}`]: 'cur' } }), A.vars({ closed: k })); const L = [], o = f(r, c, L); if (o) k++; L.forEach(p => (D[p] = o ? 'ok' : 'bad')); A.step(`${L.length} cell${L.length > 1 ? 's' : ''}: ${o ? 'closed' : 'the search left the grid, not closed'}.`, A.grid('grid', G, { hl: { ...D } }), A.vars({ closed: k })); } A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Two closed islands', '5 × 8 grid', () => run([[1, 1, 1, 1, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 1, 0], [1, 0, 1, 0, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 0, 1], [1, 1, 1, 1, 1, 1, 1, 0]]));
''',
)], },
1304: {"after": [dict(
name="Balance with the last number",
idea="Take 1 to n - 1 and the negative of their sum.",
approach=r'''
**One number repairs everything.** The first numbers are different and positive. Their negative sum is negative, or 0 for `n = 1`, so it is different from all others.

* Time: **O(n)** — one step per number.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class SumZero {

    public int[] sumZero(int n) {
        int[] out = new int[n];
        for (int i = 1; i < n; i++) {
            out[i - 1] = i;
            out[n - 1] -= i;
        }
        return out;
    }
}
''',
trace=r'''
function run(n) {
  const O = Array(n).fill(''); let s = 0; O[n - 1] = 0; A.step('The last place collects the negative sum.', A.arr('out', O)); for (let i = 1; i < n; i++) { O[i - 1] = i; s += i; O[n - 1] = -s; A.step(`Add ${i}: the last number becomes ${-s}.`, A.arr('out', O, { hl: { [i - 1]: 'ok', [n - 1]: 'cur' } })); } A.step(`${n} different number${n > 1 ? 's' : ''} with the sum 0.`, A.arr('Result', O));
}
A.scenario('Five numbers', 'n = 5', () => run(5));
A.scenario('Two numbers', 'n = 2', () => run(2));
''',
)], },
1405: {"variants": [dict(
name="Heap of letters",
idea="Take the most frequent letter from a heap, or the second one if necessary.",
approach=r'''
**Greedy with a priority queue.** If the most frequent letter would be the third equal one in a row, use the next letter of the heap instead. This version also works for more than three letters.

* Time: **O(a + b + c)** — one letter per step; the heap has at most three entries.
* Space: **O(1)** — the heap, besides the result.
''',
tc="n", sc="1",
java=r'''
public class LongestHappyString {

    public String longestDiverseString(int a, int b, int c) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((x, y) -> Integer.compare(y[1], x[1]));
        int[] counts = {a, b, c};
        for (int i = 0; i < 3; i++) if (counts[i] > 0) heap.add(new int[]{'a' + i, counts[i]});
        StringBuilder out = new StringBuilder();
        while (!heap.isEmpty()) {
            int[] most = heap.poll();
            int n = out.length();
            if (n >= 2 && out.charAt(n - 1) == most[0] && out.charAt(n - 2) == most[0]) {
                if (heap.isEmpty()) break;
                int[] second = heap.poll();
                heap.add(most);
                most = second;
            }
            out.append((char) most[0]);
            if (--most[1] > 0) heap.add(most);
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(a, b, c) {
  let H = [['a', a], ['b', b], ['c', c]].filter(x => x[1]), o = ''; const V = () => A.arr('heap', H.map(x => `${x[0]}: ${x[1]}`), { noIdx: true }); const srt = () => H.sort((x, y) => y[1] - x[1]); srt(); A.step('The most frequent letter is on top.', V()); while (H.length) { let m = H.shift(), t = ''; if (o.length > 1 && o.at(-1) === m[0] && o.at(-2) === m[0]) { if (!H.length) { A.step(`Only ${m[0]} is left, but it would be the third in a row.`, A.chars('text', o, { hl: { [o.length - 1]: 'bad', [o.length - 2]: 'bad' } })); break; } const s = H.shift(); H.push(m); t = `${m[0]} would be the third in a row, so take ${s[0]}`; m = s; } o += m[0]; if (--m[1]) H.push(m); srt(); A.step(`${t || `Take ${m[0]}`}.`, A.chars('text', o, { hl: { [o.length - 1]: t ? 'alt' : 'ok' } }), V()); } A.step(`"${o}".`, A.text('Result', `"${o}"`, 'ok'));
}
A.scenario('One large count', 'a = 1, b = 1, c = 7', () => run(1, 1, 7));
A.scenario('Two letters', 'a = 4, b = 2, c = 0', () => run(4, 2, 0));
''',
)], },
1470: {"after": [dict(
name="Two numbers in one place",
idea="Pack each pair into one integer and unpack from the end.",
approach=r'''
**In place.** The numbers are at most 1000, so they fit into 10 bits. Place `i` of the first half gets the partner in the higher bits. Unpacking from the last pair to the first never overwrites a pair that is still needed.

* Time: **O(n)** — two passes.
* Space: **O(1)** — the array is reused.
''',
tc="n", sc="1",
java=r'''
public class ShuffleTheArray {

    public int[] shuffle(int[] nums, int n) {
        for (int i = 0; i < n; i++) nums[i] |= nums[i + n] << 10;
        for (int i = n - 1; i >= 0; i--) {
            int pair = nums[i];
            nums[2 * i + 1] = pair >> 10;
            nums[2 * i] = pair & 1023;
        }
        return nums;
    }
}
''',
trace=r'''
function run(a, n) {
  a = a.slice(); A.step('The partner of i is at i + n.', A.arr('nums', a)); for (let i = 0; i < n; i++) { const x = a[i]; a[i] = `${x}|${a[i + n]}`; A.step(`Pack ${x} and ${a[i + n]} into place ${i}.`, A.arr('nums', a, { hl: { [i]: 'ok', [i + n]: 'sel' } })); } for (let i = n - 1; i >= 0; i--) { const [x, y] = String(a[i]).split('|').map(Number); a[2 * i + 1] = y; a[2 * i] = x; A.step(`Unpack ${x} and ${y} to the places ${2 * i} and ${2 * i + 1}.`, A.arr('nums', a, { hl: { [2 * i]: 'ok', [2 * i + 1]: 'ok' } })); } A.step('Done.', A.arr('Result', a));
}
A.scenario('Three pairs', '[2,5,1,3,4,7]', () => run([2, 5, 1, 3, 4, 7], 3));
A.scenario('One pair', '[1,2]', () => run([1, 2], 1));
''',
)], },
1498: {"variants": [dict(
name="Fixed smallest number",
idea="For each smallest number, double the ways for every number that fits.",
approach=r'''
**Sort and scan.** Only the smallest and the largest number count, so the order does not matter. With `nums[i]` as the smallest one, each later number that fits together with it may be taken or not, which doubles the number of ways.

* Time: **O(n²)** — a scan for each start.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
''',
tc="n2", sc="1",
java=r'''
public class NumSubseqSumCondition {

    public int numSubseq(int[] nums, int target) {
        Arrays.sort(nums);
        long total = 0;
        for (int i = 0; i < nums.length && 2 * nums[i] <= target; i++) {
            long ways = 1;
            for (int j = i + 1; j < nums.length && nums[i] + nums[j] <= target; j++) ways = 2 * ways % 1_000_000_007;
            total += ways;
        }
        return (int) (total % 1_000_000_007);
    }
}
''',
trace=r'''
function run(a, t) {
  a = a.slice().sort((x, y) => x - y); let s = 0; A.step(`Sort. The smallest plus the largest number may be at most ${t}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { if (2 * a[i] > t) { A.step(`${a[i]} + ${a[i]} is already larger than ${t}: stop.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.vars({ total: s })); break; } let j = i + 1; while (j < a.length && a[i] + a[j] <= t) j++; const w = 2 ** (j - i - 1); s += w; A.step(`Smallest ${a[i]}: ${j - i - 1} other number${j - i === 2 ? '' : 's'} may be used, ${w} way${w > 1 ? 's' : ''}.`, A.arr('nums', a, { range: [i, j - 1], hl: { ...Object.fromEntries([...Array(j - i - 1).keys()].map(k => [i + 1 + k, 'ok'])), [i]: 'cur' } }), A.vars({ total: s })); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Four numbers', '[3,5,6,7], target 9', () => run([3, 5, 6, 7], 9));
A.scenario('Six numbers', '[2,3,3,4,6,7], target 12', () => run([2, 3, 3, 4, 6, 7], 12));
''',
)], },
1523: {"variants": [dict(
name="Count one by one",
idea="Begin at the first odd number and go on in steps of two.",
approach=r'''
**Simple loop.** `low | 1` is the first odd number that is not below `low`.

* Time: **O(n)** — for a range with `n` numbers.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CountOddsInRange {

    public int countOdds(int low, int high) {
        int count = 0;
        for (int x = low | 1; x <= high; x += 2) count++;
        return count;
    }
}
''',
trace=r'''
function run(l, h) {
  const R = [...Array(h - l + 1).keys()].map(i => l + i), H = {}; let c = 0; A.step(`The first odd number is ${l | 1}.`, A.arr('range', R, { noIdx: true })); for (let x = l | 1; x <= h; x += 2) { H[x - l] = 'ok'; c++; A.step(`Count ${x}.`, A.arr('range', R, { noIdx: true, hl: { ...H } }), A.vars({ count: c })); } A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Odd ends', '3 to 7', () => run(3, 7));
A.scenario('Even ends', '8 to 14', () => run(8, 14));
''',
)], },
1572: {"variants": [dict(
name="Look at all cells",
idea="Add a cell if it lies on one of the diagonals.",
approach=r'''
**Brute force.** On the main diagonal, row and column are equal; on the other one, their sum is `n - 1`. With "or", the centre is counted once only.

* Time: **O(n²)** — all cells, although only `2n` matter.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MatrixDiagonalSum {

    public int diagonalSum(int[][] mat) {
        int n = mat.length, sum = 0;
        for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) if (r == c || r + c == n - 1) sum += mat[r][c];
        return sum;
    }
}
''',
trace=r'''
function run(M) {
  const n = M.length, H = {}; let s = 0; A.step('Test every cell.', A.grid('mat', M)); M.forEach((q, r) => q.forEach((x, c) => { const a = r === c, b = r + c === n - 1; if (a || b) { s += x; H[`${r},${c}`] = 'ok'; } A.step(a && b ? `${x} lies on both diagonals: add it once.` : a ? `${x} lies on the main diagonal.` : b ? `${x} lies on the other diagonal.` : `${x} lies on no diagonal.`, A.grid('mat', M, { hl: { ...H, [`${r},${c}`]: a || b ? 'cur' : 'bad' } }), A.vars({ sum: s })); })); A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Three rows', '3 × 3 matrix', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Two rows', '2 × 2 matrix', () => run([[4, 1], [2, 5]]));
''',
)], },
86: {"variants": [dict(
name="Collect the values",
idea="Write the small values first and the others afterwards.",
approach=r'''
**Two passes with a list.** Walk through the nodes twice: first for the values below `x`, then for the rest. The order inside both groups stays. At the end, the values are written back into the nodes.

* Time: **O(n)** — three walks.
* Space: **O(n)** — the values.
''',
tc="n", sc="n",
java=r'''
public class PartitionList {

    public ListNode partition(ListNode head, int x) {
        List<Integer> values = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) if (node.val < x) values.add(node.val);
        for (ListNode node = head; node != null; node = node.next) if (node.val >= x) values.add(node.val);
        int i = 0;
        for (ListNode node = head; node != null; node = node.next) node.val = values.get(i++);
        return head;
    }
}
''',
trace=r'''
function run(L, x) {
  const V = []; A.step(`Values below ${x} go first.`, A.list('list', L)); for (const s of [true, false]) L.forEach((v, i) => { if (v < x !== s) return; V.push(v); A.step(`${s ? 'First' : 'Second'} walk: collect ${v}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.arr('values', V, { hl: { [V.length - 1]: s ? 'ok' : 'alt' } })); }); A.step('Write the values back into the nodes.', A.list('Result', V));
}
A.scenario('Six nodes', '1→4→3→2→5→2, x = 3', () => run([1, 4, 3, 2, 5, 2], 3));
A.scenario('Two nodes', '2→1, x = 2', () => run([2, 1], 2));
''',
)], },
144: {"variants": [dict(
name="Recursion",
idea="Write the node, then the left and the right side.",
approach=r'''
**Direct translation.** The definition of preorder is already the algorithm.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class PreorderTraversal {

    public List<Integer> preorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        visit(root, out);
        return out;
    }

    private void visit(TreeNode node, List<Integer> out) {
        if (node == null) return;
        out.add(node.val);
        visit(node.left, out);
        visit(node.right, out);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), O = [], S = [], H = {}; A.step('Call for the root.', A.tree('tree', R)); const f = x => { if (!x) return; S.push(x.val); O.push(x.val); A.step(`Write ${x.val}, then visit its children.`, A.tree('tree', R, { hl: { ...H, [x.id]: 'cur' } }), A.stack('open calls', S), A.arr('output', O, { noIdx: true })); H[x.id] = 'ok'; f(x.left); f(x.right); S.pop(); }; f(R); A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
''',
)], "after": [dict(
name="Morris traversal",
idea="Temporary links lead back from the left side to the right one.",
approach=r'''
**Threads.** Before going to the left, the last node of the left side gets a link to the current node. When the link is followed, the left side is finished; it is removed and the way goes on to the right. Each node is written before going to the left.

* Time: **O(n)** — each edge is walked at most a constant number of times.
* Space: **O(1)** — besides the result; the tree is restored.
''',
tc="n", sc="1",
java=r'''
public class PreorderTraversal {

    public List<Integer> preorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        TreeNode node = root;
        while (node != null) {
            if (node.left == null) {
                out.add(node.val);
                node = node.right;
                continue;
            }
            TreeNode last = node.left;
            while (last.right != null && last.right != node) last = last.right;
            if (last.right == null) {
                out.add(node.val);
                last.right = node;
                node = node.left;
            } else {
                last.right = null;
                node = node.right;
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), O = [], T = new Map(); let x = R; const W = (h, m) => A.step(m, A.tree('tree', R, { hl: h }), A.arr('output', O, { noIdx: true }), A.arr('links', [...T].map(([a, b]) => `${a.val}→${b.val}`), { noIdx: true })); W({}, 'Begin at the root.'); const N = y => { if (T.has(y)) return T.get(y); return y.right; }; while (x) { if (!x.left) { O.push(x.val); const n = N(x); W({ [x.id]: 'ok' }, `${x.val} has no left child: write it${n ? ` and go to ${n.val}` : ''}.`); x = n; continue; } let l = x.left; while (l.right) l = l.right; if (!T.has(l)) { O.push(x.val); T.set(l, x); W({ [x.id]: 'ok', [l.id]: 'alt' }, `Write ${x.val}, link ${l.val} to it and go to the left.`); x = x.left; } else { T.delete(l); W({ [x.id]: 'cur', [l.id]: 'alt' }, `Back at ${x.val}: remove the link of ${l.val} and go to the right.`); x = N(x); } } A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
''',
)], },
1071: {"variants": [dict(
name="Try all beginnings",
idea="Test every beginning of the shorter text, the longest one first.",
approach=r'''
**Brute force.** A beginning divides a text if its length fits and repeating it produces the text. The first beginning that divides both is the result.

* Time: **O(min(m, n) · (m + n))** — each candidate is compared with both texts.
* Space: **O(m + n)** — the repeated texts.
''',
tc="n2", sc="n",
java=r'''
public class GcdOfStrings {

    public String gcdOfStrings(String str1, String str2) {
        for (int length = Math.min(str1.length(), str2.length()); length > 0; length--) {
            String part = str1.substring(0, length);
            if (divides(part, str1) && divides(part, str2)) return part;
        }
        return "";
    }

    private boolean divides(String part, String text) {
        return text.length() % part.length() == 0 && part.repeat(text.length() / part.length()).equals(text);
    }
}
''',
trace=r'''
function run(a, b) {
  const D = (p, t) => t.length % p.length === 0 && p.repeat(t.length / p.length) === t; A.step('Test the longest beginning first.', A.chars('str1', a), A.chars('str2', b)); for (let l = Math.min(a.length, b.length); l; l--) { const p = a.slice(0, l), x = D(p, a), y = D(p, b); A.step(`"${p}": ${x && y ? 'divides both texts' : !x && !y ? 'divides none of them' : `does not divide ${x ? 'str2' : 'str1'}`}.`, A.chars('str1', a, { range: [0, l - 1], hl: { 0: x ? 'ok' : 'bad' } }), A.chars('str2', b, { range: [0, l - 1], hl: { 0: y ? 'ok' : 'bad' } })); if (x && y) { A.step(`"${p}".`, A.text('Result', `"${p}"`, 'ok')); return; } } A.step('No common part exists.', A.text('Result', '""', 'bad'));
}
A.scenario('Common part', '"ABABAB" and "ABAB"', () => run('ABABAB', 'ABAB'));
A.scenario('Nothing in common', '"LEET" and "CODE"', () => run('LEET', 'CODE'));
''',
)], },
2352: {"variants": [dict(
name="Compare each row with each column",
idea="Go through all pairs and stop at the first difference.",
approach=r'''
**Brute force.** Most pairs differ at the first number already, so this is faster in practice than the bound suggests.

* Time: **O(n³)** — `n²` pairs with up to `n` comparisons.
* Space: **O(1)**
''',
tc="n3", sc="1",
java=r'''
public class EqualRowColumnPairs {

    public int equalPairs(int[][] grid) {
        int n = grid.length, pairs = 0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                int i = 0;
                while (i < n && grid[r][i] == grid[i][c]) i++;
                if (i == n) pairs++;
            }
        }
        return pairs;
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length; let p = 0; A.step('Compare every row with every column.', A.grid('grid', G)); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { let i = 0; while (i < n && G[r][i] === G[i][c]) i++; const o = i === n; if (o) p++; const H = {}; for (let k = 0; k < n; k++) { H[`${r},${k}`] = 'sel'; H[`${k},${c}`] = 'alt'; } if (o) Object.keys(H).forEach(k => (H[k] = 'ok')); else { H[`${r},${i}`] = 'bad'; H[`${i},${c}`] = 'bad'; } A.step(`Row ${r} and column ${c}: ${o ? 'equal' : `different at place ${i}`}.`, A.grid('grid', G, { hl: H }), A.vars({ pairs: p })); } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Three pairs', '4 × 4 grid', () => run([[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]));
A.scenario('One pair', '3 × 3 grid', () => run([[3, 2, 1], [1, 7, 6], [2, 7, 7]]));
''',
)], },
2130: {"variants": [dict(
name="Copy the values",
idea="An array gives access from both ends.",
approach=r'''
**Two pointers in an array.** The twin of place `i` is at `n - 1 - i`. A list cannot be read backwards, an array can.

* Time: **O(n)** — copy and half a pass.
* Space: **O(n)** — the values.
''',
tc="n", sc="n",
java=r'''
public class MaximumTwinSum {

    public int pairSum(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) values.add(node.val);
        int best = 0;
        for (int i = 0, j = values.size() - 1; i < j; i++, j--) best = Math.max(best, values.get(i) + values.get(j));
        return best;
    }
}
''',
trace=r'''
function run(L) {
  let b = 0; A.step('The list can be read in one direction only.', A.list('list', L)); A.step('Copy the values into an array.', A.arr('values', L)); for (let i = 0, j = L.length - 1; i < j; i++, j--) { const s = L[i] + L[j], n = s > b; if (n) b = s; A.step(`${L[i]} + ${L[j]} = ${s}${n ? ', a new maximum' : ''}.`, A.arr('values', L, { hl: { [i]: n ? 'ok' : 'cur', [j]: n ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four nodes', '4→2→2→3', () => run([4, 2, 2, 3]));
A.scenario('Six nodes', '1→8→3→5→2→7', () => run([1, 8, 3, 5, 2, 7]));
''',
)], },
1448: {"variants": [dict(
name="Compare with all ancestors",
idea="Keep the way from the root and test each node against it.",
approach=r'''
**Direct translation.** A node is good if no node on the way is larger. The way changes by one node per step, but each test reads all of it. Only its maximum would be needed.

* Time: **O(n · h)** — one comparison per ancestor; O(n²) for a chain.
* Space: **O(h)** — the way and the recursion, up to `n`.
''',
tc="n2", sc="n",
java=r'''
public class CountGoodNodes {

    public int goodNodes(TreeNode root) {
        return count(root, new ArrayDeque<>());
    }

    private int count(TreeNode node, Deque<Integer> way) {
        if (node == null) return 0;
        int good = 1;
        for (int above : way) if (above > node.val) good = 0;
        way.push(node.val);
        good += count(node.left, way) + count(node.right, way);
        way.pop();
        return good;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), P = [], G = {}; let g = 0; A.step('Test each node against the way from the root.', A.tree('tree', R)); const f = x => { if (!x) return; const b = P.filter(p => p.val > x.val), o = !b.length; if (o) { g++; G[x.id] = 'ok'; } A.step(o ? `${x.val}: no larger node above it, good.` : `${x.val}: ${b[0].val} above it is larger.`, A.tree('tree', R, { hl: { ...G, ...Object.fromEntries(P.map(p => [p.id, b.includes(p) ? 'bad' : 'sel'])), [x.id]: o ? 'ok' : 'cur' } }), A.arr('way', P.map(p => p.val), { noIdx: true }), A.vars({ good: g })); P.push(x); f(x.left); f(x.right); P.pop(); }; f(R); A.step(`${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Four good nodes', '[3,1,4,3,null,1,5]', () => run([3, 1, 4, 3, null, 1, 5]));
A.scenario('Equal values', '[3,3,null,4,2]', () => run([3, 3, null, 4, 2]));
''',
)], "after": [dict(
name="Stack of nodes and maxima",
idea="Each waiting node knows the largest value on its way.",
approach=r'''
**Iterative.** The maximum is stored together with the node, so nothing has to be taken back when the search changes to another branch.

* Time: **O(n)** — every node once.
* Space: **O(h)** — at most one waiting node per level, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class CountGoodNodes {

    private record Entry(TreeNode node, int largest) { }

    public int goodNodes(TreeNode root) {
        Deque<Entry> stack = new ArrayDeque<>(List.of(new Entry(root, root.val)));
        int good = 0;
        while (!stack.isEmpty()) {
            Entry e = stack.pop();
            if (e.node().val >= e.largest()) good++;
            int largest = Math.max(e.largest(), e.node().val);
            if (e.node().right != null) stack.push(new Entry(e.node().right, largest));
            if (e.node().left != null) stack.push(new Entry(e.node().left, largest));
        }
        return good;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), S = [[R, R.val]], H = {}; let g = 0; const W = () => A.stack('node, maximum', S.map(([x, m]) => `${x.val}, ${m}`)); A.step('Begin with the root.', A.tree('tree', R), W()); while (S.length) { const [x, m] = S.pop(), o = x.val >= m, n = Math.max(m, x.val); if (o) { g++; H[x.id] = 'ok'; } if (x.right) S.push([x.right, n]); if (x.left) S.push([x.left, n]); A.step(o ? `${x.val} is not smaller than ${m}: good.` : `${x.val} is smaller than ${m}: not good.`, A.tree('tree', R, { hl: { ...H, [x.id]: o ? 'ok' : 'bad' } }), W(), A.vars({ good: g })); } A.step(`${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Four good nodes', '[3,1,4,3,null,1,5]', () => run([3, 1, 4, 3, null, 1, 5]));
A.scenario('Equal values', '[3,3,null,4,2]', () => run([3, 3, null, 4, 2]));
''',
)], },
1466: {"variants": [dict(
name="Repeated passes over the roads",
idea="Grow the set of reached cities until it contains all.",
approach=r'''
**Without a graph.** A road with exactly one reached end leads to a new city. If the road points away from the reached side, it must be turned around. One pass can miss roads that become usable later, so the passes are repeated.

* Time: **O(n²)** — up to `n` passes over `n - 1` roads.
* Space: **O(n)** — one mark per city.
''',
tc="n2", sc="n",
java=r'''
public class ReorderRoutes {

    public int minReorder(int n, int[][] connections) {
        boolean[] reached = new boolean[n];
        reached[0] = true;
        int count = 1, turned = 0;
        while (count < n) {
            for (int[] road : connections) {
                if (reached[road[0]] == reached[road[1]]) continue;
                if (reached[road[0]]) turned++;
                reached[road[0]] = reached[road[1]] = true;
                count++;
            }
        }
        return turned;
    }
}
''',
trace=r'''
function run(n, C, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), R = new Set([0]), K = {}; let t = 0, p = 0; const V = (h) => A.graph('roads', N, C.map(([a, b], i) => (K[i] === 'turned' ? [b, a, '', 'bad'] : [a, b, '', h === i ? 'cur' : K[i] ? 'ok' : ''])), { directed: true, hl: Object.fromEntries([...R].map(x => [x, 'ok'])) }); A.step('Only city 0 is reached.', V()); while (R.size < n) { p++; C.forEach(([a, b], i) => { if (R.has(a) === R.has(b)) { if (!R.has(a)) A.step(`Pass ${p}: neither ${a} nor ${b} is reached yet.`, V(i), A.vars({ turned: t })); return; } const o = R.has(a); if (o) t++; K[i] = o ? 'turned' : 'kept'; R.add(a); R.add(b); A.step(o ? `Pass ${p}: ${a}→${b} points away, turn it around.` : `Pass ${p}: ${a}→${b} points to the reached side.`, V(i), A.vars({ turned: t })); }); } A.step(`${t} road${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Six cities', 'five roads', () => run(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]], [[180, 40], [100, 100], [180, 160], [40, 160], [260, 100], [340, 160]]));
A.scenario('Two passes', 'four roads', () => run(5, [[3, 4], [3, 2], [1, 2], [1, 0]], [[40, 100], [110, 100], [180, 100], [250, 100], [320, 100]]));
''',
)], },
2542: {"variants": [dict(
name="Try all selections",
idea="Take or leave each index until k are chosen.",
approach=r'''
**Brute force.** The sum and the minimum are carried along, so each complete selection is evaluated immediately.

* Time: **O(2ⁿ)** — two choices per index.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MaximumSubsequenceScore {

    public long maxScore(int[] nums1, int[] nums2, int k) {
        return best(nums1, nums2, 0, k, 0, Integer.MAX_VALUE);
    }

    private long best(int[] a, int[] b, int i, int left, long sum, int least) {
        if (left == 0) return sum * least;
        if (i == a.length) return -1;
        long take = best(a, b, i + 1, left - 1, sum + a[i], Math.min(least, b[i]));
        return Math.max(take, best(a, b, i + 1, left, sum, least));
    }
}
''',
trace=r'''
function run(a, b, k) {
  let m = -1; A.step(`Select ${k} place${k > 1 ? 's' : ''}.`, A.arr('nums1', a), A.arr('nums2', b)); const f = (i, P) => { if (P.length === k) { const s = P.reduce((x, j) => x + a[j], 0), l = Math.min(...P.map(j => b[j])), n = s * l > m; if (n) m = s * l; A.step(`${k > 1 ? `(${P.map(j => a[j]).join(' + ')})` : s} · ${l} = ${s * l}${n ? ', the best so far' : ''}.`, A.arr('nums1', a, { hl: Object.fromEntries(P.map(j => [j, n ? 'ok' : 'sel'])) }), A.arr('nums2', b, { hl: Object.fromEntries(P.map(j => [j, b[j] === l ? 'cur' : 'sel'])) }), A.vars({ best: m })); return; } if (i === a.length) return; f(i + 1, [...P, i]); f(i + 1, P); }; f(0, []); A.step(`${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three of four', '[1,3,3,2] and [2,1,3,4]', () => run([1, 3, 3, 2], [2, 1, 3, 4], 3));
A.scenario('One of five', '[4,2,3,1,1] and [7,5,10,9,6]', () => run([4, 2, 3, 1, 1], [7, 5, 10, 9, 6], 1));
''',
)], },
}
