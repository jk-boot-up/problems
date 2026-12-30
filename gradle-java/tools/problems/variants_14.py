"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
93: {"variants": [dict(
name="Three nested loops",
idea="Choose the length of each of the first three parts; the fourth takes the rest.",
approach=r'''
**Brute force.** Each part has one to three digits, so there are only 27 combinations of lengths. Build the four parts for each one and test all of them.

* Time: **O(1)** — 27 combinations with at most 12 digits.
* Space: **O(1)** — four short parts, besides the result.
''',
tc="1", sc="1",
java=r'''
public class RestoreIPAddresses {

    public List<String> restoreIpAddresses(String s) {
        List<String> out = new ArrayList<>();
        int n = s.length();
        for (int a = 1; a <= 3; a++) {
            for (int b = a + 1; b <= a + 3; b++) {
                for (int c = b + 1; c <= b + 3 && c < n; c++) {
                    String[] parts = {s.substring(0, a), s.substring(a, b), s.substring(b, c), s.substring(c)};
                    if (Arrays.stream(parts).allMatch(this::valid)) out.add(String.join(".", parts));
                }
            }
        }
        return out;
    }

    private boolean valid(String part) {
        if (part.length() > 3 || part.length() > 1 && part.charAt(0) == '0') return false;
        return Integer.parseInt(part) <= 255;
    }
}
''',
trace=r'''
function run(s) {
  const O = [], n = s.length; A.step('Try all lengths for the first three parts.', A.chars('s', s)); let sk = 0; for (let a = 1; a <= 3; a++) for (let b = a + 1; b <= a + 3; b++) for (let c = b + 1; c <= b + 3 && c < n; c++) { const P = [s.slice(0, a), s.slice(a, b), s.slice(b, c), s.slice(c)]; if (P[3].length > 3) { sk++; continue; } const k = P.findIndex(p => (p.length > 1 && p[0] === '0') || +p > 255); if (k < 0) O.push(P.join('.')); A.step(k < 0 ? `${P.join('.')} is valid.` : `${P.join('.')}: ${P[k]} ${+P[k] > 255 ? 'is above 255' : 'has a leading zero'}.`, A.arr('parts', P, { hl: k < 0 ? { 0: 'ok', 1: 'ok', 2: 'ok', 3: 'ok' } : { [k]: 'bad' } }), A.arr('found', O, { noIdx: true })); } A.step(`${sk} more combination${sk === 1 ? '' : 's'} had too many digits for the last part.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Eleven digits', '25525511135', () => run('25525511135'));
A.scenario('Zeros', '101023', () => run('101023'));
''',
)], },
103: {"variants": [dict(
name="Normal levels, then reverse",
idea="Collect the levels from left to right and turn every second one around.",
approach=r'''
**Two steps.** A depth-first search puts each value into the list of its depth. Since left children are visited first, all lists are in normal order. Finally, reverse the lists with an odd depth.

* Time: **O(n)** — each value is stored once and moved at most once.
* Space: **O(n)** — recursion depth up to the height; the lists are the result.
''',
tc="n", sc="n",
java=r'''
public class ZigzagLevelOrder {

    public List<List<Integer>> zigzagLevelOrder(TreeNode root) {
        List<List<Integer>> levels = new ArrayList<>();
        collect(root, 0, levels);
        for (int depth = 1; depth < levels.size(); depth += 2) Collections.reverse(levels.get(depth));
        return levels;
    }

    private void collect(TreeNode node, int depth, List<List<Integer>> levels) {
        if (node == null) return;
        if (depth == levels.size()) levels.add(new ArrayList<>());
        levels.get(depth).add(node.val);
        collect(node.left, depth + 1, levels);
        collect(node.right, depth + 1, levels);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = []; const M = () => A.map('levels', Object.fromEntries(L.map((l, i) => [i, l.join(', ')]))); A.step('Collect the values by depth.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; (L[d] ??= []).push(x.val); A.step(`${x.val} belongs to level ${d}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), M()); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); for (let d = 1; d < L.length; d += 2) { L[d].reverse(); A.step(`Reverse level ${d}.`, M()); } A.step('Done.', A.arr('Result', L.map(l => `[${l}]`), { noIdx: true }));
}
A.scenario('Four levels', '[1,2,3,4,5,6,7,8]', () => run([1, 2, 3, 4, 5, 6, 7, 8]));
''',
)], },
74: {"variants": [dict(
name="Staircase from the corner",
idea="Begin at the upper right corner and go left or down.",
approach=r'''
**One row or column per step.** In the upper right corner, everything to the left is smaller and everything below is larger. If the value is too large, the column is excluded; if it is too small, the row is. This also works if only rows and columns are sorted, but it does not use the full order of this matrix.

* Time: **O(m + n)** — each step excludes a row or a column.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class Search2DMatrix {

    public boolean searchMatrix(int[][] matrix, int target) {
        int r = 0, c = matrix[0].length - 1;
        while (r < matrix.length && c >= 0) {
            if (matrix[r][c] == target) return true;
            if (matrix[r][c] > target) c--;
            else r++;
        }
        return false;
    }
}
''',
trace=r'''
function run(M, t) {
  let r = 0, c = M[0].length - 1; const X = {}; A.step(`Search ${t} from the upper right corner.`, A.grid('matrix', M)); while (r < M.length && c >= 0) { const v = M[r][c], k = `${r},${c}`; if (v === t) { A.step(`${v} found.`, A.grid('matrix', M, { hl: { ...X, [k]: 'ok' } })); A.step('Present.', A.text('Result', true, 'ok')); return; } A.step(v > t ? `${v} is too large: go left.` : `${v} is too small: go down.`, A.grid('matrix', M, { hl: { ...X, [k]: 'cur' } })); if (v > t) { M.forEach((_, i) => (X[`${i},${c}`] = 'bad')); c--; } else { M[0].forEach((_, j) => (X[`${r},${j}`] = 'bad')); r++; } } A.step('The matrix is left: absent.', A.grid('matrix', M, { hl: X }), A.text('Result', false, 'bad'));
}
const M = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]];
A.scenario('Present', 'target = 11', () => run(M, 11));
A.scenario('Absent', 'target = 13', () => run(M, 13));
''',
)], },
91: {"variants": [dict(
name="Recursion",
idea="Read one or two digits and decode the rest.",
approach=r'''
**Direct translation.** A zero cannot start a letter. Otherwise, take one digit, and also two digits if they are at most 26. The same rests are decoded again and again.

* Time: **O(2ⁿ)** — up to two calls per digit.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class DecodeWays {

    public int numDecodings(String s) {
        return count(s, 0);
    }

    private int count(String s, int i) {
        if (i == s.length()) return 1;
        if (s.charAt(i) == '0') return 0;
        int ways = count(s, i + 1);
        if (i + 1 < s.length() && Integer.parseInt(s.substring(i, i + 2)) <= 26) ways += count(s, i + 2);
        return ways;
    }
}
''',
trace=r'''
function run(s) {
  let n = 0; const P = []; const V = (i, l, c) => [A.chars('s', s, { hl: Object.fromEntries([...Array(l).keys()].map(k => [i + k, c])) }), A.arr('letters', P, { noIdx: true }), A.vars({ found: n })]; A.step('Begin at the first digit.', V(0, 0, '')); const f = i => { if (i === s.length) { n++; A.step(`All digits are used: ${P.join('')}.`, V(0, s.length, 'ok')); return 1; } if (s[i] === '0') { A.step('No letter begins with 0.', V(i, 1, 'bad')); return 0; } let w = 0; for (const l of [1, 2]) { const t = +s.slice(i, i + l); if (i + l > s.length) continue; if (t > 26) { A.step(`${t} is above 26.`, V(i, l, 'bad')); continue; } P.push(String.fromCharCode(64 + t)); A.step(`Read ${t} as ${P.at(-1)}.`, V(i, l, 'cur')); w += f(i + l); P.pop(); } return w; }; const r = f(0); A.step(`${r} way${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Three ways', '226', () => run('226'));
A.scenario('Zero inside', '2101', () => run('2101'));
''',
)], },
329: {"variants": [dict(
name="Search without memory",
idea="Follow all increasing paths from every cell.",
approach=r'''
**Plain depth-first search.** The path length from a cell is 1 plus the best of its larger neighbours. No visited marks are needed because values must rise. The length of a cell is computed again for each path that leads to it.

* Time: **O(m · n · 2^(m+n))** — the number of rising paths can grow exponentially.
* Space: **O(m · n)** — longest path as recursion depth.
''',
tc="exp", sc="n2",
java=r'''
public class LongestIncreasingPath {

    public int longestIncreasingPath(int[][] matrix) {
        int best = 0;
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++) best = Math.max(best, longest(matrix, r, c, Long.MIN_VALUE));
        return best;
    }

    private int longest(int[][] matrix, int r, int c, long previous) {
        if (r < 0 || c < 0 || r == matrix.length || c == matrix[0].length || matrix[r][c] <= previous) return 0;
        int value = matrix[r][c];
        int vertical = Math.max(longest(matrix, r - 1, c, value), longest(matrix, r + 1, c, value));
        int horizontal = Math.max(longest(matrix, r, c - 1, value), longest(matrix, r, c + 1, value));
        return 1 + Math.max(vertical, horizontal);
    }
}
''',
trace=r'''
function run(M) {
  let b = 0, w = 0; A.step('Try every cell as the start.', A.grid('matrix', M)); const f = (r, c) => { w++; let B = []; for (const [a, d] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (M[a]?.[d] > M[r][c]) { const p = f(a, d); if (p.length > B.length) B = p; } return [[r, c], ...B]; }; M.forEach((q, r) => q.forEach((x, c) => { const p = f(r, c), n = p.length > b; b = Math.max(b, p.length); A.step(`From ${x} at (${r}, ${c}): ${p.map(([i, j]) => M[i][j]).join(' → ')}, length ${p.length}${n ? ', a new maximum' : ''}.`, A.grid('matrix', M, { hl: { ...Object.fromEntries(p.map(k => [k.join(','), n ? 'ok' : 'sel'])), [`${r},${c}`]: 'cur' } }), A.vars({ best: b, 'cells visited': w })); })); A.step(`Longest path: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Path around the corner', '[[9,9,4],[6,6,8],[2,1,1]]', () => run([[9, 9, 4], [6, 6, 8], [2, 1, 1]]));
A.scenario('Diagonal is not allowed', '[[3,4,5],[3,2,6],[2,2,1]]', () => run([[3, 4, 5], [3, 2, 6], [2, 2, 1]]));
''',
)], },
1143: {"variants": [dict(
name="Recursion",
idea="Compare the last characters; if they differ, drop one of them.",
approach=r'''
**Direct translation.** Equal ends belong to the common subsequence. Otherwise, leave out the end of the first or of the second text and take the better result. The same pairs of prefixes are solved many times.

* Time: **O(2^(m+n))** — two calls per difference.
* Space: **O(m + n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class LongestCommonSubsequence {

    public int longestCommonSubsequence(String text1, String text2) {
        return longest(text1, text1.length(), text2, text2.length());
    }

    private int longest(String a, int i, String b, int j) {
        if (i == 0 || j == 0) return 0;
        if (a.charAt(i - 1) == b.charAt(j - 1)) return longest(a, i - 1, b, j - 1) + 1;
        return Math.max(longest(a, i - 1, b, j), longest(a, i, b, j - 1));
    }
}
''',
trace=r'''
function run(a, b) {
  let n = 0; const S = {}; A.step('Compare the ends of both texts.', A.chars('text1', a), A.chars('text2', b)); const f = (i, j) => { n++; const k = `${a.slice(0, i) || '""'} and ${b.slice(0, j) || '""'}`, V = c => [A.chars('text1', a, { range: i ? [0, i - 1] : [-1, -1], hl: { [i - 1]: c } }), A.chars('text2', b, { range: j ? [0, j - 1] : [-1, -1], hl: { [j - 1]: c } }), A.vars({ calls: n })]; const old = S[k]; S[k] = 1; if (!i || !j) { A.step(`${k}: 0.`, V('sel')); return 0; } const e = a[i - 1] === b[j - 1]; A.step(`${k}: ${e ? 'equal ends, count 1' : 'different ends, try both sides'}.${old ? ' This was already solved before.' : ''}`, V(e ? 'ok' : 'bad')); return e ? f(i - 1, j - 1) + 1 : Math.max(f(i - 1, j), f(i, j - 1)); }; const r = f(a.length, b.length); A.step(`Length ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two common letters', 'abcd and cbd', () => run('abcd', 'cbd'));
A.scenario('Nothing in common', 'abc and de', () => run('abc', 'de'));
''',
)], },
543: {"variants": [dict(
name="Heights for every node",
idea="For each node, measure the height of both sides from the beginning.",
approach=r'''
**Brute force.** The longest path through a node has as many edges as both subtree heights together. Test every node as the highest point. The heights of deep nodes are computed again for each ancestor.

* Time: **O(n · h)** — each node is visited once per ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth, `h` is the height.
''',
tc="n2", sc="n",
java=r'''
public class DiameterOfBinaryTree {

    public int diameterOfBinaryTree(TreeNode root) {
        if (root == null) return 0;
        int through = height(root.left) + height(root.right);
        return Math.max(through, Math.max(diameterOfBinaryTree(root.left), diameterOfBinaryTree(root.right)));
    }

    private int height(TreeNode node) {
        return node == null ? 0 : 1 + Math.max(height(node.left), height(node.right));
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let b = 0, w = 0; const h = x => { if (!x) return []; w++; const l = h(x.left), r = h(x.right); return [x.id, ...(l.length >= r.length ? l : r)]; }; A.step('Every node can be the highest point of the path.', A.tree('tree', R)); const f = x => { if (!x) return; const l = h(x.left), r = h(x.right), s = l.length + r.length, n = s > b; b = Math.max(b, s); A.step(`Node ${x.val}: heights ${l.length} and ${r.length}, path length ${s}${n ? ', a new maximum' : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries([...l, ...r].map(i => [i, n ? 'ok' : 'sel'])), [x.id]: 'cur' } }), A.vars({ best: b, 'nodes visited': w })); f(x.left); f(x.right); }; f(R); A.step(`Diameter ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Through the root', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('Not through the root', '[1,2,null,3,4,5,null,null,6]', () => run([1, 2, null, 3, 4, 5, null, null, 6]));
''',
)], },
43: {"variants": [dict(
name="Add shifted partial products",
idea="Multiply by one digit at a time and add the results as texts.",
approach=r'''
**As on paper, line by line.** For each digit of `num2`, multiply the result so far by 10 (append a zero) and add `num1` as often as the digit says. Only an addition of texts is needed. Each addition creates a new text.

* Time: **O(n · (m + n))** — at most nine additions per digit of `num2`.
* Space: **O(m + n)** — the current sum.
''',
tc="n2", sc="n",
java=r'''
public class MultiplyStrings {

    public String multiply(String num1, String num2) {
        if (num1.equals("0") || num2.equals("0")) return "0";
        String total = "";
        for (char digit : num2.toCharArray()) {
            total += "0";
            for (int times = digit - '0'; times > 0; times--) total = add(total, num1);
        }
        int start = 0;
        while (total.charAt(start) == '0') start++;
        return total.substring(start);
    }

    private String add(String a, String b) {
        StringBuilder sum = new StringBuilder();
        int carry = 0;
        for (int i = a.length() - 1, j = b.length() - 1; i >= 0 || j >= 0 || carry > 0; i--, j--) {
            if (i >= 0) carry += a.charAt(i) - '0';
            if (j >= 0) carry += b.charAt(j) - '0';
            sum.append(carry % 10);
            carry /= 10;
        }
        return sum.reverse().toString();
    }
}
''',
trace=r'''
function run(a, b) {
  let t = 0n; A.step('Go through the digits of num2 from the left.', A.chars('num1', a), A.chars('num2', b)); [...b].forEach((d, i) => { t *= 10n; A.step(`Append a zero: ${t}.`, A.chars('num2', b, { hl: { [i]: 'cur' } }), A.text('total', String(t))); for (let k = 1; k <= +d; k++) { t += BigInt(a); A.step(`Add ${a} (${k} of ${d}): ${t}.`, A.chars('num2', b, { hl: { [i]: 'ok' } }), A.text('total', String(t))); } }); A.step(`${a} · ${b} = ${t}.`, A.text('Result', String(t), 'ok'));
}
A.scenario('Two digits', '123 · 45', () => run('123', '45'));
A.scenario('Zero inside', '99 · 203', () => run('99', '203'));
''',
)], },
767: {"variants": [dict(
name="Heap of letters",
idea="Always take the most frequent letter that differs from the last one.",
approach=r'''
**Greedy.** The letter with the most remaining copies is the most urgent. After it was used, it waits for one round and returns to the heap afterwards. If the heap is empty while copies are still waiting, no order exists.

* Time: **O(n log 26)** — one heap operation per letter.
* Space: **O(1)** — at most 26 letters, besides the result.
''',
tc="nlogn", sc="1",
java=r'''
public class ReorganizeString {

    public String reorganizeString(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        PriorityQueue<Integer> heap = new PriorityQueue<>((a, b) -> Integer.compare(count[b], count[a]));
        for (int c = 0; c < 26; c++) if (count[c] > 0) heap.add(c);
        StringBuilder out = new StringBuilder();
        int waiting = -1;
        while (!heap.isEmpty()) {
            int c = heap.poll();
            out.append((char) ('a' + c));
            count[c]--;
            if (waiting >= 0) heap.add(waiting);
            waiting = count[c] > 0 ? c : -1;
        }
        return waiting >= 0 ? "" : out.toString();
    }
}
''',
trace=r'''
function run(s) {
  const C = {}; for (const c of s) C[c] = (C[c] || 0) + 1; let H = Object.keys(C).sort(), w = null, o = ''; const V = () => [A.arr('heap', H.slice().sort((a, b) => C[b] - C[a] || (a < b ? -1 : 1)).map(c => `${c}: ${C[c]}`), { noIdx: true }), A.vars({ waiting: w ? `${w}: ${C[w]}` : 'nobody' }), A.chars('result', o || ' ')]; A.step('Count the letters and put them into a heap.', A.chars('s', s), V()); while (H.length) { H.sort((a, b) => C[b] - C[a] || (a < b ? -1 : 1)); const c = H.shift(); o += c; C[c]--; const back = w; if (w) H.push(w); w = C[c] ? c : null; A.step(`Take ${c}${back ? `, ${back} returns to the heap` : ''}${w ? `, ${c} waits` : ''}.`, V()); } if (w) { A.step(`Only ${w} is left, but it was just used.`, V()); A.step('Impossible.', A.text('Result', '""', 'bad')); } else A.step('All letters are placed.', A.text('Result', o, 'ok'));
}
A.scenario('Possible', '"aaabbc"', () => run('aaabbc'));
A.scenario('Impossible', '"aaab"', () => run('aaab'));
''',
)], },
150: {"variants": [dict(
name="Replace step by step",
idea="Find the first operator, calculate, and replace three entries by the result.",
approach=r'''
**Simulation in a list.** The first operator always stands behind its two operands. The three entries become one. Moving the rest of the list costs time after each operation.

* Time: **O(n²)** — each replacement may move the rest of the list.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class EvaluateRPN {

    public int evalRPN(String[] tokens) {
        List<String> list = new ArrayList<>(Arrays.asList(tokens));
        int i = 0;
        while (list.size() > 1) {
            while (!"+-*/".contains(list.get(i))) i++;
            int a = Integer.parseInt(list.get(i - 2)), b = Integer.parseInt(list.get(i - 1));
            int value = switch (list.get(i)) {
                case "+" -> a + b;
                case "-" -> a - b;
                case "*" -> a * b;
                default -> a / b;
            };
            list.set(i - 2, String.valueOf(value));
            list.subList(i - 1, i + 1).clear();
            i--;
        }
        return Integer.parseInt(list.getFirst());
    }
}
''',
trace=r'''
function run(T) {
  T = T.slice(); A.step('Search the first operator.', A.arr('tokens', T)); while (T.length > 1) { const i = T.findIndex(t => '+-*/'.includes(t)), a = +T[i - 2], b = +T[i - 1], v = T[i] === '+' ? a + b : T[i] === '-' ? a - b : T[i] === '*' ? a * b : Math.trunc(a / b) || 0; A.step(`${a} ${T[i]} ${b} = ${v}.`, A.arr('tokens', T, { hl: { [i]: 'cur', [i - 1]: 'sel', [i - 2]: 'sel' } })); T.splice(i - 2, 3, String(v)); A.step('Replace the three entries.', A.arr('tokens', T, { hl: { [i - 2]: 'ok' } })); } A.step(`${T[0]}.`, A.text('Result', T[0], 'ok'));
}
A.scenario('Sum and product', '2 1 + 3 *', () => run(['2', '1', '+', '3', '*']));
A.scenario('Division truncates', '4 13 5 / +', () => run(['4', '13', '5', '/', '+']));
''',
)], },
51: {"variants": [dict(
name="Test all orders of columns",
idea="Each row gets a different column; test the diagonals at the end.",
approach=r'''
**Brute force over permutations.** Different columns are ensured from the start. Only complete boards are tested: two queens share a diagonal if their distance in rows equals their distance in columns. Most orders have a conflict in the first rows already, but this is noticed late.

* Time: **O(n! · n²)** — all orders, each with a comparison of all pairs.
* Space: **O(n)** — one order, besides the result.
''',
tc="exp", sc="n",
java=r'''
public class NQueens {

    public List<List<String>> solveNQueens(int n) {
        List<List<String>> out = new ArrayList<>();
        place(0, new int[n], new boolean[n], out);
        return out;
    }

    private void place(int row, int[] column, boolean[] used, List<List<String>> out) {
        int n = column.length;
        if (row == n) {
            if (peaceful(column)) out.add(board(column));
            return;
        }
        for (int c = 0; c < n; c++) {
            if (used[c]) continue;
            used[c] = true;
            column[row] = c;
            place(row + 1, column, used, out);
            used[c] = false;
        }
    }

    private boolean peaceful(int[] column) {
        for (int a = 0; a < column.length; a++)
            for (int b = a + 1; b < column.length; b++)
                if (b - a == Math.abs(column[a] - column[b])) return false;
        return true;
    }

    private List<String> board(int[] column) {
        List<String> rows = new ArrayList<>();
        for (int c : column) rows.add(".".repeat(c) + "Q" + ".".repeat(column.length - c - 1));
        return rows;
    }
}
''',
trace=r'''
function run(n) {
  let k = 0, t = 0; A.step('One queen per row, all in different columns.', A.vars({ n })); const f = p => { if (p.length === n) { t++; let x = null; for (let a = 0; a < n && !x; a++) for (let b = a + 1; b < n && !x; b++) if (b - a === Math.abs(p[a] - p[b])) x = [a, b]; if (!x) k++; const G = p.map(c => [...Array(n).keys()].map(j => (j === c ? 'Q' : '.'))); A.step(x ? `Columns ${p.join(', ')}: rows ${x[0]} and ${x[1]} share a diagonal.` : `Columns ${p.join(', ')}: a solution.`, A.grid('board', G, { hl: Object.fromEntries((x || [...p.keys()]).map(r => [`${r},${p[r]}`, x ? 'bad' : 'ok'])) }), A.vars({ tested: t, solutions: k })); return; } for (let c = 0; c < n; c++) if (!p.includes(c)) f([...p, c]); }; f([]); A.step(`${k} solutions in ${t} orders.`, A.text('Result', k, 'ok'));
}
A.scenario('Four queens', 'n = 4', () => run(4));
''',
)], },
695: {"variants": [dict(
name="Breadth-first search",
idea="Visit each island in rings with a queue and count its cells.",
approach=r'''
**Queue instead of recursion.** Each unvisited land cell starts a search. Cells are marked when they enter the queue, so none is counted twice. Large islands cannot overflow the call stack.

* Time: **O(m · n)** — each cell enters the queue at most once.
* Space: **O(m · n)** — marks and queue.
''',
tc="n2", sc="n",
java=r'''
public class MaxAreaOfIsland {

    public int maxAreaOfIsland(int[][] grid) {
        int m = grid.length, n = grid[0].length, best = 0;
        boolean[] seen = new boolean[m * n];
        for (int start = 0; start < m * n; start++) {
            if (grid[start / n][start % n] == 0 || seen[start]) continue;
            seen[start] = true;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            int area = 0;
            while (!queue.isEmpty()) {
                int cell = queue.poll();
                area++;
                for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                    int r = cell / n + d[0], c = cell % n + d[1];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r][c] == 0 || seen[r * n + c]) continue;
                    seen[r * n + c] = true;
                    queue.add(r * n + c);
                }
            }
            best = Math.max(best, area);
        }
        return best;
    }
}
''',
trace=r'''
function run(G) {
  const S = {}; let b = 0; A.step('Search an unvisited land cell.', A.grid('grid', G)); G.forEach((q, i) => q.forEach((x, j) => { if (!x || S[`${i},${j}`]) return; const Q = [[i, j]]; S[`${i},${j}`] = 'sel'; let a = 0; A.step(`A new island begins at (${i}, ${j}).`, A.grid('grid', G, { hl: { ...S, [`${i},${j}`]: 'cur' } }), A.vars({ area: a, best: b })); while (Q.length) { const [r, c] = Q.shift(); a++; for (const [u, v] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (G[u]?.[v] && !S[`${u},${v}`]) { S[`${u},${v}`] = 'sel'; Q.push([u, v]); } A.step(`Count (${r}, ${c}): area ${a}.`, A.grid('grid', G, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.arr('queue', Q.map(p => `(${p})`), { noIdx: true }), A.vars({ area: a, best: b })); } b = Math.max(b, a); })); A.step(`Largest area ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Several islands', '4 × 5 grid', () => run([[0, 0, 1, 0, 0], [0, 1, 1, 0, 1], [0, 0, 0, 1, 1], [1, 1, 0, 1, 1]]));
''',
)], },
678: {"variants": [dict(
name="All possible balances",
idea="Store every number of open brackets that is possible after each character.",
approach=r'''
**Set of states.** An opening bracket raises each possible balance by 1, a closing one lowers it, and a star allows both or no change. Negative balances are dropped. At the end, 0 must be possible.

* Time: **O(n²)** — up to `n` balances per character.
* Space: **O(n)** — the possible balances.
''',
tc="n2", sc="n",
java=r'''
public class ValidParenthesisString {

    public boolean checkValidString(String s) {
        int n = s.length();
        boolean[] possible = new boolean[n + 2];
        possible[0] = true;
        for (char c : s.toCharArray()) {
            boolean[] next = new boolean[n + 2];
            for (int open = 0; open <= n; open++) {
                if (!possible[open]) continue;
                if (c != ')') next[open + 1] = true;
                if (c != '(' && open > 0) next[open - 1] = true;
                if (c == '*') next[open] = true;
            }
            possible = next;
        }
        return possible[0];
    }
}
''',
trace=r'''
function run(s) {
  let P = new Set([0]); const V = i => [A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('possible balances', [...P].sort((a, b) => a - b), { noIdx: true })]; A.step('At the start, nothing is open.', V(-1)); [...s].forEach((c, i) => { const N = new Set(); for (const o of P) { if (c !== ')') N.add(o + 1); if (c !== '(' && o) N.add(o - 1); if (c === '*') N.add(o); } P = N; A.step(c === '(' ? 'Every balance grows by 1.' : c === ')' ? `Every balance shrinks by 1${P.size ? '' : ': nothing is left'}.` : 'A star: one more, one less, or unchanged.', V(i)); }); const o = P.has(0); A.step(o ? '0 is possible: valid.' : '0 is not possible: not valid.', V(-1), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Valid', '(*))', () => run('(*))'));
A.scenario('Not valid', '((*', () => run('((*'));
''',
)], },
435: {"variants": [dict(
name="Longest chain of intervals",
idea="Find how many intervals can stay, and remove the rest.",
approach=r'''
**DP over sorted starts.** `keep[i]` is the largest number of non-overlapping intervals that ends with interval `i`. It extends the best earlier interval that ends before `i` begins. This is the pattern of the longest increasing subsequence.

* Time: **O(n²)** — each pair is compared once.
* Space: **O(n)** — one number per interval.
''',
tc="n2", sc="n",
java=r'''
public class NonOverlappingIntervals {

    public int eraseOverlapIntervals(int[][] intervals) {
        int[][] sorted = intervals.clone();
        Arrays.sort(sorted, Comparator.comparingInt(x -> x[0]));
        int n = sorted.length, best = 0;
        int[] keep = new int[n];
        for (int i = 0; i < n; i++) {
            keep[i] = 1;
            for (int j = 0; j < i; j++) if (sorted[j][1] <= sorted[i][0]) keep[i] = Math.max(keep[i], keep[j] + 1);
            best = Math.max(best, keep[i]);
        }
        return n - best;
    }
}
''',
trace=r'''
function run(I) {
  I = I.slice().sort((a, b) => a[0] - b[0]); const n = I.length, K = new Array(n).fill(''), L = I.map(x => `${x[0]}–${x[1]}`); let b = 0; A.step('Sort by start.', A.arr('intervals', L)); for (let i = 0; i < n; i++) { let p = -1; const h = {}; for (let j = 0; j < i; j++) if (I[j][1] <= I[i][0]) { h[j] = 'sel'; if (p < 0 || K[j] > K[p]) p = j; } K[i] = p < 0 ? 1 : K[p] + 1; if (p >= 0) h[p] = 'ok'; b = Math.max(b, K[i]); A.step(p < 0 ? `${L[i]}: no earlier interval fits before it, chain 1.` : `${L[i]}: follows ${L[p]}, chain ${K[i]}.`, A.arr('intervals', L, { hl: { ...h, [i]: 'cur' } }), A.arr('keep', K, { hl: { [i]: 'cur' } })); } A.step(`${b} can stay, remove ${n - b}.`, A.text('Result', n - b, 'ok'));
}
A.scenario('One removal', '[[1,2],[2,3],[3,4],[1,3]]', () => run([[1, 2], [2, 3], [3, 4], [1, 3]]));
A.scenario('One long interval', '[[1,10],[2,3],[4,6],[5,8]]', () => run([[1, 10], [2, 3], [4, 6], [5, 8]]));
''',
)], },
8: {"after": [dict(
name="State machine",
idea="A small table says which state follows for each kind of character.",
approach=r'''
**Automaton.** The states are start, sign, number and end; the kinds of characters are space, sign, digit and other. The rules are data instead of nested conditions, so special cases such as `+-12` need no extra code. The value is kept as a `long` and limited after every digit.

* Time: **O(n)** — one table lookup per character.
* Space: **O(1)** — a fixed table.
''',
tc="n", sc="1",
java=r'''
public class StringToInteger {

    private static final int START = 0, SIGN = 1, NUMBER = 2, END = 3;
    private static final int[][] NEXT = {
            {START, SIGN, NUMBER, END},
            {END, END, NUMBER, END},
            {END, END, NUMBER, END}};

    public int myAtoi(String s) {
        int state = START, sign = 1;
        long value = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            int kind = c == ' ' ? 0 : c == '+' || c == '-' ? 1 : c >= '0' && c <= '9' ? 2 : 3;
            state = NEXT[state][kind];
            if (state == END) break;
            if (state == SIGN && c == '-') sign = -1;
            if (state == NUMBER) value = Math.min(10 * value + c - '0', sign > 0 ? Integer.MAX_VALUE : 1L + Integer.MAX_VALUE);
        }
        return (int) (sign * value);
    }
}
''',
trace=r'''
function run(s) {
  const N = [[0, 1, 2, 3], [3, 3, 2, 3], [3, 3, 2, 3]], W = ['start', 'sign', 'number', 'end'], K = ['space', 'sign', 'digit', 'other']; let t = 0, g = 1, v = 0; const T = [['state', ...K], ...N.map((r, i) => [W[i], ...r.map(x => W[x])])]; const V = (i, h) => [A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid('next state', T, { hl: h }), A.vars({ state: W[t], sign: g, value: v })]; A.step('Begin in the state start.', V(-1, {})); for (let i = 0; i < s.length; i++) { const c = s[i], k = c === ' ' ? 0 : '+-'.includes(c) ? 1 : c >= '0' && c <= '9' ? 2 : 3, o = t; t = N[t][k]; if (t === 1 && c === '-') g = -1; if (t === 2) v = Math.min(10 * v + +c, g > 0 ? 2147483647 : 2147483648); A.step(`${c === ' ' ? 'Space' : c}: from ${W[o]} to ${W[t]}.`, V(i, { [`${o + 1},${k + 1}`]: 'ok' })); if (t === 3) break; } A.step(`${g * v || 0}.`, A.text('Result', g * v || 0, 'ok'));
}
A.scenario('Spaces and sign', '"  -042"', () => run('  -042'));
A.scenario('Letters end the number', '"1337c0d3"', () => run('1337c0d3'));
A.scenario('Two signs', '"+-12"', () => run('+-12'));
''',
)], },
18: {"variants": [dict(
name="Four loops and a set",
idea="Test all groups of four numbers and remove duplicates.",
approach=r'''
**Brute force.** After sorting, equal groups look the same, so a set recognizes them. The sums need `long`, since four large numbers exceed the range of `int`.

* Time: **O(n⁴)** — all groups of four.
* Space: **O(n + r)** — sorted copy and `r` different results in the set.
''',
tc="exp", sc="n",
java=r'''
public class FourSum {

    public List<List<Integer>> fourSum(int[] nums, int target) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int n = a.length;
        MyHashSet<List<Integer>> seen = new MyHashSet<>();
        List<List<Integer>> out = new ArrayList<>();
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++)
                    for (int l = k + 1; l < n; l++) {
                        if ((long) a[i] + a[j] + a[k] + a[l] != target) continue;
                        List<Integer> four = List.of(a[i], a[j], a[k], a[l]);
                        if (seen.add(four)) out.add(four);
                    }
        return out;
    }
}
''',
trace=r'''
function run(a, t) {
  a = a.slice().sort((x, y) => x - y); const n = a.length, O = []; A.step(`Sort, then test all groups of four for the sum ${t}.`, A.arr('nums', a)); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) { const q = [a[i], a[j], a[k], a[l]], s = q.reduce((x, y) => x + y), o = s === t, d = o && O.includes(q.join(' ')); if (o && !d) O.push(q.join(' ')); A.step(`${q.join(', ')}: sum ${s}${d ? ', already known' : o ? ', a new result' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries([i, j, k, l].map(x => [x, d ? 'alt' : o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} result${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three results', '[1,0,-1,0,-2,2], sum 0', () => run([1, 0, -1, 0, -2, 2], 0));
A.scenario('Only equal numbers', '[2,2,2,2,2], sum 8', () => run([2, 2, 2, 2, 2], 8));
''',
)], },
179: {"variants": [dict(
name="Select the best number each time",
idea="Search the number that should come next and move it to the front.",
approach=r'''
**Selection sort.** `a` belongs before `b` if the text `a + b` is larger than `b + a`. In each round, go through the remaining numbers and keep the best one. The order rule is the same as with a library sort, only the sorting is slower.

* Time: **O(n² · L)** — `n` rounds, texts of length `L`.
* Space: **O(n · L)** — the numbers as texts.
''',
tc="n2", sc="n",
java=r'''
public class LargestNumber {

    public String largestNumber(int[] nums) {
        List<String> rest = new ArrayList<>();
        for (int x : nums) rest.add(String.valueOf(x));
        StringBuilder out = new StringBuilder();
        while (!rest.isEmpty()) {
            String best = rest.getFirst();
            for (String s : rest) if ((s + best).compareTo(best + s) > 0) best = s;
            rest.remove(best);
            out.append(best);
        }
        return out.charAt(0) == '0' ? "0" : out.toString();
    }
}
''',
trace=r'''
function run(a) {
  const R = a.map(String); let o = ''; A.step('Which number should be the first?', A.arr('rest', R)); while (R.length) { let b = R[0]; const C = []; for (const s of R) if (s + b > b + s) { C.push(`${s} before ${b}`); b = s; } A.step(`Best number: ${b}${C.length ? ` (${C.join(', ')})` : ''}.`, A.arr('rest', R, { hl: { [R.indexOf(b)]: 'ok' } }), A.text('result', o || '(empty)')); R.splice(R.indexOf(b), 1); o += b; A.step(`Append ${b}.`, A.arr('rest', R, { noIdx: true }), A.text('result', o)); } if (o[0] === '0') o = '0'; A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Five numbers', '[3,30,34,5,9]', () => run([3, 30, 34, 5, 9]));
A.scenario('Smaller number first', '[10,2]', () => run([10, 2]));
''',
)], },
863: {"variants": [dict(
name="Recursion with distances",
idea="Go down from the target, and from each ancestor to its other side.",
approach=r'''
**Without a parent map.** `search` returns the distance from a node to the target, or -1 if the target is not below it. At an ancestor with distance `d`, the nodes on the other side at depth `k - d - 1` belong to the result. The nodes below the target at depth `k` are found directly. The hits are sorted at the end so that the output has a fixed order.

* Time: **O(n)** — each node is visited at most twice, plus sorting the hits.
* Space: **O(n)** — recursion depth up to the height.
''',
tc="n", sc="n",
java=r'''
public class DistanceK {

    private List<Integer> found;

    public List<Integer> distanceK(TreeNode root, TreeNode target, int k) {
        found = new ArrayList<>();
        search(root, target, k);
        Collections.sort(found);
        return found;
    }

    private int search(TreeNode node, TreeNode target, int k) {
        if (node == null) return -1;
        if (node == target) {
            collect(node, k);
            return 0;
        }
        int left = search(node.left, target, k);
        int right = left >= 0 ? -1 : search(node.right, target, k);
        if (left < 0 && right < 0) return -1;
        int distance = Math.max(left, right) + 1;
        if (distance == k) found.add(node.val);
        else collect(left >= 0 ? node.right : node.left, k - distance - 1);
        return distance;
    }

    private void collect(TreeNode node, int depth) {
        if (node == null || depth < 0) return;
        if (depth == 0) found.add(node.val);
        collect(node.left, depth - 1);
        collect(node.right, depth - 1);
    }
}
''',
trace=r'''
function run(V, t, k) {
  const R = A.mkTree(V), F = [], H = {}; const T = (h, ...x) => [A.tree('tree', R, { hl: { ...H, ...h } }), A.arr('found', F, { noIdx: true }), ...x]; A.step(`Search the target ${t}.`, T({})); const c = (x, d) => { if (!x || d < 0) return []; if (!d) { F.push(x.val); H[x.id] = 'ok'; return [x.val]; } return [...c(x.left, d - 1), ...c(x.right, d - 1)]; }; const f = x => { if (!x) return -1; if (x.val === t) { H[x.id] = 'alt'; const g = c(x, k); if (!k) H[x.id] = 'ok'; A.step(`Target found. ${g.length ? `${k} below it: ${g.join(' and ')}` : `Nothing lies ${k} below it`}.`, T({})); return 0; } A.step(`${x.val} is not the target.`, T({ [x.id]: 'cur' })); const l = f(x.left), r = l >= 0 ? -1 : f(x.right); if (l < 0 && r < 0) return -1; const d = Math.max(l, r) + 1; if (d === k) { F.push(x.val); H[x.id] = 'ok'; A.step(`${x.val} has distance ${d}: a hit.`, T({})); } else { const g = c(l >= 0 ? x.right : x.left, k - d - 1); A.step(d > k ? `${x.val} has distance ${d}: too far away.` : `${x.val} has distance ${d}, go ${k - d} down on the other side: ${g.length ? g.join(' and ') : 'nothing'}.`, T({ [x.id]: 'cur' })); } return d; }; f(R); F.sort((a, b) => a - b); A.step('Sort the hits.', A.arr('Result', F, { noIdx: true }));
}
A.scenario('Hits above and below', 'target 5, k = 2', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 2));
A.scenario('Target is a leaf', 'target 7, k = 3', () => run([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 7, 3));
''',
)], },
135: {"variants": [dict(
name="Correct until nothing changes",
idea="Give everyone one candy and raise each child that has too few.",
approach=r'''
**Repeat the rules.** Go through the row; a child with a higher rating than a neighbour needs at least one candy more than this neighbour. Raise only as far as needed. A pass without a change ends the search. Long falling rows need many passes.

* Time: **O(n²)** — up to `n` passes.
* Space: **O(n)** — the candies.
''',
tc="n2", sc="n",
java=r'''
public class Candy {

    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] candies = new int[n];
        Arrays.fill(candies, 1);
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < n; i++) {
                int need = 1;
                if (i > 0 && ratings[i] > ratings[i - 1]) need = candies[i - 1] + 1;
                if (i + 1 < n && ratings[i] > ratings[i + 1]) need = Math.max(need, candies[i + 1] + 1);
                if (candies[i] < need) {
                    candies[i] = need;
                    changed = true;
                }
            }
        }
        return Arrays.stream(candies).sum();
    }
}
''',
trace=r'''
function run(R) {
  const n = R.length, C = R.map(() => 1); A.step('One candy for everyone.', A.arr('ratings', R), A.arr('candies', C)); for (let p = 1; ; p++) { let ch = false; for (let i = 0; i < n; i++) { let q = 1; if (i && R[i] > R[i - 1]) q = C[i - 1] + 1; if (i + 1 < n && R[i] > R[i + 1]) q = Math.max(q, C[i + 1] + 1); if (C[i] < q) { C[i] = q; ch = true; A.step(`Pass ${p}: child ${i} needs ${q}.`, A.arr('ratings', R, { hl: { [i]: 'cur' } }), A.arr('candies', C, { hl: { [i]: 'ok' } })); } } if (!ch) { A.step(`Pass ${p}: nothing changes.`, A.arr('ratings', R), A.arr('candies', C)); break; } } const s = C.reduce((a, b) => a + b); A.step(`${s} candies.`, A.text('Result', s, 'ok'));
}
A.scenario('Mountain', '[1,3,4,5,2]', () => run([1, 3, 4, 5, 2]));
A.scenario('Falling row', '[5,4,3,1]', () => run([5, 4, 3, 1]));
''',
)], },
6: {"variants": [dict(
name="Fill a real grid",
idea="Write the zigzag into a table and read it row by row.",
approach=r'''
**Draw the picture.** Go down one column, then diagonally up to the right, and again down. The table needs at most one column per character. Most of its cells stay empty, but all of them are read.

* Time: **O(n · r)** — all cells of the table; `r` is the number of rows.
* Space: **O(n · r)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class ZigzagConversion {

    public String convert(String s, int numRows) {
        if (numRows == 1) return s;
        char[][] grid = new char[numRows][s.length()];
        int r = 0, c = 0;
        boolean down = true;
        for (char letter : s.toCharArray()) {
            grid[r][c] = letter;
            if (r == numRows - 1) down = false;
            else if (r == 0) down = true;
            if (down) {
                r++;
            } else {
                r--;
                c++;
            }
        }
        StringBuilder out = new StringBuilder();
        for (char[] row : grid) for (char letter : row) if (letter != 0) out.append(letter);
        return out.toString();
    }
}
''',
trace=r'''
function run(s, n) {
  let r = 0, c = 0, d = true; const P = []; for (const _ of s) { P.push([r, c]); if (r === n - 1) d = false; else if (!r) d = true; if (d) r++; else { r--; c++; } } const w = Math.max(...P.map(p => p[1])) + 1, G = [...Array(n)].map(() => new Array(w).fill('')); A.step(`A table with ${n} rows.`, A.chars('s', s), A.grid('table', G)); [...s].forEach((x, i) => { const [a, b] = P[i]; G[a][b] = x; A.step(`Write ${x} in row ${a}, column ${b}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid('table', G, { hl: { [`${a},${b}`]: 'ok' } })); }); let o = ''; G.forEach((q, i) => { o += q.join(''); A.step(`Read row ${i}: ${q.join('')}.`, A.grid('table', G, { hl: Object.fromEntries(q.flatMap((x, j) => (x ? [[`${i},${j}`, 'cur']] : []))) }), A.text('text', o)); }); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Three rows', 'PAYPALISHI', () => run('PAYPALISHI', 3));
A.scenario('Four rows', 'PAYPALISH', () => run('PAYPALISH', 4));
''',
)], },
}
