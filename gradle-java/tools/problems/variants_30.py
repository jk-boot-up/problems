"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
1514: {"variants": [dict(
name="Repeated passes over the edges",
idea="Improve the probabilities along all edges until nothing changes.",
approach=r'''
**Bellman–Ford.** After `i` passes, the best ways with up to `i` edges are known. A best way visits no node twice, so `n - 1` passes are enough. Usually, the loop ends much earlier.

* Time: **O(V · E)** — up to `V - 1` passes over all edges.
* Space: **O(V)** — one probability per node.
''',
tc="n2", sc="n",
java=r'''
public class MaxProbabilityPath {

    public double maxProbability(int n, int[][] edges, double[] succProb, int start, int end) {
        double[] best = new double[n];
        best[start] = 1;
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < edges.length; i++) {
                int a = edges[i][0], b = edges[i][1];
                if (best[a] * succProb[i] > best[b]) {
                    best[b] = best[a] * succProb[i];
                    changed = true;
                }
                if (best[b] * succProb[i] > best[a]) {
                    best[a] = best[b] * succProb[i];
                    changed = true;
                }
            }
        }
        return best[end];
    }
}
''',
trace=r'''
function run(P, E, W, s, t) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), B = P.map(() => 0), f = x => +x.toFixed(4); B[s] = 1; const V = (i, c, h) => [A.graph('graph', N, E.map(([a, b], j) => [a, b, String(W[j]), j === i ? c : '']), { hl: h || {} }), A.arr('best', B, { hl: h || {} })]; A.step(`Node ${s} is reached with probability 1.`, V(-1, '', { [s]: 'ok' })); let p = 0, ch = true; while (ch) { ch = false; p++; E.forEach(([a, b], i) => { let m = null; for (const [x, y] of [[a, b], [b, a]]) if (f(B[x] * W[i]) > B[y]) { B[y] = f(B[x] * W[i]); m = `${y} improves to ${B[x]} · ${W[i]} = ${B[y]}`; ch = true; A.step(`Pass ${p}: ${m}.`, V(i, 'ok', { [x]: 'sel', [y]: 'ok' })); } if (!m) A.step(`Pass ${p}: edge ${a}–${b} improves nothing.`, V(i, 'cur')); }); } A.step(`Nothing changed in pass ${p}. The answer is ${B[t]}.`, V(-1, '', { [t]: 'ok' }), A.text('Result', B[t], B[t] ? 'ok' : 'bad'));
}
A.scenario('Two ways', '0 to 2', () => run([[50, 150], [150, 40], [250, 150]], [[0, 1], [1, 2], [0, 2]], [0.5, 0.5, 0.2], 0, 2));
A.scenario('Four nodes', '0 to 3', () => run([[50, 100], [150, 40], [150, 160], [250, 100]], [[0, 1], [1, 3], [0, 2], [2, 3]], [0.9, 0.8, 0.95, 0.7], 0, 3));
''',
)], },
1609: {"after": [dict(
name="Depth-first search",
idea="Remember the last value of each level.",
approach=r'''
**One neighbour is enough.** The left side is visited first, so the nodes of each level come from left to right, although the levels alternate. A new node is compared with the last value of its level. A wrong node ends the search.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one value per level, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class EvenOddTree {

    public boolean isEvenOddTree(TreeNode root) {
        return fits(root, 0, new ArrayList<>());
    }

    private boolean fits(TreeNode node, int depth, List<Integer> last) {
        if (node == null) return true;
        boolean even = depth % 2 == 0;
        if (even == (node.val % 2 == 0)) return false;
        if (depth == last.size()) {
            last.add(node.val);
        } else {
            if (even ? node.val <= last.get(depth) : node.val >= last.get(depth)) return false;
            last.set(depth, node.val);
        }
        return fits(node.left, depth + 1, last) && fits(node.right, depth + 1, last);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = [], D = {}; A.step('Even levels: odd, increasing values. Odd levels: even, decreasing values.', A.tree('tree', R)); const f = (x, d) => { if (!x) return true; const e = d % 2 === 0, w = L[d], p = (x.val % 2 === 0) === e; let m = `the first value on level ${d}`, o = true; if (p) { o = false; m = `the value must be ${e ? 'odd' : 'even'} on level ${d}`; } else if (w !== undefined) { o = e ? x.val > w : x.val < w; m = `${o ? '' : 'not '}${e ? 'larger' : 'smaller'} than ${w} on level ${d}`; } if (o) L[d] = x.val; D[x.id] = o ? 'ok' : 'bad'; A.step(`${x.val}: ${m}.`, A.tree('tree', R, { hl: D }), A.arr('last value per level', L)); return o && f(x.left, d + 1) && f(x.right, d + 1); }, r = f(R, 0); A.step(r ? 'All nodes fit.' : 'The rule is broken.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Valid', '[1,10,4,3,null,7,9]', () => run([1, 10, 4, 3, null, 7, 9]));
A.scenario('Wrong order', '[5,4,2,3,3,7]', () => run([5, 4, 2, 3, 3, 7]));
''',
)], },
318: {"variants": [dict(
name="Compare the letters directly",
idea="Search for a common letter in every pair of words.",
approach=r'''
**Brute force.** Pairs whose product cannot beat the best one are skipped. For the others, each letter of one word is searched in the other one.

* Time: **O(L²)** — for words with `L` letters in total.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaxProductWordLengths {

    public int maxProduct(String[] words) {
        int best = 0;
        for (int i = 0; i < words.length; i++) {
            for (int j = i + 1; j < words.length; j++) {
                int product = words[i].length() * words[j].length();
                if (product > best && !common(words[i], words[j])) best = product;
            }
        }
        return best;
    }

    private boolean common(String a, String b) {
        for (char c : a.toCharArray()) if (b.indexOf(c) >= 0) return true;
        return false;
    }
}
''',
trace=r'''
function run(W) {
  let b = 0; A.step('Test all pairs of words.', A.arr('words', W)); for (let i = 0; i < W.length; i++) for (let j = i + 1; j < W.length; j++) { const p = W[i].length * W[j].length, c = [...W[i]].find(x => W[j].includes(x)), s = p <= b, o = !s && !c; if (o) b = p; A.step(`${W[i]} and ${W[j]}: ${s ? `the product ${p} is not larger than ${b}, skip` : c ? `both contain ${c}` : `no common letter, ${p} is the new maximum`}.`, A.arr('words', W, { hl: { [i]: o ? 'ok' : s ? 'sel' : 'bad', [j]: o ? 'ok' : s ? 'sel' : 'bad' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Six words', 'abcw, baz, foo, bar, xtfn, abcdef', () => run(['abcw', 'baz', 'foo', 'bar', 'xtfn', 'abcdef']));
A.scenario('Always a common letter', 'a, aa, aaa', () => run(['a', 'aa', 'aaa']));
''',
)], },
589: {"variants": [dict(
name="Recursion",
idea="Write the node and call the method for each child.",
approach=r'''
**Direct translation.** The children are visited from left to right, so nothing has to be reversed.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth, up to `n` for a chain.
''',
tc="n", sc="n",
java=r'''
public class NaryPreorder {

    public static final class Node {
        public int val;
        public List<Node> children;

        public Node(int val, Node... children) {
            this.val = val;
            this.children = new ArrayList<>(List.of(children));
        }
    }

    public List<Integer> preorder(Node root) {
        List<Integer> out = new ArrayList<>();
        if (root != null) visit(root, out);
        return out;
    }

    private void visit(Node node, List<Integer> out) {
        out.add(node.val);
        for (Node child : node.children) visit(child, out);
    }
}
''',
trace=r'''
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), O = [], S = [], D = {}; const V = h => [A.graph('tree', N, E, { hl: { ...D, ...h } }), A.stack('open calls', S), A.arr('output', O, { noIdx: true })]; A.step('Call for the root.', V({})); const f = x => { S.push(x); O.push(x); const K = E.filter(e => e[0] === x).map(e => e[1]); A.step(K.length ? `Write ${x}, then visit ${K.join(', ')}.` : `Write ${x}, it has no children.`, V({ [x]: 'cur' })); D[x] = 'ok'; K.forEach(f); S.pop(); }; f(1); A.step('Done.', A.arr('Result', O));
}
A.scenario('Three children', '1 → (3 → 5, 6), 2, 4', () => run([[1, 3], [1, 2], [1, 4], [3, 5], [3, 6]], [[160, 30], [160, 100], [70, 100], [250, 100], [30, 170], [110, 170]]));
''',
)], },
559: {"after": [dict(
name="Level by level",
idea="Count how often the search goes one level down.",
approach=r'''
**Breadth-first search.** The queue contains exactly one level at the beginning of each round. This avoids deep recursion for long chains.

* Time: **O(n)** — every node enters the queue once.
* Space: **O(w)** — the widest level; up to `n`.
''',
tc="n", sc="n",
java=r'''
public class NaryMaxDepth {

    public static final class Node {
        public int val;
        public List<Node> children;

        public Node(int val, Node... children) {
            this.val = val;
            this.children = new ArrayList<>(List.of(children));
        }
    }

    public int maxDepth(Node root) {
        if (root == null) return 0;
        Deque<Node> queue = new ArrayDeque<>(List.of(root));
        int depth = 0;
        while (!queue.isEmpty()) {
            depth++;
            for (int i = queue.size(); i > 0; i--) queue.addAll(queue.poll().children);
        }
        return depth;
    }
}
''',
trace=r'''
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })); let Q = [1], d = 0; const D = {}; A.step('The queue contains the root.', A.graph('tree', N, E), A.arr('queue', Q, { noIdx: true })); while (Q.length) { d++; const L = Q; Q = L.flatMap(x => E.filter(e => e[0] === x).map(e => e[1])); A.step(`Level ${d}: ${L.join(', ')}. ${Q.length ? `The next level has ${Q.length} node${Q.length > 1 ? 's' : ''}` : 'No further level'}.`, A.graph('tree', N, E, { hl: { ...D, ...Object.fromEntries(L.map(x => [x, 'cur'])) } }), A.arr('queue', Q, { noIdx: true }), A.vars({ depth: d })); L.forEach(x => (D[x] = 'ok')); } A.step(`${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Three levels', '1 → (3 → 5, 6), 2, 4', () => run([[1, 3], [1, 2], [1, 4], [3, 5], [3, 6]], [[160, 30], [160, 100], [70, 100], [250, 100], [30, 170], [110, 170]]));
A.scenario('Chain', '1 → 2 → 3 → 4', () => run([[1, 2], [2, 3], [3, 4]], [[50, 100], [130, 100], [210, 100], [290, 100]]));
''',
)], },
712: {"variants": [dict(
name="Keep the most valuable common part",
idea="Maximise what stays instead of minimising what goes.",
approach=r'''
**Change the question.** The letters that stay form a common subsequence. It stays in both texts, so the cost is the sum of all letters minus twice the value of this subsequence. `keep[i][j]` is its best value for the first `i` and `j` letters.

* Time: **O(m · n)** — one step per pair.
* Space: **O(m · n)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class MinimumDeleteSum {

    public int minimumDeleteSum(String s1, String s2) {
        int m = s1.length(), n = s2.length();
        int[][] keep = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                keep[i][j] = Math.max(keep[i - 1][j], keep[i][j - 1]);
                if (s1.charAt(i - 1) == s2.charAt(j - 1))
                    keep[i][j] = Math.max(keep[i][j], keep[i - 1][j - 1] + s1.charAt(i - 1));
            }
        }
        return s1.chars().sum() + s2.chars().sum() - 2 * keep[m][n];
    }
}
''',
trace=r'''
function run(a, b) {
  const v = c => c.charCodeAt(0), K = Array.from({ length: a.length + 1 }, () => Array(b.length + 1).fill('')); K[0].fill(0); K.forEach(r => (r[0] = 0)); A.step('An empty text has nothing in common.', A.chars('s1', a), A.chars('s2', b), A.grid('keep', K)); for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) { const e = a[i - 1] === b[j - 1], m = Math.max(K[i - 1][j], K[i][j - 1]), d = K[i - 1][j - 1] + v(a[i - 1]); K[i][j] = e ? Math.max(m, d) : m; A.step(e ? `Both have ${a[i - 1]} (${v(a[i - 1])}): ${K[i - 1][j - 1]} + ${v(a[i - 1])} = ${d}.` : `${a[i - 1]} and ${b[j - 1]} are different: take over ${m}.`, A.chars('s1', a, { hl: { [i - 1]: 'cur' } }), A.chars('s2', b, { hl: { [j - 1]: 'cur' } }), A.grid('keep', K, { hl: { ...(e ? { [`${i - 1},${j - 1}`]: 'sel' } : { [`${i - 1},${j}`]: 'sel', [`${i},${j - 1}`]: 'sel' }), [`${i},${j}`]: 'ok' } })); } const s = [...a + b].reduce((x, c) => x + v(c), 0), k = K[a.length][b.length]; A.step(`All letters: ${s}. ${s} - 2 · ${k} = ${s - 2 * k}.`, A.text('Result', s - 2 * k, 'ok'));
}
A.scenario('Three letters each', '"sea" and "eat"', () => run('sea', 'eat'));
A.scenario('Different lengths', '"ab" and "bab"', () => run('ab', 'bab'));
''',
)], },
1305: {"variants": [dict(
name="Collect and sort",
idea="Put all values into one list and let the library sort it.",
approach=r'''
**Without the tree order.** The traversal order does not matter, because everything is sorted afterwards. This also works for trees that are no search trees.

* Time: **O(n log n)** — for `n` nodes in both trees together.
* Space: **O(n)** — the list.
''',
tc="nlogn", sc="n",
java=r'''
public class AllElementsTwoBST {

    public List<Integer> getAllElements(TreeNode root1, TreeNode root2) {
        List<Integer> all = new ArrayList<>();
        collect(root1, all);
        collect(root2, all);
        Collections.sort(all);
        return all;
    }

    private void collect(TreeNode node, List<Integer> all) {
        if (node == null) return;
        all.add(node.val);
        collect(node.left, all);
        collect(node.right, all);
    }
}
''',
trace=r'''
function run(p, q) {
  const P = A.mkTree(p), Q = A.mkTree(q), L = []; const V = h => [A.tree('root1', P, { hl: h }), A.tree('root2', Q, { hl: h }), A.arr('all', L, { noIdx: true })]; A.step('Collect the values of both trees.', V({})); const f = x => { if (!x) return; L.push(x.val); A.step(`Add ${x.val}.`, V({ [x.id]: 'cur' })); f(x.left); f(x.right); }; f(P); f(Q); L.sort((a, b) => a - b); A.step('Sort the list.', A.arr('Result', L));
}
A.scenario('Three nodes each', '[2,1,4] and [1,0,3]', () => run([2, 1, 4], [1, 0, 3]));
A.scenario('Two nodes each', '[1,null,8] and [8,1]', () => run([1, null, 8], [8, 1]));
''',
)], },
1491: {"variants": [dict(
name="Sort first",
idea="After sorting, skip the first and the last salary.",
approach=r'''
**Sorting.** The smallest and the largest value stand at the ends. The complete order is more than needed.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
''',
tc="nlogn", sc="1",
java=r'''
public class AverageSalary {

    public double average(int[] salary) {
        Arrays.sort(salary);
        double sum = 0;
        for (int i = 1; i < salary.length - 1; i++) sum += salary[i];
        return sum / (salary.length - 2);
    }
}
''',
trace=r'''
function run(a) {
  A.step('The salaries.', A.arr('salary', a)); a = a.slice().sort((x, y) => x - y); const n = a.length, H = { 0: 'bad', [n - 1]: 'bad' }; A.step('Sort them. The two ends do not count.', A.arr('salary', a, { hl: H })); let s = 0; for (let i = 1; i < n - 1; i++) { s += a[i]; A.step(`Add ${a[i]}.`, A.arr('salary', a, { hl: { ...H, [i]: 'cur' } }), A.vars({ sum: s })); } A.step(`${s} / ${n - 2} = ${s / (n - 2)}.`, A.text('Result', s / (n - 2), 'ok'));
}
A.scenario('Four salaries', '[4000,3000,1000,2000]', () => run([4000, 3000, 1000, 2000]));
A.scenario('Three salaries', '[1000,2000,3000]', () => run([1000, 2000, 3000]));
''',
)], },
1372: {"variants": [dict(
name="Walk from every node",
idea="Begin a zigzag at each node in both directions.",
approach=r'''
**Brute force.** From a start and a first direction, the way is fixed: change the side after every step. Long ways are walked again from each of their nodes.

* Time: **O(n · h)** — two ways per node; O(n²) for one long zigzag.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n2", sc="n",
java=r'''
public class LongestZigZag {

    public int longestZigZag(TreeNode root) {
        if (root == null) return 0;
        int here = Math.max(walk(root, true), walk(root, false));
        return Math.max(here, Math.max(longestZigZag(root.left), longestZigZag(root.right)));
    }

    private int walk(TreeNode node, boolean left) {
        int steps = -1;
        for (; node != null; left = !left, steps++) node = left ? node.left : node.right;
        return steps;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let b = 0; A.step('Try both first directions at each node.', A.tree('tree', R)); const f = x => { if (!x) return; for (const s of ['left', 'right']) { const P = []; let y = x[s], l = s === 'left'; while (y) { P.push(y); l = !l; y = l ? y.left : y.right; } if (!P.length) continue; const n = P.length > b; b = Math.max(b, P.length); A.step(`Begin to the ${s}: ${P.length} step${P.length > 1 ? 's' : ''}${n ? ', a new maximum' : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(p => [p.id, n ? 'ok' : 'sel'])), [x.id]: 'cur' } }), A.vars({ best: b })); } f(x.left); f(x.right); }; f(R); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four steps', '[1,2,3,null,4,null,null,5,6,null,7]', () => run([1, 2, 3, null, 4, null, null, 5, 6, null, 7]));
''',
)], },
376: {"variants": [dict(
name="Best subsequence ending here",
idea="Store for each number the longest one that ends with a rise and with a fall.",
approach=r'''
**DP over pairs.** A rise to `nums[i]` continues a subsequence that ended with a fall at a smaller number, and the other way around. All numbers before are tested, although only the neighbour matters.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — two lengths per number.
''',
tc="n2", sc="n",
java=r'''
public class WiggleSubsequence {

    public int wiggleMaxLength(int[] nums) {
        int n = nums.length, best = 1;
        int[] up = new int[n], down = new int[n];
        for (int i = 0; i < n; i++) {
            up[i] = down[i] = 1;
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) up[i] = Math.max(up[i], down[j] + 1);
                if (nums[j] > nums[i]) down[i] = Math.max(down[i], up[j] + 1);
            }
            best = Math.max(best, Math.max(up[i], down[i]));
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const U = [], D = []; A.step('Compute both lengths for each number.', A.arr('nums', a)); a.forEach((x, i) => { U[i] = D[i] = 1; let p = -1, q = -1; for (let j = 0; j < i; j++) { if (a[j] < x && D[j] + 1 > U[i]) { U[i] = D[j] + 1; p = j; } if (a[j] > x && U[j] + 1 > D[i]) { D[i] = U[j] + 1; q = j; } } A.step(`${x}: ${p < 0 ? 'no rise' : `rise from ${a[p]}, length ${U[i]}`}; ${q < 0 ? 'no fall' : `fall from ${a[q]}, length ${D[i]}`}.`, A.arr('nums', a, { hl: { ...(p < 0 ? {} : { [p]: 'ok' }), ...(q < 0 ? {} : { [q]: 'bad' }), [i]: 'cur' } }), A.arr('up', U, { hl: { [i]: 'ok' } }), A.arr('down', D, { hl: { [i]: 'ok' } })); }); const r = Math.max(...U, ...D); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Every number is used', '[1,7,4,9,2,5]', () => run([1, 7, 4, 9, 2, 5]));
A.scenario('Longer rises', '[1,17,5,10,13,15,10,5,16,8]', () => run([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]));
''',
)], },
2108: {"variants": [dict(
name="Compare with the reversed word",
idea="Turn each word around and test whether it is the same.",
approach=r'''
**Library functions.** This is short, but always reverses the whole word, even if the first and the last letter are different already.

* Time: **O(L)** — for `L` letters in all words.
* Space: **O(w)** — a copy of the longest word with `w` letters.
''',
tc="n", sc="n",
java=r'''
public class FirstPalindrome {

    public String firstPalindrome(String[] words) {
        for (String word : words) if (new StringBuilder(word).reverse().toString().equals(word)) return word;
        return "";
    }
}
''',
trace=r'''
function run(W) {
  A.step('Test the words in order.', A.arr('words', W)); for (let i = 0; i < W.length; i++) { const r = [...W[i]].reverse().join(''), o = r === W[i]; A.step(o ? `${W[i]} is the same in reverse.` : `${W[i]} becomes ${r}.`, A.arr('words', W, { hl: { [i]: o ? 'ok' : 'bad' } }), A.chars('word', W[i]), A.chars('reversed', r)); if (o) { A.step(`"${r}".`, A.text('Result', `"${r}"`, 'ok')); return; } } A.step('No word is a palindrome.', A.text('Result', '""', 'bad'));
}
A.scenario('Third word', 'abc, car, ada, racecar, cool', () => run(['abc', 'car', 'ada', 'racecar', 'cool']));
A.scenario('No palindrome', 'def, ghi', () => run(['def', 'ghi']));
''',
)], },
}
