"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
643: {"variants": [dict(
name="Sum each window again",
idea="Add k numbers for every start.",
approach=r'''
**Brute force.** Neighbouring windows share `k - 1` numbers, but all of them are added again. Dividing once at the end is enough, because the largest sum has the largest average.

* Time: **O(n · k)** — `k` additions per window.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumAverageSubarray {

    public double findMaxAverage(int[] nums, int k) {
        int best = Integer.MIN_VALUE;
        for (int start = 0; start + k <= nums.length; start++) {
            int sum = 0;
            for (int i = start; i < start + k; i++) sum += nums[i];
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = -Infinity; A.step(`Windows with ${k} numbers.`, A.arr('nums', a)); for (let i = 0; i + k <= a.length; i++) { const w = a.slice(i, i + k), s = w.reduce((x, y) => x + y), n = s > b; b = Math.max(b, s); A.step(`${w.join(' + ')} = ${s}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, i + k - 1], hl: Object.fromEntries(w.map((_, j) => [i + j, n ? 'ok' : 'sel'])) }), A.vars({ sum: s, best: b })); } A.step(`${b} / ${k} = ${b / k}.`, A.text('Result', b / k, 'ok'));
}
A.scenario('Four numbers per window', 'k = 4', () => run([1, 12, -5, -6, 50, 3], 4));
A.scenario('Two numbers per window', 'k = 2', () => run([4, -1, 3, 5, 0], 2));
''',
)], },
785: {"variants": [dict(
name="Union-find",
idea="All neighbours of a node must be on the same side.",
approach=r'''
**Join the opposite side.** For each node, join all its neighbours into one group. If a node is in the same group as one of its neighbours, both would need the same color, which is impossible. No colors need to be stored.

* Time: **O(V + E)** — nearly constant work per edge, thanks to path shortening.
* Space: **O(V)** — one parent per node.
''',
tc="n", sc="n",
java=r'''
public class IsGraphBipartite {

    public boolean isBipartite(int[][] graph) {
        int[] parent = new int[graph.length];
        for (int i = 0; i < parent.length; i++) parent[i] = i;
        for (int node = 0; node < graph.length; node++) {
            for (int next : graph[node]) {
                if (find(parent, node) == find(parent, next)) return false;
                parent[find(parent, next)] = find(parent, graph[node][0]);
            }
        }
        return true;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
trace=r'''
function run(G, P) {
  const F = G.map((_, i) => i), f = x => (F[x] === x ? x : f(F[x])), N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), E = []; G.forEach((l, i) => l.forEach(j => i < j && E.push([i, j]))); const V = h => [A.graph('graph', N, E, { hl: h }), A.arr('group of each node', F.map((_, i) => f(i)))]; A.step('Neighbours of a node must be on the same side.', V({})); for (let i = 0; i < G.length; i++) { for (const j of G[i]) { if (f(i) === f(j)) { A.step(`${i} and its neighbour ${j} are in one group: a contradiction.`, V({ [i]: 'bad', [j]: 'bad' })); A.step('Not bipartite.', A.text('Result', false, 'bad')); return; } F[f(j)] = f(G[i][0]); } A.step(`Join the neighbours of ${i}: ${G[i].join(', ')}.`, V({ [i]: 'cur', ...Object.fromEntries(G[i].map(j => [j, 'ok'])) })); } A.step('No node is in the group of a neighbour.', A.text('Result', true, 'ok'));
}
const Q = [[70, 40], [250, 40], [250, 160], [70, 160]];
A.scenario('Square', 'four nodes in a circle', () => run([[1, 3], [0, 2], [1, 3], [0, 2]], Q));
A.scenario('Triangle inside', 'square with a diagonal', () => run([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]], Q));
''',
)], },
844: {"variants": [dict(
name="Build both results",
idea="Type both texts with a stack and compare what is left.",
approach=r'''
**Simulation.** A letter is appended, and `#` removes the last letter if there is one. The two final texts must be equal.

* Time: **O(m + n)** — each character is handled once.
* Space: **O(m + n)** — both results.
''',
tc="n", sc="n",
java=r'''
public class BackspaceStringCompare {

    public boolean backspaceCompare(String s, String t) {
        return typed(s).equals(typed(t));
    }

    private String typed(String text) {
        StringBuilder out = new StringBuilder();
        for (char c : text.toCharArray()) {
            if (c != '#') out.append(c);
            else if (!out.isEmpty()) out.deleteCharAt(out.length() - 1);
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(s, t) {
  const R = []; A.step('Type both texts.', A.chars('s', s), A.chars('t', t)); for (const [n, x] of [['s', s], ['t', t]]) { let o = ''; [...x].forEach((c, i) => { const e = !o; o = c === '#' ? o.slice(0, -1) : o + c; A.step(c !== '#' ? `${n}: type ${c}.` : e ? `${n}: nothing to delete.` : `${n}: delete the last letter.`, A.chars(n, x, { hl: { [i]: c === '#' ? 'bad' : 'cur' } }), A.chars('typed', o || ' ')); }); R.push(o); } const q = R[0] === R[1]; A.step(`"${R[0]}" and "${R[1]}" are ${q ? 'equal' : 'different'}.`, A.text('Result', q, q ? 'ok' : 'bad'));
}
A.scenario('Equal', '"ab#c" and "ad#c"', () => run('ab#c', 'ad#c'));
A.scenario('Different', '"a#c" and "b"', () => run('a#c', 'b'));
''',
)], },
38: {"variants": [dict(
name="Recursion and pattern matching",
idea="Get the previous term by a call and split it into runs with a regular expression.",
approach=r'''
**Regular expression.** The pattern `(.)\1*` matches one character and all following equal ones. Each match is replaced by its length and its character.

* Time: **O(Lₙ)** — `Lₙ` is the total length of all terms; the length grows by about 30 percent per term.
* Space: **O(Lₙ)** — the current terms and recursion depth `n`.
''',
tc="exp", sc="exp",
java=r'''
public class CountAndSay {

    public String countAndSay(int n) {
        if (n == 1) return "1";
        return java.util.regex.Pattern.compile("(.)\\1*").matcher(countAndSay(n - 1))
                .replaceAll(run -> run.group().length() + run.group(1));
    }
}
''',
trace=r'''
function run(n) {
  let s = '1'; A.step(`Term ${n} calls the method for term ${n - 1}, and so on down to 1.`, A.stack('open calls', [...Array(n - 1).keys()].map(i => `term ${n - i}`))); A.step('Term 1 is "1".', A.chars('term', s)); for (let k = 2; k <= n; k++) { const R = s.match(/(.)\1*/g); let p = 0; const H = {}; R.forEach((r, i) => { for (let j = 0; j < r.length; j++) H[p++] = i % 2 ? 'alt' : 'cur'; }); A.step(`Split into runs: ${R.join(', ')}.`, A.chars(`term ${k - 1}`, s, { hl: H })); s = R.map(r => r.length + r[0]).join(''); A.step(`Term ${k}: ${R.map(r => `${r.length} × ${r[0]}`).join(', ')}.`, A.chars(`term ${k}`, s)); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Six terms', 'n = 6', () => run(6));
''',
)], },
59: {"variants": [dict(
name="Turn at obstacles",
idea="Walk straight on and turn right if the next cell is taken.",
approach=r'''
**Simulation.** Four directions stand in order. Before each step, look at the next cell; if it is outside or not 0 any more, take the next direction. The matrix itself shows which cells are taken.

* Time: **O(n²)** — one step per cell.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class SpiralMatrixII {

    public int[][] generateMatrix(int n) {
        int[][] matrix = new int[n][n];
        int r = 0, c = 0, dr = 0, dc = 1;
        for (int value = 1; value <= n * n; value++) {
            matrix[r][c] = value;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == n || b == n || matrix[a][b] != 0) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return matrix;
    }
}
''',
trace=r'''
function run(n) {
  const M = [...Array(n)].map(() => new Array(n).fill('')), W = { '0,1': 'right', '1,0': 'down', '0,-1': 'left', '-1,0': 'up' }; let r = 0, c = 0, x = 0, y = 1; A.step('Begin at the top left and go right.', A.grid('matrix', M)); for (let v = 1; v <= n * n; v++) { M[r][c] = v; const a = r + x, b = c + y, t = M[a]?.[b] !== ''; const o = [r, c]; if (t) [x, y] = [y, -x || 0]; A.step(`Write ${v}${v === n * n ? '' : t ? `; the way is blocked, turn: ${W[`${x},${y}`]}` : ''}.`, A.grid('matrix', M, { hl: { [o.join(',')]: t ? 'alt' : 'cur' } })); r += x; c += y; } A.step('All cells are filled.', A.grid('Result', M));
}
A.scenario('Four rows', 'n = 4', () => run(4));
A.scenario('Three rows', 'n = 3', () => run(3));
''',
)], },
109: {"variants": [dict(
name="Find the middle each time",
idea="Slow and fast pointers find the root of each part.",
approach=r'''
**Direct translation.** The middle node becomes the root. The part before it forms the left subtree, the part behind it the right one. Each part is walked through again to find its middle.

* Time: **O(n log n)** — all parts of one level have `n` nodes together, and there are `log n` levels.
* Space: **O(log n)** — recursion depth.
''',
tc="nlogn", sc="logn",
java=r'''
public class SortedListToBST {

    public TreeNode sortedListToBST(ListNode head) {
        return build(head, null);
    }

    private TreeNode build(ListNode from, ListNode end) {
        if (from == end) return null;
        ListNode slow = from, fast = from;
        while (fast != end && fast.next != end) {
            slow = slow.next;
            fast = fast.next.next;
        }
        TreeNode root = new TreeNode(slow.val);
        root.left = build(from, slow);
        root.right = build(slow.next, end);
        return root;
    }
}
''',
trace=r'''
function run(L) {
  const N = { r: null }; let w = 0; A.step('The middle of each part becomes a root.', A.list('list', L)); const b = (f, e, set, t) => { if (f === e) return; let s = f, q = f; while (q !== e && q + 1 !== e) { s++; q += 2; w++; } const x = A.node(L[s]); set(x); A.step(`Part ${L.slice(f, e).join(', ')}: ${s - f} step${s - f === 1 ? '' : 's'} to the middle ${L[s]}. It becomes ${t}.`, A.list('list', L, { hl: { ...Object.fromEntries([...Array(e - f).keys()].map(i => [f + i, 'sel'])), [s]: 'cur' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } }), A.vars({ 'steps in total': w })); b(f, s, y => (x.left = y), `the left child of ${L[s]}`); b(s + 1, e, y => (x.right = y), `the right child of ${L[s]}`); }; b(0, L.length, x => (N.r = x), 'the root'); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Five values', '-10 → -3 → 0 → 5 → 9', () => run([-10, -3, 0, 5, 9]));
A.scenario('Seven values', '1 → 2 → … → 7', () => run([1, 2, 3, 4, 5, 6, 7]));
''',
), dict(
name="Copy the values first",
idea="With an array, the middle can be read directly.",
approach=r'''
**Index instead of walking.** Copy the list into an array. Then each root needs only constant time.

* Time: **O(n)** — copying and one step per node.
* Space: **O(n)** — the array.
''',
tc="n", sc="n",
java=r'''
public class SortedListToBST {

    public TreeNode sortedListToBST(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (; head != null; head = head.next) values.add(head.val);
        return build(values, 0, values.size() - 1);
    }

    private TreeNode build(List<Integer> values, int from, int to) {
        if (from > to) return null;
        int middle = (from + to) >>> 1;
        TreeNode root = new TreeNode(values.get(middle));
        root.left = build(values, from, middle - 1);
        root.right = build(values, middle + 1, to);
        return root;
    }
}
''',
trace=r'''
function run(L) {
  const N = { r: null }; A.step('Copy the list.', A.list('list', L)); A.step('Now every position can be read directly.', A.arr('values', L)); const b = (f, t, set, w) => { if (f > t) return; const m = (f + t) >> 1, x = A.node(L[m]); set(x); A.step(`${f} to ${t}: the middle ${L[m]} becomes ${w}.`, A.arr('values', L, { range: [f, t], hl: { [m]: 'cur' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } })); b(f, m - 1, y => (x.left = y), `the left child of ${L[m]}`); b(m + 1, t, y => (x.right = y), `the right child of ${L[m]}`); }; b(0, L.length - 1, x => (N.r = x), 'the root'); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Five values', '-10 → -3 → 0 → 5 → 9', () => run([-10, -3, 0, 5, 9]));
A.scenario('Four values', '1 → 2 → 3 → 4', () => run([1, 2, 3, 4]));
''',
)], },
165: {"variants": [dict(
name="Split at the points",
idea="Convert all parts to numbers and compare them in pairs.",
approach=r'''
**Library split.** Missing parts count as 0. The point has a special meaning in regular expressions and must be escaped.

* Time: **O(m + n)** — splitting and comparing.
* Space: **O(m + n)** — the parts.
''',
tc="n", sc="n",
java=r'''
public class CompareVersionNumbers {

    public int compareVersion(String version1, String version2) {
        String[] a = version1.split("\\."), b = version2.split("\\.");
        for (int i = 0; i < Math.max(a.length, b.length); i++) {
            int x = i < a.length ? Integer.parseInt(a[i]) : 0;
            int y = i < b.length ? Integer.parseInt(b[i]) : 0;
            if (x != y) return Integer.compare(x, y);
        }
        return 0;
    }
}
''',
trace=r'''
function run(p, q) {
  const a = p.split('.'), b = q.split('.'); A.step('Split both versions at the points.', A.text('version1', p), A.text('version2', q)); A.step('Compare the parts as numbers.', A.arr('parts 1', a), A.arr('parts 2', b)); for (let i = 0; i < Math.max(a.length, b.length); i++) { const x = +(a[i] || 0), y = +(b[i] || 0), e = x === y; A.step(`${x} and ${y}${i >= a.length || i >= b.length ? ' (a missing part is 0)' : ''}: ${e ? 'equal' : x < y ? 'the first version is older' : 'the first version is newer'}.`, A.arr('parts 1', a, { hl: { [i]: e ? 'ok' : 'cur' } }), A.arr('parts 2', b, { hl: { [i]: e ? 'ok' : 'cur' } })); if (!e) { A.step(`${x < y ? -1 : 1}.`, A.text('Result', x < y ? -1 : 1, 'ok')); return; } } A.step('All parts are equal.', A.text('Result', 0, 'ok'));
}
A.scenario('Numbers, not text', '1.2 and 1.10', () => run('1.2', '1.10'));
A.scenario('Missing parts', '1.0 and 1.0.0', () => run('1.0', '1.0.0'));
''',
)], },
168: {"variants": [dict(
name="Length first",
idea="Subtract all shorter titles, then convert as a usual number in base 26.",
approach=r'''
**Groups by length.** There are 26 titles with one letter, 26² with two, and so on. After all shorter groups are subtracted, the rest is the index inside the group, counted from 0. This index is an ordinary number in base 26 with a fixed number of places, where A stands for 0.

* Time: **O(log n)** — one step per letter.
* Space: **O(1)** — besides the result.
''',
tc="logn", sc="1",
java=r'''
public class ExcelColumnTitle {

    public String convertToTitle(int columnNumber) {
        long index = columnNumber - 1L, size = 26;
        int length = 1;
        while (index >= size) {
            index -= size;
            size *= 26;
            length++;
        }
        char[] title = new char[length];
        for (int i = length - 1; i >= 0; i--) {
            title[i] = (char) ('A' + index % 26);
            index /= 26;
        }
        return new String(title);
    }
}
''',
trace=r'''
function run(n) {
  let i = n - 1, s = 26, l = 1; A.step(`Count from 0: index ${i}.`, A.vars({ index: i })); while (i >= s) { A.step(`${s} titles have ${l} letter${l > 1 ? 's' : ''}: subtract them.`, A.vars({ index: i - s, letters: l + 1 })); i -= s; s *= 26; l++; } A.step(`The title has ${l} letter${l > 1 ? 's' : ''} and the index ${i} among them.`, A.vars({ index: i, letters: l })); const T = new Array(l).fill('?'); for (let k = l - 1; k >= 0; k--) { const r = i % 26; T[k] = String.fromCharCode(65 + r); A.step(`${i} mod 26 = ${r}: ${T[k]}.`, A.chars('title', T, { hl: { [k]: 'ok' } }), A.vars({ index: Math.floor(i / 26) })); i = Math.floor(i / 26); } A.step(`${T.join('')}.`, A.text('Result', T.join(''), 'ok'));
}
A.scenario('Two letters', '28', () => run(28));
A.scenario('Three letters', '703', () => run(703));
''',
)], },
231: {"variants": [dict(
name="Halve repeatedly",
idea="Divide by 2 as long as the number is even; 1 must be left.",
approach=r'''
**Direct test.** Every power of two consists only of factors 2. Zero must be excluded, because it stays even forever.

* Time: **O(log n)** — at most 31 divisions.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class PowerOfTwo {

    public boolean isPowerOfTwo(int n) {
        if (n <= 0) return false;
        while (n % 2 == 0) n /= 2;
        return n == 1;
    }
}
''',
trace=r'''
function run(n) {
  A.step(`Is ${n} a power of two?`, A.vars({ n })); if (n <= 0) { A.step('Powers of two are positive.', A.vars({ n })); A.step('No.', A.vars({ n })); A.step('Not a power of two.', A.text('Result', false, 'bad')); return; } while (n % 2 === 0) { A.step(`${n} is even: ${n} / 2 = ${n / 2}.`, A.vars({ n: n / 2 })); n /= 2; } A.step(`${n} is odd.`, A.vars({ n })); A.step(n === 1 ? 'Only 1 is left: a power of two.' : `The factor ${n} is left: no power of two.`, A.text('Result', n === 1, n === 1 ? 'ok' : 'bad'));
}
A.scenario('Power', 'n = 16', () => run(16));
A.scenario('No power', 'n = 12', () => run(12));
''',
)], },
1838: {"variants": [dict(
name="Raise to each number",
idea="For every number, raise the next smaller ones as long as k allows it.",
approach=r'''
**Brute force after sorting.** The final value is one of the given numbers. The cheapest numbers to raise are the next smaller ones, which stand directly to the left.

* Time: **O(n²)** — up to `n` steps to the left for each number.
* Space: **O(1)** — the array is sorted in place.
''',
tc="n2", sc="1",
java=r'''
public class MostFrequentAfterIncrements {

    public int maxFrequency(int[] nums, int k) {
        Arrays.sort(nums);
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            long left = k;
            int j = i;
            while (j >= 0 && nums[i] - nums[j] <= left) left -= nums[i] - nums[j--];
            best = Math.max(best, i - j);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let b = 0; A.step('Sort the numbers.', A.arr('nums', a), A.vars({ k })); for (let i = 0; i < a.length; i++) { let l = k, j = i; while (j >= 0 && a[i] - a[j] <= l) l -= a[i] - a[j--]; const n = i - j > b; b = Math.max(b, i - j); A.step(`Raise to ${a[i]}: ${i - j} number${i - j > 1 ? 's' : ''} for ${k - l} step${k - l === 1 ? '' : 's'}${j >= 0 ? `; ${a[j]} would need ${a[i] - a[j]}, but ${l} ${l === 1 ? 'is' : 'are'} left` : ''}${n ? '. A new maximum' : ''}.`, A.arr('nums', a, { range: [j + 1, i], hl: { [i]: 'cur', ...(j >= 0 ? { [j]: 'bad' } : {}) } }), A.vars({ left: l, best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('All three', '[1,2,4], k = 5', () => run([1, 2, 4], 5));
A.scenario('Large distances', '[1,4,8,13], k = 5', () => run([1, 4, 8, 13], 5));
''',
)], },
27: {"variants": [dict(
name="Shift the rest",
idea="Close the gap after each removal by moving everything to the left.",
approach=r'''
**Direct simulation.** Behind each removed value, all following numbers move one place to the left. The index stays, since a new number has arrived there.

* Time: **O(n²)** — up to `n` moves per removal.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class RemoveElement {

    public int removeElement(int[] nums, int val) {
        int size = nums.length, i = 0;
        while (i < size) {
            if (nums[i] != val) {
                i++;
                continue;
            }
            for (int j = i + 1; j < size; j++) nums[j - 1] = nums[j];
            size--;
        }
        return size;
    }
}
''',
trace=r'''
function run(a, v) {
  a = a.slice(); let n = a.length, i = 0; A.step(`Remove every ${v}.`, A.arr('nums', a)); while (i < n) { if (a[i] !== v) { A.step(`${a[i]} stays.`, A.arr('nums', a, { range: [0, n - 1], hl: { [i]: 'ok' } }), A.vars({ size: n })); i++; continue; } for (let j = i + 1; j < n; j++) a[j - 1] = a[j]; n--; A.step(i < n ? `Remove ${v} at ${i}: move ${n - i} number${n - i > 1 ? 's' : ''} to the left.` : `Remove ${v} at the end.`, A.arr('nums', a, { range: [0, n - 1], hl: Object.fromEntries([...Array(n - i).keys()].map(k => [i + k, 'cur'])) }), A.vars({ size: n })); } A.step(`${n} numbers are left.`, A.arr('nums', a, { range: [0, n - 1] }), A.text('Result', n, 'ok'));
}
A.scenario('Mixed values', '[0,1,2,2,3,0,4,2], val = 2', () => run([0, 1, 2, 2, 3, 0, 4, 2], 2));
A.scenario('Everything is removed', '[7,7,7], val = 7', () => run([7, 7, 7], 7));
''',
)], },
290: {"variants": [dict(
name="Compare first positions",
idea="A letter and its word must appear for the first time at the same index.",
approach=r'''
**Library search.** For each index, compare the first position of the letter in the pattern with the first position of the word in the list. If they always agree, letters and words belong together one to one.

* Time: **O(n²)** — a search for each index.
* Space: **O(n)** — the words.
''',
tc="n2", sc="n",
java=r'''
public class WordPattern {

    public boolean wordPattern(String pattern, String s) {
        List<String> words = List.of(s.split(" "));
        if (words.size() != pattern.length()) return false;
        for (int i = 0; i < words.size(); i++)
            if (pattern.indexOf(pattern.charAt(i)) != words.indexOf(words.get(i))) return false;
        return true;
    }
}
''',
trace=r'''
function run(p, s) {
  const W = s.split(' '); A.step('Compare the first positions.', A.chars('pattern', p), A.arr('words', W)); if (W.length !== p.length) { A.step(`${p.length} letters, but ${W.length} word${W.length === 1 ? '' : 's'}.`, A.vars({ letters: p.length, words: W.length })); A.step('Different lengths.', A.text('Result', false, 'bad')); return; } for (let i = 0; i < W.length; i++) { const a = p.indexOf(p[i]), b = W.indexOf(W[i]), o = a === b; A.step(`Index ${i}: ${p[i]} first at ${a}, ${W[i]} first at ${b}${o ? '' : ': no match'}.`, A.chars('pattern', p, { hl: { [a]: 'sel', [i]: o ? 'ok' : 'bad' } }), A.arr('words', W, { hl: { [b]: 'sel', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('It does not follow the pattern.', A.text('Result', false, 'bad')); return; } } A.step('It follows the pattern.', A.text('Result', true, 'ok'));
}
A.scenario('Follows the pattern', 'abba', () => run('abba', 'dog cat cat dog'));
A.scenario('One word for two letters', 'abba', () => run('abba', 'dog dog dog dog'));
''',
)], },
909: {"variants": [dict(
name="Update until nothing changes",
idea="Improve the number of throws for every square in repeated rounds.",
approach=r'''
**Relaxation (Bellman–Ford).** All squares begin with an unknown distance, only square 1 with 0. In each round, every known square improves the six targets behind it. When a round changes nothing, all distances are final. A breadth-first search needs to look at each square only once.

* Time: **O(n² · r)** — `r` rounds over all squares; `r` is at most the largest number of throws plus one.
* Space: **O(n²)** — one distance per square.
''',
tc="n3", sc="n2",
java=r'''
public class SnakesAndLadders {

    public int snakesAndLadders(int[][] board) {
        int n = board.length, goal = n * n, unknown = goal + 1;
        int[] throwsTo = new int[goal + 1];
        Arrays.fill(throwsTo, unknown);
        throwsTo[1] = 0;
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int square = 1; square < goal; square++) {
                if (throwsTo[square] == unknown) continue;
                for (int next = square + 1; next <= Math.min(square + 6, goal); next++) {
                    int row = (next - 1) / n, column = (next - 1) % n;
                    int jump = board[n - 1 - row][row % 2 == 0 ? column : n - 1 - column];
                    int end = jump > 0 ? jump : next;
                    if (throwsTo[square] + 1 >= throwsTo[end]) continue;
                    throwsTo[end] = throwsTo[square] + 1;
                    changed = true;
                }
            }
        }
        return throwsTo[goal] == unknown ? -1 : throwsTo[goal];
    }
}
''',
trace=r'''
function run(B) {
  const n = B.length, g = n * n, D = new Array(g + 1).fill(Infinity); D[1] = 0; const P = q => { const r = Math.floor((q - 1) / n), c = (q - 1) % n; return [n - 1 - r, r % 2 ? n - 1 - c : c]; }, J = q => { const [a, b] = P(q); return B[a][b] > 0 ? B[a][b] : q; }; const V = h => { const G = B.map(r => r.map(() => '')), H = {}; for (let q = 1; q <= g; q++) { const [a, b] = P(q); G[a][b] = `${q}${J(q) !== q ? `→${J(q)}` : ''}: ${D[q] === Infinity ? '?' : D[q]}`; if (h[q]) H[`${a},${b}`] = h[q]; } return A.grid('square: throws', G, { hl: H }); }; A.step('Only square 1 is known.', V({ 1: 'ok' })); for (let r = 1; ; r++) { let ch = false; for (let q = 1; q < g; q++) { if (D[q] === Infinity) continue; const I = {}; for (let x = q + 1; x <= Math.min(q + 6, g); x++) { const e = J(x); if (D[q] + 1 < D[e]) { D[e] = D[q] + 1; I[e] = 'ok'; ch = true; } } if (Object.keys(I).length) A.step(`Round ${r}, square ${q}: improve ${Object.keys(I).join(', ')} to ${D[q] + 1}.`, V({ ...I, [q]: 'cur' })); } if (!ch) { A.step(`Round ${r} changes nothing.`, V({})); break; } } const z = D[g] === Infinity ? -1 : D[g]; A.step(`${z} throws.`, A.text('Result', z, 'ok'));
}
A.scenario('Ladder and snake', '2 → 15 and 14 → 3', () => run([[-1, -1, -1, -1], [-1, 3, -1, -1], [-1, -1, -1, -1], [-1, 15, -1, -1]]));
''',
)], },
108: {"after": [dict(
name="Queue of ranges",
idea="Create the tree level by level without recursion.",
approach=r'''
**Iterative.** Each queue entry holds a node and the two borders of its range. The node gets the middle value; non-empty halves become new children with their own ranges.

* Time: **O(n)** — one step per node.
* Space: **O(n)** — the queue can hold half of all nodes.
''',
tc="n", sc="n",
java=r'''
public class SortedArrayToBST {

    private record Part(TreeNode node, int from, int to) { }

    public TreeNode sortedArrayToBST(int[] nums) {
        if (nums.length == 0) return null;
        TreeNode root = new TreeNode(0);
        Deque<Part> queue = new ArrayDeque<>();
        queue.add(new Part(root, 0, nums.length - 1));
        while (!queue.isEmpty()) {
            Part part = queue.poll();
            int middle = (part.from() + part.to()) / 2;
            part.node().val = nums[middle];
            if (part.from() < middle) {
                part.node().left = new TreeNode(0);
                queue.add(new Part(part.node().left, part.from(), middle - 1));
            }
            if (middle < part.to()) {
                part.node().right = new TreeNode(0);
                queue.add(new Part(part.node().right, middle + 1, part.to()));
            }
        }
        return root;
    }
}
''',
trace=r'''
function run(a) {
  const R = A.node('?'), Q = [[R, 0, a.length - 1]]; const V = (h, r, m) => [A.arr('nums', a, { ...(r ? { range: r } : {}), hl: m === undefined ? {} : { [m]: 'cur' } }), A.tree('tree', R, { hl: h }), A.arr('waiting ranges', Q.map(q => `${q[1]}–${q[2]}`), { noIdx: true })]; A.step('An empty root stands for the whole array.', V({})); while (Q.length) { const [x, f, t] = Q.shift(), m = (f + t) >> 1; x.val = a[m]; const k = []; if (f < m) { x.left = A.node('?'); Q.push([x.left, f, m - 1]); k.push('left'); } if (m < t) { x.right = A.node('?'); Q.push([x.right, m + 1, t]); k.push('right'); } A.step(`${f} to ${t}: fill in ${a[m]}${k.length ? `, open ${k.join(' and ')}` : ', a leaf'}.`, V({ [x.id]: 'ok' }, [f, t], m)); } A.step('No range is left.', A.tree('Result', R));
}
A.scenario('Five values', '[-10,-3,0,5,9]', () => run([-10, -3, 0, 5, 9]));
A.scenario('Seven values', '[1,2,3,4,5,6,7]', () => run([1, 2, 3, 4, 5, 6, 7]));
''',
)], },
373: {"variants": [dict(
name="Sort all pairs",
idea="Build every pair, sort by sum, and take the first k.",
approach=r'''
**Brute force.** Only the first `k` numbers of each array can be part of the result, which limits the pairs a little. The sort keeps the order of pairs with equal sums.

* Time: **O(m · n · log(m · n))** — sorting all pairs.
* Space: **O(m · n)** — all pairs.
''',
tc="n2", sc="n2",
java=r'''
public class KSmallestPairs {

    public List<List<Integer>> kSmallestPairs(int[] nums1, int[] nums2, int k) {
        List<List<Integer>> pairs = new ArrayList<>();
        for (int i = 0; i < Math.min(k, nums1.length); i++)
            for (int j = 0; j < Math.min(k, nums2.length); j++) pairs.add(List.of(nums1[i], nums2[j]));
        pairs.sort(Comparator.comparingInt(p -> p.get(0) + p.get(1)));
        return new ArrayList<>(pairs.subList(0, Math.min(k, pairs.size())));
    }
}
''',
trace=r'''
function run(a, b, k) {
  const P = []; A.step('Build all pairs.', A.arr('nums1', a), A.arr('nums2', b)); const W = p => `${p[0]}+${p[1]}=${p[0] + p[1]}`; a.slice(0, k).forEach((x, i) => { b.slice(0, k).forEach(y => P.push([x, y])); A.step(`All pairs with ${x}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('nums2', b), A.arr('pairs', P.map(W), { noIdx: true })); }); P.sort((p, q) => p[0] + p[1] - q[0] - q[1]); A.step('Sort them by sum.', A.arr('pairs', P.map(W), { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'ok'])) })); A.step(`Take the first ${k}.`, A.arr('Result', P.slice(0, k).map(p => `[${p}]`), { noIdx: true }));
}
A.scenario('Three pairs', '[1,7,11] and [2,4,6]', () => run([1, 7, 11], [2, 4, 6], 3));
A.scenario('Five pairs', '[1,2,4] and [1,3,5]', () => run([1, 2, 4], [1, 3, 5], 5));
''',
)], },
120: {"variants": [dict(
name="Recursion",
idea="From each number, go to both neighbours in the next row.",
approach=r'''
**Direct translation.** The smallest sum from a number is its value plus the better way below. Inner numbers belong to many ways and are computed again each time.

* Time: **O(2ⁿ)** — `n` rows with two choices each.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class Triangle {

    public int minimumTotal(List<List<Integer>> triangle) {
        return best(triangle, 0, 0);
    }

    private int best(List<List<Integer>> triangle, int row, int i) {
        if (row == triangle.size()) return 0;
        return triangle.get(row).get(i) + Math.min(best(triangle, row + 1, i), best(triangle, row + 1, i + 1));
    }
}
''',
trace=r'''
function run(T) {
  const n = T.length; let b = Infinity, B = null, c = 0; const G = T.map(r => [...r, ...new Array(n - r.length).fill('')]); A.step('Try all ways from the top to the bottom.', A.grid('triangle', G)); const f = (r, i, s, P) => { s += T[r][i]; P = [...P, i]; if (r === n - 1) { c++; const m = s < b; if (m) { b = s; B = P; } A.step(`${P.map((j, k) => T[k][j]).join(' + ')} = ${s}${m ? ', the best so far' : ''}.`, A.grid('triangle', G, { hl: Object.fromEntries(P.map((j, k) => [`${k},${j}`, m ? 'ok' : 'sel'])) }), A.vars({ ways: c, best: b })); return; } f(r + 1, i, s, P); f(r + 1, i + 1, s, P); }; f(0, 0, 0, []); A.step(`Smallest sum ${b}.`, A.grid('triangle', G, { hl: Object.fromEntries(B.map((j, k) => [`${k},${j}`, 'ok'])) }), A.text('Result', b, 'ok'));
}
A.scenario('Four rows', '[[2],[3,4],[6,5,7],[4,1,8,3]]', () => run([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]));
''',
)], },
188: {"variants": [dict(
name="Table of trades and days",
idea="Store the best profit for every number of trades up to every day.",
approach=r'''
**Full DP table.** `best[t][day]` is either the value of the day before, or a sale today: `price` plus the best earlier state "`t - 1` trades finished, then bought". This best purchase is carried along the row, so each cell needs constant work.

* Time: **O(n · k)** — one step per cell.
* Space: **O(n · k)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class BestTimeToBuyAndSellStockIV {

    public int maxProfit(int k, int[] prices) {
        int n = prices.length;
        int trades = Math.min(k, n / 2);
        int[][] best = new int[trades + 1][n];
        for (int t = 1; t <= trades; t++) {
            int bought = -prices[0];
            for (int day = 1; day < n; day++) {
                best[t][day] = Math.max(best[t][day - 1], bought + prices[day]);
                bought = Math.max(bought, best[t - 1][day] - prices[day]);
            }
        }
        return n == 0 ? 0 : best[trades][n - 1];
    }
}
''',
trace=r'''
function run(k, P) {
  const n = P.length, T = Math.min(k, n >> 1), B = [...Array(T + 1)].map((_, t) => new Array(n).fill(t ? '' : 0)); A.step(`At most ${T} trade${T === 1 ? '' : 's'} fit into ${n} days.`, A.arr('prices', P), A.grid('best profit (row = trades)', B)); for (let t = 1; t <= T; t++) { let b = -P[0]; B[t][0] = 0; for (let d = 1; d < n; d++) { const s = b + P[d], o = s > B[t][d - 1]; B[t][d] = Math.max(B[t][d - 1], s); A.step(`${t} trade${t > 1 ? 's' : ''}, day ${d}: selling gives ${b} + ${P[d]} = ${s}${o ? '' : `, keep ${B[t][d]}`}.`, A.arr('prices', P, { hl: { [d]: 'cur' } }), A.grid('best profit (row = trades)', B, { hl: { [`${t},${d}`]: o ? 'ok' : 'cur' } }), A.vars({ 'best purchase': b })); b = Math.max(b, B[t - 1][d] - P[d]); } } A.step(`Largest profit ${B[T][n - 1]}.`, A.text('Result', B[T][n - 1], 'ok'));
}
A.scenario('Two trades', '[3,2,6,5,0,3]', () => run(2, [3, 2, 6, 5, 0, 3]));
A.scenario('One trade only', '[1,3,1,7], k = 1', () => run(1, [1, 3, 1, 7]));
''',
)], },
704: {"variants": [dict(
name="Linear search",
idea="Look at every number until the target or a larger number appears.",
approach=r'''
**One after the other.** Since the array is sorted, the search may stop at the first larger number.

* Time: **O(n)** — one pass in the worst case.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BinarySearch {

    public int search(int[] nums, int target) {
        for (int i = 0; i < nums.length && nums[i] <= target; i++) if (nums[i] == target) return i;
        return -1;
    }
}
''',
trace=r'''
function run(a, t) {
  A.step(`Search ${t} from the left.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const o = a[i] === t, l = a[i] > t; A.step(o ? `${t} is at ${i}.` : l ? `${a[i]} is already larger: stop.` : `${a[i]} is smaller.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : l ? 'bad' : 'sel' } })); if (o) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } if (l) break; } A.step('Not found.', A.text('Result', -1, 'bad'));
}
A.scenario('Present', 'target = 9', () => run([-1, 0, 3, 5, 9, 12], 9));
A.scenario('Absent', 'target = 2', () => run([-1, 0, 3, 5, 9, 12], 2));
''',
)], },
96: {"variants": [dict(
name="Recursion over the root",
idea="Choose each value as the root and multiply the numbers of both sides.",
approach=r'''
**Direct translation.** With root `r`, there are `r - 1` smaller and `n - r` larger values. Every left tree can be combined with every right tree. The same sizes are computed again and again.

* Time: **O(3ⁿ)** — the calls triple with each further value.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class UniqueBSTs {

    public int numTrees(int n) {
        if (n <= 1) return 1;
        int count = 0;
        for (int root = 1; root <= n; root++) count += numTrees(root - 1) * numTrees(n - root);
        return count;
    }
}
''',
trace=r'''
function run(n) {
  let c = 0; const f = m => { c++; if (m <= 1) return 1; let t = 0; for (let r = 1; r <= m; r++) t += f(r - 1) * f(m - r); return t; }, g = m => (m <= 1 ? 1 : [...Array(m).keys()].reduce((t, r) => t + g(r) * g(m - 1 - r), 0)); A.step(`The values 1 to ${n}.`, A.arr('values', [...Array(n).keys()].map(i => i + 1))); let t = 0; for (let r = 1; r <= n; r++) { const a = f(r - 1), b = f(n - r); t += a * b; A.step(`Root ${r}: ${r - 1} on the left and ${n - r} on the right, ${a} · ${b} = ${a * b}.`, A.arr('values', [...Array(n).keys()].map(i => i + 1), { hl: Object.fromEntries([...Array(n).keys()].map(i => [i, i < r - 1 ? 'sel' : i > r - 1 ? 'alt' : 'cur'])) }), A.vars({ total: t, calls: c + 1 })); } A.step(`${c + 1} calls for only ${n + 1} different sizes.`, A.arr('results by size', [...Array(n + 1).keys()].map(g))); A.step(`${t} trees.`, A.text('Result', t, 'ok'));
}
A.scenario('Four values', 'n = 4', () => run(4));
A.scenario('Three values', 'n = 3', () => run(3));
''',
)], "after": [dict(
name="Catalan formula",
idea="Compute the result directly from the previous Catalan number.",
approach=r'''
**Closed form.** The numbers 1, 1, 2, 5, 14, … are the Catalan numbers with `C(k+1) = C(k) · 2(2k+1) / (k+2)`. The division always comes out even.

* Time: **O(n)** — one step per number.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class UniqueBSTs {

    public int numTrees(int n) {
        long catalan = 1;
        for (int k = 0; k < n; k++) catalan = catalan * 2 * (2 * k + 1) / (k + 2);
        return (int) catalan;
    }
}
''',
trace=r'''
function run(n) {
  let c = 1; const L = [1]; A.step('No value: one empty tree.', A.arr('Catalan numbers', L)); for (let k = 0; k < n; k++) { const d = c * 2 * (2 * k + 1) / (k + 2); A.step(`${k + 1} value${k ? 's' : ''}: ${c} · ${2 * (2 * k + 1)} / ${k + 2} = ${d}.`, A.arr('Catalan numbers', [...L, d], { hl: { [k]: 'sel', [k + 1]: 'ok' } })); c = d; L.push(d); } A.step(`${c} trees.`, A.text('Result', c, 'ok'));
}
A.scenario('Four values', 'n = 4', () => run(4));
A.scenario('Eight values', 'n = 8', () => run(8));
''',
)], },
110: {"variants": [dict(
name="Measure heights at each node",
idea="Compare the heights of both sides, then do the same for the children.",
approach=r'''
**From the top.** For every node, both heights are measured completely, although the deeper nodes will be measured again later.

* Time: **O(n log n)** — in a balanced tree, each node is visited once per ancestor; an unbalanced node ends the check, so the worst case O(n · h) is rarely reached.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="nlogn", sc="n",
java=r'''
public class BalancedBinaryTree {

    public boolean isBalanced(TreeNode root) {
        if (root == null) return true;
        if (Math.abs(height(root.left) - height(root.right)) > 1) return false;
        return isBalanced(root.left) && isBalanced(root.right);
    }

    private int height(TreeNode node) {
        return node == null ? 0 : 1 + Math.max(height(node.left), height(node.right));
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let w = 0; const h = x => { if (!x) return 0; w++; return 1 + Math.max(h(x.left), h(x.right)); }, D = {}; const I = x => (x ? [x.id, ...I(x.left), ...I(x.right)] : []); A.step('Begin at the root.', A.tree('tree', R)); const f = x => { if (!x) return true; const l = h(x.left), r = h(x.right), o = Math.abs(l - r) <= 1; A.step(`Node ${x.val}: heights ${l} and ${r}${o ? '' : ', the difference is too large'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries([...I(x.left), ...I(x.right)].map(i => [i, 'sel'])), [x.id]: o ? 'ok' : 'bad' } }), A.vars({ 'nodes visited': w })); return o && f(x.left) && f(x.right); }; const r = f(R); A.step(r ? 'All nodes are balanced.' : 'Not balanced.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Balanced', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Not balanced below the root', '[1,2,3,4,null,null,5,6,null,null,7]', () => run([1, 2, 3, 4, null, null, 5, 6, null, null, 7]));
''',
)], },
}
