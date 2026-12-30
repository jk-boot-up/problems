PROBLEMS = [
P(num=989, slug="add-to-array-form-of-integer", title="Add to Array-Form of Integer", diff="Easy", topic="Array", cls="AddToArrayForm",
idea="Add the whole number k at the last digit and carry the rest to the left.",
vname="The number is the carry",
variants=[dict(
name="Large integers",
idea="Convert to a BigInteger, add, and split it into digits.",
approach=r'''
**Library class.** Converting between decimal text and `BigInteger` is the expensive part.

* Time: **O(n²)** — conversion of a long number in both directions.
* Space: **O(n)** — text and number.
''',
tc="n2", sc="n",
java=r'''
public class AddToArrayForm {

    public List<Integer> addToArrayForm(int[] num, int k) {
        StringBuilder text = new StringBuilder();
        for (int d : num) text.append(d);
        String sum = new java.math.BigInteger(text.toString()).add(java.math.BigInteger.valueOf(k)).toString();
        List<Integer> out = new ArrayList<>();
        for (char c : sum.toCharArray()) out.add(c - '0');
        return out;
    }
}
''',
trace=r'''
function run(a, k) {
  const t = a.join(''), s = String(BigInt(t) + BigInt(k)); A.step('Join the digits to a text.', A.arr('num', a)); A.step(`"${t}" becomes a large integer.`, A.vars({ num: t })); A.step(`${t} + ${k} = ${s}.`, A.vars({ num: t, k, sum: s })); A.step('Split the sum into digits.', A.chars('sum', s)); A.step('Done.', A.arr('Result', [...s].map(Number)));
}
A.scenario('One digit more', 'k = 806', () => run([2, 1, 5], 806));
''',
)],
spec=r'''
`num` holds the digits of an integer from left to right. Return the digits of `num + k`.

**Example**
```
[1,2,0,0], k = 34 → [1,2,3,4]
[2,7,4], k = 181  → [4,5,5]
[2,1,5], k = 806  → [1,0,2,1]
```

**Constraints**
* up to `10^4` digits, `1 <= k <= 10^4`
''',
approach=r'''
**One variable.** `k` itself is used as the carry: add the current digit to `k`, write `k % 10` and keep `k / 10`. The loop ends when both the digits and the carry are used up. The digits come out from right to left, so reverse the list at the end.

* Time: **O(n + log k)** — one step per digit.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class AddToArrayForm {

    public List<Integer> addToArrayForm(int[] num, int k) {
        List<Integer> out = new ArrayList<>();
        for (int i = num.length - 1; i >= 0 || k > 0; i--) {
            if (i >= 0) k += num[i];
            out.add(k % 10);
            k /= 10;
        }
        Collections.reverse(out);
        return out;
    }
}
''',
test=r'''
class AddToArrayFormTest {

    private final AddToArrayForm solution = new AddToArrayForm();

    @Test
    void examples() {
        assertEquals(List.of(1, 2, 3, 4), solution.addToArrayForm(new int[]{1, 2, 0, 0}, 34));
        assertEquals(List.of(4, 5, 5), solution.addToArrayForm(new int[]{2, 7, 4}, 181));
        assertEquals(List.of(1, 0, 2, 1), solution.addToArrayForm(new int[]{2, 1, 5}, 806));
        assertEquals(List.of(1, 0, 0, 0, 0), solution.addToArrayForm(new int[]{0}, 10000));
    }
}
''',
trace=r'''
function run(a, k) {
  const O = []; A.step(`Add ${k} at the last digit.`, A.arr('num', a), A.vars({ k })); for (let i = a.length - 1; i >= 0 || k > 0; i--) { const s = k + (i >= 0 ? a[i] : 0); O.unshift(s % 10); A.step(i >= 0 ? `${a[i]} + ${k} = ${s}: write ${s % 10}, carry ${Math.floor(s / 10)}.` : `No digit left, only the carry ${k}: write ${s % 10}.`, A.arr('num', a, { hl: { [i]: 'cur' } }), A.arr('result', O, { noIdx: true, hl: { 0: 'ok' } }), A.vars({ k: Math.floor(s / 10) })); k = Math.floor(s / 10); } A.step(`${O.join('')}.`, A.arr('Result', O));
}
A.scenario('Same length', 'k = 34', () => run([1, 2, 0, 0], 34));
A.scenario('One digit more', 'k = 806', () => run([2, 1, 5], 806));
'''),

P(num=1408, slug="string-matching-in-an-array", title="String Matching in an Array", diff="Easy", topic="Trie", cls="WordsInWords",
idea="Every substring is the beginning of a suffix; count how many suffixes pass each node.",
vname="Trie of all suffixes",
variants=[dict(
name="Compare all pairs",
idea="Test for each word whether another one contains it.",
approach=r'''
**Brute force.** Stop at the first word that contains it.

* Time: **O(n² · L²)** — all pairs with a simple substring search.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class WordsInWords {

    public List<String> stringMatching(String[] words) {
        List<String> out = new ArrayList<>();
        for (String word : words) {
            for (String other : words) {
                if (word == other || !other.contains(word)) continue;
                out.add(word);
                break;
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(W) {
  const O = []; A.step('Compare each word with all others.', A.arr('words', W)); W.forEach((w, i) => { for (let j = 0; j < W.length; j++) { if (i === j) continue; const p = W[j].indexOf(w), o = p >= 0; A.step(`${w} in ${W[j]}: ${o ? 'yes' : 'no'}.`, A.arr('words', W, { hl: { [i]: 'cur', [j]: o ? 'ok' : 'bad' } }), A.chars('other', W[j], o ? { range: [p, p + w.length - 1], hl: Object.fromEntries([...w].map((_, k) => [p + k, 'ok'])) } : {}), A.arr('found', O, { noIdx: true })); if (o) { O.push(w); break; } } }); A.step(`${O.length} words.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two matches', '4 words', () => run(['mass', 'as', 'hero', 'superhero']));
''',
)],
spec=r'''
Return all strings in `words` that are a substring of another word, in any order. All words are different.

**Example**
```
["mass","as","hero","superhero"] → ["as","hero"]
["leetcode","et","code"]         → ["et","code"]
["blue","green","bu"]            → []
```

**Constraints**
* up to `100` words with up to `30` letters
''',
approach=r'''
**Suffix trie.** Insert every suffix of every word and count the visits per node. A word occurs in itself once, so if the node at its end has more than one visit, there is another occurrence. A word cannot occur twice in itself at full length, so this one lies in another word.

* Time: **O(n · L²)** — `L` is the length of a word; it has `L` suffixes.
* Space: **O(n · L²)** — the nodes.
''',
tc="n", sc="n",
java=r'''
public class WordsInWords {

    private static class Node {
        final Node[] next = new Node[26];
        int visits;
    }

    public List<String> stringMatching(String[] words) {
        Node root = new Node();
        for (String word : words) {
            for (int from = 0; from < word.length(); from++) {
                Node node = root;
                for (int i = from; i < word.length(); i++) {
                    int c = word.charAt(i) - 'a';
                    if (node.next[c] == null) node.next[c] = new Node();
                    node = node.next[c];
                    node.visits++;
                }
            }
        }
        List<String> out = new ArrayList<>();
        for (String word : words) {
            Node node = root;
            for (char c : word.toCharArray()) node = node.next[c - 'a'];
            if (node.visits > 1) out.add(word);
        }
        return out;
    }
}
''',
test=r'''
class WordsInWordsTest {

    private final WordsInWords solution = new WordsInWords();

    @Test
    void examples() {
        assertEquals(List.of("as", "hero"), solution.stringMatching(new String[]{"mass","as","hero","superhero"}));
        assertEquals(List.of("et", "code"), solution.stringMatching(new String[]{"leetcode","et","code"}));
        assertEquals(List.of(), solution.stringMatching(new String[]{"blue","green","bu"}));
    }
}
''',
trace=r'''
function run(W) {
  const C = {}, O = []; A.step('Insert all suffixes of all words. The table shows the visits of each path in the trie.', A.arr('words', W)); W.forEach((w, k) => { for (let f = 0; f < w.length; f++) for (let i = f + 1; i <= w.length; i++) { const s = w.slice(f, i); C[s] = (C[s] || 0) + 1; } const S = [...w].map((_, f) => w.slice(f)); A.step(`${w}: insert ${S.join(', ')}.`, A.arr('words', W, { hl: { [k]: 'cur' } }), A.map('visits of the words so far', Object.fromEntries(W.map(x => [x, C[x] || 0])), { hl: w }), A.vars({ nodes: Object.keys(C).length })); }); W.forEach((w, k) => { const o = C[w] > 1; if (o) O.push(w); A.step(`${w} was visited ${C[w]} time${C[w] > 1 ? 's' : ''}: ${o ? 'it is also in another word' : 'only by itself'}.`, A.arr('words', W, { hl: { [k]: o ? 'ok' : 'bad' } }), A.arr('found', O, { noIdx: true })); }); A.step(`${O.length} words.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two matches', '4 words', () => run(['mass', 'as', 'hero', 'superhero']));
A.scenario('No match', '3 words', () => run(['blue', 'green', 'bu']));
'''),

P(num=2503, slug="maximum-number-of-points-from-grid-queries", title="Maximum Number of Points From Grid Queries", diff="Hard", topic="Heap", cls="GridQueries",
idea="A larger query reaches everything that a smaller one does, so the search can simply go on.",
vname="Answer small queries first",
variants=[dict(
name="One search per query",
idea="Begin a new breadth-first search for each query.",
approach=r'''
**Brute force.** Every query visits the same small cells again.

* Time: **O(k · N)** — one search per query.
* Space: **O(N)** — marks and queue.
''',
tc="n2", sc="n",
java=r'''
public class GridQueries {

    public int[] maxPoints(int[][] grid, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < out.length; q++) out[q] = reach(grid, queries[q]);
        return out;
    }

    private int reach(int[][] grid, int limit) {
        int m = grid.length, n = grid[0].length, points = 0;
        if (grid[0][0] >= limit) return 0;
        boolean[][] seen = new boolean[m][n];
        seen[0][0] = true;
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0});
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            points++;
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c] || grid[r][c] >= limit) continue;
                seen[r][c] = true;
                queue.add(new int[]{r, c});
            }
        }
        return points;
    }
}
''',
trace=r'''
function run(G, Q) {
  const R = Q.map(() => ''); A.step('Search again from the start for each query.', A.grid('grid', G), A.arr('queries', Q)); Q.forEach((l, k) => { const S = {}; let q = G[0][0] < l ? [[0, 0]] : [], p = 0; if (q.length) S['0,0'] = 'ok'; while (q.length) { const N = []; for (const [r, c] of q) { p++; for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (G[a]?.[b] < l && !S[`${a},${b}`]) { S[`${a},${b}`] = 'ok'; N.push([a, b]); } } A.step(`Query ${l}: ${p} cell${p > 1 ? 's' : ''} so far.`, A.grid('grid', G, { hl: { ...S, ...Object.fromEntries(q.map(x => [x.join(), 'cur'])) } }), A.arr('answers', R)); q = N; } R[k] = p; A.step(`Query ${l}: ${p} point${p === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: S }), A.arr('answers', R, { hl: { [k]: 'ok' } })); }); A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Three queries', '3 × 3', () => run([[1, 2, 3], [2, 5, 7], [3, 5, 1]], [5, 6, 2]));
''',
)],
spec=r'''
For each query `q`, begin in the upper left cell. A cell can be entered only if its value is less than `q`; each new cell gives one point. Moves go in four directions. Return the largest number of points for each query.

**Example**
```
[[1,2,3],[2,5,7],[3,5,1]], [5,6,2] → [5,8,1]
[[5,2,1],[1,1,2]], [3]             → [0]
```

**Constraints**
* up to `10^5` cells and `10^4` queries
''',
approach=r'''
**Offline with a heap.** Sort the queries. The heap holds the border of the visited area, smallest value first. For each query, take cells from the heap as long as their value is less than `q` and add their neighbours. The count continues with the next query.

* Time: **O(N log N + k log k)** — `N` cells, `k` queries.
* Space: **O(N + k)** — heap, marks and the order of the queries.
''',
tc="nlogn", sc="n",
java=r'''
public class GridQueries {

    public int[] maxPoints(int[][] grid, int[] queries) {
        int m = grid.length, n = grid[0].length, points = 0;
        Integer[] order = new Integer[queries.length];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> queries[i]));
        int[] out = new int[queries.length];
        boolean[][] seen = new boolean[m][n];
        PriorityQueue<int[]> border = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        border.add(new int[]{grid[0][0], 0, 0});
        seen[0][0] = true;
        for (int q : order) {
            while (!border.isEmpty() && border.peek()[0] < queries[q]) {
                int[] cell = border.poll();
                points++;
                for (int d = 0; d < 4; d++) {
                    int r = cell[1] + (d - 1) % 2, c = cell[2] + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                    seen[r][c] = true;
                    border.add(new int[]{grid[r][c], r, c});
                }
            }
            out[q] = points;
        }
        return out;
    }
}
''',
test=r'''
class GridQueriesTest {

    private final GridQueries solution = new GridQueries();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 8, 1}, solution.maxPoints(new int[][]{{1, 2, 3}, {2, 5, 7}, {3, 5, 1}}, new int[]{5, 6, 2}));
        assertArrayEquals(new int[]{0}, solution.maxPoints(new int[][]{{5, 2, 1}, {1, 1, 2}}, new int[]{3}));
        assertArrayEquals(new int[]{4, 4, 1}, solution.maxPoints(new int[][]{{1, 2}, {3, 4}}, new int[]{9, 5, 2}));
    }
}
''',
trace=r'''
function run(G, Q) {
  const O = Q.map((_, i) => i).sort((a, b) => Q[a] - Q[b]), R = Q.map(() => ''), S = { '0,0': 1 }, D = {}; let B = [[G[0][0], 0, 0]], p = 0; const V = h => [A.grid('grid', G, { hl: { ...Object.fromEntries(B.map(b => [`${b[1]},${b[2]}`, 'alt'])), ...D, ...h } }), A.arr('border values', B.map(b => b[0]), { noIdx: true, hl: { 0: 'cur' } })]; A.step('Sort the queries. The border holds only the start.', A.arr('queries', Q), V({})); for (const q of O) { while (B.length && B[0][0] < Q[q]) { const [v, r, c] = B.shift(); p++; D[`${r},${c}`] = 'ok'; for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (G[a]?.[b] !== undefined && !S[`${a},${b}`]) { S[`${a},${b}`] = 1; B.push([G[a][b], a, b]); } B.sort((x, y) => x[0] - y[0]); A.step(`${v} is less than ${Q[q]}: enter this cell.`, V({ [`${r},${c}`]: 'cur' }), A.vars({ query: Q[q], points: p })); } R[q] = p; A.step(B.length ? `The smallest border value ${B[0][0]} is not less than ${Q[q]}: ${p} point${p === 1 ? '' : 's'}.` : `All cells are visited: ${p} points.`, V({}), A.arr('queries', Q, { hl: { [q]: 'cur' } }), A.arr('answers', R, { hl: { [q]: 'ok' } })); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Three queries', '3 × 3', () => run([[1, 2, 3], [2, 5, 7], [3, 5, 1]], [5, 6, 2]));
A.scenario('Start is blocked at first', '2 × 3', () => run([[4, 2, 1], [1, 1, 6]], [3, 7]));
'''),

P(num=1306, slug="jump-game-iii", title="Jump Game III", diff="Medium", topic="Graph BFS", cls="JumpGameThree",
idea="Each index is a node with at most two edges; search for a zero.",
vname="Breadth-first search",
variants=[dict(
name="Recursion with marks in the array",
idea="Follow both jumps and make visited values negative.",
approach=r'''
**Depth-first search.** The sign serves as the mark, so no second array is needed; the input is changed. A visited or outside index ends this way.

* Time: **O(n)** — each index at most once.
* Space: **O(n)** — recursion depth in the worst case.
''',
tc="n", sc="n",
java=r'''
public class JumpGameThree {

    public boolean canReach(int[] arr, int start) {
        if (start < 0 || start >= arr.length || arr[start] < 0) return false;
        if (arr[start] == 0) return true;
        int jump = arr[start];
        arr[start] = -jump;
        return canReach(arr, start + jump) || canReach(arr, start - jump);
    }
}
''',
trace=r'''
function run(a, s) {
  a = a.slice(); let d = 0; A.step(`Begin at index ${s}.`, A.arr('arr', a, { hl: { [s]: 'cur' } })); const f = i => { if (i < 0 || i >= a.length) { A.step(`Index ${i} is outside.`, A.arr('arr', a), A.vars({ depth: d })); return false; } if (a[i] < 0) { A.step(`Index ${i} was already visited.`, A.arr('arr', a, { hl: { [i]: 'bad' } }), A.vars({ depth: d })); return false; } if (!a[i]) { A.step(`Index ${i} holds 0.`, A.arr('arr', a, { hl: { [i]: 'ok' } }), A.vars({ depth: d })); return true; } const j = a[i]; a[i] = -j; A.step(`Mark index ${i}. Jump ${j} to the right or to the left.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.vars({ depth: d })); d++; const r = f(i + j) || f(i - j); d--; return r; }; const r = f(s); A.step(r ? 'A zero can be reached.' : 'No zero can be reached.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Reachable', 'start = 5', () => run([4, 2, 3, 0, 3, 1, 2], 5));
A.scenario('Going in circles', 'start = 2', () => run([3, 0, 2, 1, 2], 2));
''',
)],
spec=r'''
From index `i`, you can jump to `i + arr[i]` or `i - arr[i]` inside the array. Return whether an index with the value 0 can be reached from `start`.

**Example**
```
[4,2,3,0,3,1,2], start = 5 → true
[4,2,3,0,3,1,2], start = 0 → true
[3,0,2,1,2], start = 2     → false
```

**Constraints**
* up to `5 * 10^4` numbers
''',
approach=r'''
**Graph search.** Put the start into a queue. For each index taken out: a 0 ends the search; otherwise, add both targets if they are inside and new. Marks prevent endless loops.

* Time: **O(n)** — each index at most once.
* Space: **O(n)** — marks and queue.
''',
tc="n", sc="n",
java=r'''
public class JumpGameThree {

    public boolean canReach(int[] arr, int start) {
        boolean[] seen = new boolean[arr.length];
        Deque<Integer> queue = new ArrayDeque<>();
        queue.add(start);
        seen[start] = true;
        while (!queue.isEmpty()) {
            int i = queue.poll();
            if (arr[i] == 0) return true;
            for (int next : new int[]{i - arr[i], i + arr[i]}) {
                if (next < 0 || next >= arr.length || seen[next]) continue;
                seen[next] = true;
                queue.add(next);
            }
        }
        return false;
    }
}
''',
test=r'''
class JumpGameThreeTest {

    private final JumpGameThree solution = new JumpGameThree();

    @Test
    void examples() {
        assertTrue(solution.canReach(new int[]{4, 2, 3, 0, 3, 1, 2}, 5));
        assertTrue(solution.canReach(new int[]{4, 2, 3, 0, 3, 1, 2}, 0));
        assertFalse(solution.canReach(new int[]{3, 0, 2, 1, 2}, 2));
        assertTrue(solution.canReach(new int[]{0}, 0));
    }
}
''',
trace=r'''
function run(a, s) {
  const S = { [s]: 'sel' }, q = [s]; A.step(`Begin at index ${s}.`, A.arr('arr', a, { hl: { [s]: 'cur' } }), A.arr('queue', q, { noIdx: true })); while (q.length) { const i = q.shift(); if (!a[i]) { A.step(`Index ${i} holds 0: reached.`, A.arr('arr', a, { hl: { ...S, [i]: 'ok' } })); A.step('A zero can be reached.', A.text('Result', true, 'ok')); return; } const N = [i - a[i], i + a[i]].filter(x => x >= 0 && x < a.length), M = N.filter(x => !S[x]); M.forEach(x => { S[x] = 'sel'; }); q.push(...new Set(M)); A.step(`From ${i}, ${a[i]} step${a[i] > 1 ? 's' : ''}: ${N.length ? N.join(' or ') : 'no target inside'}${N.length && !M.length ? ', already known' : ''}.`, A.arr('arr', a, { hl: { ...S, ...Object.fromEntries(M.map(x => [x, 'alt'])), [i]: 'cur' } }), A.arr('queue', q, { noIdx: true })); } A.step('The queue is empty.', A.arr('arr', a, { hl: S })); A.step('No zero can be reached.', A.text('Result', false, 'bad'));
}
A.scenario('Reachable', 'start = 5', () => run([4, 2, 3, 0, 3, 1, 2], 5));
A.scenario('Going in circles', 'start = 2', () => run([3, 0, 2, 1, 2], 2));
'''),

P(num=3356, slug="zero-array-transformation-ii", title="Zero Array Transformation II", diff="Medium", topic="Prefix Sum", cls="ZeroArrayTwo",
idea="Go through the array once and take the next query only if the current number is not covered yet.",
vname="Use queries only on demand",
variants=[dict(
name="Binary search over k",
idea="More queries never hurt, so search the smallest k that is sufficient.",
approach=r'''
**Test with a difference array.** For a fixed `k`, add the first `k` ranges to a difference array and compare its running sum with each number.

* Time: **O((n + q) log q)** — one test per search step.
* Space: **O(n)** — the difference array.
''',
tc="nlogn", sc="n",
java=r'''
public class ZeroArrayTwo {

    public int minZeroArray(int[] nums, int[][] queries) {
        int lo = 0, hi = queries.length;
        if (!enough(nums, queries, hi)) return -1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (enough(nums, queries, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean enough(int[] nums, int[][] queries, int k) {
        long[] change = new long[nums.length + 1];
        for (int i = 0; i < k; i++) {
            change[queries[i][0]] += queries[i][2];
            change[queries[i][1] + 1] -= queries[i][2];
        }
        long active = 0;
        for (int i = 0; i < nums.length; i++) if ((active += change[i]) < nums[i]) return false;
        return true;
    }
}
''',
trace=r'''
function run(a, Q) {
  const L = Q.map(q => `${q[0]}–${q[1]}: ${q[2]}`), T = k => a.map((_, i) => Q.slice(0, k).filter(q => q[0] <= i && i <= q[1]).reduce((s, q) => s + q[2], 0)); const S = (k, t) => { const c = T(k), o = c.every((x, i) => x >= a[i]); A.step(`${t} ${k} quer${k === 1 ? 'y' : 'ies'}: ${o ? 'enough' : 'not enough'}.`, A.arr('queries', L, { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'cur'])) }), A.arr('nums', a), A.arr('possible reduction', c, { hl: Object.fromEntries(c.map((x, i) => [i, x >= a[i] ? 'ok' : 'bad'])) })); return o; }; A.step('Search the smallest sufficient number of queries.', A.arr('nums', a), A.arr('queries', L)); let l = 0, h = Q.length; if (!S(h, 'All')) { A.step('Even all queries do not help.', A.vars({ queries: h })); A.step('Not possible.', A.vars({ k: 'none' })); A.step('No answer.', A.text('Result', -1, 'bad')); return; } while (l < h) { const m = (l + h) >> 1; if (S(m, 'Test')) h = m; else l = m + 1; A.step(`The answer is between ${l} and ${h}.`, A.vars({ lo: l, hi: h })); } A.step(`${l} quer${l === 1 ? 'y is' : 'ies are'} enough.`, A.text('Result', l, 'ok'));
}
A.scenario('Two queries are enough', '3 numbers', () => run([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]));
A.scenario('Not possible', '4 numbers', () => run([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]));
''',
)],
spec=r'''
Query `[l, r, v]` allows each number in `l … r` to be reduced by at most `v`, chosen separately per index. Return the smallest `k` for which the first `k` queries can make all numbers 0, or `-1`.

**Example**
```
[2,0,2], [[0,2,1],[0,2,1],[1,1,3]] → 2
[4,3,2,1], [[1,3,2],[0,2,1]]       → -1
```

**Constraints**
* up to `10^5` numbers and queries
''',
approach=r'''
**Sweep with a difference array.** `active` is the total reduction at the current index. If it is less than the number, add the next query: ranges that ended before are ignored, ranges that already began count at once, and all others are noted in the difference array. The number of used queries only grows, and each one was really necessary.

* Time: **O(n + q)** — each index and query once.
* Space: **O(n)** — the difference array.
''',
tc="n", sc="n",
java=r'''
public class ZeroArrayTwo {

    public int minZeroArray(int[] nums, int[][] queries) {
        int n = nums.length, used = 0;
        long active = 0;
        long[] change = new long[n + 1];
        for (int i = 0; i < n; i++) {
            active += change[i];
            while (active < nums[i]) {
                if (used == queries.length) return -1;
                int[] q = queries[used++];
                if (q[1] < i) continue;
                if (q[0] <= i) active += q[2];
                else change[q[0]] += q[2];
                change[q[1] + 1] -= q[2];
            }
        }
        return used;
    }
}
''',
test=r'''
class ZeroArrayTwoTest {

    private final ZeroArrayTwo solution = new ZeroArrayTwo();

    @Test
    void examples() {
        assertEquals(2, solution.minZeroArray(new int[]{2, 0, 2}, new int[][]{{0, 2, 1}, {0, 2, 1}, {1, 1, 3}}));
        assertEquals(-1, solution.minZeroArray(new int[]{4, 3, 2, 1}, new int[][]{{1, 3, 2}, {0, 2, 1}}));
        assertEquals(0, solution.minZeroArray(new int[]{0, 0}, new int[][]{{0, 1, 1}}));
        assertEquals(3, solution.minZeroArray(new int[]{0, 8}, new int[][]{{0, 1, 4}, {0, 0, 5}, {1, 1, 4}}));
    }
}
''',
trace=r'''
function run(a, Q) {
  const n = a.length, D = new Array(n + 1).fill(0), L = Q.map(q => `${q[0]}–${q[1]}: ${q[2]}`); let c = 0, u = 0; const V = i => [A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('queries', L, { hl: Object.fromEntries([...Array(u).keys()].map(k => [k, 'ok'])) }), A.arr('change', D), A.vars({ active: c, used: u })]; A.step('No query is used yet.', V(-1)); for (let i = 0; i < n; i++) { c += D[i]; A.step(`Index ${i}: ${c} available, ${a[i]} needed.`, V(i)); while (c < a[i]) { if (u === Q.length) { A.step('No query is left.', V(i)); A.step('Not possible.', A.text('Result', -1, 'bad')); return; } const [l, r, v] = Q[u++]; let t; if (r < i) t = 'it ends before this index'; else { if (l <= i) { c += v; t = `${v} more at once`; } else { D[l] += v; t = `it begins only at ${l}`; } D[r + 1] -= v; } A.step(`Use query ${u - 1}: ${t}.`, V(i)); } } A.step(`${u} quer${u === 1 ? 'y is' : 'ies are'} enough.`, A.text('Result', u, 'ok'));
}
A.scenario('Two queries are enough', '3 numbers', () => run([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]));
A.scenario('Not possible', '4 numbers', () => run([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]));
'''),

P(num=2011, slug="final-value-of-variable-after-performing-operations", title="Final Value of Variable After Performing Operations", diff="Easy", topic="Simulation", cls="VariableOperations",
idea="The character at index 1 is the sign in every operation.",
vname="Look at the middle character",
variants=[dict(
name="Compare the texts",
idea="Handle the four operations with a switch.",
approach=r'''
**Direct translation.** Easy to extend by further operations.

* Time: **O(n)** — one comparison of short texts per operation.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class VariableOperations {

    public int finalValueAfterOperations(String[] operations) {
        int x = 0;
        for (String operation : operations) {
            switch (operation) {
                case "++X", "X++" -> x++;
                case "--X", "X--" -> x--;
                default -> throw new IllegalArgumentException(operation);
            }
        }
        return x;
    }
}
''',
trace=r'''
function run(O) {
  let x = 0; A.step('Carry out one operation after the other.', A.arr('operations', O), A.vars({ X: x })); O.forEach((o, i) => { const u = o.includes('+'); x += u ? 1 : -1; A.step(`${o} ${u ? 'increases' : 'decreases'} X to ${x}.`, A.arr('operations', O, { hl: { [i]: u ? 'ok' : 'bad' } }), A.vars({ X: x })); }); A.step(`X is ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up and down', '4 operations', () => run(['X++', '++X', '--X', 'X--']));
''',
)],
spec=r'''
The operations `++X` and `X++` increase X by 1, `--X` and `X--` decrease it by 1. X begins with 0. Return the final value.

**Example**
```
["--X","X++","X++"]       → 1
["X++","++X","--X","X--"] → 0
```

**Constraints**
* up to `100` operations
''',
approach=r'''
**Common position.** In all four texts, the middle character is `+` or `-`. The ASCII codes are 43 and 45, so `44 - code` is directly +1 or -1.

* Time: **O(n)** — one character per operation.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class VariableOperations {

    public int finalValueAfterOperations(String[] operations) {
        int x = 0;
        for (String operation : operations) x += 44 - operation.charAt(1);
        return x;
    }
}
''',
test=r'''
class VariableOperationsTest {

    private final VariableOperations solution = new VariableOperations();

    @Test
    void examples() {
        assertEquals(1, solution.finalValueAfterOperations(new String[]{"--X","X++","X++"}));
        assertEquals(3, solution.finalValueAfterOperations(new String[]{"++X","++X","X++"}));
        assertEquals(0, solution.finalValueAfterOperations(new String[]{"X++","++X","--X","X--"}));
    }
}
''',
trace=r'''
function run(O) {
  let x = 0; A.step('The middle character decides.', A.arr('operations', O), A.vars({ X: x })); O.forEach((o, i) => { const c = o.charCodeAt(1); x += 44 - c; A.step(`${o}: 44 − ${c} = ${44 - c}.`, A.arr('operations', O, { hl: { [i]: 'cur' } }), A.chars('operation', o, { hl: { 1: c === 43 ? 'ok' : 'bad' } }), A.vars({ X: x })); }); A.step(`X is ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up and down', '4 operations', () => run(['X++', '++X', '--X', 'X--']));
A.scenario('Mostly up', '3 operations', () => run(['--X', 'X++', 'X++']));
'''),

P(num=1446, slug="consecutive-characters", title="Consecutive Characters", diff="Easy", topic="String", cls="PowerOfString",
idea="Count equal neighbours and start again at each change.",
vname="Length of the current run",
variants=[dict(
name="Extend from each index",
idea="Go to the right from every start as long as the letters are equal.",
approach=r'''
**Brute force.** Every index is the start of a run once.

* Time: **O(n²)** — if all letters are equal.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class PowerOfString {

    public int maxPower(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int j = i;
            while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;
            best = Math.max(best, j - i);
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  let b = 0, w = 0; A.step('Extend from every start.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { let j = i; while (s[j] === s[i]) { j++; w++; } b = Math.max(b, j - i); A.step(`Start ${i}: ${j - i} equal letter${j - i > 1 ? 's' : ''}.`, A.chars('s', s, { range: [i, j - 1], hl: { [i]: 'cur' } }), A.vars({ best: b, comparisons: w })); } A.step(`Longest run: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Runs of different length', '"abbcccdd"', () => run('abbcccdd'));
''',
)],
spec=r'''
Return the length of the longest substring that consists of only one letter.

**Example**
```
"leetcode"           → 2
"abbcccddddeeeeedcba" → 5
```

**Constraints**
* `1 <= s.length <= 500`
''',
approach=r'''
**One counter.** If the letter equals the one before, the run grows by one; otherwise, a new run of length 1 begins. Keep the maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PowerOfString {

    public int maxPower(String s) {
        int best = 1, run = 1;
        for (int i = 1; i < s.length(); i++) {
            run = s.charAt(i) == s.charAt(i - 1) ? run + 1 : 1;
            best = Math.max(best, run);
        }
        return best;
    }
}
''',
test=r'''
class PowerOfStringTest {

    private final PowerOfString solution = new PowerOfString();

    @Test
    void examples() {
        assertEquals(2, solution.maxPower("leetcode"));
        assertEquals(5, solution.maxPower("abbcccddddeeeeedcba"));
        assertEquals(1, solution.maxPower("j"));
    }
}
''',
trace=r'''
function run(s) {
  let b = 1, r = 1; A.step('The first letter is a run of length 1.', A.chars('s', s, { hl: { 0: 'cur' } }), A.vars({ run: r, best: b })); for (let i = 1; i < s.length; i++) { const e = s[i] === s[i - 1]; r = e ? r + 1 : 1; b = Math.max(b, r); A.step(e ? `${s[i]} again: length ${r}.` : `${s[i]} begins a new run.`, A.chars('s', s, { range: [i - r + 1, i], hl: { [i]: r === b && e ? 'ok' : 'cur' } }), A.vars({ run: r, best: b })); } A.step(`Longest run: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Runs of different length', '"abbcccdd"', () => run('abbcccdd'));
A.scenario('Short runs', '"leetcode"', () => run('leetcode'));
'''),

P(num=3217, slug="delete-nodes-from-linked-list-present-in-array", title="Delete Nodes From Linked List Present in Array", diff="Medium", topic="Linked List", cls="DeleteNodesInArray",
idea="A set answers whether a value must go; a dummy node makes the head a normal case.",
vname="Set and dummy node", helpers=["ListNode"],
variants=[dict(
name="Search in the array",
idea="Look through nums for every node.",
approach=r'''
**Without extra memory.** The list is changed in the same way, but each question costs a complete search.

* Time: **O(n · m)** — one search per node.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class DeleteNodesInArray {

    public ListNode modifiedList(int[] nums, ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode node = dummy; node.next != null; ) {
            boolean found = false;
            for (int x : nums) found |= x == node.next.val;
            if (found) node.next = node.next.next;
            else node = node.next;
        }
        return dummy.next;
    }
}
''',
trace=r'''
function run(N, L) {
  const K = []; let w = 0; A.step('Search each value in the array.', A.list('list', L), A.arr('nums', N)); L.forEach((v, i) => { const j = N.indexOf(v); w += N.length; if (j < 0) K.push(v); A.step(j < 0 ? `${v} is not in the array and stays.` : `${v} is in the array: remove it.`, A.list('list', L, { hl: { [i]: j < 0 ? 'ok' : 'bad' } }), A.arr('nums', N, { hl: { [j]: 'bad' } }), A.list('kept', K), A.vars({ comparisons: w })); }); A.step(`${K.length} node${K.length === 1 ? '' : 's'} left.`, A.list('Result', K));
}
A.scenario('Head is removed', 'nums = [1,2,3]', () => run([1, 2, 3], [1, 2, 3, 4, 5]));
''',
)],
spec=r'''
Remove all nodes whose value occurs in `nums` from the linked list and return its head. At least one node remains.

**Example**
```
nums = [1,2,3], [1,2,3,4,5] → [4,5]
nums = [1], [1,2,1,2,1,2]   → [2,2,2]
```

**Constraints**
* up to `10^5` numbers and nodes
''',
approach=r'''
**Look ahead.** `node` is always the last node that stays. If the value behind it is in the set, skip that node by changing the link; otherwise, move on.

* Time: **O(n + m)** — `m` numbers for the set, `n` nodes.
* Space: **O(m)** — the set.
''',
tc="n", sc="n",
java=r'''
public class DeleteNodesInArray {

    public ListNode modifiedList(int[] nums, ListNode head) {
        MyHashSet<Integer> remove = new MyHashSet<>();
        for (int x : nums) remove.add(x);
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode node = dummy; node.next != null; ) {
            if (remove.contains(node.next.val)) node.next = node.next.next;
            else node = node.next;
        }
        return dummy.next;
    }
}
''',
test=r'''
class DeleteNodesInArrayTest {

    private final DeleteNodesInArray solution = new DeleteNodesInArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{4, 5}, ListNode.toArray(solution.modifiedList(new int[]{1, 2, 3}, ListNode.of(1, 2, 3, 4, 5))));
        assertArrayEquals(new int[]{2, 2, 2}, ListNode.toArray(solution.modifiedList(new int[]{1}, ListNode.of(1, 2, 1, 2, 1, 2))));
        assertArrayEquals(new int[]{1, 2, 3, 4}, ListNode.toArray(solution.modifiedList(new int[]{5}, ListNode.of(1, 2, 3, 4))));
    }
}
''',
trace=r'''
function run(N, L) {
  const S = new Set(N), K = [], X = {}; A.step('Put the values to remove into a set.', A.list('list', L), A.hashTable('remove', S)); L.forEach((v, i) => { const o = S.has(v); if (!o) K.push(v); X[i] = o ? 'bad' : 'ok'; A.step(o ? `${v} is in the set: skip this node.` : `${v} stays.`, A.list('list', L, { hl: { ...X, [i]: o ? 'bad' : 'cur' } }), A.hashTable('remove', S, { hl: v }), A.list('kept', K)); }); A.step(`${K.length} node${K.length === 1 ? '' : 's'} left.`, A.list('Result', K));
}
A.scenario('Head is removed', 'nums = [1,2,3]', () => run([1, 2, 3], [1, 2, 3, 4, 5]));
A.scenario('Every second node', 'nums = [1]', () => run([1], [1, 2, 1, 2, 1, 2]));
'''),

P(num=832, slug="flipping-an-image", title="Flipping an Image", diff="Easy", topic="Matrix", cls="FlipImage",
idea="Reversing a row and inverting it can be done in one step with two pointers.",
vname="Swap and invert together",
variants=[dict(
name="New matrix",
idea="Compute each cell of the result from the mirrored cell.",
approach=r'''
**Formula.** `out[r][c] = 1 - image[r][n - 1 - c]`. The input stays unchanged.

* Time: **O(n²)** — each cell once.
* Space: **O(n²)** — the new matrix.
''',
tc="n2", sc="n2",
java=r'''
public class FlipImage {

    public int[][] flipAndInvertImage(int[][] image) {
        int n = image.length;
        int[][] out = new int[n][n];
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) out[r][c] = 1 - image[r][n - 1 - c];
        return out;
    }
}
''',
trace=r'''
function run(M) {
  const n = M.length, O = M.map(r => r.map(() => '')); A.step('Read the mirrored cell and invert it.', A.grid('image', M)); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { O[r][c] = 1 - M[r][n - 1 - c]; A.step(`Row ${r}, column ${c}: 1 − ${M[r][n - 1 - c]} = ${O[r][c]}.`, A.grid('image', M, { hl: { [`${r},${n - 1 - c}`]: 'cur' } }), A.grid('out', O, { hl: { [`${r},${c}`]: 'ok' } })); } A.step('Done.', A.grid('Result', O));
}
A.scenario('Odd size', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 0, 0]]));
''',
)],
spec=r'''
Reverse each row of the binary matrix, then replace every 0 by 1 and every 1 by 0. Return the result.

**Example**
```
[[1,1,0],[1,0,1],[0,0,0]] → [[1,0,0],[0,1,0],[1,1,1]]
```

**Constraints**
* `1 <= n <= 20`
''',
approach=r'''
**Two pointers per row.** Take the values at both ends, write each one inverted to the other side and move inwards. `x ^ 1` inverts a bit. In the middle of an odd row, both pointers meet, and the value is simply inverted.

* Time: **O(n²)** — each cell once.
* Space: **O(1)** — in place.
''',
tc="n2", sc="1",
java=r'''
public class FlipImage {

    public int[][] flipAndInvertImage(int[][] image) {
        for (int[] row : image) {
            for (int l = 0, r = row.length - 1; l <= r; l++, r--) {
                int left = row[l];
                row[l] = row[r] ^ 1;
                row[r] = left ^ 1;
            }
        }
        return image;
    }
}
''',
test=r'''
class FlipImageTest {

    private final FlipImage solution = new FlipImage();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{1, 0, 0}, {0, 1, 0}, {1, 1, 1}}, solution.flipAndInvertImage(new int[][]{{1, 1, 0}, {1, 0, 1}, {0, 0, 0}}));
        assertArrayEquals(new int[][]{{1, 1, 0, 0}, {0, 1, 1, 0}, {0, 0, 0, 1}, {1, 0, 1, 0}}, solution.flipAndInvertImage(new int[][]{{1, 1, 0, 0}, {1, 0, 0, 1}, {0, 1, 1, 1}, {1, 0, 1, 0}}));
    }
}
''',
trace=r'''
function run(M) {
  M = M.map(r => r.slice()); const D = {}; A.step('Two pointers per row.', A.grid('image', M)); M.forEach((R, i) => { for (let l = 0, r = R.length - 1; l <= r; l++, r--) { const a = R[l], b = R[r]; R[l] = b ^ 1; R[r] = a ^ 1; A.step(l === r ? `The middle ${a} becomes ${a ^ 1}.` : `${a} and ${b}: swap and invert to ${b ^ 1} and ${a ^ 1}.`, A.grid('image', M, { hl: { ...D, [`${i},${l}`]: 'cur', [`${i},${r}`]: 'cur' } })); D[`${i},${l}`] = D[`${i},${r}`] = 'ok'; } }); A.step('Done.', A.grid('Result', M));
}
A.scenario('Odd size', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 0, 0]]));
A.scenario('Even size', '4 × 4', () => run([[1, 1, 0, 0], [1, 0, 0, 1], [0, 1, 1, 1], [1, 0, 1, 0]]));
'''),

P(num=1329, slug="sort-the-matrix-diagonally", title="Sort the Matrix Diagonally", diff="Medium", topic="Matrix", cls="DiagonalSort",
idea="All values are between 1 and 100, so each diagonal can be sorted by counting.",
vname="Counting sort per diagonal",
variants=[dict(
name="Collect all diagonals",
idea="Put the values into one heap per diagonal and take them out in order.",
approach=r'''
**Heaps by difference.** `row - column` is the same for all cells of a diagonal and serves as the number of its heap. The second pass takes the smallest value from the heap for each cell. This does not depend on the range of the values.

* Time: **O(m · n · log min(m, n))** — one insertion and one removal per cell.
* Space: **O(m · n)** — the heaps.
''',
tc="n2", sc="n2",
java=r'''
public class DiagonalSort {

    public int[][] diagonalSort(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        List<PriorityQueue<Integer>> heaps = new ArrayList<>();
        for (int d = 0; d < m + n; d++) heaps.add(new PriorityQueue<>());
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) heaps.get(r - c + n).add(mat[r][c]);
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) mat[r][c] = heaps.get(r - c + n).poll();
        return mat;
    }
}
''',
trace=r'''
function run(M) {
  M = M.map(r => r.slice()); const n = M[0].length, H = {}; const V = () => A.map('heaps by row − column', Object.fromEntries(Object.entries(H).sort((a, b) => a[0] - b[0]).map(([k, v]) => [k, v.join(' ') || '–']))); M.forEach((r, i) => r.forEach((x, j) => (H[i - j] ??= []).push(x))); Object.values(H).forEach(h => h.sort((a, b) => a - b)); A.step('One heap per diagonal.', A.grid('mat', M), A.grid('row − column', M.map((r, i) => r.map((_, j) => i - j)))); A.step('All values are in the heaps.', V()); const D = {}; M.forEach((r, i) => r.forEach((_, j) => { const x = H[i - j].shift(); M[i][j] = x; A.step(`Heap ${i - j} gives ${x}.`, A.grid('mat', M, { hl: { ...D, [`${i},${j}`]: 'cur' } }), V()); D[`${i},${j}`] = 'ok'; })); A.step('All diagonals are sorted.', A.grid('Result', M));
}
A.scenario('Wide matrix', '3 × 4', () => run([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]));
''',
)],
spec=r'''
Sort each diagonal of the matrix, from the upper left to the lower right, in ascending order. Return the matrix.

**Example**
```
[[3,3,1,1],[2,2,1,2],[1,1,1,2]] → [[1,1,1,1],[1,2,2,2],[1,2,3,3]]
```

**Constraints**
* up to `100 × 100` values from `1` to `100`
''',
approach=r'''
**One diagonal after the other.** Diagonals begin in the first row or the first column. Go down the diagonal and count the values, then go down again and write them in ascending order.

* Time: **O(m · n)** — two passes per diagonal, plus 100 counters each.
* Space: **O(1)** — 101 counters.
''',
tc="n2", sc="1",
java=r'''
public class DiagonalSort {

    public int[][] diagonalSort(int[][] mat) {
        for (int c = 0; c < mat[0].length; c++) sort(mat, 0, c);
        for (int r = 1; r < mat.length; r++) sort(mat, r, 0);
        return mat;
    }

    private void sort(int[][] mat, int row, int col) {
        int[] count = new int[101];
        int length = Math.min(mat.length - row, mat[0].length - col);
        for (int i = 0; i < length; i++) count[mat[row + i][col + i]]++;
        for (int i = 0, value = 0; i < length; i++) {
            while (count[value] == 0) value++;
            count[value]--;
            mat[row + i][col + i] = value;
        }
    }
}
''',
test=r'''
class DiagonalSortTest {

    private final DiagonalSort solution = new DiagonalSort();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{1, 1, 1, 1}, {1, 2, 2, 2}, {1, 2, 3, 3}}, solution.diagonalSort(new int[][]{{3, 3, 1, 1}, {2, 2, 1, 2}, {1, 1, 1, 2}}));
        assertArrayEquals(new int[][]{{5, 17, 4, 1, 52, 7}, {11, 11, 25, 45, 8, 69}, {14, 23, 25, 44, 58, 15}, {22, 27, 31, 36, 50, 66}, {84, 28, 75, 33, 55, 68}}, solution.diagonalSort(new int[][]{{11, 25, 66, 1, 69, 7}, {23, 55, 17, 45, 15, 52}, {75, 31, 36, 44, 58, 8}, {22, 27, 33, 25, 68, 4}, {84, 28, 14, 11, 5, 50}}));
        assertArrayEquals(new int[][]{{7}}, solution.diagonalSort(new int[][]{{7}}));
    }
}
''',
trace=r'''
function run(M) {
  M = M.map(r => r.slice()); const m = M.length, n = M[0].length, S = [...[...Array(n).keys()].map(c => [0, c]), ...[...Array(m - 1).keys()].map(r => [r + 1, 0])]; A.step('Diagonals begin in the first row or in the first column.', A.grid('mat', M, { hl: Object.fromEntries(S.map(s => [s.join(), 'alt'])) })); for (const [r, c] of S) { const l = Math.min(m - r, n - c), K = [...Array(l).keys()].map(i => `${r + i},${c + i}`), v = K.map((_, i) => M[r + i][c + i]), C = {}; v.forEach(x => (C[x] = (C[x] || 0) + 1)); if (l === 1) { A.step(`The diagonal from (${r}, ${c}) has one value.`, A.grid('mat', M, { hl: { [K[0]]: 'ok' } })); continue; } A.step(`Diagonal from (${r}, ${c}): count ${v.join(', ')}.`, A.grid('mat', M, { hl: Object.fromEntries(K.map(k => [k, 'cur'])) }), A.map('count', C)); v.sort((a, b) => a - b).forEach((x, i) => (M[r + i][c + i] = x)); A.step(`Write ${v.join(', ')}.`, A.grid('mat', M, { hl: Object.fromEntries(K.map(k => [k, 'ok'])) })); } A.step('All diagonals are sorted.', A.grid('Result', M));
}
A.scenario('Wide matrix', '3 × 4', () => run([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]));
A.scenario('Square matrix', '3 × 3', () => run([[9, 8, 7], [6, 5, 4], [3, 2, 1]]));
'''),

P(num=3345, slug="smallest-divisible-digit-product-i", title="Smallest Divisible Digit Product I", diff="Easy", topic="Math", cls="DivisibleDigitProduct",
idea="Keep the leading digits and search a fitting last digit; the next multiple of ten always works.",
vname="Choose the last digit",
variants=[dict(
name="Count up",
idea="Test one number after the other.",
approach=r'''
**Simulation.** Compute the product of all digits for each number. After at most ten numbers, one ends with 0.

* Time: **O(1)** — at most ten numbers with up to three digits.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class DivisibleDigitProduct {

    public int smallestNumber(int n, int t) {
        while (product(n) % t != 0) n++;
        return n;
    }

    private int product(int x) {
        int product = 1;
        for (; x > 0; x /= 10) product *= x % 10;
        return product;
    }
}
''',
trace=r'''
function run(n, t) {
  A.step(`Search from ${n} on, divisible by ${t}.`, A.vars({ n, t })); for (let x = n; ; x++) { const D = [...String(x)], p = D.reduce((a, c) => a * +c, 1), o = p % t === 0; A.step(`${D.join(' · ')} = ${p}: ${o ? 'divisible' : 'not divisible'}.`, A.chars('number', String(x), { hl: Object.fromEntries(D.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ product: p, remainder: p % t })); if (o) { A.step('Stop here.', A.vars({ tested: x - n + 1 })); A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } }
A.scenario('A digit fits', 'n = 15, t = 7', () => run(15, 7));
A.scenario('Next multiple of ten', 'n = 11, t = 10', () => run(11, 10));
''',
)],
spec=r'''
Return the smallest number `>= n` whose product of digits is divisible by `t`.

**Example**
```
n = 10, t = 2 → 10
n = 15, t = 3 → 16
```

**Constraints**
* `1 <= n <= 100`, `1 <= t <= 10`
''',
approach=r'''
**At most ten candidates.** Let `front` be the product of all digits except the last. Try the last digits from the current one up to 9. If none fits, the next number ends with 0, its product is 0, and 0 is divisible by everything.

* Time: **O(1)** — the product once, then up to ten tests.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class DivisibleDigitProduct {

    public int smallestNumber(int n, int t) {
        int front = 1;
        for (int rest = n / 10; rest > 0; rest /= 10) front *= rest % 10;
        int tens = n - n % 10;
        for (int last = n % 10; last < 10; last++) if (front * last % t == 0) return tens + last;
        return tens + 10;
    }
}
''',
test=r'''
class DivisibleDigitProductTest {

    private final DivisibleDigitProduct solution = new DivisibleDigitProduct();

    @Test
    void examples() {
        assertEquals(10, solution.smallestNumber(10, 2));
        assertEquals(16, solution.smallestNumber(15, 3));
        assertEquals(20, solution.smallestNumber(11, 10));
        assertEquals(100, solution.smallestNumber(100, 7));
        assertEquals(7, solution.smallestNumber(1, 7));
    }
}
''',
trace=r'''
function run(n, t) {
  const D = [...String(n)], f = D.slice(0, -1).reduce((p, c) => p * +c, 1), T = n - n % 10; A.step(`Digits of ${n}; the last one may change.`, A.chars('n', String(n), { hl: { [D.length - 1]: 'cur' } })); A.step(`Product of the leading digits: ${f}.`, A.vars({ front: f, t })); for (let l = n % 10; l < 10; l++) { const o = f * l % t === 0; A.step(`Last digit ${l}: ${f} · ${l} = ${f * l}, ${o ? 'divisible' : 'not divisible'} by ${t}.`, A.chars('candidate', String(T + l), { hl: { [D.length - 1]: o ? 'ok' : 'bad' } })); if (o) { A.step('This is the smallest one.', A.vars({ product: f * l })); A.step(`${T + l}.`, A.text('Result', T + l, 'ok')); return; } } A.step(`No last digit fits: take the next number with a zero, ${T + 10}.`, A.chars('candidate', String(T + 10))); A.step(`${T + 10}.`, A.text('Result', T + 10, 'ok'));
}
A.scenario('A digit fits', 'n = 15, t = 7', () => run(15, 7));
A.scenario('Next multiple of ten', 'n = 11, t = 10', () => run(11, 10));
'''),

P(num=2044, slug="count-number-of-maximum-bitwise-or-subsets", title="Count Number of Maximum Bitwise-OR Subsets", diff="Medium", topic="Backtracking", cls="MaximumOrSubsets",
idea="As soon as a subset has the maximum OR, all ways to continue it count at once.",
vname="Stop when the maximum is reached",
variants=[dict(
name="All subsets as bitmasks",
idea="Compute the OR of each subset from a smaller one.",
approach=r'''
**Table.** Removing the lowest set bit of a mask gives a subset whose OR is already known; combine it with the number of this bit.

* Time: **O(2^n)** — constant work per subset.
* Space: **O(2^n)** — the table.
''',
tc="exp", sc="exp",
java=r'''
public class MaximumOrSubsets {

    public int countMaxOrSubsets(int[] nums) {
        int all = 1 << nums.length, count = 0;
        int[] or = new int[all];
        for (int mask = 1; mask < all; mask++) or[mask] = or[mask & mask - 1] | nums[Integer.numberOfTrailingZeros(mask)];
        for (int x : or) if (x == or[all - 1]) count++;
        return count;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, O = [0]; A.step('Each binary number stands for a subset.', A.arr('nums', a)); for (let m = 1; m < 1 << n; m++) { const l = Math.log2(m & -m), p = m & (m - 1); O[m] = O[p] | a[l]; A.step(`Subset ${m.toString(2).padStart(n, '0')}: ${O[p]} | ${a[l]} = ${O[m]}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, (m >> i) & 1 ? (i === l ? 'cur' : 'alt') : ''])) }), A.arr('or', O, { hl: { [m]: 'ok', [p]: 'alt' } })); } const M = O.at(-1), c = O.filter(x => x === M).length; A.step(`The maximum is ${M}.`, A.arr('or', O, { hl: Object.fromEntries(O.map((x, i) => [i, x === M ? 'ok' : ''])) })); A.step(`${c} subsets.`, A.text('Result', c, 'ok'));
}
A.scenario('Different numbers', '[3,2,1,5]', () => run([3, 2, 1, 5]));
''',
)],
spec=r'''
The largest possible OR of a subset is the OR of all numbers. Return how many non-empty subsets reach it; subsets with different indices are different.

**Example**
```
[3,1]     → 2
[2,2,2]   → 7
[3,2,1,5] → 6
```

**Constraints**
* `1 <= nums.length <= 16`
''',
approach=r'''
**Take or leave, with a shortcut.** Decide for each number whether it belongs to the subset. OR never loses bits, so once the maximum is reached, the remaining `r` numbers can be chosen freely: `2^r` subsets.

* Time: **O(2^n)** — in the worst case; the shortcut often saves most of it.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MaximumOrSubsets {

    public int countMaxOrSubsets(int[] nums) {
        int max = 0;
        for (int x : nums) max |= x;
        return count(nums, 0, 0, max);
    }

    private int count(int[] nums, int i, int or, int max) {
        if (or == max) return 1 << nums.length - i;
        if (i == nums.length) return 0;
        return count(nums, i + 1, or, max) + count(nums, i + 1, or | nums[i], max);
    }
}
''',
test=r'''
class MaximumOrSubsetsTest {

    private final MaximumOrSubsets solution = new MaximumOrSubsets();

    @Test
    void examples() {
        assertEquals(2, solution.countMaxOrSubsets(new int[]{3, 1}));
        assertEquals(7, solution.countMaxOrSubsets(new int[]{2, 2, 2}));
        assertEquals(6, solution.countMaxOrSubsets(new int[]{3, 2, 1, 5}));
        assertEquals(1, solution.countMaxOrSubsets(new int[]{4}));
    }
}
''',
trace=r'''
function run(a) {
  const M = a.reduce((x, y) => x | y), n = a.length, C = []; let t = 0; A.step(`The OR of all numbers is ${M}.`, A.arr('nums', a), A.arr('in binary', a.map(x => x.toString(2).padStart(M.toString(2).length, '0')))); const V = c => A.arr('nums', a, { hl: Object.fromEntries(C.map((x, i) => [i, x ? c : ''])) }); const f = (i, o) => { if (o === M) { const w = 1 << (n - i); t += w; A.step(`${a.filter((_, j) => C[j]).join(', ')}: maximum reached, ${n - i} number${n - i === 1 ? '' : 's'} free: ${w} subset${w > 1 ? 's' : ''}.`, V('ok'), A.vars({ or: o, count: t })); return; } if (i === n) { A.step(`${a.filter((_, j) => C[j]).join(', ') || 'Nothing'}: OR ${o}, not the maximum.`, V('bad'), A.vars({ or: o, count: t })); return; } C[i] = false; f(i + 1, o); C[i] = true; f(i + 1, o | a[i]); C.length = i; }; f(0, 0); A.step(`${t} subsets.`, A.text('Result', t, 'ok'));
}
A.scenario('Different numbers', '[3,2,1,5]', () => run([3, 2, 1, 5]));
A.scenario('Equal numbers', '[2,2,2]', () => run([2, 2, 2]));
'''),

P(num=3471, slug="find-the-largest-almost-missing-integer", title="Find the Largest Almost Missing Integer", diff="Easy", topic="Counting", cls="AlmostMissing",
idea="A number inside the array belongs to several windows, so only the first and last one can be the answer.",
vname="Only the ends matter",
variants=[dict(
name="Look at every window",
idea="Count for each value in how many windows it occurs.",
approach=r'''
**Definition as code.** For each value, go through the array and note in how many windows it lies: windows that contain it more than once count only once.

* Time: **O(n · k)** — all windows with all their numbers.
* Space: **O(1)** — two arrays with 51 entries.
''',
tc="n2", sc="1",
java=r'''
public class AlmostMissing {

    public int largestInteger(int[] nums, int k) {
        int[] windows = new int[51], last = new int[51];
        for (int start = 0; start + k <= nums.length; start++) {
            for (int i = start; i < start + k; i++) {
                if (last[nums[i]] == start + 1) continue; // already counted in this window
                last[nums[i]] = start + 1;
                windows[nums[i]]++;
            }
        }
        int best = 50;
        while (best >= 0 && windows[best] != 1) best--;
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  const W = {}; A.step(`All windows of length ${k}.`, A.arr('nums', a)); for (let s = 0; s + k <= a.length; s++) { const S = new Set(a.slice(s, s + k)); S.forEach(x => (W[x] = (W[x] || 0) + 1)); A.step(`Window from ${s}: count ${[...S].join(', ')} once each.`, A.arr('nums', a, { range: [s, s + k - 1] }), A.map('windows per value', W)); } const C = Object.keys(W).map(Number).filter(x => W[x] === 1), b = C.length ? Math.max(...C) : -1; A.step(C.length ? `In exactly one window: ${C.join(', ')}.` : 'No number is in exactly one window.', A.map('windows per value', W, { hl: b })); A.step(b < 0 ? 'No such number.' : `${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Both ends are possible', 'k = 3', () => run([3, 9, 2, 1, 7], 3));
A.scenario('Last number repeats', 'k = 4', () => run([3, 9, 7, 2, 1, 7], 4));
''',
)],
spec=r'''
A number is almost missing if it occurs in exactly one subarray of length `k`. Return the largest almost missing number, or `-1`.

**Example**
```
[3,9,2,1,7], k = 3   → 7
[3,9,7,2,1,7], k = 4 → 3
[0,0], k = 1         → -1
```

**Constraints**
* `1 <= k <= n <= 50`, values from `0` to `50`
''',
approach=r'''
**Three cases.** For `k == n`, there is only one window: take the maximum. For `k == 1`, every number that occurs once counts. Otherwise, each inner index lies in at least two windows; only the first and the last number can be in exactly one, and only if they do not occur again.

* Time: **O(n)** — count once, look once.
* Space: **O(1)** — 51 counters.
''',
tc="n", sc="1",
java=r'''
public class AlmostMissing {

    public int largestInteger(int[] nums, int k) {
        int n = nums.length, best = -1;
        int[] count = new int[51];
        for (int x : nums) count[x]++;
        for (int i = 0; i < n; i++) {
            boolean possible = k == n || count[nums[i]] == 1 && (k == 1 || i == 0 || i == n - 1);
            if (possible) best = Math.max(best, nums[i]);
        }
        return best;
    }
}
''',
test=r'''
class AlmostMissingTest {

    private final AlmostMissing solution = new AlmostMissing();

    @Test
    void examples() {
        assertEquals(7, solution.largestInteger(new int[]{3, 9, 2, 1, 7}, 3));
        assertEquals(3, solution.largestInteger(new int[]{3, 9, 7, 2, 1, 7}, 4));
        assertEquals(-1, solution.largestInteger(new int[]{0, 0}, 1));
        assertEquals(4, solution.largestInteger(new int[]{4, 4}, 2));
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); let b = -1; A.step(`Windows of length ${k}.`, A.arr('nums', a), A.map('count', C)); A.step(k === n ? 'There is only one window: every number counts.' : k === 1 ? 'Each window is one number: it must occur once.' : 'Inner numbers lie in several windows.', A.arr('windows at each index', a.map((_, i) => Math.min(i, n - k) - Math.max(0, i - k + 1) + 1))); a.forEach((x, i) => { const e = k === 1 || i === 0 || i === n - 1, o = k === n || (C[x] === 1 && e); if (o) b = Math.max(b, x); A.step(`${x}: ${o ? 'in exactly one window' : e ? `occurs ${C[x]} times` : 'inside the array, in several windows'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ best: b })); }); A.step(b < 0 ? 'No such number.' : `${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Both ends are possible', 'k = 3', () => run([3, 9, 2, 1, 7], 3));
A.scenario('Last number repeats', 'k = 4', () => run([3, 9, 7, 2, 1, 7], 4));
'''),

P(num=2342, slug="max-sum-of-a-pair-with-equal-sum-of-digits", title="Max Sum of a Pair With Equal Sum of Digits", diff="Medium", topic="Hash Map", cls="EqualDigitSum",
idea="For each digit sum, only the largest number so far is a useful partner.",
vname="Largest number per digit sum",
variants=[dict(
name="Compare all pairs",
idea="Compute all digit sums, then test every pair.",
approach=r'''
**Brute force.** The digit sums are computed once in advance.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the digit sums.
''',
tc="n2", sc="n",
java=r'''
public class EqualDigitSum {

    public int maximumSum(int[] nums) {
        int n = nums.length, best = -1;
        int[] sum = new int[n];
        for (int i = 0; i < n; i++) {
            for (int rest = nums[i]; rest > 0; rest /= 10) sum[i] += rest % 10;
            for (int j = 0; j < i; j++) if (sum[i] == sum[j]) best = Math.max(best, nums[i] + nums[j]);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const S = a.map(x => [...String(x)].reduce((p, c) => p + +c, 0)); let b = -1; A.step('Digit sums of all numbers.', A.arr('nums', a), A.arr('digit sum', S)); for (let i = 1; i < a.length; i++) for (let j = 0; j < i; j++) { const o = S[i] === S[j]; if (o) b = Math.max(b, a[i] + a[j]); A.step(`${a[j]} and ${a[i]}: ${o ? `equal, together ${a[i] + a[j]}` : 'different digit sums'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.arr('digit sum', S, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad' } }), A.vars({ best: b })); } A.step(b < 0 ? 'No two numbers fit.' : `Largest sum ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two pairs', '[18,43,36,13,7]', () => run([18, 43, 36, 13, 7]));
''',
)],
spec=r'''
Return the largest `nums[i] + nums[j]` with `i != j` for two numbers with equal digit sums, or `-1`.

**Example**
```
[18,43,36,13,7] → 54   (18 + 36, digit sum 9)
[10,12,19,14]   → -1
```

**Constraints**
* up to `10^5` numbers up to `10^9`
''',
approach=r'''
**Small table.** Digit sums are at most 81 (`999999999`), so an array with 82 entries replaces a map. For each number, combine it with the stored one, then keep the larger of both.

* Time: **O(n · d)** — `d` is the number of digits, at most ten.
* Space: **O(1)** — 82 entries.
''',
tc="n", sc="1",
java=r'''
public class EqualDigitSum {

    public int maximumSum(int[] nums) {
        int[] largest = new int[82];
        int best = -1;
        for (int x : nums) {
            int sum = 0;
            for (int rest = x; rest > 0; rest /= 10) sum += rest % 10;
            if (largest[sum] > 0) best = Math.max(best, largest[sum] + x);
            largest[sum] = Math.max(largest[sum], x);
        }
        return best;
    }
}
''',
test=r'''
class EqualDigitSumTest {

    private final EqualDigitSum solution = new EqualDigitSum();

    @Test
    void examples() {
        assertEquals(54, solution.maximumSum(new int[]{18, 43, 36, 13, 7}));
        assertEquals(-1, solution.maximumSum(new int[]{10, 12, 19, 14}));
        assertEquals(1999999998, solution.maximumSum(new int[]{999999999, 999999999}));
    }
}
''',
trace=r'''
function run(a) {
  const L = {}; let b = -1; A.step('Store the largest number for each digit sum.', A.arr('nums', a)); a.forEach((x, i) => { const s = [...String(x)].reduce((p, c) => p + +c, 0), o = L[s]; if (o) b = Math.max(b, o + x); L[s] = Math.max(o || 0, x); A.step(`${x} has the digit sum ${s}: ${o ? `${o} + ${x} = ${o + x}` : 'no partner yet'}.`, A.arr('nums', a, { hl: { [i]: 'cur', [o ? a.indexOf(o) : -1]: 'ok' } }), A.map('largest by digit sum', L, { hl: s }), A.vars({ best: b })); }); A.step(b < 0 ? 'No two numbers fit.' : `Largest sum ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two pairs', '[18,43,36,13,7]', () => run([18, 43, 36, 13, 7]));
A.scenario('No pair', '[10,12,19,14]', () => run([10, 12, 19, 14]));
'''),

P(num=1718, slug="construct-the-lexicographically-largest-valid-sequence", title="Construct the Lexicographically Largest Valid Sequence", diff="Medium", topic="Backtracking", cls="DistancedSequence",
idea="Fill the places from left to right and always try the largest unused number first.",
vname="Largest number first",
variants=[dict(
name="Generate all and compare",
idea="Place each number at every possible position and keep the largest sequence.",
approach=r'''
**Exhaustive search.** Go through the numbers from `n` down to 1 and try all positions for each. Every solution is compared with the best one. This is only useful for small `n`.

* Time: **O((2n)^n)** — up to `2n` positions for each number.
* Space: **O(n)** — two sequences and the recursion.
''',
tc="exp", sc="n",
java=r'''
public class DistancedSequence {

    private int[] best;

    public int[] constructDistancedSequence(int n) {
        best = new int[2 * n - 1];
        place(new int[2 * n - 1], n);
        return best;
    }

    private void place(int[] sequence, int x) {
        if (x == 0) {
            if (Arrays.compare(sequence, best) > 0) best = sequence.clone();
            return;
        }
        int distance = x == 1 ? 0 : x;
        for (int i = 0; i + distance < sequence.length; i++) {
            if (sequence[i] != 0 || sequence[i + distance] != 0) continue;
            sequence[i] = sequence[i + distance] = x;
            place(sequence, x - 1);
            sequence[i] = sequence[i + distance] = 0;
        }
    }
}
''',
trace=r'''
function run(n) {
  const S = new Array(2 * n - 1).fill(''); let b = null, c = 0; A.step('Place the numbers from large to small, at all positions.', A.arr('sequence', S)); const f = x => { if (!x) { c++; const w = !b || S.some((v, i) => v > b[i] && S.slice(0, i).every((y, j) => y === b[j])); if (w) b = S.slice(); A.step(`Complete sequence${w ? ', the largest so far' : ', not larger'}.`, A.arr('sequence', S, { hl: Object.fromEntries(S.map((_, i) => [i, w ? 'ok' : 'sel'])) }), A.arr('best', b), A.vars({ solutions: c })); return; } const d = x === 1 ? 0 : x; let any = false; for (let i = 0; i + d < S.length; i++) { if (S[i] !== '' || S[i + d] !== '') continue; any = true; S[i] = S[i + d] = x; if (x > 1) A.step(`${x} at the places ${i} and ${i + d}.`, A.arr('sequence', S, { hl: { [i]: 'cur', [i + d]: 'cur' } })); f(x - 1); S[i] = S[i + d] = ''; } if (!any) A.step(`There is no position for ${x}.`, A.arr('sequence', S)); }; f(n); A.step('This is the largest sequence.', A.arr('Result', b));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
''',
)],
spec=r'''
Build a sequence from the numbers `1 … n`: 1 occurs once, every other number `i` occurs twice at the distance `i`. Return the lexicographically largest one.

**Example**
```
n = 3 → [3,1,2,3,2]
n = 5 → [5,3,1,4,3,5,2,4,2]
```

**Constraints**
* `1 <= n <= 20`
''',
approach=r'''
**Backtracking in the right order.** The sequence has `2n - 1` places. At the first free place, try the numbers from `n` down to 1. A number `i > 1` also needs the place `i` further to the right. Because larger numbers are tried first, the first complete sequence is the largest one.

* Time: **O(n!)** — in the worst case; in practice, the first solution is found quickly.
* Space: **O(n)** — sequence, marks and recursion.
''',
tc="exp", sc="n",
java=r'''
public class DistancedSequence {

    public int[] constructDistancedSequence(int n) {
        int[] sequence = new int[2 * n - 1];
        fill(sequence, new boolean[n + 1], 0);
        return sequence;
    }

    private boolean fill(int[] sequence, boolean[] used, int place) {
        while (place < sequence.length && sequence[place] != 0) place++;
        if (place == sequence.length) return true;
        for (int x = used.length - 1; x > 0; x--) {
            int partner = x == 1 ? place : place + x;
            if (used[x] || partner >= sequence.length || sequence[partner] != 0) continue;
            used[x] = true;
            sequence[place] = sequence[partner] = x;
            if (fill(sequence, used, place + 1)) return true;
            sequence[place] = sequence[partner] = 0;
            used[x] = false;
        }
        return false;
    }
}
''',
test=r'''
class DistancedSequenceTest {

    private final DistancedSequence solution = new DistancedSequence();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 1, 2, 3, 2}, solution.constructDistancedSequence(3));
        assertArrayEquals(new int[]{5, 3, 1, 4, 3, 5, 2, 4, 2}, solution.constructDistancedSequence(5));
        assertArrayEquals(new int[]{1}, solution.constructDistancedSequence(1));
        assertArrayEquals(new int[]{2, 1, 2}, solution.constructDistancedSequence(2));
    }
}
''',
trace=r'''
function run(n) {
  const S = new Array(2 * n - 1).fill(''), U = new Set(); A.step(`${2 * n - 1} places for the numbers 1 to ${n}.`, A.arr('sequence', S)); const f = p => { while (p < S.length && S[p] !== '') p++; if (p === S.length) return true; for (let x = n; x; x--) { const q = x === 1 ? p : p + x; if (U.has(x) || q >= S.length || S[q] !== '') continue; U.add(x); S[p] = S[q] = x; A.step(x === 1 ? `Place ${p}: 1 occurs only once.` : `Put ${x} at the places ${p} and ${q}.`, A.arr('sequence', S, { hl: { [p]: 'ok', [q]: 'ok' } }), A.arr('used', [...U], { noIdx: true })); if (f(p + 1)) return true; S[p] = S[q] = ''; U.delete(x); A.step(`This leads nowhere: take ${x} back.`, A.arr('sequence', S, { hl: { [p]: 'bad', [q]: 'bad' } }), A.arr('used', [...U], { noIdx: true })); } return false; }; f(0); A.step('Every place is filled.', A.arr('sequence', S)); A.step('This is the largest sequence.', A.arr('Result', S));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
A.scenario('Going back is needed', 'n = 5', () => run(5));
'''),

P(num=3067, slug="count-pairs-of-connectable-servers-in-a-weighted-tree-network", title="Count Pairs of Connectable Servers in a Weighted Tree Network", diff="Medium", topic="Tree", cls="ConnectableServers",
idea="For each center, count the servers with a fitting distance in every branch and multiply.",
vname="Branch by branch",
variants=[dict(
name="Distances between all servers",
idea="Test every pair for every center.",
approach=r'''
**Triangle test.** In a tree, `c` lies on the way between `a` and `b` exactly if `d(a,c) + d(c,b) = d(a,b)`. A search from each server gives all distances.

* Time: **O(n³)** — all triples.
* Space: **O(n²)** — the distances.
''',
tc="n3", sc="n2",
java=r'''
public class ConnectableServers {

    public int[] countPairsOfConnectableServers(int[][] edges, int signalSpeed) {
        int n = edges.length + 1;
        List<List<int[]>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[][] d = new int[n][n];
        for (int i = 0; i < n; i++) measure(graph, i, -1, 0, d[i]);
        int[] count = new int[n];
        for (int c = 0; c < n; c++) {
            for (int a = 0; a < n; a++) {
                if (a == c || d[a][c] % signalSpeed != 0) continue;
                for (int b = a + 1; b < n; b++)
                    if (b != c && d[c][b] % signalSpeed == 0 && d[a][c] + d[c][b] == d[a][b]) count[c]++;
            }
        }
        return count;
    }

    private void measure(List<List<int[]>> graph, int node, int parent, int distance, int[] row) {
        row[node] = distance;
        for (int[] e : graph.get(node)) if (e[0] != parent) measure(graph, e[0], node, distance + e[1], row);
    }
}
''',
trace=r'''
function run(E, s, P) {
  const n = E.length + 1, C = new Array(n).fill(0), N = P.map(([x, y], i) => ({ id: i, x, y })), D = [...Array(n)].map((_, i) => { const r = new Array(n).fill(0); const f = (u, p, d) => { r[u] = d; for (const [a, b, w] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && v !== p) f(v, u, d + w); } }; f(i, -1, 0); return r; }); A.step('First measure all distances.', A.graph('servers', N, E), A.grid('distance', D)); for (let c = 0; c < n; c++) for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) { if (a === c || b === c) continue; const t = D[a][c] + D[c][b] === D[a][b], o = t && D[a][c] % s === 0 && D[c][b] % s === 0; if (o) C[c]++; A.step(`Center ${c}, servers ${a} and ${b}: ${D[a][c]} + ${D[c][b]} and ${D[a][b]}: ${t ? (o ? 'fits' : 'a distance is not divisible') : `${c} is not between them`}.`, A.graph('servers', N, E, { hl: { [a]: o ? 'ok' : 'bad', [b]: o ? 'ok' : 'bad', [c]: 'cur' } }), A.arr('count', C)); } A.step('All centers are done.', A.arr('Result', C));
}
A.scenario('Speed 2', '4 servers', () => run([[0, 1, 2], [1, 2, 4], [1, 3, 3]], 2, [[50, 60], [150, 100], [250, 60], [150, 190]]));
''',
)],
spec=r'''
A tree connects the servers `0 … n-1` with weighted edges. Two servers `a < b`, both different from `c`, are connectable through `c` if their distances to `c` are divisible by `signalSpeed` and their ways to `c` share no edge. Return the number of such pairs for each `c`.

**Example**
```
[[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], speed = 1 → [0,4,6,6,4,0]
[[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], speed = 3 → [2,0,0,0,0,0,2]
```

**Constraints**
* `2 <= n <= 1000`
''',
approach=r'''
**Different branches.** The ways share no edge exactly if `a` and `b` lie in different branches of `c`. A depth-first search counts the fitting servers in each branch. Each new branch with `x` servers forms `x · before` pairs with the branches already counted.

* Time: **O(n²)** — one complete search per center.
* Space: **O(n)** — lists and recursion depth.
''',
tc="n2", sc="n",
java=r'''
public class ConnectableServers {

    private final List<List<int[]>> graph = new ArrayList<>();
    private int speed;

    public int[] countPairsOfConnectableServers(int[][] edges, int signalSpeed) {
        int n = edges.length + 1;
        speed = signalSpeed;
        graph.clear();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[] count = new int[n];
        for (int c = 0; c < n; c++) {
            int before = 0;
            for (int[] e : graph.get(c)) {
                int branch = fitting(e[0], c, e[1]);
                count[c] += before * branch;
                before += branch;
            }
        }
        return count;
    }

    private int fitting(int node, int parent, int distance) {
        int found = distance % speed == 0 ? 1 : 0;
        for (int[] e : graph.get(node)) if (e[0] != parent) found += fitting(e[0], node, distance + e[1]);
        return found;
    }
}
''',
test=r'''
class ConnectableServersTest {

    private final ConnectableServers solution = new ConnectableServers();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 4, 6, 6, 4, 0}, solution.countPairsOfConnectableServers(new int[][]{{0, 1, 1}, {1, 2, 5}, {2, 3, 13}, {3, 4, 9}, {4, 5, 2}}, 1));
        assertArrayEquals(new int[]{2, 0, 0, 0, 0, 0, 2}, solution.countPairsOfConnectableServers(new int[][]{{0, 6, 3}, {6, 5, 3}, {0, 3, 1}, {3, 2, 7}, {3, 1, 6}, {3, 4, 2}}, 3));
        assertArrayEquals(new int[]{0, 0}, solution.countPairsOfConnectableServers(new int[][]{{0, 1, 4}}, 2));
    }
}
''',
trace=r'''
function run(E, s, P) {
  const n = E.length + 1, C = new Array(n).fill(''), N = P.map(([x, y], i) => ({ id: i, x, y })); const nb = u => E.flatMap(([a, b, w]) => (a === u ? [[b, w]] : b === u ? [[a, w]] : [])); A.step(`Distances must be divisible by ${s}.`, A.graph('servers', N, E)); for (let c = 0; c < n; c++) { let b = 0, t = 0; C[c] = 0; const h = { [c]: 'cur' }, T = []; for (const [v, w] of nb(c)) { let x = 0; const f = (u, p, d) => { const o = d % s === 0; if (o) x++; h[u] = o ? 'ok' : 'sel'; for (const [q, e] of nb(u)) if (q !== p) f(q, u, d + e); }; f(v, c, w); t += b * x; b += x; T.push(x); } C[c] = t; A.step(`Center ${c}: ${T.length > 1 ? `branches with ${T.join(', ')} fitting servers give ${t} pair${t === 1 ? '' : 's'}` : 'only one branch, no pair'}.`, A.graph('servers', N, E, { hl: h }), A.arr('count', C, { hl: { [c]: 'cur' } })); } A.step('All centers are done.', A.arr('Result', C));
}
A.scenario('Speed 3', '7 servers', () => run([[0, 6, 3], [6, 5, 3], [0, 3, 1], [3, 2, 7], [3, 1, 6], [3, 4, 2]], 3, [[200, 60], [330, 170], [230, 250], [230, 150], [130, 230], [60, 130], [110, 40]]));
A.scenario('Every distance fits', '4 servers', () => run([[0, 1, 1], [1, 2, 5], [1, 3, 2]], 1, [[50, 60], [150, 100], [250, 60], [150, 190]]));
'''),

P(num=405, slug="convert-a-number-to-hexadecimal", title="Convert a Number to Hexadecimal", diff="Easy", topic="Bit Manipulation", cls="ToHex",
idea="Each hexadecimal digit stands for exactly four bits.",
vname="Four bits per digit",
variants=[dict(
name="Divide by 16",
idea="Convert to an unsigned value first and collect the remainders.",
approach=r'''
**Arithmetic.** Two's complement means that a negative number stands for `num + 2^32`. With this positive `long`, the usual conversion by division works.

* Time: **O(1)** — at most eight divisions.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ToHex {

    public String toHex(int num) {
        long value = num < 0 ? num + (1L << 32) : num;
        String out = "";
        do {
            int digit = (int) (value % 16);
            out = (char) (digit < 10 ? '0' + digit : 'a' + digit - 10) + out;
            value /= 16;
        } while (value > 0);
        return out;
    }
}
''',
trace=r'''
function run(x) {
  let v = x < 0 ? x + 2 ** 32 : x, o = ''; A.step(x < 0 ? `${x} is negative: add 2 to the power of 32.` : `${x} is not negative.`, A.vars({ value: v })); do { const d = v % 16, q = Math.floor(v / 16); o = d.toString(16) + o; A.step(`${v} = 16 · ${q} + ${d}: digit ${d.toString(16)}.`, A.chars('result', o, { hl: { 0: 'ok' } }), A.vars({ value: q })); v = q; } while (v); A.step('The value is 0.', A.vars({ value: 0 })); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Positive number', '700', () => run(700));
A.scenario('Negative number', '-20', () => run(-20));
''',
)],
spec=r'''
Return the 32-bit number `num` in hexadecimal notation with lowercase letters and without leading zeros. Negative numbers use two's complement. Library methods for this conversion are not allowed.

**Example**
```
26 → "1a"
-1 → "ffffffff"
```

**Constraints**
* `-2^31 <= num <= 2^31 - 1`
''',
approach=r'''
**Mask and shift.** `num & 15` gives the last four bits, and `>>>` moves the number to the right and fills with zeros, also for negative numbers. After at most eight digits, 0 is left. The digits come out from right to left.

* Time: **O(1)** — at most eight digits.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ToHex {

    public String toHex(int num) {
        if (num == 0) return "0";
        StringBuilder out = new StringBuilder();
        for (; num != 0; num >>>= 4) out.append("0123456789abcdef".charAt(num & 15));
        return out.reverse().toString();
    }
}
''',
test=r'''
class ToHexTest {

    private final ToHex solution = new ToHex();

    @Test
    void examples() {
        assertEquals("1a", solution.toHex(26));
        assertEquals("ffffffff", solution.toHex(-1));
        assertEquals("0", solution.toHex(0));
        assertEquals("80000000", solution.toHex(Integer.MIN_VALUE));
    }
}
''',
trace=r'''
function run(x) {
  let u = x >>> 0, o = ''; const B = v => v.toString(2).padStart(32, '0').match(/.{4}/g), all = B(u); A.step(`${x} in groups of four bits.`, A.arr('bits', all, { noIdx: true })); for (let k = 7; u; k--) { const d = u & 15, h = d.toString(16); o = h + o; A.step(`Last group ${d.toString(2).padStart(4, '0')} = ${d}: digit ${h}.`, A.arr('bits', all, { noIdx: true, hl: { [k]: 'cur', ...Object.fromEntries([...Array(7 - k).keys()].map(i => [k + 1 + i, 'ok'])) } }), A.chars('result', o, { hl: { 0: 'ok' } })); u = Math.floor(u / 16); } A.step('Only zeros are left.', A.arr('bits', all, { noIdx: true })); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Positive number', '700', () => run(700));
A.scenario('Negative number', '-20', () => run(-20));
'''),

P(num=2411, slug="smallest-subarrays-with-maximum-bitwise-or", title="Smallest Subarrays With Maximum Bitwise OR", diff="Medium", topic="Bit Manipulation", cls="SmallestOrSubarrays",
idea="Go from right to left and remember where each bit occurs next.",
vname="Next place of every bit",
variants=[dict(
name="Extend until nothing is missing",
idea="Compute the largest OR of each suffix and extend from every start until it is reached.",
approach=r'''
**Brute force.** The largest OR from `i` on is the OR of the whole suffix.

* Time: **O(n²)** — if the last number has a bit that no other one has.
* Space: **O(n)** — the ORs of the suffixes.
''',
tc="n2", sc="n",
java=r'''
public class SmallestOrSubarrays {

    public int[] smallestSubarrays(int[] nums) {
        int n = nums.length;
        int[] suffix = new int[n + 1], out = new int[n];
        for (int i = n - 1; i >= 0; i--) suffix[i] = suffix[i + 1] | nums[i];
        for (int i = 0; i < n; i++) {
            int or = nums[i], end = i;
            while (or != suffix[i]) or |= nums[++end];
            out[i] = end - i + 1;
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, S = a.map((_, i) => a.slice(i).reduce((x, y) => x | y)), R = a.map(() => ''); A.step('Largest OR from each index on.', A.arr('nums', a), A.arr('suffix OR', S)); for (let i = 0; i < n; i++) { let o = a[i], e = i; while (o !== S[i]) o |= a[++e]; R[i] = e - i + 1; A.step(`From ${i}: ${a.slice(i, e + 1).join(' | ')} = ${o}. Length ${R[i]}.`, A.arr('nums', a, { range: [i, e], hl: { [i]: 'cur' } }), A.arr('suffix OR', S, { hl: { [i]: 'ok' } }), A.arr('lengths', R, { hl: { [i]: 'ok' } })); } A.step('All lengths.', A.arr('Result', R));
}
A.scenario('Bits far apart', '[1,0,2,1,3]', () => run([1, 0, 2, 1, 3]));
''',
)],
spec=r'''
For each start `i`, return the length of the shortest subarray beginning at `i` that has the largest possible OR of all subarrays from `i`.

**Example**
```
[1,0,2,1,3] → [3,3,2,2,1]
[1,2]       → [2,1]
```

**Constraints**
* up to `10^5` numbers up to `10^9`
''',
approach=r'''
**One position per bit.** The largest OR contains every bit that still occurs from `i` on. For each bit, `next[b]` is the first index from `i` on with this bit. The subarray must reach the farthest of these positions; if there are none, length 1 is enough.

* Time: **O(30 · n)** — 30 bits per index.
* Space: **O(1)** — 30 positions.
''',
tc="n", sc="1",
java=r'''
public class SmallestOrSubarrays {

    public int[] smallestSubarrays(int[] nums) {
        int n = nums.length;
        int[] next = new int[30], out = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int end = i;
            for (int b = 0; b < 30; b++) {
                if ((nums[i] >> b & 1) == 1) next[b] = i;
                end = Math.max(end, next[b]);
            }
            out[i] = end - i + 1;
        }
        return out;
    }
}
''',
test=r'''
class SmallestOrSubarraysTest {

    private final SmallestOrSubarrays solution = new SmallestOrSubarrays();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 3, 2, 2, 1}, solution.smallestSubarrays(new int[]{1, 0, 2, 1, 3}));
        assertArrayEquals(new int[]{2, 1}, solution.smallestSubarrays(new int[]{1, 2}));
        assertArrayEquals(new int[]{1, 1}, solution.smallestSubarrays(new int[]{0, 0}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, W = Math.max(1, Math.max(...a).toString(2).length), X = new Array(W).fill('–'), R = a.map(() => ''); A.step('Go from right to left.', A.arr('nums', a), A.arr('in binary', a.map(x => x.toString(2).padStart(W, '0')))); for (let i = n - 1; i >= 0; i--) { const h = {}; for (let b = 0; b < W; b++) if ((a[i] >> b) & 1) { X[b] = i; h[b] = 'ok'; } const e = Math.max(i, ...X.filter(x => x !== '–')); R[i] = e - i + 1; A.step(`Index ${i}, value ${a[i]}: the farthest needed position is ${e}, length ${R[i]}.`, A.arr('nums', a, { range: [i, e], hl: { [i]: 'cur' } }), A.arr('next index of bit', X, { hl: h }), A.arr('lengths', R, { hl: { [i]: 'ok' } })); } A.step('All lengths.', A.arr('Result', R));
}
A.scenario('Bits far apart', '[1,0,2,1,3]', () => run([1, 0, 2, 1, 3]));
A.scenario('One number has all bits', '[4,1,7,2,0]', () => run([4, 1, 7, 2, 0]));
'''),

P(num=1769, slug="minimum-number-of-operations-to-move-all-balls-to-each-box", title="Minimum Number of Operations to Move All Balls to Each Box", diff="Medium", topic="Prefix Sum", cls="MoveAllBalls",
idea="One box further, every ball on this side costs one operation more.",
vname="Cost grows by the number of balls",
variants=[dict(
name="Add up all distances",
idea="Sum the distances of all balls for each box.",
approach=r'''
**Brute force.** A ball in box `j` needs `|i - j|` operations to box `i`.

* Time: **O(n²)** — all pairs of boxes.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class MoveAllBalls {

    public int[] minOperations(String boxes) {
        int n = boxes.length();
        int[] out = new int[n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) if (boxes.charAt(j) == '1') out[i] += Math.abs(i - j);
        return out;
    }
}
''',
trace=r'''
function run(s) {
  const B = [...s].flatMap((c, i) => (c === '1' ? [i] : [])), R = [...s].map(() => ''); A.step(`Balls lie in the boxes ${B.join(', ')}.`, A.chars('boxes', s, { hl: Object.fromEntries(B.map(i => [i, 'alt'])) })); for (let i = 0; i < s.length; i++) { const D = B.map(j => Math.abs(i - j)); R[i] = D.reduce((a, b) => a + b, 0); A.step(`Box ${i}: ${D.join(' + ')} = ${R[i]}.`, A.chars('boxes', s, { hl: { ...Object.fromEntries(B.map(j => [j, 'alt'])), [i]: 'cur' } }), A.arr('operations', R, { hl: { [i]: 'ok' } })); } A.step('All boxes.', A.arr('Result', R));
}
A.scenario('Three balls', '"001011"', () => run('001011'));
''',
)],
spec=r'''
`boxes[i]` is `'1'` if box `i` holds a ball. One operation moves a ball to a neighbouring box. Return for each box how many operations bring all balls into it, always starting from the original state.

**Example**
```
"110"    → [1,1,3]
"001011" → [11,8,5,4,3,4]
```

**Constraints**
* `1 <= n <= 2000`
''',
approach=r'''
**Two directions.** From left to right: `balls` is the number of balls on the left, `cost` the operations to bring them here. For the next box, `cost` grows by `balls`. Do the same from the right and add both.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class MoveAllBalls {

    public int[] minOperations(String boxes) {
        int n = boxes.length();
        int[] out = new int[n];
        for (int i = 0, balls = 0, cost = 0; i < n; i++) {
            out[i] += cost;
            balls += boxes.charAt(i) - '0';
            cost += balls;
        }
        for (int i = n - 1, balls = 0, cost = 0; i >= 0; i--) {
            out[i] += cost;
            balls += boxes.charAt(i) - '0';
            cost += balls;
        }
        return out;
    }
}
''',
test=r'''
class MoveAllBallsTest {

    private final MoveAllBalls solution = new MoveAllBalls();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 1, 3}, solution.minOperations("110"));
        assertArrayEquals(new int[]{11, 8, 5, 4, 3, 4}, solution.minOperations("001011"));
        assertArrayEquals(new int[]{0}, solution.minOperations("1"));
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, R = new Array(n).fill(0); A.step('First collect the balls from the left.', A.chars('boxes', s), A.arr('operations', R)); for (const d of [1, -1]) { let b = 0, c = 0; for (let k = 0; k < n; k++) { const i = d > 0 ? k : n - 1 - k; R[i] += c; A.step(`Box ${i}: ${b} ball${b === 1 ? '' : 's'} from the ${d > 0 ? 'left' : 'right'} cost ${c}.`, A.chars('boxes', s, { range: d > 0 ? [0, i] : [i, n - 1], hl: { [i]: 'cur' } }), A.arr('operations', R, { hl: { [i]: 'ok' } }), A.vars({ balls: b, cost: c })); b += +s[i]; c += b; } } A.step('Both directions are added.', A.arr('Result', R));
}
A.scenario('Three balls', '"001011"', () => run('001011'));
A.scenario('Balls on the left', '"1100"', () => run('1100'));
'''),

P(num=1608, slug="special-array-with-x-elements-greater-than-or-equal-x", title="Special Array With X Elements Greater Than or Equal X", diff="Easy", topic="Counting", cls="SpecialArray",
idea="x can be at most n, so count the numbers by value and add up from the top.",
vname="Count from the right",
variants=[dict(
name="Try each x",
idea="Count the sufficiently large numbers for every candidate.",
approach=r'''
**Brute force.** Test all `x` from 1 to `n`.

* Time: **O(n²)** — one pass per candidate.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SpecialArray {

    public int specialArray(int[] nums) {
        for (int x = 1; x <= nums.length; x++) {
            int atLeast = 0;
            for (int v : nums) if (v >= x) atLeast++;
            if (atLeast == x) return x;
        }
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Test each x from 1 on.', A.arr('nums', a)); for (let x = 1; x <= a.length; x++) { const t = a.filter(v => v >= x).length, o = t === x; A.step(`x = ${x}: ${t} number${t === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((v, i) => [i, v >= x ? (o ? 'ok' : 'cur') : ''])) }), A.vars({ x, atLeast: t })); if (o) { A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } A.step('Not special.', A.text('Result', -1, 'bad'));
}
A.scenario('Special', '[0,4,3,0,4]', () => run([0, 4, 3, 0, 4]));
A.scenario('Not special', '[3,6,7,7,0]', () => run([3, 6, 7, 7, 0]));
''',
), dict(
name="Sort and compare",
idea="In the sorted array, the number of large values can be read off the index.",
approach=r'''
**Gap between two neighbours.** After sorting, `n - i` numbers begin at index `i`. For `x = n - i`, all of them must be at least `x`, and the number before index `i` must be smaller than `x`.

* Time: **O(n log n)** — sorting, then one pass.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class SpecialArray {

    public int specialArray(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        for (int i = 0; i < sorted.length; i++) {
            int x = sorted.length - i;
            if (sorted[i] >= x && (i == 0 || sorted[i - 1] < x)) return x;
        }
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y), n = s.length; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them.', A.arr('sorted', s)); for (let i = 0; i < n; i++) { const x = n - i, p = s[i] >= x, q = i === 0 || s[i - 1] < x; A.step(`x = ${x}: ${s[i]} ${p ? 'is large enough' : 'is too small'}${p ? (q ? ', and the one before is smaller' : ', but the one before as well') : ''}.`, A.arr('sorted', s, { range: [i, n - 1], hl: { [i]: p ? 'ok' : 'bad', [i - 1]: q ? 'sel' : 'bad' } })); if (p && q) { A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } A.step('Not special.', A.text('Result', -1, 'bad'));
}
A.scenario('Special', '[0,4,3,0,4]', () => run([0, 4, 3, 0, 4]));
A.scenario('Not special', '[3,6,7,7,0]', () => run([3, 6, 7, 7, 0]));
''',
)],
spec=r'''
Return the number `x` for which exactly `x` numbers of the array are greater than or equal to `x`, or `-1`. There is at most one such `x`.

**Example**
```
[3,5]       → 2
[0,0]       → -1
[0,4,3,0,4] → 3
```

**Constraints**
* `1 <= n <= 100`, values up to `1000`
''',
approach=r'''
**Buckets.** Numbers above `n` can be counted as `n`, because `x` is never larger than `n`. Going down from `x = n`, `atLeast` grows by the numbers with exactly this value. If it equals `x`, the answer is found.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the buckets.
''',
tc="n", sc="n",
java=r'''
public class SpecialArray {

    public int specialArray(int[] nums) {
        int n = nums.length, atLeast = 0;
        int[] count = new int[n + 1];
        for (int v : nums) count[Math.min(v, n)]++;
        for (int x = n; x > 0; x--) {
            atLeast += count[x];
            if (atLeast == x) return x;
        }
        return -1;
    }
}
''',
test=r'''
class SpecialArrayTest {

    private final SpecialArray solution = new SpecialArray();

    @Test
    void examples() {
        assertEquals(2, solution.specialArray(new int[]{3, 5}));
        assertEquals(-1, solution.specialArray(new int[]{0, 0}));
        assertEquals(3, solution.specialArray(new int[]{0, 4, 3, 0, 4}));
        assertEquals(-1, solution.specialArray(new int[]{3, 6, 7, 7, 0}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, C = new Array(n + 1).fill(0); let t = 0; a.forEach(v => C[Math.min(v, n)]++); A.step(`Values above ${n} count as ${n}.`, A.arr('nums', a), A.arr('count', C)); for (let x = n; x > 0; x--) { t += C[x]; const o = t === x; A.step(`x = ${x}: ${t} number${t === 1 ? ' is' : 's are'} at least ${x}${o ? '. This fits' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((v, i) => [i, v >= x ? (o ? 'ok' : 'cur') : ''])) }), A.arr('count', C, { range: [x, n] }), A.vars({ atLeast: t })); if (o) { A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } A.step('No x fits.', A.arr('count', C)); A.step('Not special.', A.text('Result', -1, 'bad'));
}
A.scenario('Special', '[0,4,3,0,4]', () => run([0, 4, 3, 0, 4]));
A.scenario('Not special', '[3,6,7,7,0]', () => run([3, 6, 7, 7, 0]));
'''),
]
