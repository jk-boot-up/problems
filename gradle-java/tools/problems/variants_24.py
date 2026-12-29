"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
455: {"variants": [dict(
name="Smallest fitting cookie by search",
idea="Search for each child the smallest free cookie that is large enough.",
approach=r'''
**Greedy without sorting.** The order of the children does not matter here. A child takes a cookie that is much too large only if all closer ones are gone already, so another assignment could not serve more children.

* Time: **O(n · m)** — a search over all cookies per child.
* Space: **O(m)** — marks for used cookies.
''',
tc="n2", sc="n",
java=r'''
public class AssignCookies {

    public int findContentChildren(int[] g, int[] s) {
        boolean[] used = new boolean[s.length];
        int content = 0;
        for (int greed : g) {
            int best = -1;
            for (int j = 0; j < s.length; j++)
                if (!used[j] && s[j] >= greed && (best < 0 || s[j] < s[best])) best = j;
            if (best < 0) continue;
            used[best] = true;
            content++;
        }
        return content;
    }
}
''',
trace=r'''
function run(g, s) {
  const U = {}; let c = 0; A.step('Give each child the smallest cookie that is enough.', A.arr('greed', g), A.arr('cookies', s)); g.forEach((x, i) => { let b = -1; s.forEach((y, j) => { if (!U[j] && y >= x && (b < 0 || y < s[b])) b = j; }); if (b >= 0) c++; A.step(b < 0 ? `Greed ${x}: no free cookie is large enough.` : `Greed ${x}: take the cookie of size ${s[b]}.`, A.arr('greed', g, { hl: { [i]: b < 0 ? 'bad' : 'ok' } }), A.arr('cookies', s, { hl: { ...U, ...(b < 0 ? {} : { [b]: 'ok' }) } }), A.vars({ content: c })); if (b >= 0) U[b] = 'sel'; }); A.step(`${c} content child${c === 1 ? '' : 'ren'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Not enough cookies', '[1,2,3] and [1,1]', () => run([1, 2, 3], [1, 1]));
A.scenario('Large cookie is kept', '[7,10,8] and [9,12,5]', () => run([7, 10, 8], [9, 12, 5]));
''',
)], },
515: {"after": [dict(
name="Depth-first search",
idea="Visit the tree in depth and update the maximum of the current row.",
approach=r'''
**Depth as index.** The first node of a row adds an entry, every further node can only increase it. The order of the visits does not matter for a maximum.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion depth, up to `n`, besides the result.
''',
tc="n", sc="n",
java=r'''
public class LargestValuePerRow {

    public List<Integer> largestValues(TreeNode root) {
        List<Integer> largest = new ArrayList<>();
        visit(root, 0, largest);
        return largest;
    }

    private void visit(TreeNode node, int depth, List<Integer> largest) {
        if (node == null) return;
        if (depth == largest.size()) largest.add(node.val);
        else largest.set(depth, Math.max(largest.get(depth), node.val));
        visit(node.left, depth + 1, largest);
        visit(node.right, depth + 1, largest);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = []; A.step('One maximum per row.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; const w = L[d], n = d === L.length || x.val > w; L[d] = n ? x.val : w; A.step(w === undefined ? `${x.val} is the first value in row ${d}.` : n ? `${x.val} is larger than ${w} in row ${d}.` : `${x.val} is not larger than ${w} in row ${d}.`, A.tree('tree', R, { hl: { [x.id]: n ? 'ok' : 'cur' } }), A.arr('largest', L, { hl: { [d]: n ? 'ok' : 'sel' } })); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('Done.', A.arr('Result', L));
}
A.scenario('Three rows', '[1,3,2,5,3,null,9]', () => run([1, 3, 2, 5, 3, null, 9]));
A.scenario('Maximum on the left', '[4,8,6,1,2]', () => run([4, 8, 6, 1, 2]));
''',
)], },
979: {"variants": [dict(
name="Compute each subtree again",
idea="For every edge, count the nodes and the coins below it.",
approach=r'''
**One edge at a time.** A subtree with `k` nodes and `c` coins must send or receive exactly `|c - k|` coins over the edge to its parent. The sum over all edges is the number of moves. Here, each subtree is counted from scratch.

* Time: **O(n · h)** — each node is counted once for every ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n2", sc="n",
java=r'''
public class DistributeCoins {

    public int distributeCoins(TreeNode root) {
        if (root == null) return 0;
        return Math.abs(balance(root)) + distributeCoins(root.left) + distributeCoins(root.right);
    }

    private int balance(TreeNode node) {
        return node == null ? 0 : node.val - 1 + balance(node.left) + balance(node.right);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let m = 0; const I = x => (x ? [x, ...I(x.left), ...I(x.right)] : []); A.step('Each node shows its coins.', A.tree('tree', R)); for (const x of I(R)) { const S = I(x), c = S.reduce((a, y) => a + y.val, 0), k = S.length, d = Math.abs(c - k); m += d; A.step(x === R ? `Whole tree: ${k} nodes and ${c} coins, balanced.` : `Subtree with ${k} node${k > 1 ? 's' : ''} and ${c} coin${c === 1 ? '' : 's'}: ${d ? `${d} move${d > 1 ? 's' : ''} over the edge above` : 'no move needed'}.`, A.tree('tree', R, { hl: Object.fromEntries(S.map(y => [y.id, y === x ? 'cur' : 'sel'])) }), A.vars({ moves: m })); } A.step(`${m} move${m === 1 ? '' : 's'}.`, A.text('Result', m, 'ok'));
}
A.scenario('Coins in a leaf', '[0,3,0]', () => run([0, 3, 0]));
A.scenario('Coins further down', '[1,0,0,null,3]', () => run([1, 0, 0, null, 3]));
''',
)], },
1162: {"variants": [dict(
name="Compare with all land cells",
idea="Compute for each water cell the distance to the nearest land cell.",
approach=r'''
**Brute force.** Nothing blocks the way, so the distance is the difference of the rows plus the difference of the columns. The result is the largest of the smallest distances.

* Time: **O(n⁴)** — up to `n²` water cells times `n²` land cells; the chart has no class above n³.
* Space: **O(n²)** — the list of land cells.
''',
tc="n3", sc="n2",
java=r'''
public class AsFarFromLand {

    public int maxDistance(int[][] grid) {
        List<int[]> land = new ArrayList<>();
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid.length; c++) if (grid[r][c] == 1) land.add(new int[]{r, c});
        if (land.isEmpty()) return -1;
        int best = -1;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid.length; c++) {
                if (grid[r][c] == 1) continue;
                int nearest = Integer.MAX_VALUE;
                for (int[] cell : land) nearest = Math.min(nearest, Math.abs(cell[0] - r) + Math.abs(cell[1] - c));
                best = Math.max(best, nearest);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(G) {
  const L = {}, W = []; G.forEach((q, r) => q.forEach((x, c) => (x ? (L[`${r},${c}`] = 'sel') : W.push([r, c])))); const K = Object.keys(L).map(k => k.split(',').map(Number)); let b = -1; A.step(`${K.length} land cell${K.length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: L })); for (const [r, c] of W) { const D = K.map(([x, y]) => Math.abs(x - r) + Math.abs(y - c)), m = Math.min(...D), j = D.indexOf(m), n = m > b; if (n) b = m; A.step(`(${r}, ${c}): the nearest land is at distance ${m}${n ? ', a new maximum' : ''}.`, A.grid('grid', G, { hl: { ...L, [K[j].join(',')]: 'ok', [`${r},${c}`]: 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four islands', '3 × 3 grid', () => run([[1, 0, 1], [0, 0, 0], [1, 0, 1]]));
A.scenario('Land in one corner', '3 × 3 grid', () => run([[1, 0, 0], [0, 0, 0], [0, 0, 0]]));
''',
)], "after": [dict(
name="Two passes over the grid",
idea="Distances come from the top left first, and from the bottom right afterwards.",
approach=r'''
**DP without a queue.** A shortest way to land can be split into steps up or left and steps down or right. The first pass uses the neighbours above and on the left, the second one those below and on the right. After both, every distance is correct.

* Time: **O(n²)** — two passes.
* Space: **O(n²)** — the distances.
''',
tc="n2", sc="n2",
java=r'''
public class AsFarFromLand {

    public int maxDistance(int[][] grid) {
        int n = grid.length, far = 2 * n, best = 0;
        int[][] d = new int[n + 2][n + 2];
        for (int[] row : d) Arrays.fill(row, far);
        for (int r = 1; r <= n; r++)
            for (int c = 1; c <= n; c++) d[r][c] = grid[r - 1][c - 1] == 1 ? 0 : 1 + Math.min(d[r - 1][c], d[r][c - 1]);
        for (int r = n; r >= 1; r--) {
            for (int c = n; c >= 1; c--) {
                d[r][c] = Math.min(d[r][c], 1 + Math.min(d[r + 1][c], d[r][c + 1]));
                best = Math.max(best, d[r][c]);
            }
        }
        return best == 0 || best >= far ? -1 : best;
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length, D = G.map(r => r.map(() => '')), g = (r, c) => (D[r]?.[c] === undefined || D[r][c] === '∞' || D[r][c] === '' ? Infinity : D[r][c]), s = v => (v === Infinity ? '∞' : v); A.step('1 is land, 0 is water.', A.grid('grid', G)); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { D[r][c] = G[r][c] ? 0 : s(1 + Math.min(g(r - 1, c), g(r, c - 1))); A.step(`First pass, (${r}, ${c}): ${G[r][c] ? 'land, 0' : D[r][c] === '∞' ? 'no land above or on the left' : `${D[r][c]} from above or the left`}.`, A.grid('distance', D, { hl: { [`${r},${c}`]: 'cur' } })); } for (let r = n - 1; r >= 0; r--) for (let c = n - 1; c >= 0; c--) { const o = D[r][c], v = Math.min(g(r, c), 1 + Math.min(g(r + 1, c), g(r, c + 1))); D[r][c] = s(v); if (o !== D[r][c]) A.step(`Second pass, (${r}, ${c}): ${D[r][c]} instead of ${o}.`, A.grid('distance', D, { hl: { [`${r},${c}`]: 'ok' } })); } const m = Math.max(...D.flat().map(x => (x === '∞' ? Infinity : x))), v = m === 0 || m === Infinity ? -1 : m; A.step(v < 0 ? 'Only one kind of cell exists.' : `The largest distance is ${v}.`, A.grid('distance', D, { hl: v < 0 ? {} : Object.fromEntries(D.flatMap((q, r) => q.map((x, c) => [r, c, x])).filter(t => t[2] === m).map(t => [`${t[0]},${t[1]}`, 'ok'])) }), A.text('Result', v, v < 0 ? 'bad' : 'ok'));
}
A.scenario('Four islands', '3 × 3 grid', () => run([[1, 0, 1], [0, 0, 0], [1, 0, 1]]));
A.scenario('Land in the last corner', '3 × 3 grid', () => run([[0, 0, 0], [0, 0, 0], [0, 0, 1]]));
''',
)], },
1475: {"variants": [dict(
name="Look ahead for each price",
idea="Search the first later price that is not higher.",
approach=r'''
**Brute force.** The first match behind the price is the discount. Without a match, the price stays.

* Time: **O(n²)** — for increasing prices, every search runs to the end.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class FinalPrices {

    public int[] finalPrices(int[] prices) {
        int[] out = prices.clone();
        for (int i = 0; i < prices.length; i++) {
            int j = i + 1;
            while (j < prices.length && prices[j] > prices[i]) j++;
            if (j < prices.length) out[i] -= prices[j];
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const O = a.slice(); A.step('Search a discount for each price.', A.arr('prices', a)); a.forEach((x, i) => { let j = i + 1; const S = {}; while (j < a.length && a[j] > x) S[j++] = 'bad'; const o = j < a.length; if (o) O[i] -= a[j]; A.step(o ? `${x} - ${a[j]} = ${O[i]}.` : `No later price is ${x} or lower.`, A.arr('prices', a, { hl: { ...S, ...(o ? { [j]: 'ok' } : {}), [i]: 'cur' } }), A.arr('final prices', O, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Mixed prices', '[8,4,6,2,3]', () => run([8, 4, 6, 2, 3]));
A.scenario('Equal prices', '[10,1,1,6]', () => run([10, 1, 1, 6]));
''',
)], },
1029: {"variants": [dict(
name="Table by people in the first city",
idea="Decide for each person, knowing how many went to city A so far.",
approach=r'''
**DP.** `best[a]` is the lowest cost with `a` people in city A; the others are in city B. Each person continues either from `a - 1` (goes to A) or from `a` (goes to B). Going down with `a` keeps the old values intact.

* Time: **O(n²)** — up to `n / 2` counts per person.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class TwoCityScheduling {

    public int twoCitySchedCost(int[][] costs) {
        int half = costs.length / 2, far = Integer.MAX_VALUE / 2;
        int[] best = new int[half + 1];
        Arrays.fill(best, far);
        best[0] = 0;
        for (int i = 0; i < costs.length; i++) {
            for (int a = Math.min(half, i + 1); a >= 0; a--) {
                int toB = i - a < half ? best[a] + costs[i][1] : far;
                int toA = a > 0 ? best[a - 1] + costs[i][0] : far;
                best[a] = Math.min(far, Math.min(toA, toB));
            }
        }
        return best[half];
    }
}
''',
trace=r'''
function run(C) {
  const h = C.length / 2, F = Infinity, s = v => (v === F ? '–' : v); let B = Array(h + 1).fill(F); B[0] = 0; A.step(`${h} people go to each city.`, A.grid('cost in A, cost in B', C), A.arr('best with a people in A', B.map(s))); C.forEach(([x, y], i) => { const N = B.map((v, a) => Math.min(a ? B[a - 1] + x : F, i - a < h ? v + y : F)); B = N; A.step(`Person ${i}: ${x} for A or ${y} for B.`, A.grid('cost in A, cost in B', C, { hl: { [`${i},0`]: 'cur', [`${i},1`]: 'cur' } }), A.arr('best with a people in A', B.map(s))); }); A.step(`${h} people in A: ${B[h]}.`, A.arr('best with a people in A', B.map(s), { hl: { [h]: 'ok' } }), A.text('Result', B[h], 'ok'));
}
A.scenario('Four people', '[[10,20],[30,200],[400,50],[30,20]]', () => run([[10, 20], [30, 200], [400, 50], [30, 20]]));
''',
)], },
433: {"variants": [dict(
name="Try all ways",
idea="Follow each chain of mutations through the bank with backtracking.",
approach=r'''
**Depth-first search.** From the current gene, continue with every unused bank gene that differs in one letter. Afterwards, release the gene again. The shortest chain is known only after all chains have been tried.

* Time: **O(B! · L)** — in the worst case all orders of the `B` bank genes, each compared in `L` letters.
* Space: **O(B)** — marks and recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MinimumGeneticMutation {

    public int minMutation(String startGene, String endGene, String[] bank) {
        int steps = search(startGene, endGene, bank, new boolean[bank.length]);
        return steps > bank.length ? -1 : steps;
    }

    private int search(String gene, String goal, String[] bank, boolean[] used) {
        if (gene.equals(goal)) return 0;
        int best = bank.length + 1;
        for (int i = 0; i < bank.length; i++) {
            if (used[i] || !oneApart(gene, bank[i])) continue;
            used[i] = true;
            best = Math.min(best, 1 + search(bank[i], goal, bank, used));
            used[i] = false;
        }
        return best;
    }

    private boolean oneApart(String a, String b) {
        int different = 0;
        for (int i = 0; i < a.length(); i++) if (a.charAt(i) != b.charAt(i)) different++;
        return different == 1;
    }
}
''',
trace=r'''
function run(s, e, B) {
  const D = (a, b) => [...a].filter((c, i) => c !== b[i]).length; let m = Infinity; A.step(`From ${s} to ${e}.`, A.arr('bank', B)); const f = (g, P) => { if (g === e) { m = Math.min(m, P.length - 1); A.step(`Goal reached in ${P.length - 1} step${P.length === 2 ? '' : 's'}.`, A.arr('bank', B, { hl: Object.fromEntries(P.slice(1).map(p => [B.indexOf(p), 'ok'])) }), A.stack('chain', P), A.vars({ best: m })); return; } const N = B.map((b, i) => i).filter(i => !P.includes(B[i]) && D(g, B[i]) === 1); A.step(N.length ? `${g}: ${N.length} possible mutation${N.length > 1 ? 's' : ''}.` : `${g}: dead end, go back.`, A.arr('bank', B, { hl: { ...Object.fromEntries(P.slice(1).map(p => [B.indexOf(p), 'sel'])), ...Object.fromEntries(N.map(i => [i, 'cur'])) } }), A.stack('chain', P)); N.forEach(i => f(B[i], [...P, B[i]])); }; f(s, [s]); const r = m === Infinity ? -1 : m; A.step(r < 0 ? 'No chain reaches the goal.' : `The shortest chain has ${r} step${r === 1 ? '' : 's'}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Two mutations', 'AACCGGTT → AAACGGTA', () => run('AACCGGTT', 'AAACGGTA', ['AACCGGTA', 'AACCGCTA', 'AAACGGTA']));
A.scenario('Unreachable', 'AAAAAAAA → CCCCCCCC', () => run('AAAAAAAA', 'CCCCCCCC', ['AAAAAAAC', 'CCCCCCCC']));
''',
)], },
172: {"variants": [dict(
name="Count the fives of each number",
idea="Look at every fifth number and count how often 5 divides it.",
approach=r'''
**Follow the definition.** Each zero at the end needs a factor 10 = 2 · 5. There are always enough twos, so only the fives count. 25 contains two of them, 125 three.

* Time: **O(n)** — `n / 5` numbers; the inner loop runs 1.25 times on average.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FactorialTrailingZeroes {

    public int trailingZeroes(int n) {
        int fives = 0;
        for (int i = 5; i <= n; i += 5) for (int x = i; x % 5 == 0; x /= 5) fives++;
        return fives;
    }
}
''',
trace=r'''
function run(n) {
  const M = [], F = []; let t = 0; A.step(`Go through the multiples of 5 up to ${n}.`, A.vars({ n, fives: 0 })); for (let i = 5; i <= n; i += 5) { let c = 0, x = i; while (x % 5 === 0) { x /= 5; c++; } t += c; M.push(i); F.push(c); A.step(`${i} contains ${c === 1 ? 'one five' : `${c} fives`}.`, A.arr('number', M, { noIdx: true, hl: { [M.length - 1]: 'cur' } }), A.arr('fives', F, { noIdx: true, hl: { [M.length - 1]: c > 1 ? 'ok' : 'cur' } }), A.vars({ fives: t })); } A.step(`${n}! ends with ${t} zero${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Up to 30', 'n = 30', () => run(30));
A.scenario('Up to 12', 'n = 12', () => run(12));
''',
)], },
111: {"variants": [dict(
name="Recursion",
idea="The depth is one more than that of the shallower child.",
approach=r'''
**Mind missing children.** If one child is missing, only the other side counts, because a node with one child is no leaf. The whole tree is visited, even if a leaf is very close to the root.

* Time: **O(n)** — every node.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class MinimumDepth {

    public int minDepth(TreeNode root) {
        if (root == null) return 0;
        int left = minDepth(root.left), right = minDepth(root.right);
        if (left == 0 || right == 0) return 1 + left + right;
        return 1 + Math.min(left, right);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = {}; A.step('Compute the children first.', A.tree('tree', R)); const f = x => { if (!x) return 0; const a = f(x.left), b = f(x.right), d = !a || !b ? 1 + a + b : 1 + Math.min(a, b); A.step(!a && !b ? `${x.val} is a leaf: depth 1.` : !a || !b ? `${x.val} has one child: 1 + ${a + b} = ${d}.` : `${x.val}: 1 + the smaller of ${a} and ${b} = ${d}.`, A.tree('tree', R, { hl: { ...L, [x.id]: 'cur' } }), A.vars({ depth: d })); L[x.id] = 'ok'; return d; }, r = f(R); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Leaf near the root', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Chain', '[2,null,3,null,4]', () => run([2, null, 3, null, 4]));
''',
)], },
700: {"variants": [dict(
name="Recursion",
idea="Ask the child on the correct side.",
approach=r'''
**Short form.** A missing node or a hit ends the search. Otherwise, only one of the two children can contain the value.

* Time: **O(h)** — one way down; up to `n` for a chain.
* Space: **O(h)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class SearchInBST {

    public TreeNode searchBST(TreeNode root, int val) {
        if (root == null || root.val == val) return root;
        return searchBST(val < root.val ? root.left : root.right, val);
    }
}
''',
trace=r'''
function run(V, v) {
  const R = A.mkTree(V), C = []; A.step(`Search ${v}.`, A.tree('tree', R)); let x = R; for (;;) { if (!x) { A.step('The place is empty: return null through all calls.', A.tree('tree', R), A.stack('open calls', C)); A.step('Not found.', A.text('Result', 'null', 'bad')); return; } C.push(x.val); if (x.val === v) { A.step(`${v} is found.`, A.tree('tree', R, { hl: { [x.id]: 'ok' } }), A.stack('open calls', C)); A.step('Return this subtree.', A.tree('Result', x)); return; } const l = v < x.val; A.step(`${v} is ${l ? 'smaller' : 'larger'} than ${x.val}: ask the ${l ? 'left' : 'right'} child.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.stack('open calls', C)); x = l ? x.left : x.right; }
}
A.scenario('Found', 'val = 3', () => run([4, 2, 7, 1, 3], 3));
A.scenario('Missing', 'val = 5', () => run([4, 2, 7, 1, 3], 5));
''',
)], },
846: {"variants": [dict(
name="Take the smallest card from a heap",
idea="Begin a group with the smallest card and take the following ones out.",
approach=r'''
**Direct simulation.** The smallest remaining card must begin a group, so the rest of the group is fixed. The library heap finds the minimum quickly, but removing a certain card needs a search through the heap.

* Time: **O(n²)** — a linear search for each removed card.
* Space: **O(n)** — the heap.
''',
tc="n2", sc="n",
java=r'''
public class HandOfStraights {

    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;
        PriorityQueue<Integer> cards = new PriorityQueue<>();
        for (int card : hand) cards.add(card);
        while (!cards.isEmpty()) {
            int first = cards.poll();
            for (int i = 1; i < groupSize; i++) if (!cards.remove(first + i)) return false;
        }
        return true;
    }
}
''',
trace=r'''
function run(h, k) {
  const C = h.slice().sort((a, b) => a - b), G = []; A.step(`Build groups of ${k}.`, A.arr('hand', h)); if (h.length % k) { A.step(`${h.length} cards cannot be divided into groups of ${k}.`, A.text('Result', false, 'bad')); return; } while (C.length) { const f = C.shift(), g = [f]; A.step(`${f} is the smallest card and begins a group.`, A.arr('group', g, { noIdx: true, hl: { 0: 'cur' } }), A.arr('other cards', C, { noIdx: true }), A.arr('finished', G, { noIdx: true })); for (let i = 1; i < k; i++) { const j = C.indexOf(f + i); if (j < 0) { A.step(`${f + i} is missing.`, A.arr('group', g, { noIdx: true }), A.arr('other cards', C, { noIdx: true }), A.text('Result', false, 'bad')); return; } g.push(f + i); C.splice(j, 1); } G.push(g.join(' ')); A.step(`Take the following cards: ${g.join(', ')}.`, A.arr('group', g, { noIdx: true, hl: Object.fromEntries(g.map((_, i) => [i, 'ok'])) }), A.arr('other cards', C, { noIdx: true }), A.arr('finished', G, { noIdx: true })); } A.step('All cards are used.', A.arr('finished', G, { noIdx: true }), A.text('Result', true, 'ok'));
}
A.scenario('Possible', '[1,2,3,6,2,3,4,7,8], groups of 3', () => run([1, 2, 3, 6, 2, 3, 4, 7, 8], 3));
A.scenario('Card is missing', '[1,2,4,5,7,9], groups of 2', () => run([1, 2, 4, 5, 7, 9], 2));
''',
)], },
1431: {"variants": [dict(
name="Compare with every other kid",
idea="Give the extra candies to one kid and compare with all.",
approach=r'''
**Brute force.** The kid has the greatest number if nobody has more. Searching the maximum once would replace all these comparisons.

* Time: **O(n²)** — `n` comparisons per kid.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class KidsWithCandies {

    public List<Boolean> kidsWithCandies(int[] candies, int extraCandies) {
        List<Boolean> out = new ArrayList<>();
        for (int own : candies) {
            boolean greatest = true;
            for (int other : candies) if (other > own + extraCandies) greatest = false;
            out.add(greatest);
        }
        return out;
    }
}
''',
trace=r'''
function run(a, e) {
  const O = []; A.step(`Each kid gets ${e} extra candies in turn.`, A.arr('candies', a)); a.forEach((x, i) => { const B = a.map((_, j) => j).filter(j => a[j] > x + e); O.push(!B.length); A.step(`${x} + ${e} = ${x + e}: ${B.length ? `${B.length} kid${B.length > 1 ? 's have' : ' has'} more` : 'nobody has more'}.`, A.arr('candies', a, { hl: { ...Object.fromEntries(B.map(j => [j, 'bad'])), [i]: B.length ? 'cur' : 'ok' } }), A.arr('result', O)); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('One kid stays behind', '[2,3,5,1,3], 3 extra', () => run([2, 3, 5, 1, 3], 3));
A.scenario('Only one kid', '[4,2,1,1,2], 1 extra', () => run([4, 2, 1, 1, 2], 1));
''',
)], },
334: {"variants": [dict(
name="Smaller before and larger behind",
idea="Test each number as the middle of the triplet.",
approach=r'''
**Two helper arrays.** The middle number needs a smaller one before it and a larger one behind it. The smallest number on the left and the largest one on the right are enough to decide.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
''',
tc="n", sc="n",
java=r'''
public class IncreasingTriplet {

    public boolean increasingTriplet(int[] nums) {
        int n = nums.length;
        int[] least = nums.clone(), greatest = nums.clone();
        for (int i = 1; i < n; i++) least[i] = Math.min(least[i - 1], nums[i]);
        for (int i = n - 2; i >= 0; i--) greatest[i] = Math.max(greatest[i + 1], nums[i]);
        for (int i = 0; i < n; i++) if (least[i] < nums[i] && nums[i] < greatest[i]) return true;
        return false;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, L = a.map((_, i) => Math.min(...a.slice(0, i + 1))), G = a.map((_, i) => Math.max(...a.slice(i))); A.step('Search a middle number.', A.arr('nums', a)); A.step('The smallest number up to each place.', A.arr('nums', a), A.arr('least', L)); A.step('The largest number from each place on.', A.arr('nums', a), A.arr('least', L), A.arr('greatest', G)); for (let i = 0; i < n; i++) { const p = L[i] < a[i], q = a[i] < G[i]; A.step(p && q ? `${L[i]} < ${a[i]} < ${G[i]}: a triplet.` : `${a[i]}: ${!p ? 'nothing smaller before it' : 'nothing larger behind it'}.`, A.arr('nums', a, { hl: { [i]: p && q ? 'ok' : 'cur' } }), A.arr('least', L, { hl: { [i]: p ? 'ok' : 'bad' } }), A.arr('greatest', G, { hl: { [i]: q ? 'ok' : 'bad' } })); if (p && q) { A.step('Found.', A.text('Result', true, 'ok')); return; } } A.step('No number fits.', A.text('Result', false, 'bad'));
}
A.scenario('Numbers far apart', '[2,1,5,0,4,6]', () => run([2, 1, 5, 0, 4, 6]));
A.scenario('Decreasing', '[5,4,3,2,1]', () => run([5, 4, 3, 2, 1]));
''',
)], },
2215: {"variants": [dict(
name="Search in the other array",
idea="Test each number by going through the other array.",
approach=r'''
**Brute force.** A number may occur several times, so it is added only if the result does not contain it yet.

* Time: **O(m · n + m² + n²)** — searches in the other array and in the result.
* Space: **O(m + n)** — the result.
''',
tc="n2", sc="n",
java=r'''
public class DifferenceOfTwoArrays {

    public List<List<Integer>> findDifference(int[] nums1, int[] nums2) {
        return List.of(onlyIn(nums1, nums2), onlyIn(nums2, nums1));
    }

    private List<Integer> onlyIn(int[] a, int[] b) {
        List<Integer> out = new ArrayList<>();
        for (int x : a) {
            boolean found = out.contains(x);
            for (int y : b) if (y == x) found = true;
            if (!found) out.add(x);
        }
        return out;
    }
}
''',
trace=r'''
function run(p, q) {
  const R = []; A.step('Compare both arrays in both directions.', A.arr('nums1', p), A.arr('nums2', q)); [[p, q, 'nums1', 'nums2'], [q, p, 'nums2', 'nums1']].forEach(([a, b, s, t]) => { const O = []; a.forEach((x, i) => { const j = b.indexOf(x), d = O.includes(x); if (j < 0 && !d) O.push(x); A.step(j >= 0 ? `${x} is also in ${t}.` : d ? `${x} was already added.` : `${x} is only in ${s}.`, A.arr(s, a, { hl: { [i]: j < 0 && !d ? 'ok' : 'cur' } }), A.arr(t, b, { hl: j < 0 ? {} : { [j]: 'bad' } }), A.arr(`only in ${s}`, O, { noIdx: true })); }); R.push(O); }); A.step('Done.', A.arr('only in nums1', R[0], { noIdx: true }), A.arr('only in nums2', R[1], { noIdx: true }));
}
A.scenario('Different numbers', '[1,2,3] and [2,4,6]', () => run([1, 2, 3], [2, 4, 6]));
A.scenario('Repeated numbers', '[1,2,3,3] and [1,1,2,2]', () => run([1, 2, 3, 3], [1, 1, 2, 2]));
''',
)], },
1207: {"variants": [dict(
name="Sort twice",
idea="Sort the numbers to get the counts, then sort the counts.",
approach=r'''
**Without hashing.** Equal numbers stand side by side after sorting, so their number is easy to read. After sorting the counts, equal counts are neighbours, too.

* Time: **O(n log n)** — two sorts.
* Space: **O(n)** — the counts.
''',
tc="nlogn", sc="n",
java=r'''
public class UniqueOccurrences {

    public boolean uniqueOccurrences(int[] arr) {
        Arrays.sort(arr);
        int[] counts = new int[arr.length];
        int groups = 0;
        for (int i = 0; i < arr.length; i++) {
            if (i > 0 && arr[i] != arr[i - 1]) groups++;
            counts[groups]++;
        }
        Arrays.sort(counts, 0, groups + 1);
        for (int i = 1; i <= groups; i++) if (counts[i] == counts[i - 1]) return false;
        return true;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Sort the numbers.', A.arr('arr', a)); a = a.slice().sort((x, y) => x - y); const C = []; let i = 0; while (i < a.length) { let j = i; while (j < a.length && a[j] === a[i]) j++; C.push(j - i); A.step(`${a[i]} occurs ${j - i === 1 ? 'once' : `${j - i} times`}.`, A.arr('sorted', a, { range: [i, j - 1] }), A.arr('counts', C, { hl: { [C.length - 1]: 'cur' } })); i = j; } C.sort((x, y) => x - y); A.step('Sort the counts.', A.arr('counts', C)); for (let k = 1; k < C.length; k++) { const e = C[k] === C[k - 1]; A.step(e ? `${C[k]} occurs twice.` : `${C[k - 1]} and ${C[k]} are different.`, A.arr('counts', C, { hl: { [k - 1]: e ? 'bad' : 'ok', [k]: e ? 'bad' : 'ok' } })); if (e) { A.step('Not unique.', A.text('Result', false, 'bad')); return; } } A.step('All counts are different.', A.text('Result', true, 'ok'));
}
A.scenario('Unique counts', '[1,2,2,1,1,3]', () => run([1, 2, 2, 1, 1, 3]));
A.scenario('Repeated count', '[4,5,4,6,5]', () => run([4, 5, 4, 6, 5]));
''',
)], },
1657: {"variants": [dict(
name="Pair up the counts",
idea="Search for each count of the first word an equal, free count of the second one.",
approach=r'''
**Direct comparison.** The first operation makes the order of the letters unimportant, the second one lets counts change their letters. So the same letters must occur, and each count needs a partner. With 26 letters, the nested search is constant work.

* Time: **O(n)** — counting; pairing takes at most 26 · 26 steps.
* Space: **O(1)** — two arrays with 26 counters.
''',
tc="n", sc="1",
java=r'''
public class CloseStrings {

    public boolean closeStrings(String word1, String word2) {
        int[] a = new int[26], b = new int[26];
        for (char c : word1.toCharArray()) a[c - 'a']++;
        for (char c : word2.toCharArray()) b[c - 'a']++;
        for (int i = 0; i < 26; i++) if (a[i] == 0 != (b[i] == 0)) return false;
        for (int count : a) {
            int j = 0;
            while (j < 26 && b[j] != count) j++;
            if (j == 26) return false;
            b[j] = -1;
        }
        return true;
    }
}
''',
trace=r'''
function run(p, q) {
  const C = w => { const m = {}; for (const c of [...w].sort()) m[c] = (m[c] || 0) + 1; return m; }, a = C(p), b = C(q), K = Object.keys(a), L = Object.keys(b); A.step('Count the letters of both words.', A.map(p, a), A.map(q, b)); const m = K.find(c => !b[c]) || L.find(c => !a[c]); if (m) { A.step(`The letter ${m} occurs in only one word.`, A.map(p, a, { hl: m }), A.map(q, b, { hl: m }), A.text('Result', false, 'bad')); return; } A.step('Both words use the same letters.', A.arr('counts of the first word', Object.values(a)), A.arr('counts of the second word', Object.values(b))); const U = {}, X = Object.values(a), Y = Object.values(b); for (let i = 0; i < X.length; i++) { const j = Y.findIndex((y, k) => !U[k] && y === X[i]); A.step(j < 0 ? `${X[i]} finds no partner.` : `${X[i]} finds a partner at index ${j}.`, A.arr('counts of the first word', X, { hl: { [i]: j < 0 ? 'bad' : 'ok' } }), A.arr('counts of the second word', Y, { hl: { ...U, ...(j < 0 ? {} : { [j]: 'ok' }) } })); if (j < 0) { A.step('Not close.', A.text('Result', false, 'bad')); return; } U[j] = 'sel'; } A.step('Every count has a partner.', A.text('Result', true, 'ok'));
}
A.scenario('Close', '"cabbba" and "abbccc"', () => run('cabbba', 'abbccc'));
A.scenario('Different letters', '"uau" and "ssx"', () => run('uau', 'ssx'));
A.scenario('Different counts', '"aabb" and "aaab"', () => run('aabb', 'aaab'));
''',
)], },
649: {"variants": [dict(
name="Strike out the next opponent",
idea="Go around the circle and remove the next active opponent each time.",
approach=r'''
**Direct simulation.** Each active senator bans the opponent who would act next, because this one is the most dangerous. If no opponent is found, the own party has won.

* Time: **O(n²)** — a search around the circle for each ban.
* Space: **O(n)** — the marks.
''',
tc="n2", sc="n",
java=r'''
public class Dota2Senate {

    public String predictPartyVictory(String senate) {
        int n = senate.length();
        boolean[] banned = new boolean[n];
        for (int i = 0; ; i = (i + 1) % n) {
            if (banned[i]) continue;
            int j = (i + 1) % n;
            while (j != i && (banned[j] || senate.charAt(j) == senate.charAt(i))) j = (j + 1) % n;
            if (j == i) return senate.charAt(i) == 'R' ? "Radiant" : "Dire";
            banned[j] = true;
        }
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, B = {}; A.step('R is Radiant, D is Dire.', A.chars('senate', s)); for (let i = 0; ; i = (i + 1) % n) { if (B[i]) continue; let j = (i + 1) % n; while (j !== i && (B[j] || s[j] === s[i])) j = (j + 1) % n; const w = s[i] === 'R' ? 'Radiant' : 'Dire'; if (j === i) { A.step(`${s[i]} at ${i} finds no opponent.`, A.chars('senate', s, { hl: { ...B, [i]: 'ok' } })); A.step(`${w} wins.`, A.text('Result', w, 'ok')); return; } B[j] = 'bad'; A.step(`${s[i]} at ${i} bans ${s[j]} at ${j}.`, A.chars('senate', s, { hl: { ...B, [i]: 'cur' } })); }
}
A.scenario('Dire wins', '"RDD"', () => run('RDD'));
A.scenario('Longer senate', '"DDRRR"', () => run('DDRRR'));
''',
)], },
1137: {"variants": [dict(
name="Memoized recursion",
idea="Follow the definition and store each value.",
approach=r'''
**Top-down.** Without the memory, the number of calls would grow exponentially. With it, each value is computed once.

* Time: **O(n)** — one computation per index.
* Space: **O(n)** — memory and recursion depth.
''',
tc="n", sc="n",
java=r'''
public class Tribonacci {

    public int tribonacci(int n) {
        return value(n, new int[n + 1]);
    }

    private int value(int n, int[] memo) {
        if (n < 2) return n;
        if (n == 2) return 1;
        if (memo[n] == 0) memo[n] = value(n - 1, memo) + value(n - 2, memo) + value(n - 3, memo);
        return memo[n];
    }
}
''',
trace=r'''
function run(n) {
  const M = Array(n + 1).fill(''), S = []; const V = i => [A.arr('memory', M, { hl: i === undefined ? {} : { [i]: 'cur' } }), A.stack('open calls', S)]; A.step(`Ask for T(${n}).`, V()); const f = i => { if (i <= 2) return i ? 1 : 0; if (M[i] !== '') { A.step(`T(${i}) = ${M[i]} is already stored.`, V(i)); return M[i]; } S.push(`T(${i})`); A.step(`T(${i}) needs T(${i - 1}), T(${i - 2}) and T(${i - 3}).`, V(i)); const v = f(i - 1) + f(i - 2) + f(i - 3); M[i] = v; A.step(`T(${i}) = ${v}: store it.`, V(i)); S.pop(); return v; }, r = f(n); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Seventh value', 'n = 7', () => run(7));
A.scenario('Fourth value', 'n = 4', () => run(4));
''',
)], },
746: {"variants": [dict(
name="Recursion",
idea="The cost to reach a step comes from one or two steps below.",
approach=r'''
**Direct translation.** Leaving step `i` costs `cost[i]`. The goal is one step above the last one. The same steps are computed many times.

* Time: **O(2ⁿ)** — two calls per step.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MinCostClimbingStairs {

    public int minCostClimbingStairs(int[] cost) {
        return reach(cost, cost.length);
    }

    private int reach(int[] cost, int step) {
        if (step < 2) return 0;
        return Math.min(reach(cost, step - 1) + cost[step - 1], reach(cost, step - 2) + cost[step - 2]);
    }
}
''',
trace=r'''
function run(c) {
  const n = c.length, S = []; let k = 0; const V = i => [A.arr('cost', c, { hl: i < n ? { [i]: 'cur' } : {} }), A.stack('open calls', S), A.vars({ calls: k })]; A.step(`The top is step ${n}.`, V(n)); const f = i => { k++; S.push(`step ${i}`); if (i < 2) { A.step(`Step ${i} is a free start.`, V(i)); S.pop(); return 0; } const a = f(i - 1) + c[i - 1], b = f(i - 2) + c[i - 2], m = Math.min(a, b); A.step(`${i === n ? 'Top' : `Step ${i}`}: the smaller of ${a} and ${b} is ${m}.`, V(i)); S.pop(); return m; }, r = f(n); A.step(`${r} after ${k} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Three steps', '[10,15,20]', () => run([10, 15, 20]));
A.scenario('Repeated calls', '[1,5,1,1]', () => run([1, 5, 1, 1]));
''',
), dict(
name="Table",
idea="Store the lowest cost to reach each step.",
approach=r'''
**Bottom-up DP.** Steps 0 and 1 are free. Each further value needs only the two before it, so two variables would be enough.

* Time: **O(n)** — one comparison per step.
* Space: **O(n)** — the table.
''',
tc="n", sc="n",
java=r'''
public class MinCostClimbingStairs {

    public int minCostClimbingStairs(int[] cost) {
        int[] reach = new int[cost.length + 1];
        for (int i = 2; i <= cost.length; i++)
            reach[i] = Math.min(reach[i - 1] + cost[i - 1], reach[i - 2] + cost[i - 2]);
        return reach[cost.length];
    }
}
''',
trace=r'''
function run(c) {
  const n = c.length, R = Array(n + 1).fill(''); R[0] = R[1] = 0; A.step('You may begin at step 0 or 1 for free.', A.arr('cost', c), A.arr('reach', R, { hl: { 0: 'ok', 1: 'ok' } })); for (let i = 2; i <= n; i++) { const a = R[i - 1] + c[i - 1], b = R[i - 2] + c[i - 2]; R[i] = Math.min(a, b); A.step(`${i === n ? 'Top' : `Step ${i}`}: ${R[i - 1]} + ${c[i - 1]} or ${R[i - 2]} + ${c[i - 2]}, so ${R[i]}.`, A.arr('cost', c, { hl: { [i - 1]: a <= b ? 'sel' : 'alt', [i - 2]: a <= b ? 'alt' : 'sel' } }), A.arr('reach', R, { hl: { [i]: 'ok' } })); } A.step(`${R[n]}.`, A.text('Result', R[n], 'ok'));
}
A.scenario('Three steps', '[10,15,20]', () => run([10, 15, 20]));
A.scenario('Expensive steps', '[1,100,1,1,1,100,1,1,100,1]', () => run([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]));
''',
)], },
790: {"variants": [dict(
name="Full and partial boards",
idea="Count complete boards and boards with one cell sticking out.",
approach=r'''
**Two states.** `full[i]` counts tilings of exactly `i` columns, `part[i]` those of `i` columns plus one more cell in the next column (for one fixed side). A full board ends with a vertical domino, two horizontal ones, or a tromino that closes a partial board on either side. A partial board ends with a tromino on a full one or a horizontal domino on a partial one.

* Time: **O(n)** — two sums per column.
* Space: **O(n)** — two tables.
''',
tc="n", sc="n",
java=r'''
public class DominoTrominoTiling {

    public int numTilings(int n) {
        long mod = 1_000_000_007;
        long[] full = new long[n + 1], part = new long[n + 1];
        full[0] = full[1] = part[1] = 1;
        for (int i = 2; i <= n; i++) {
            full[i] = (full[i - 1] + full[i - 2] + 2 * part[i - 2]) % mod;
            part[i] = (full[i - 1] + part[i - 1]) % mod;
        }
        return (int) full[n];
    }
}
''',
trace=r'''
function run(n) {
  const F = Array(n + 1).fill(''), P = Array(n + 1).fill(''); F[0] = F[1] = P[1] = 1; P[0] = 0; A.step('Begin with zero columns and one column.', A.arr('full', F, { hl: { 0: 'ok', 1: 'ok' } }), A.arr('part', P, { hl: { 0: 'ok', 1: 'ok' } })); for (let i = 2; i <= n; i++) { F[i] = F[i - 1] + F[i - 2] + 2 * P[i - 2]; A.step(`Full board with ${i} columns: ${F[i - 1]} + ${F[i - 2]} + 2 · ${P[i - 2]} = ${F[i]}.`, A.arr('full', F, { hl: { [i - 1]: 'sel', [i - 2]: 'sel', [i]: 'ok' } }), A.arr('part', P, { hl: { [i - 2]: 'sel' } })); if (i === n) break; P[i] = F[i - 1] + P[i - 1]; A.step(`Partial board: ${F[i - 1]} + ${P[i - 1]} = ${P[i]}.`, A.arr('full', F, { hl: { [i - 1]: 'sel' } }), A.arr('part', P, { hl: { [i - 1]: 'sel', [i]: 'ok' } })); } A.step(`${F[n]} tilings.`, A.text('Result', F[n], 'ok'));
}
A.scenario('Five columns', 'n = 5', () => run(5));
A.scenario('Three columns', 'n = 3', () => run(3));
''',
)], },
}
