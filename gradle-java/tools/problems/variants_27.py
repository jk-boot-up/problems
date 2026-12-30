"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
561: {"after": [dict(
name="Count the values",
idea="Counters for all possible values replace the sort.",
approach=r'''
**Counting sort.** The numbers lie between -10,000 and 10,000. Go through the counters in order: every second number is the smaller one of its pair. `first` tells whether the next number begins a pair.

* Time: **O(n + R)** — `R` is the number of possible values, 20,001.
* Space: **O(R)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class ArrayPartition {

    public int arrayPairSum(int[] nums) {
        int[] count = new int[20_001];
        for (int x : nums) count[x + 10_000]++;
        int sum = 0;
        boolean first = true;
        for (int i = 0; i < count.length; i++) {
            for (int k = count[i]; k > 0; k--) {
                if (first) sum += i - 10_000;
                first = !first;
            }
        }
        return sum;
    }
}
''',
trace=r'''
function run(a) {
  const l = Math.min(...a), h = Math.max(...a), V = [...Array(h - l + 1).keys()].map(i => i + l), C = V.map(() => 0); A.step(`The values lie between ${l} and ${h}.`, A.arr('nums', a), A.arr('value', V, { noIdx: true }), A.arr('count', C, { noIdx: true })); a.forEach(x => C[x - l]++); A.step('Count every value.', A.arr('nums', a), A.arr('value', V, { noIdx: true }), A.arr('count', C, { noIdx: true })); let s = 0, f = true; V.forEach((v, i) => { for (let k = C[i]; k > 0; k--) { if (f) s += v; A.step(f ? `${v} begins a pair: add it.` : `${v} completes the pair.`, A.arr('value', V, { noIdx: true, hl: { [i]: f ? 'ok' : 'sel' } }), A.arr('count', C, { noIdx: true, hl: { [i]: f ? 'ok' : 'sel' } }), A.vars({ sum: s })); f = !f; } }); A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Six numbers', '[6,2,6,5,1,2]', () => run([6, 2, 6, 5, 1, 2]));
A.scenario('Negative numbers', '[-3,1,0,-3]', () => run([-3, 1, 0, -3]));
''',
)], },
566: {"variants": [dict(
name="Put everything into one row",
idea="Write the matrix into a flat array and cut it into new rows.",
approach=r'''
**Two steps.** The flat array has the reading order of the old matrix. Each new row is a part of length `c`. The index formula of the next version makes the array unnecessary.

* Time: **O(m · n)** — each number is copied twice.
* Space: **O(m · n)** — flat array and result.
''',
tc="n2", sc="n2",
java=r'''
public class ReshapeMatrix {

    public int[][] matrixReshape(int[][] mat, int r, int c) {
        int n = mat[0].length;
        if (mat.length * n != r * c) return mat;
        int[] flat = new int[r * c];
        for (int i = 0; i < mat.length; i++) System.arraycopy(mat[i], 0, flat, i * n, n);
        int[][] out = new int[r][];
        for (int i = 0; i < r; i++) out[i] = Arrays.copyOfRange(flat, i * c, (i + 1) * c);
        return out;
    }
}
''',
trace=r'''
function run(M, r, c) {
  const F = M.flat(), n = M[0].length; A.step(`Change ${M.length} × ${n} to ${r} × ${c}.`, A.grid('mat', M)); if (F.length !== r * c) { A.step(`${F.length} numbers do not fit into ${r * c} places: return the old matrix.`, A.grid('Result', M)); return; } M.forEach((q, i) => A.step(`Copy row ${i}.`, A.grid('mat', M, { hl: Object.fromEntries(q.map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('flat', F.map((x, k) => (k < (i + 1) * n ? x : '')), { range: [i * n, (i + 1) * n - 1] }))); const O = Array.from({ length: r }, () => Array(c).fill('')); for (let i = 0; i < r; i++) { for (let j = 0; j < c; j++) O[i][j] = F[i * c + j]; A.step(`The places ${i * c} to ${(i + 1) * c - 1} become row ${i}.`, A.arr('flat', F, { range: [i * c, (i + 1) * c - 1] }), A.grid('out', O, { hl: Object.fromEntries(O[i].map((_, j) => [`${i},${j}`, 'ok'])) })); }
}
A.scenario('Possible', '2 × 3 to 3 × 2', () => run([[1, 2, 3], [4, 5, 6]], 3, 2));
A.scenario('One row', '2 × 2 to 1 × 4', () => run([[1, 2], [3, 4]], 1, 4));
''',
)], },
674: {"variants": [dict(
name="Extend from every start",
idea="Go on from each place as long as the numbers increase.",
approach=r'''
**Brute force.** The parts of the same run are walked through again for each start.

* Time: **O(n²)** — for increasing numbers.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LongestContinuousIncreasing {

    public int findLengthOfLCIS(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int end = start + 1;
            while (end < nums.length && nums[end] > nums[end - 1]) end++;
            best = Math.max(best, end - start);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Begin at each place.', A.arr('nums', a)); a.forEach((_, s) => { let e = s + 1; while (e < a.length && a[e] > a[e - 1]) e++; const n = e - s > b; b = Math.max(b, e - s); A.step(`From ${s}: length ${e - s}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [s, e - 1], hl: { [s]: n ? 'ok' : 'cur', ...(e < a.length ? { [e]: 'bad' } : {}) } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs', '[1,3,5,4,7]', () => run([1, 3, 5, 4, 7]));
A.scenario('Equal numbers', '[2,2,2,2]', () => run([2, 2, 2, 2]));
''',
)], },
771: {"variants": [dict(
name="Search each stone among the jewels",
idea="Go through the jewels for every stone.",
approach=r'''
**Brute force.** This is fast enough, because there are at most 52 different jewels.

* Time: **O(j · s)** — up to `j` comparisons for each of the `s` stones.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class JewelsAndStones {

    public int numJewelsInStones(String jewels, String stones) {
        int count = 0;
        for (char stone : stones.toCharArray()) if (jewels.indexOf(stone) >= 0) count++;
        return count;
    }
}
''',
trace=r'''
function run(j, s) {
  let c = 0; A.step('Test each stone.', A.chars('jewels', j), A.chars('stones', s)); [...s].forEach((x, i) => { const k = j.indexOf(x); if (k >= 0) c++; A.step(k >= 0 ? `${x} is a jewel.` : `${x} is no jewel.`, A.chars('jewels', j, { hl: k >= 0 ? { [k]: 'ok' } : {} }), A.chars('stones', s, { hl: { [i]: k >= 0 ? 'ok' : 'bad' } }), A.vars({ count: c })); }); A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Three jewels', '"aA" and "aAAbbbb"', () => run('aA', 'aAAbbbb'));
A.scenario('Small and capital letter', '"z" and "ZZ"', () => run('z', 'ZZ'));
''',
)], },
797: {"after": [dict(
name="Queue of paths",
idea="Extend all unfinished paths step by step.",
approach=r'''
**Breadth-first.** The queue contains whole paths. A path at the target is finished; any other one is copied for each following node. The graph has no circles, so every path ends. Short paths are found first, but all unfinished ones are kept in memory.

* Time: **O(2ⁿ · n)** — up to 2ⁿ⁻² paths, each copied in O(n).
* Space: **O(2ⁿ · n)** — the paths in the queue.
''',
tc="exp", sc="exp",
java=r'''
public class AllPathsSourceTarget {

    public List<List<Integer>> allPathsSourceTarget(int[][] graph) {
        List<List<Integer>> out = new ArrayList<>();
        Deque<List<Integer>> queue = new ArrayDeque<>(List.of(List.of(0)));
        while (!queue.isEmpty()) {
            List<Integer> path = queue.poll();
            int last = path.get(path.size() - 1);
            if (last == graph.length - 1) out.add(path);
            for (int next : graph[last]) {
                List<Integer> longer = new ArrayList<>(path);
                longer.add(next);
                queue.add(longer);
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(G, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), E = G.flatMap((l, a) => l.map(b => [a, b])), Q = [[0]], O = []; const V = (p, c) => [A.graph('graph', N, E.map(([a, b]) => [a, b, '', p && p.some((x, i) => x === a && p[i + 1] === b) ? c : '']), { directed: true, hl: p ? Object.fromEntries(p.map(x => [x, c])) : {} }), A.arr('queue', Q.map(q => q.join('→')), { noIdx: true }), A.arr('finished', O.map(q => q.join('→')), { noIdx: true })]; A.step('The first path contains only node 0.', V()); while (Q.length) { const p = Q.shift(), l = p.at(-1), d = l === G.length - 1; if (d) O.push(p); G[l].forEach(n => Q.push([...p, n])); A.step(d ? `${p.join('→')} is finished.` : G[l].length ? `Extend ${p.join('→')} by ${G[l].join(' and ')}.` : `${p.join('→')} is a dead end.`, V(p, d ? 'ok' : 'cur')); } A.step(`${O.length} path${O.length === 1 ? '' : 's'}.`, A.arr('Result', O.map(q => q.join('→')), { noIdx: true }));
}
A.scenario('Two paths', 'four nodes', () => run([[1, 2], [3], [3], []], [[50, 100], [150, 40], [150, 160], [250, 100]]));
A.scenario('Five paths', 'five nodes', () => run([[4, 3, 1], [3, 2, 4], [3], [4], []], [[50, 100], [130, 30], [230, 30], [230, 170], [310, 100]]));
''',
)], },
1009: {"variants": [dict(
name="Turn each bit around",
idea="Read the bits from the right and build the opposite number.",
approach=r'''
**Bit by bit.** Each 0 adds its place value to the result, each 1 adds nothing. The loop runs at least once, so 0 correctly becomes 1.

* Time: **O(log n)** — one step per bit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class ComplementOfBase10 {

    public int bitwiseComplement(int n) {
        int out = 0, place = 1;
        do {
            if (n % 2 == 0) out += place;
            n /= 2;
            place *= 2;
        } while (n > 0);
        return out;
    }
}
''',
trace=r'''
function run(n) {
  const b = n.toString(2), O = Array(b.length).fill(' '); let s = 0; A.step(`${n} in binary.`, A.chars('n', b)); for (let i = b.length - 1, p = 1; i >= 0; i--, p *= 2) { const z = b[i] === '0'; if (z) s += p; O[i] = z ? '1' : '0'; A.step(z ? `0 becomes 1: add ${p}.` : '1 becomes 0: add nothing.', A.chars('n', b, { hl: { [i]: 'cur' } }), A.chars('out', O, { hl: { [i]: z ? 'ok' : 'sel' } }), A.vars({ value: s })); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Four bits', 'n = 10', () => run(10));
A.scenario('Zero', 'n = 0', () => run(0));
''',
)], },
1512: {"variants": [dict(
name="Compare all pairs",
idea="Count the equal numbers behind each number.",
approach=r'''
**Brute force.** Beginning at `i + 1` counts each pair once.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class NumberOfGoodPairs {

    public int numIdenticalPairs(int[] nums) {
        int pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) if (nums[i] == nums[j]) pairs++;
        return pairs;
    }
}
''',
trace=r'''
function run(a) {
  let p = 0; A.step('Search equal numbers behind each number.', A.arr('nums', a)); a.forEach((x, i) => { const J = a.map((_, j) => j).filter(j => j > i && a[j] === x); p += J.length; A.step(`${x} at ${i}: ${J.length || 'no'} pair${J.length === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { [i]: 'cur', ...Object.fromEntries(J.map(j => [j, 'ok'])) } }), A.vars({ pairs: p })); }); A.step(`${p}.`, A.text('Result', p, 'ok'));
}
A.scenario('Four pairs', '[1,2,3,1,1,3]', () => run([1, 2, 3, 1, 1, 3]));
A.scenario('All equal', '[1,1,1,1]', () => run([1, 1, 1, 1]));
''',
)], },
87: {"after": [dict(
name="Table by length",
idea="Decide all pairs of parts from short to long.",
approach=r'''
**Bottom-up DP.** `ok[length][i][j]` tells whether the part of `s1` from `i` and the part of `s2` from `j` can be scrambled into each other. For each cut, compare front with front and back with back, or crosswise after a swap. All shorter lengths are already finished.

* Time: **O(n⁴)** — `n³` entries with up to `n` cuts; the chart has no class above n³.
* Space: **O(n³)** — the table.
''',
tc="n3", sc="n3",
java=r'''
public class ScrambleString {

    public boolean isScramble(String s1, String s2) {
        int n = s1.length();
        boolean[][][] ok = new boolean[n + 1][n][n];
        for (int length = 1; length <= n; length++) {
            for (int i = 0; i + length <= n; i++) {
                for (int j = 0; j + length <= n; j++) {
                    boolean fits = length == 1 && s1.charAt(i) == s2.charAt(j);
                    for (int k = 1; k < length && !fits; k++)
                        fits = ok[k][i][j] && ok[length - k][i + k][j + k]
                                || ok[k][i][j + length - k] && ok[length - k][i + k][j];
                    ok[length][i][j] = fits;
                }
            }
        }
        return ok[n][0][0];
    }
}
''',
trace=r'''
function run(s, t) {
  const n = s.length, K = Array.from({ length: n + 1 }, () => Array.from({ length: n }, () => Array(n).fill(''))); A.step('Row i: part of s1 from i. Column j: part of s2 from j.', A.chars('s1', s), A.chars('s2', t)); for (let l = 1; l <= n; l++) { for (let i = 0; i + l <= n; i++) for (let j = 0; j + l <= n; j++) { let f = l === 1 && s[i] === t[j], w = ''; for (let k = 1; k < l && !f; k++) { if (K[k][i][j] && K[l - k][i + k][j + k]) { f = true; w = `cut after ${k}, not swapped`; } else if (K[k][i][j + l - k] && K[l - k][i + k][j]) { f = true; w = `cut after ${k}, swapped`; } } K[l][i][j] = f ? '✓' : ''; if (f && l > 1) A.step(`Length ${l}: ${s.slice(i, i + l)} and ${t.slice(j, j + l)} fit, ${w}.`, A.chars('s1', s, { range: [i, i + l - 1] }), A.chars('s2', t, { range: [j, j + l - 1] }), A.grid(`length ${l}`, K[l], { hl: { [`${i},${j}`]: 'ok' } })); } if (l === 1) A.step('Length 1: equal letters.', A.chars('s1', s), A.chars('s2', t), A.grid('length 1', K[1], { hl: Object.fromEntries(K[1].flatMap((q, i) => q.map((x, j) => [x, `${i},${j}`])).filter(p => p[0]).map(p => [p[1], 'ok'])) })); } const o = !!K[n][0][0]; A.step(o ? 'The whole texts fit.' : 'The whole texts do not fit.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Possible', '"great" and "rgeat"', () => run('great', 'rgeat'));
A.scenario('Impossible', '"abcde" and "caebd"', () => run('abcde', 'caebd'));
''',
)], },
95: {"after": [dict(
name="Insert the largest number",
idea="Create the trees for n from those for n - 1.",
approach=r'''
**Bottom-up.** The largest number can only be the root or lie on the way that always goes to the right. At each place of this way, it replaces the old subtree, which becomes its left child. Only the nodes above the new one are copied; all other parts are shared by several trees.

* Time: **O(n · Cₙ)** — `Cₙ` trees (Catalan number), each with up to `n` copied nodes.
* Space: **O(n · Cₙ)** — the trees.
''',
tc="exp", sc="exp",
java=r'''
public class UniqueBSTsII {

    public List<TreeNode> generateTrees(int n) {
        List<TreeNode> trees = new ArrayList<>();
        trees.add(null);
        for (int x = 1; x <= n; x++) {
            List<TreeNode> larger = new ArrayList<>();
            for (TreeNode tree : trees) {
                int places = 1;
                for (TreeNode node = tree; node != null; node = node.right) places++;
                for (int depth = 0; depth < places; depth++) larger.add(insert(tree, depth, x));
            }
            trees = larger;
        }
        return trees;
    }

    private TreeNode insert(TreeNode tree, int depth, int x) {
        TreeNode node = new TreeNode(depth == 0 ? x : tree.val);
        node.left = depth == 0 ? tree : tree.left;
        if (depth > 0) node.right = insert(tree.right, depth - 1, x);
        return node;
    }
}
''',
trace=r'''
function run(n) {
  let T = [null]; const C = (t, d, x) => { const y = A.node(d ? t.val : x); y.left = d ? t.left : t; y.right = d ? C(t.right, d - 1, x) : null; return y; }; A.step('Begin with the empty tree.', A.vars({ trees: 1 })); for (let x = 1; x <= n; x++) { const L = []; for (const t of T) { let p = 1; for (let y = t; y; y = y.right) p++; for (let d = 0; d < p; d++) { const r = C(t, d, x); L.push(r); let w = r; for (let k = 0; k < d; k++) w = w.right; A.step(d ? `${x} on the right way at depth ${d}.` : `${x} becomes the root.`, t ? A.tree('before', t) : A.text('before', 'empty tree', 'ok'), A.tree('after', r, { hl: { [w.id]: 'ok' } }), A.vars({ 'new trees': L.length })); } } T = L; } A.step(`${T.length} trees.`, T.slice(0, 5).map((t, i) => A.tree(`tree ${i + 1}`, t)));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
''',
)], },
147: {"variants": [dict(
name="Sort the values in an array",
idea="Copy the values, sort them by insertion and write them back.",
approach=r'''
**Insertion sort with moves.** In an array, all larger values move one place to the right to make room. The list version avoids these moves and the copy.

* Time: **O(n²)** — up to `i` moves for the value at `i`.
* Space: **O(n)** — the values.
''',
tc="n2", sc="n",
java=r'''
public class InsertionSortList {

    public ListNode insertionSortList(ListNode head) {
        int[] values = ListNode.toArray(head);
        for (int i = 1; i < values.length; i++) {
            int x = values[i], j = i;
            for (; j > 0 && values[j - 1] > x; j--) values[j] = values[j - 1];
            values[j] = x;
        }
        int i = 0;
        for (ListNode node = head; node != null; node = node.next) node.val = values[i++];
        return head;
    }
}
''',
trace=r'''
function run(L) {
  const a = L.slice(); A.step('Copy the values.', A.list('list', L), A.arr('values', a)); for (let i = 1; i < a.length; i++) { const x = a[i]; let j = i; while (j > 0 && a[j - 1] > x) { a[j] = a[j - 1]; j--; } a[j] = x; A.step(j === i ? `${x} is already in the correct place.` : `${x} moves to place ${j}; ${i - j} larger value${i - j > 1 ? 's move' : ' moves'} to the right.`, A.arr('values', a, { range: [0, i], hl: { [j]: 'ok' } })); } A.step('Write the values back.', A.list('Result', a));
}
A.scenario('Five values', '-1→5→3→4→0', () => run([-1, 5, 3, 4, 0]));
A.scenario('Decreasing', '4→3→2→1', () => run([4, 3, 2, 1]));
''',
)], },
154: {"variants": [dict(
name="Search the drop",
idea="Go through the array until a number is smaller than the one before.",
approach=r'''
**One pass.** The sorted array was rotated, so there is at most one drop. The number behind it is the minimum. Without a drop, it is the first number. With many equal numbers, binary search cannot do better in the worst case either.

* Time: **O(n)** — up to all numbers.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FindMinimumRotatedII {

    public int findMin(int[] nums) {
        for (int i = 1; i < nums.length; i++) if (nums[i] < nums[i - 1]) return nums[i];
        return nums[0];
    }
}
''',
trace=r'''
function run(a) {
  A.step('Search a number that is smaller than the one before.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { const d = a[i] < a[i - 1]; A.step(`${a[i]} is ${d ? 'smaller' : 'not smaller'} than ${a[i - 1]}.`, A.arr('nums', a, { hl: { [i - 1]: 'sel', [i]: d ? 'ok' : 'cur' } })); if (d) { A.step(`${a[i]}.`, A.text('Result', a[i], 'ok')); return; } } A.step(`No drop: ${a[0]} is the minimum.`, A.text('Result', a[0], 'ok'));
}
A.scenario('Drop in the middle', '[2,2,2,0,1]', () => run([2, 2, 2, 0, 1]));
A.scenario('Not rotated', '[1,3,3,5]', () => run([1, 3, 3, 5]));
''',
)], },
313: {"variants": [dict(
name="Heap of candidates",
idea="Take the smallest number and add its products with all primes.",
approach=r'''
**Priority queue.** Every super ugly number is a smaller one times a prime. The same product can be created in several ways, so equal numbers are removed together. Most of the products are never needed. They can exceed 32 bits, so use `long`.

* Time: **O(n · k · log(n · k))** — `k` products per number, each with a heap operation.
* Space: **O(n · k)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class SuperUglyNumber {

    public int nthSuperUglyNumber(int n, int[] primes) {
        PriorityQueue<Long> heap = new PriorityQueue<>(List.of(1L));
        while (true) {
            long smallest = heap.poll();
            while (!heap.isEmpty() && heap.peek() == smallest) heap.poll();
            if (--n == 0) return (int) smallest;
            for (int prime : primes) heap.add(smallest * prime);
        }
    }
}
''',
trace=r'''
function run(n, P) {
  let H = [1]; const O = []; A.step('Begin with 1.', A.arr('primes', P), A.arr('heap, sorted', H, { noIdx: true })); while (O.length < n) { H.sort((a, b) => a - b); const x = H[0], d = H.filter(y => y === x).length; H = H.filter(y => y !== x); O.push(x); if (O.length === n) { A.step(`${x} is number ${n}.`, A.arr('numbers', O, { noIdx: true, hl: { [n - 1]: 'ok' } }), A.text('Result', x, 'ok')); return; } P.forEach(p => H.push(x * p)); H.sort((a, b) => a - b); A.step(`Take ${x}${d > 1 ? ` (${d} times in the heap)` : ''} and add ${P.map(p => x * p).join(', ')}.`, A.arr('numbers', O, { noIdx: true, hl: { [O.length - 1]: 'ok' } }), A.arr('heap, sorted', H.slice(0, 12), { noIdx: true })); }
}
A.scenario('Four primes', 'n = 8, primes 2, 7, 13, 19', () => run(8, [2, 7, 13, 19]));
A.scenario('Repeated products', 'n = 7, primes 2, 3, 5', () => run(7, [2, 3, 5]));
''',
)], },
377: {"variants": [dict(
name="Recursion with memory",
idea="Choose the first number and store the result for each rest.",
approach=r'''
**Top-down.** The number of sequences for a rest does not depend on the numbers chosen before. Without the memory, the number of calls would grow exponentially. Only rests that can be reached are computed.

* Time: **O(target · n)** — `n` choices per rest.
* Space: **O(target)** — memory and recursion depth.
''',
tc="n2", sc="n",
java=r'''
public class CombinationSumIV {

    public int combinationSum4(int[] nums, int target) {
        return count(nums, target, new Integer[target + 1]);
    }

    private int count(int[] nums, int rest, Integer[] memo) {
        if (rest == 0) return 1;
        if (memo[rest] != null) return memo[rest];
        int ways = 0;
        for (int x : nums) if (x <= rest) ways += count(nums, rest - x, memo);
        return memo[rest] = ways;
    }
}
''',
trace=r'''
function run(a, t) {
  const M = Array(t + 1).fill(''), S = []; const V = r => [A.arr('nums', a), A.arr('memory', M, { hl: { [r]: 'cur' } }), A.stack('open rests', S)]; A.step(`In how many ways can ${t} be reached?`, V(t)); const f = r => { if (!r) return 1; if (M[r] !== '') { A.step(`Rest ${r}: ${M[r]} is already stored.`, V(r)); return M[r]; } S.push(r); A.step(`Rest ${r}: try ${a.filter(x => x <= r).join(', ') || 'nothing, all numbers are too large'}.`, V(r)); let w = 0; for (const x of a) if (x <= r) w += f(r - x); M[r] = w; A.step(`Rest ${r}: ${w} way${w === 1 ? '' : 's'}.`, V(r)); S.pop(); return w; }, r = f(t); A.step(`${r}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Seven ways', '[1,2,3], target 4', () => run([1, 2, 3], 4));
A.scenario('Unreachable', '[9], target 3', () => run([9], 3));
''',
)], },
386: {"variants": [dict(
name="Sort as texts",
idea="Convert the numbers to texts and sort them.",
approach=r'''
**Library sort.** The order of the texts is exactly the wanted order. The sort does not use that the numbers form a regular pattern.

* Time: **O(n log n · log n)** — `n log n` comparisons of up to `log n` digits.
* Space: **O(n)** — the texts.
''',
tc="nlogn", sc="n",
java=r'''
public class LexicographicalNumbers {

    public List<Integer> lexicalOrder(int n) {
        String[] texts = new String[n];
        for (int i = 0; i < n; i++) texts[i] = String.valueOf(i + 1);
        Arrays.sort(texts);
        List<Integer> out = new ArrayList<>();
        for (String text : texts) out.add(Integer.parseInt(text));
        return out;
    }
}
''',
trace=r'''
function run(n) {
  const T = [...Array(n).keys()].map(i => String(i + 1)); A.step('Write the numbers as texts.', A.arr('texts', T, { noIdx: true })); for (const m of [1, 2]) { T.sort((a, b) => a.slice(0, m) < b.slice(0, m) ? -1 : a.slice(0, m) > b.slice(0, m) ? 1 : 0); A.step(m === 1 ? 'The first letter decides first.' : 'For equal first letters, the shorter text or the second letter decides.', A.arr('texts', T, { noIdx: true, hl: Object.fromEntries(T.map((t, i) => [i, t.length > 1 ? 'alt' : 'ok'])) })); } A.step('Convert them back.', A.arr('Result', T.map(Number), { noIdx: true }));
}
A.scenario('Up to 13', 'n = 13', () => run(13));
A.scenario('Up to 21', 'n = 21', () => run(21));
''',
), dict(
name="Recursion over the digits",
idea="Append each digit to a number and visit the longer numbers first.",
approach=r'''
**Depth-first search.** The numbers form a tree: the children of 1 are 10 to 19. Its preorder is the wanted order. A number above `n` ends the branch, because all following ones are larger, too.

* Time: **O(n)** — one call per number and a few that fail.
* Space: **O(log n)** — recursion depth, one level per digit.
''',
tc="n", sc="logn",
java=r'''
public class LexicographicalNumbers {

    public List<Integer> lexicalOrder(int n) {
        List<Integer> out = new ArrayList<>();
        for (int first = 1; first <= 9; first++) visit(first, n, out);
        return out;
    }

    private void visit(int x, int n, List<Integer> out) {
        if (x > n) return;
        out.add(x);
        for (int digit = 0; digit <= 9; digit++) visit(10 * x + digit, n, out);
    }
}
''',
trace=r'''
function run(n) {
  const O = [], S = []; A.step(`All numbers up to ${n}, ordered like words.`, A.vars({ n })); const f = x => { if (x > n) return; O.push(x); S.push(x); A.step(10 * x <= n ? `Write ${x}, then the numbers that begin with ${x}.` : `Write ${x}; ${10 * x} is too large.`, A.arr('output', O, { noIdx: true, hl: { [O.length - 1]: 'ok' } }), A.stack('open calls', S)); for (let d = 0; d < 10; d++) f(10 * x + d); S.pop(); }; for (let i = 1; i < 10; i++) f(i); A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Up to 13', 'n = 13', () => run(13));
A.scenario('Up to 21', 'n = 21', () => run(21));
''',
)], },
406: {"after": [dict(
name="Fill the free places",
idea="Place the shortest person first and count free places.",
approach=r'''
**The other way around.** All who come later are at least as tall, so they will count for the person who is placed now. A person with `k` therefore needs exactly `k` free places in front. For equal heights, the larger `k` comes first. Nobody is moved afterwards.

* Time: **O(n²)** — a search for the place per person.
* Space: **O(n)** — the result.
''',
tc="n2", sc="n",
java=r'''
public class QueueReconstruction {

    public int[][] reconstructQueue(int[][] people) {
        int[][] sorted = people.clone(), queue = new int[people.length][];
        Arrays.sort(sorted, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        for (int[] person : sorted) {
            int place = 0;
            for (int free = person[1]; free > 0 || queue[place] != null; place++) if (queue[place] == null) free--;
            queue[place] = person;
        }
        return queue;
    }
}
''',
trace=r'''
function run(P) {
  const S = P.slice().sort((a, b) => a[0] - b[0] || b[1] - a[1]), Q = Array(P.length).fill(''), T = S.map(p => p.join(':')); A.step('Height and number of taller people in front, sorted by height.', A.arr('people', T, { noIdx: true })); S.forEach((p, i) => { let j = 0, f = p[1]; const C = {}; while (f > 0 || Q[j]) { if (!Q[j]) { f--; C[j] = 'sel'; } j++; } Q[j] = T[i]; A.step(`${T[i]}: leave ${p[1]} free place${p[1] === 1 ? '' : 's'} in front, take place ${j}.`, A.arr('people', T, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('queue', Q, { hl: { ...C, [j]: 'ok' } })); }); A.step('Done.', A.arr('Result', Q));
}
A.scenario('Six people', 'heights 4 to 7', () => run([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]));
''',
)], },
687: {"variants": [dict(
name="Measure at every node",
idea="Use each node as the highest point and measure both arms again.",
approach=r'''
**Direct translation.** The arm lengths of a node are computed from scratch, although they contain those of the children.

* Time: **O(n²)** — for a chain of equal values; O(n log n) for a balanced tree.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n2", sc="n",
java=r'''
public class LongestUnivaluePath {

    public int longestUnivaluePath(TreeNode root) {
        if (root == null) return 0;
        int here = arm(root.left, root.val) + arm(root.right, root.val);
        return Math.max(here, Math.max(longestUnivaluePath(root.left), longestUnivaluePath(root.right)));
    }

    private int arm(TreeNode node, int value) {
        if (node == null || node.val != value) return 0;
        return 1 + Math.max(arm(node.left, value), arm(node.right, value));
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let b = 0; const W = (x, v) => { if (!x || x.val !== v) return []; const a = W(x.left, v), c = W(x.right, v); return [x, ...(a.length >= c.length ? a : c)]; }; A.step('Measure both arms at each node.', A.tree('tree', R)); const f = x => { if (!x) return; const l = W(x.left, x.val), r = W(x.right, x.val), n = l.length + r.length, o = n > b; b = Math.max(b, n); A.step(`${x.val}: ${l.length} on the left and ${r.length} on the right${o ? ', a new maximum' : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries([...l, ...r].map(y => [y.id, 'ok'])), [x.id]: 'cur' } }), A.vars({ longest: b })); f(x.left); f(x.right); }; f(R); A.step(`${b} edge${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('Path with a bend', '[1,4,5,4,4,null,5]', () => run([1, 4, 5, 4, 4, null, 5]));
A.scenario('All equal', '[1,1,1,1,1,1]', () => run([1, 1, 1, 1, 1, 1]));
''',
)], },
946: {"after": [dict(
name="Use the input as the stack",
idea="The finished part of the pushed array has room for the stack.",
approach=r'''
**In place.** The stack never contains more numbers than were read, so it fits into the front of `pushed`. `size` is the number of entries. The input is overwritten.

* Time: **O(n)** — each number is written and removed at most once.
* Space: **O(1)** — besides the overwritten input.
''',
tc="n", sc="1",
java=r'''
public class ValidateStackSequences {

    public boolean validateStackSequences(int[] pushed, int[] popped) {
        int size = 0, next = 0;
        for (int x : pushed) {
            pushed[size++] = x;
            while (size > 0 && pushed[size - 1] == popped[next]) {
                size--;
                next++;
            }
        }
        return size == 0;
    }
}
''',
trace=r'''
function run(p, q) {
  p = p.slice(); let s = 0, n = 0; A.step('The front of pushed serves as the stack.', A.arr('pushed', p), A.arr('popped', q)); for (let i = 0; i < p.length; i++) { const x = p[i]; p[s++] = x; const V = c => [A.arr('pushed', p, { ...(s ? { range: [0, s - 1] } : {}), hl: { ...(s ? { [s - 1]: c } : {}) } }), A.arr('popped', q, { hl: n < q.length ? { [n]: 'cur' } : {} }), A.vars({ size: s })]; A.step(`Push ${x} to place ${s - 1}.`, V('sel')); while (s && p[s - 1] === q[n]) { s--; n++; A.step(`Pop ${q[n - 1]}: ${s} left on the stack.`, V('sel')); } } A.step(s ? `${s} number${s > 1 ? 's' : ''} cannot be popped in this order.` : 'The stack is empty.', A.text('Result', !s, s ? 'bad' : 'ok'));
}
A.scenario('Valid', '[4,5,3,2,1]', () => run([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]));
A.scenario('Invalid', '[4,3,5,1,2]', () => run([1, 2, 3, 4, 5], [4, 3, 5, 1, 2]));
''',
)], },
1219: {"after": [dict(
name="Remember sets of visited cells",
idea="The best continuation depends only on the cell and the set of used cells.",
approach=r'''
**Bitmask with memory.** Each cell with gold gets a number, so a set of cells is a bit pattern. Different ways can lead to the same cell with the same set; the rest is then computed only once. This needs much memory, but helps for large areas.

* Time: **O(k · 2ᵏ)** — for `k` cells with gold; at most one computation per cell and set.
* Space: **O(k · 2ᵏ)** — the memory.
''',
tc="exp", sc="exp",
java=r'''
public class PathWithMaximumGold {

    private int[][] number;
    private MyHashMap<Integer, Integer> memo;

    public int getMaximumGold(int[][] grid) {
        number = new int[grid.length][grid[0].length];
        memo = new MyHashMap<>();
        int k = 0, best = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++) if (grid[r][c] > 0) number[r][c] = k++;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++) best = Math.max(best, collect(grid, r, c, 0));
        return best;
    }

    private int collect(int[][] grid, int r, int c, int used) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] == 0) return 0;
        int bit = 1 << number[r][c];
        if ((used & bit) != 0) return 0;
        int key = used * 32 + number[r][c];
        Integer known = memo.get(key);
        if (known != null) return known;
        int now = used | bit;
        int best = Math.max(Math.max(collect(grid, r + 1, c, now), collect(grid, r - 1, c, now)),
                Math.max(collect(grid, r, c + 1, now), collect(grid, r, c - 1, now)));
        memo.put(key, grid[r][c] + best);
        return grid[r][c] + best;
    }
}
''',
trace=r'''
function run(G) {
  const N = {}, M = new Map(); let k = 0, b = 0, h = 0; G.forEach((q, r) => q.forEach((x, c) => { if (x) N[`${r},${c}`] = k++; })); A.step(`${k} cells contain gold and get a bit each.`, A.grid('grid', G), A.grid('bit', G.map((q, r) => q.map((x, c) => (x ? N[`${r},${c}`] : ''))))); const f = (r, c, u) => { const p = `${r},${c}`; if (!G[r]?.[c] || u & (1 << N[p])) return 0; const K = `${u.toString(2).padStart(k, '0')} ${N[p]}`; const H = {}; for (const q in N) if (u & (1 << N[q])) H[q] = 'sel'; if (M.has(K)) { h++; A.step(`Cell ${G[r][c]} with the same used cells is known: ${M.get(K)}.`, A.grid('grid', G, { hl: { ...H, [p]: 'alt' } }), A.vars({ stored: M.size, reused: h })); return M.get(K); } const v = G[r][c] + Math.max(f(r + 1, c, u | (1 << N[p])), f(r - 1, c, u | (1 << N[p])), f(r, c + 1, u | (1 << N[p])), f(r, c - 1, u | (1 << N[p]))); M.set(K, v); A.step(`From ${G[r][c]}, at most ${v} can still be collected.`, A.grid('grid', G, { hl: { ...H, [p]: 'cur' } }), A.vars({ stored: M.size, reused: h })); return v; }; G.forEach((q, r) => q.forEach((x, c) => (b = Math.max(b, f(r, c, 0))))); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Square of cells', '[[1,2],[4,3]]', () => run([[1, 2], [4, 3]]));
A.scenario('Cross', '[[0,6,0],[5,8,7],[0,9,0]]', () => run([[0, 6, 0], [5, 8, 7], [0, 9, 0]]));
''',
)], },
1291: {"after": [dict(
name="Queue of growing numbers",
idea="Append the next digit to each number, from short to long.",
approach=r'''
**Breadth-first.** Begin with 1 to 9. Each number whose last digit is below 9 creates one longer number. The queue delivers all numbers in increasing order, without sorting.

* Time: **O(1)** — there are only 45 numbers with one to nine digits.
* Space: **O(1)** — at most nine numbers wait.
''',
tc="1", sc="1",
java=r'''
public class SequentialDigits {

    public List<Integer> sequentialDigits(int low, int high) {
        List<Integer> out = new ArrayList<>();
        Deque<Integer> queue = new ArrayDeque<>(List.of(1, 2, 3, 4, 5, 6, 7, 8, 9));
        while (!queue.isEmpty()) {
            int x = queue.poll(), last = x % 10;
            if (x >= low && x <= high) out.add(x);
            if (last < 9) queue.add(10 * x + last + 1);
        }
        return out;
    }
}
''',
trace=r'''
function run(l, h) {
  const Q = [1, 2, 3, 4, 5, 6, 7, 8, 9], O = []; const V = () => [A.arr('queue', Q, { noIdx: true }), A.arr('result', O, { noIdx: true })]; A.step(`Numbers between ${l} and ${h}.`, V()); while (Q.length) { const x = Q.shift(), d = x % 10, i = x >= l && x <= h; if (x > h) { A.step(`${x} is too large, and so are all following numbers.`, V()); break; } if (i) O.push(x); if (d < 9) Q.push(10 * x + d + 1); A.step(`${x}: ${i ? 'inside the range' : 'too small'}${d < 9 ? `, append ${10 * x + d + 1}` : ', ends with 9'}.`, V()); } A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three digits', '100 to 300', () => run(100, 300));
A.scenario('Two digits', '40 to 90', () => run(40, 90));
''',
)], },
1337: {"after": [dict(
name="Column by column",
idea="Rows whose ones end early are found first.",
approach=r'''
**Without sorting.** All ones stand in front. Go through the columns from left to right: a row is weaker if its first 0 comes earlier. In each column, the rows are read from top to bottom, which gives the correct order for equal rows. Rows without a 0 come last. The search can end after `k` rows.

* Time: **O(m · n)** — up to all cells.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class KWeakestRows {

    public int[] kWeakestRows(int[][] mat, int k) {
        int[] out = new int[k];
        int found = 0, n = mat[0].length;
        for (int c = 0; c <= n; c++) {
            for (int r = 0; r < mat.length && found < k; r++) {
                boolean endsHere = (c == n || mat[r][c] == 0) && (c == 0 || mat[r][c - 1] == 1);
                if (endsHere) out[found++] = r;
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(M, k) {
  const n = M[0].length, O = [], D = {}; A.step(`Search the ${k} rows whose ones end first.`, A.grid('mat', M)); for (let c = 0; c <= n && O.length < k; c++) { const F = []; M.forEach((q, r) => { if (O.length < k && (c === n || !q[c]) && (!c || q[c - 1])) { O.push(r); F.push(r); } }); F.forEach(r => (D[`${r},${Math.min(c, n - 1)}`] = 'ok')); A.step(`${c === n ? 'Rows without a 0' : `Column ${c}`}: ${F.length ? `row${F.length > 1 ? 's' : ''} ${F.join(' and ')}` : 'no row ends here'}.`, A.grid('mat', M, { hl: { ...(c < n ? Object.fromEntries(M.map((_, r) => [`${r},${c}`, 'sel'])) : {}), ...D } }), A.arr('weakest', O, { noIdx: true })); } A.step('Done.', A.arr('Result', O));
}
A.scenario('Three of five', '5 × 5 matrix, k = 3', () => run([[1, 1, 0, 0, 0], [1, 1, 1, 1, 0], [1, 0, 0, 0, 0], [1, 1, 0, 0, 0], [1, 1, 1, 1, 1]], 3));
A.scenario('Row without zeros', '2 × 2 matrix, k = 2', () => run([[1, 1], [0, 0]], 2));
''',
)], },
}
