PROBLEMS = [
P(num=1392, slug="longest-happy-prefix", title="Longest Happy Prefix", diff="Hard", topic="String Matching", cls="HappyPrefix",
idea="The last value of the KMP prefix function is exactly the length that is asked for.",
vname="Prefix function",
variants=[dict(
name="Compare every length",
idea="Test each length from the longest to the shortest.",
approach=r'''
**Brute force.** `regionMatches` compares both parts without copying them.

* Time: **O(n²)** — up to `n` comparisons of up to `n` letters.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class HappyPrefix {

    public String longestPrefix(String s) {
        int length = s.length() - 1;
        while (length > 0 && !s.regionMatches(0, s, s.length() - length, length)) length--;
        return s.substring(0, length);
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length; A.step('Begin with the longest possible length.', A.chars('s', s)); let l = n - 1; for (; l; l--) { const p = s.slice(0, l), q = s.slice(n - l), o = p === q; A.step(`Length ${l}: ${p} and ${q} are ${o ? 'equal' : 'different'}.`, A.chars('prefix', s, { range: [0, l - 1], hl: Object.fromEntries([...Array(l).keys()].map(i => [i, o ? 'ok' : 'cur'])) }), A.chars('suffix', s, { range: [n - l, n - 1], hl: Object.fromEntries([...Array(l).keys()].map(i => [n - l + i, o ? 'ok' : 'cur'])) })); if (o) break; } A.step(l ? `Longest happy prefix: ${s.slice(0, l)}.` : 'There is no happy prefix.', A.text('Result', JSON.stringify(s.slice(0, l)), l ? 'ok' : 'bad'));
}
A.scenario('Only one letter', '"level"', () => run('level'));
A.scenario('Nothing fits', '"abcde"', () => run('abcde'));
''',
), dict(
name="Rolling hash",
idea="Grow the hashes of prefix and suffix by one letter at a time.",
approach=r'''
**Two hashes.** The prefix gets its new letter at the end: multiply, then add. The suffix gets it in front: add the letter times a power. Equal hashes mark a candidate; it is confirmed by a real comparison.

* Time: **O(n)** — expected; each step is constant and false candidates are very rare. Strings with many borders need further comparisons.
* Space: **O(1)** — two hashes and one power.
''',
tc="n", sc="1",
java=r'''
public class HappyPrefix {

    public String longestPrefix(String s) {
        final long mod = 1_000_000_007, base = 131;
        long prefix = 0, suffix = 0, power = 1;
        int n = s.length(), best = 0;
        for (int length = 1; length < n; length++) {
            prefix = (prefix * base + s.charAt(length - 1)) % mod;
            suffix = (suffix + s.charAt(n - length) * power) % mod;
            power = power * base % mod;
            if (prefix == suffix && s.regionMatches(0, s, n - length, length)) best = length;
        }
        return s.substring(0, best);
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, M = 10007, B = 31, v = c => c.charCodeAt(0) - 96; let p = 0, q = 0, w = 1, b = 0; A.step('Both hashes start at 0. (Shown with small numbers.)', A.chars('s', s)); for (let l = 1; l < n; l++) { p = (p * B + v(s[l - 1])) % M; q = (q + v(s[n - l]) * w) % M; w = w * B % M; const o = p === q; if (o) b = l; A.step(`Length ${l}: ${p} and ${q}${o ? ', equal' : ''}.`, A.chars('s', s, { hl: { ...Object.fromEntries([...Array(l).keys()].map(i => [n - 1 - i, 'alt'])), [l - 1]: o ? 'ok' : 'cur' } }), A.vars({ prefix: p, suffix: q, best: b })); } A.step(b ? `Longest happy prefix: ${s.slice(0, b)}.` : 'There is no happy prefix.', A.text('Result', JSON.stringify(s.slice(0, b)), b ? 'ok' : 'bad'));
}
A.scenario('Two candidates', '"ababab"', () => run('ababab'));
''',
)],
spec=r'''
A happy prefix is a non-empty prefix of `s` that is also a suffix, but not the whole string. Return the longest one, or `""`.

**Example**
```
"level"  → "l"
"ababab" → "abab"
```

**Constraints**
* `1 <= s.length <= 10^5`
''',
approach=r'''
**Extend or fall back.** `border[i]` is the length of the longest prefix that also ends at index `i`. If the next letter continues the current border, it grows by one. Otherwise, try the next shorter one, which is the border of the border.

* Time: **O(n)** — every fall back is paid for by an earlier extension.
* Space: **O(n)** — the border lengths.
''',
tc="n", sc="n",
java=r'''
public class HappyPrefix {

    public String longestPrefix(String s) {
        int[] border = new int[s.length()];
        for (int i = 1, length = 0; i < s.length(); i++) {
            while (length > 0 && s.charAt(i) != s.charAt(length)) length = border[length - 1];
            if (s.charAt(i) == s.charAt(length)) length++;
            border[i] = length;
        }
        return s.substring(0, border[s.length() - 1]);
    }
}
''',
test=r'''
class HappyPrefixTest {

    private final HappyPrefix solution = new HappyPrefix();

    @Test
    void examples() {
        assertEquals("l", solution.longestPrefix("level"));
        assertEquals("abab", solution.longestPrefix("ababab"));
        assertEquals("", solution.longestPrefix("a"));
        assertEquals("aabaa", solution.longestPrefix("aabaabaa"));
    }
}
''',
trace=r'''
function run(s) {
  const B = [0]; let l = 0; const V = (i, h) => [A.chars('s', s, { hl: h }), A.arr('border', B, { hl: { [i]: 'cur' } })]; A.step('A single letter has no border.', V(0, { 0: 'cur' })); for (let i = 1; i < s.length; i++) { const b = []; while (l && s[i] !== s[l]) { l = B[l - 1]; b.push(l); } const o = s[i] === s[l]; if (o) l++; B[i] = l; A.step(`Index ${i}, ${s[i]}: ${b.length ? `fall back to length ${b.join(', ')}, ` : ''}${o ? `the border grows to ${l}` : 'no border'}.`, V(i, { ...Object.fromEntries([...Array(l).keys()].flatMap(k => [[k, 'ok'], [i - k, 'alt']])), ...(l ? {} : { [i]: 'bad' }) })); } A.step(l ? `The prefix of length ${l} is also the suffix.` : 'There is no happy prefix.', A.text('Result', JSON.stringify(s.slice(0, l)), l ? 'ok' : 'bad'));
}
A.scenario('Overlapping prefix and suffix', '"ababab"', () => run('ababab'));
A.scenario('Falling back', '"aabaaab"', () => run('aabaaab'));
'''),

P(num=2259, slug="remove-digit-from-number-to-maximize-result", title="Remove Digit From Number to Maximize Result", diff="Easy", topic="Greedy", cls="RemoveDigit",
idea="Removing the digit helps most at the first place where a larger digit follows.",
vname="First smaller neighbour",
variants=[dict(
name="Try all removals",
idea="Build each possible result and keep the largest.",
approach=r'''
**Brute force.** All candidates have equal length, so comparing texts is the same as comparing numbers.

* Time: **O(n²)** — up to `n` candidates of length `n`.
* Space: **O(n)** — the candidates.
''',
tc="n2", sc="n",
java=r'''
public class RemoveDigit {

    public String removeDigit(String number, char digit) {
        String best = "";
        for (int i = 0; i < number.length(); i++) {
            if (number.charAt(i) != digit) continue;
            String candidate = number.substring(0, i) + number.substring(i + 1);
            if (candidate.compareTo(best) > 0) best = candidate;
        }
        return best;
    }
}
''',
trace=r'''
function run(s, d) {
  let b = ''; A.step(`Remove each ${d} once.`, A.chars('number', s)); [...s].forEach((c, i) => { if (c !== d) return; const t = s.slice(0, i) + s.slice(i + 1), o = t > b; if (o) b = t; A.step(`Without index ${i}: ${t}${o ? ', the best so far' : ''}.`, A.chars('number', s, { hl: { [i]: 'bad' } }), A.vars({ candidate: t, best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three candidates', '"53525", digit 5', () => run('53525', '5'));
''',
)],
spec=r'''
Remove exactly one occurrence of `digit` from `number` so that the result is as large as possible.

**Example**
```
"123", '3'  → "12"
"1231", '1' → "231"
"551", '5'  → "51"
```

**Constraints**
* `2 <= number.length <= 100`, digits 1 to 9
''',
approach=r'''
**Compare with the next digit.** All results have the same length, so the first difference decides. After the removal, the next digit moves to this place. If it is larger, the result improves, and earlier is better. If this never happens, each removal makes the number smaller at some place, so take the last occurrence.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class RemoveDigit {

    public String removeDigit(String number, char digit) {
        int cut = -1;
        for (int i = 0; i < number.length(); i++) {
            if (number.charAt(i) != digit) continue;
            cut = i;
            if (i + 1 < number.length() && number.charAt(i + 1) > digit) break;
        }
        return number.substring(0, cut) + number.substring(cut + 1);
    }
}
''',
test=r'''
class RemoveDigitTest {

    private final RemoveDigit solution = new RemoveDigit();

    @Test
    void examples() {
        assertEquals("12", solution.removeDigit("123", '3'));
        assertEquals("231", solution.removeDigit("1231", '1'));
        assertEquals("51", solution.removeDigit("551", '5'));
        assertEquals("7353", solution.removeDigit("73535", '5'));
    }
}
''',
trace=r'''
function run(s, d) {
  let c = -1; const n = s.length; A.step(`Which ${d} should go?`, A.chars('number', s, { hl: Object.fromEntries([...s].flatMap((x, i) => (x === d ? [[i, 'sel']] : []))) })); for (let i = 0; i < n; i++) { if (s[i] !== d) continue; c = i; const b = i + 1 < n && s[i + 1] > d; A.step(i + 1 < n ? `Index ${i}: the next digit ${s[i + 1]} is ${b ? 'larger, remove here' : `not larger than ${d}`}.` : `Index ${i}: the last digit, nothing follows.`, A.chars('number', s, { hl: { [i]: 'cur', [i + 1]: b ? 'ok' : 'bad' } })); if (b) break; } const r = s.slice(0, c) + s.slice(c + 1); A.step(`Remove index ${c}.`, A.chars('number', s, { hl: { [c]: 'bad' } }), A.chars('result', r)); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('A larger digit follows', '"53525", digit 5', () => run('53525', '5'));
A.scenario('Early improvement', '"1231", digit 1', () => run('1231', '1'));
'''),

P(num=3488, slug="closest-equal-element-queries", title="Closest Equal Element Queries", diff="Medium", topic="Hash Map", cls="ClosestEqualElement",
idea="Walk around the circle twice and remember where each value was seen last.",
vname="Two rounds in each direction",
variants=[dict(
name="Search outwards",
idea="From each query index, look at distance 1, 2, 3, … on both sides.",
approach=r'''
**Brute force.** Half a round is enough, because then both sides meet.

* Time: **O(q · n)** — up to `n / 2` steps per query.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class ClosestEqualElement {

    public List<Integer> solveQueries(int[] nums, int[] queries) {
        int n = nums.length;
        List<Integer> out = new ArrayList<>();
        for (int q : queries) {
            int d = 1;
            while (2 * d <= n && nums[(q + d) % n] != nums[q] && nums[(q - d + n) % n] != nums[q]) d++;
            out.add(2 * d <= n ? d : -1);
        }
        return out;
    }
}
''',
trace=r'''
function run(a, Q) {
  const n = a.length, R = []; A.step(`Queries: ${Q.join(', ')}.`, A.arr('nums', a)); for (const q of Q) { let d = 1, f = false; for (; 2 * d <= n; d++) { const i = (q + d) % n, j = (q - d + n) % n; f = a[i] === a[q] || a[j] === a[q]; A.step(`Query ${q}, distance ${d}: ${a[j]} on the left, ${a[i]} on the right.`, A.arr('nums', a, { hl: { [i]: a[i] === a[q] ? 'ok' : 'sel', [j]: a[j] === a[q] ? 'ok' : 'sel', [q]: 'cur' } }), A.arr('answers', R)); if (f) break; } R.push(f ? d : -1); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Several equal values', '7 numbers', () => run([1, 3, 1, 4, 1, 3, 2], [0, 3, 5]));
''',
)],
spec=r'''
`nums` is circular. For each query index `q`, return the smallest distance to another index with the same value, or `-1` if there is none.

**Example**
```
[1,3,1,4,1,3,2], queries [0,3,5] → [2,-1,3]
[1,2,3,4], queries [0,1,2,3]     → [-1,-1,-1,-1]
```

**Constraints**
* up to `10^5` numbers and queries
''',
approach=r'''
**Last occurrence.** Going through `2n` positions, the previous position with the same value is known from a map. Its distance counts for both indices, as the closest one before and after. If the distance is `n`, it is the same element again, so there is no other one.

* Time: **O(n + q)** — two rounds, then one lookup per query.
* Space: **O(n)** — map and distances.
''',
tc="n", sc="n",
java=r'''
public class ClosestEqualElement {

    public List<Integer> solveQueries(int[] nums, int[] queries) {
        int n = nums.length;
        int[] distance = new int[n];
        Arrays.fill(distance, n);
        MyHashMap<Integer, Integer> last = new MyHashMap<>();
        for (int i = 0; i < 2 * n; i++) {
            Integer before = last.put(nums[i % n], i);
            if (before == null) continue;
            distance[i % n] = Math.min(distance[i % n], i - before);
            distance[before % n] = Math.min(distance[before % n], i - before);
        }
        List<Integer> out = new ArrayList<>();
        for (int q : queries) out.add(distance[q] == n ? -1 : distance[q]);
        return out;
    }
}
''',
test=r'''
class ClosestEqualElementTest {

    private final ClosestEqualElement solution = new ClosestEqualElement();

    @Test
    void examples() {
        assertEquals(List.of(2, -1, 3), solution.solveQueries(new int[]{1, 3, 1, 4, 1, 3, 2}, new int[]{0, 3, 5}));
        assertEquals(List.of(-1, -1, -1, -1), solution.solveQueries(new int[]{1, 2, 3, 4}, new int[]{0, 1, 2, 3}));
        assertEquals(List.of(1, 1), solution.solveQueries(new int[]{6, 6}, new int[]{0, 1}));
        assertEquals(List.of(1), solution.solveQueries(new int[]{5, 2, 3, 5}, new int[]{3}));
    }
}
''',
trace=r'''
function run(a, Q) {
  const n = a.length, D = a.map(() => n), M = {}; A.step(`Distance ${n} means: only the element itself.`, A.arr('nums', a), A.arr('distance', D)); for (let i = 0; i < 2 * n; i++) { const x = a[i % n], b = M[x]; M[x] = i; if (b !== undefined) { D[i % n] = Math.min(D[i % n], i - b); D[b % n] = Math.min(D[b % n], i - b); } A.step(`Position ${i}${i >= n ? ` is index ${i % n}` : ''}: ${x} was ${b === undefined ? 'not seen yet' : `last at ${b}, distance ${i - b}`}.`, A.arr('nums', a, { hl: { [b === undefined ? -1 : b % n]: 'ok', [i % n]: 'cur' } }), A.arr('distance', D, { hl: { [i % n]: 'cur' } }), A.map('last position', M, { hl: x })); } const R = Q.map(q => (D[q] === n ? -1 : D[q])); A.step(`Answer the queries ${Q.join(', ')}.`, A.arr('distance', D, { hl: Object.fromEntries(Q.map(q => [q, D[q] === n ? 'bad' : 'ok'])) }), A.arr('Result', R));
}
A.scenario('Several equal values', '7 numbers', () => run([1, 3, 1, 4, 1, 3, 2], [0, 3, 5]));
A.scenario('Closest one across the border', '4 numbers', () => run([5, 2, 3, 5], [3, 1]));
'''),

P(num=3418, slug="maximum-amount-of-money-robot-can-earn", title="Maximum Amount of Money Robot Can Earn", diff="Medium", topic="Multidimensional DP", cls="RobotMoney",
idea="Keep the best profit with zero, one or two robbers neutralized.",
vname="Three values per cell",
variants=[dict(
name="Recursion with memory",
idea="Ask for the best profit from a cell to the goal.",
approach=r'''
**Top down.** The state is the cell and the number of neutralizations left. Each state is computed once and stored.

* Time: **O(m · n)** — three states per cell.
* Space: **O(m · n)** — memory and recursion depth `m + n`.
''',
tc="n2", sc="n2",
java=r'''
public class RobotMoney {

    private int[][] coins;
    private Integer[][][] memo;

    public int maximumAmount(int[][] coins) {
        this.coins = coins;
        memo = new Integer[coins.length][coins[0].length][3];
        return profit(0, 0, 2);
    }

    private int profit(int r, int c, int left) {
        int m = coins.length, n = coins[0].length;
        if (r == m || c == n) return Integer.MIN_VALUE / 2;
        if (memo[r][c][left] != null) return memo[r][c][left];
        boolean goal = r == m - 1 && c == n - 1;
        int best = coins[r][c] + (goal ? 0 : Math.max(profit(r + 1, c, left), profit(r, c + 1, left)));
        if (coins[r][c] < 0 && left > 0)
            best = Math.max(best, goal ? 0 : Math.max(profit(r + 1, c, left - 1), profit(r, c + 1, left - 1)));
        return memo[r][c][left] = best;
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, M = {}; let h = 0; A.step('Best profit from the start to the goal with two neutralizations?', A.grid('coins', G)); const f = (r, c, l) => { if (r === m || c === n) return -1e9; const k = [r, c, l].join(); if (k in M) { h++; return M[k]; } const g = r === m - 1 && c === n - 1, w = q => (g ? 0 : Math.max(f(r + 1, c, q), f(r, c + 1, q))); let b = G[r][c] + w(l); if (G[r][c] < 0 && l) b = Math.max(b, w(l - 1)); M[k] = b; A.step(`From cell ${r}, ${c} with ${l} left: ${b}.`, A.grid('coins', G, { hl: { [`${r},${c}`]: 'cur' } }), A.grid(`profit with ${l} left`, G.map((q, i) => q.map((_, j) => M[[i, j, l].join()] ?? '')), { hl: { [`${r},${c}`]: 'ok' } }), A.vars({ 'stored states': Object.keys(M).length, 'found in memory': h })); return b; }; const r = f(0, 0, 2); A.step(`Largest profit ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Robbers on the way', '3 × 3', () => run([[0, 1, -1], [1, -2, 3], [2, -3, 4]]));
''',
)],
spec=r'''
A robot goes from the upper left to the lower right cell, only right or down. It collects positive values and loses negative ones to robbers. It may neutralize the robbers in at most 2 cells, which then cost nothing. Return the largest profit (it can be negative).

**Example**
```
[[0,1,-1],[1,-2,3],[2,-3,4]] → 8
[[10,10,10],[10,10,10]]      → 40
```

**Constraints**
* up to `500 × 500` cells
''',
approach=r'''
**DP with a counter.** `best[c][k]` is the largest profit at column `c` of the current row with at most `k` neutralized cells. Come from above or from the left with the same `k` and take the value; if it is negative, coming with `k - 1` and taking nothing is another choice. One row is enough.

* Time: **O(m · n)** — three values per cell.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class RobotMoney {

    public int maximumAmount(int[][] coins) {
        int n = coins[0].length;
        int[][] best = new int[n + 1][3]; // best[0]: border on the left
        for (int[] b : best) Arrays.fill(b, Integer.MIN_VALUE / 2);
        Arrays.fill(best[1], 0); // so that the first cell has a predecessor
        for (int[] row : coins) {
            for (int c = 1; c <= n; c++) {
                for (int k = 2; k >= 0; k--) {
                    int value = Math.max(best[c][k], best[c - 1][k]) + row[c - 1];
                    if (k > 0) value = Math.max(value, Math.max(best[c][k - 1], best[c - 1][k - 1]));
                    best[c][k] = value;
                }
            }
        }
        return best[n][2];
    }
}
''',
test=r'''
class RobotMoneyTest {

    private final RobotMoney solution = new RobotMoney();

    @Test
    void examples() {
        assertEquals(8, solution.maximumAmount(new int[][]{{0, 1, -1}, {1, -2, 3}, {2, -3, 4}}));
        assertEquals(40, solution.maximumAmount(new int[][]{{10, 10, 10}, {10, 10, 10}}));
        assertEquals(0, solution.maximumAmount(new int[][]{{-5}}));
        assertEquals(-3, solution.maximumAmount(new int[][]{{-5, -3, -4}}));
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, L = -1e9, T = [0, 1, 2].map(() => G.map(r => r.map(() => ''))), g = (k, r, c) => (r < 0 || c < 0 ? (r + c === -1 && (r === 0 || c === 0) ? 0 : L) : T[k][r][c]); A.step('Values of the cells; negative ones are robbers.', A.grid('coins', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { const F = r || c ? k => Math.max(r ? T[k][r - 1][c] : L, c ? T[k][r][c - 1] : L) : () => 0; for (let k = 0; k < 3; k++) T[k][r][c] = Math.max(F(k) + G[r][c], k ? F(k - 1) : L); A.step(`Value ${G[r][c]}: best profit ${T[0][r][c]} without help, ${T[1][r][c]} with one, ${T[2][r][c]} with two neutralized cells.`, A.grid('coins', G, { hl: { [`${r},${c}`]: G[r][c] < 0 ? 'bad' : 'cur' } }), T.map((t, k) => A.grid(`up to ${k} neutralized`, t, { hl: { [`${r},${c}`]: 'cur' } }))); } const x = T[2][m - 1][n - 1]; A.step(`Largest profit ${x}.`, A.text('Result', x, x < 0 ? 'bad' : 'ok'));
}
A.scenario('Robbers on the way', '3 × 3', () => run([[0, 1, -1], [1, -2, 3], [2, -3, 4]]));
A.scenario('Three robbers in a row', '1 × 4', () => run([[-5, -3, 2, -4]]));
'''),

P(num=1465, slug="maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts", title="Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts", diff="Medium", topic="Sorting", cls="LargestCakePiece",
idea="The largest piece lies between the widest gap of horizontal and the widest gap of vertical cuts.",
vname="Largest gap in each direction",
variants=[dict(
name="Look at every piece",
idea="Compute the area of all pieces.",
approach=r'''
**Brute force.** After sorting, go through all pairs of neighbouring horizontal and vertical cuts.

* Time: **O(n · m)** — one area per piece.
* Space: **O(n + m)** — the cut positions with both edges.
''',
tc="n2", sc="n",
java=r'''
public class LargestCakePiece {

    public int maxArea(int h, int w, int[] horizontalCuts, int[] verticalCuts) {
        int[] rows = edges(h, horizontalCuts), cols = edges(w, verticalCuts);
        long best = 0;
        for (int r = 1; r < rows.length; r++)
            for (int c = 1; c < cols.length; c++) best = Math.max(best, (long) (rows[r] - rows[r - 1]) * (cols[c] - cols[c - 1]));
        return (int) (best % 1_000_000_007);
    }

    private int[] edges(int size, int[] cuts) {
        int[] all = Arrays.copyOf(cuts, cuts.length + 2); // one 0 for the first edge
        all[cuts.length] = size;
        Arrays.sort(all);
        return all;
    }
}
''',
trace=r'''
function run(h, w, H, V) {
  const s = (z, C) => [0, ...C, z].sort((a, b) => a - b), R = s(h, H), C = s(w, V), G = R.slice(1).map(() => C.slice(1).map(() => '')); let b = 0, k = ''; A.step('Cut positions with both edges.', A.arr('horizontal', R), A.arr('vertical', C)); G.forEach((g, i) => g.forEach((_, j) => { const x = (R[i + 1] - R[i]) * (C[j + 1] - C[j]); G[i][j] = x; if (x > b) { b = x; k = `${i},${j}`; } A.step(`Piece ${R[i + 1] - R[i]} · ${C[j + 1] - C[j]} = ${x}.`, A.grid('areas', G, { hl: { [`${i},${j}`]: 'cur', [k]: 'ok' } }), A.vars({ best: b })); })); A.step(`Largest piece ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Several cuts', '5 × 4', () => run(5, 4, [1, 2, 4], [1, 3]));
''',
)],
spec=r'''
A cake of size `h × w` is cut completely at all given horizontal and vertical positions. Return the area of the largest piece modulo `10^9 + 7`.

**Example**
```
h = 5, w = 4, [1,2,4], [1,3] → 4
h = 5, w = 4, [3,1], [1]     → 6
```

**Constraints**
* `2 <= h, w <= 10^9`, up to `10^5` cuts per direction
''',
approach=r'''
**Both directions are independent.** Every horizontal strip crosses every vertical one, so the largest height and the largest width appear together in one piece. Sort the cuts and look at neighbouring distances, including both edges. Multiply as `long` and take the remainder only at the end.

* Time: **O(n log n + m log m)** — sorting.
* Space: **O(n + m)** — sorted copies.
''',
tc="nlogn", sc="n",
java=r'''
public class LargestCakePiece {

    public int maxArea(int h, int w, int[] horizontalCuts, int[] verticalCuts) {
        return (int) ((long) widest(h, horizontalCuts) * widest(w, verticalCuts) % 1_000_000_007);
    }

    private int widest(int size, int[] cuts) {
        int[] sorted = cuts.clone();
        Arrays.sort(sorted);
        int best = size - sorted[sorted.length - 1], before = 0;
        for (int cut : sorted) {
            best = Math.max(best, cut - before);
            before = cut;
        }
        return best;
    }
}
''',
test=r'''
class LargestCakePieceTest {

    private final LargestCakePiece solution = new LargestCakePiece();

    @Test
    void examples() {
        assertEquals(4, solution.maxArea(5, 4, new int[]{1, 2, 4}, new int[]{1, 3}));
        assertEquals(6, solution.maxArea(5, 4, new int[]{3, 1}, new int[]{1}));
        assertEquals(9, solution.maxArea(5, 4, new int[]{3}, new int[]{3}));
        assertEquals(81, solution.maxArea(1000000000, 1000000000, new int[]{2}, new int[]{2}));
    }
}
''',
trace=r'''
function run(h, w, H, V) {
  A.step(`The cake is ${h} high and ${w} wide.`, A.arr('horizontal cuts', H), A.arr('vertical cuts', V)); const f = (s, C, n) => { const a = [0, ...C.slice().sort((x, y) => x - y), s]; let b = 0; A.step(`Sort the ${n} cuts and add both edges.`, A.arr(n, a)); for (let i = 1; i < a.length; i++) { const d = a[i] - a[i - 1]; b = Math.max(b, d); A.step(`From ${a[i - 1]} to ${a[i]}: ${d}.`, A.arr(n, a, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ widest: b })); } return b; }; const x = f(h, H, 'horizontal'), y = f(w, V, 'vertical'), r = Number(BigInt(x) * BigInt(y) % 1000000007n); A.step(`${x} · ${y} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Several cuts', '5 × 4', () => run(5, 4, [1, 2, 4], [1, 3]));
A.scenario('Unsorted cuts', '9 × 8', () => run(9, 8, [6, 2], [7, 1, 3]));
'''),

P(num=2161, slug="partition-array-according-to-given-pivot", title="Partition Array According to Given Pivot", diff="Medium", topic="Two Pointers", cls="PivotPartition",
idea="Two pointers read in opposite directions, so both groups keep their order.",
vname="Fill from both ends",
variants=[dict(
name="Three passes",
idea="Copy the smaller, then the equal, then the larger numbers.",
approach=r'''
**Group by group.** Each pass reads from left to right, so the order is kept automatically.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class PivotPartition {

    public int[] pivotArray(int[] nums, int pivot) {
        int[] out = new int[nums.length];
        int next = 0;
        for (int group = -1; group <= 1; group++)
            for (int x : nums) if (Integer.compare(x, pivot) == group) out[next++] = x;
        return out;
    }
}
''',
trace=r'''
function run(a, p) {
  const R = a.map(() => ''); let k = 0; A.step(`Pivot ${p}.`, A.arr('nums', a)); [['smaller', x => x < p], ['equal', x => x === p], ['larger', x => x > p]].forEach(([n, f]) => { const h = {}, g = {}; a.forEach((x, i) => { if (f(x)) { h[i] = 'cur'; g[k] = 'ok'; R[k++] = x; } }); A.step(`Copy the ${n} numbers.`, A.arr('nums', a, { hl: h }), A.arr('out', R, { hl: g })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Pivot occurs twice', 'pivot = 10', () => run([9, 12, 5, 10, 14, 3, 10], 10));
''',
)],
spec=r'''
Rearrange `nums`: first all numbers below `pivot`, then those equal to it, then the larger ones. Smaller and larger numbers keep their relative order.

**Example**
```
[9,12,5,10,14,3,10], pivot = 10 → [9,5,3,10,10,12,14]
[-3,4,3,2], pivot = 2           → [-3,2,4,3]
```

**Constraints**
* up to `10^5` numbers
''',
approach=r'''
**One loop, two directions.** Reading from the left, write smaller numbers from the front. Reading from the right, write larger numbers from the back. Everything in between is the pivot.

* Time: **O(n)** — one loop.
* Space: **O(n)** — the result; keeping the order in place would be much slower.
''',
tc="n", sc="n",
java=r'''
public class PivotPartition {

    public int[] pivotArray(int[] nums, int pivot) {
        int n = nums.length, front = 0, back = n - 1;
        int[] out = new int[n];
        for (int i = 0, j = n - 1; i < n; i++, j--) {
            if (nums[i] < pivot) out[front++] = nums[i];
            if (nums[j] > pivot) out[back--] = nums[j];
        }
        while (front <= back) out[front++] = pivot;
        return out;
    }
}
''',
test=r'''
class PivotPartitionTest {

    private final PivotPartition solution = new PivotPartition();

    @Test
    void examples() {
        assertArrayEquals(new int[]{9, 5, 3, 10, 10, 12, 14}, solution.pivotArray(new int[]{9, 12, 5, 10, 14, 3, 10}, 10));
        assertArrayEquals(new int[]{-3, 2, 4, 3}, solution.pivotArray(new int[]{-3, 4, 3, 2}, 2));
        assertArrayEquals(new int[]{7}, solution.pivotArray(new int[]{7}, 7));
    }
}
''',
trace=r'''
function run(a, p) {
  const n = a.length, R = a.map(() => ''); let f = 0, b = n - 1; A.step(`Pivot ${p}: read from both ends.`, A.arr('nums', a), A.arr('out', R)); for (let i = 0, j = n - 1; i < n; i++, j--) { const h = {}, T = []; if (a[i] < p) { h[f] = 'ok'; R[f++] = a[i]; T.push(`${a[i]} is smaller, write it in front`); } if (a[j] > p) { h[b] = 'alt'; R[b--] = a[j]; T.push(`${a[j]} is larger, write it at the back`); } A.step(`${T.length ? T.join('; ') : `Left ${a[i]}, right ${a[j]}: nothing to write`}.`, A.arr('nums', a, { hl: { [j]: 'alt', [i]: 'cur' } }), A.arr('out', R, { hl: h })); } const h = {}; while (f <= b) { h[f] = 'cur'; R[f++] = p; } A.step('Fill the gap with the pivot.', A.arr('out', R, { hl: h })); A.step('Done.', A.arr('Result', R));
}
A.scenario('Pivot occurs twice', 'pivot = 10', () => run([9, 12, 5, 10, 14, 3, 10], 10));
A.scenario('Pivot occurs once', 'pivot = 2', () => run([-3, 4, 3, 2], 2));
'''),

P(num=821, slug="shortest-distance-to-a-character", title="Shortest Distance to a Character", diff="Easy", topic="Two Pointers", cls="DistanceToCharacter",
idea="The closest occurrence is either the last one on the left or the next one on the right.",
vname="Two passes",
variants=[dict(
name="Search from each index",
idea="Go outwards from every index until the character appears.",
approach=r'''
**Brute force.** Check distance 0, 1, 2, … on both sides.

* Time: **O(n²)** — up to `n` steps per index.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class DistanceToCharacter {

    public int[] shortestToChar(String s, char c) {
        int n = s.length();
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            int d = 0;
            while (!(i - d >= 0 && s.charAt(i - d) == c || i + d < n && s.charAt(i + d) == c)) d++;
            out[i] = d;
        }
        return out;
    }
}
''',
trace=r'''
function run(s, c) {
  const n = s.length, R = new Array(n).fill(''); A.step(`Search ${c} from each index.`, A.chars('s', s)); for (let i = 0; i < n; i++) { let d = 0; while (s[i - d] !== c && s[i + d] !== c) d++; R[i] = d; const j = s[i - d] === c ? i - d : i + d; A.step(`Index ${i}: found after ${d} step${d === 1 ? '' : 's'}.`, A.chars('s', s, { range: [Math.max(0, i - d), Math.min(n - 1, i + d)], hl: { [i]: 'cur', [j]: 'ok' } }), A.arr('distance', R, { hl: { [i]: 'ok' } })); } A.step('All distances.', A.arr('Result', R));
}
A.scenario('Several occurrences', '"loveleet", e', () => run('loveleet', 'e'));
''',
)],
spec=r'''
For each index of `s`, return the distance to the closest occurrence of the character `c`, which occurs at least once.

**Example**
```
"loveleetcode", 'e' → [3,2,1,0,1,0,0,1,2,2,1,0]
"aaab", 'b'         → [3,2,1,0]
```

**Constraints**
* `1 <= s.length <= 10^4`
''',
approach=r'''
**Left to right, then back.** The first pass stores the distance to the last occurrence seen. The second pass does the same from the right and keeps the smaller value.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class DistanceToCharacter {

    public int[] shortestToChar(String s, char c) {
        int n = s.length(), last = -n;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == c) last = i;
            out[i] = i - last;
        }
        last = 2 * n;
        for (int i = n - 1; i >= 0; i--) {
            if (s.charAt(i) == c) last = i;
            out[i] = Math.min(out[i], last - i);
        }
        return out;
    }
}
''',
test=r'''
class DistanceToCharacterTest {

    private final DistanceToCharacter solution = new DistanceToCharacter();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0}, solution.shortestToChar("loveleetcode", 'e'));
        assertArrayEquals(new int[]{3, 2, 1, 0}, solution.shortestToChar("aaab", 'b'));
        assertArrayEquals(new int[]{0, 1, 2}, solution.shortestToChar("bca", 'b'));
    }
}
''',
trace=r'''
function run(s, c) {
  const n = s.length, R = new Array(n).fill(''), D = new Array(n).fill(Infinity); A.step(`Distances to the closest ${c}.`, A.chars('s', s, { hl: Object.fromEntries([...s].flatMap((x, i) => (x === c ? [[i, 'alt']] : []))) })); let l = -Infinity; const V = i => [A.chars('s', s, { hl: { [Math.abs(l) === Infinity ? -1 : l]: 'ok', [i]: 'cur' } }), A.arr('distance', R, { hl: { [i]: 'cur' } })]; for (let i = 0; i < n; i++) { if (s[i] === c) l = i; D[i] = i - l; R[i] = D[i] === Infinity ? '∞' : D[i]; A.step(`Index ${i}, looking left: ${R[i]}.`, V(i)); } l = Infinity; for (let i = n - 1; i >= 0; i--) { if (s[i] === c) l = i; const o = l - i < D[i]; D[i] = Math.min(D[i], l - i); R[i] = D[i] === Infinity ? '∞' : D[i]; A.step(`Index ${i}, looking right: ${o ? `${l - i} is closer` : 'no improvement'}.`, V(i)); } A.step('All distances.', A.arr('Result', R));
}
A.scenario('Several occurrences', '"loveleet", e', () => run('loveleet', 'e'));
A.scenario('Only at the end', '"aaab", b', () => run('aaab', 'b'));
'''),

P(num=877, slug="stone-game", title="Stone Game", diff="Medium", topic="Math", cls="StoneGame",
idea="Alice can take all piles with an even index or all with an odd index, whichever is worth more.",
vname="The first player chooses the color",
variants=[dict(
name="Best difference per interval",
idea="Compute how many stones the player to move can be ahead at the end.",
approach=r'''
**Game DP.** `lead[i][j]` is the best difference for the player who moves with the piles `i … j` left. After taking one end, the opponent has the lead of the rest, so subtract it. This also works for variants of the game without the trick, for example with an odd number of piles.

* Time: **O(n²)** — two choices per interval.
* Space: **O(n²)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class StoneGame {

    public boolean stoneGame(int[] piles) {
        int n = piles.length;
        int[][] lead = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            lead[i][i] = piles[i];
            for (int j = i + 1; j < n; j++) lead[i][j] = Math.max(piles[i] - lead[i + 1][j], piles[j] - lead[i][j - 1]);
        }
        return lead[0][n - 1] > 0;
    }
}
''',
trace=r'''
function run(p) {
  const n = p.length, D = p.map(() => p.map(() => '')); A.step('Best lead of the player to move, for all intervals.', A.arr('piles', p)); for (let i = n - 1; i >= 0; i--) { D[i][i] = p[i]; for (let j = i + 1; j < n; j++) { const a = p[i] - D[i + 1][j], b = p[j] - D[i][j - 1]; D[i][j] = Math.max(a, b); A.step(`Piles ${i} to ${j}: left ${p[i]} − (${D[i + 1][j]}) = ${a}, right ${p[j]} − (${D[i][j - 1]}) = ${b}.`, A.arr('piles', p, { range: [i, j], hl: { [a >= b ? i : j]: 'ok' } }), A.grid('lead', D, { hl: { [`${i},${j}`]: 'cur' } })); } } const w = D[0][n - 1]; A.step(`Alice is ahead by ${w}.`, A.text('Result', w > 0, w > 0 ? 'ok' : 'bad'));
}
A.scenario('Four piles', '[3,7,2,3]', () => run([3, 7, 2, 3]));
''',
)],
spec=r'''
An even number of piles stands in a row, with an odd total of stones. Alice and Bob take turns, Alice first; each takes the whole first or last pile. Whoever has more stones wins. Return whether Alice wins if both play as well as possible.

**Example**
```
[5,3,4,5] → true
[3,7,2,3] → true
```

**Constraints**
* `2 <= piles.length <= 500`
''',
approach=r'''
**Strategy argument.** At Alice's turn, the two ends always have different parity: one even and one odd index. If she takes an even one, only odd ones are at both ends for Bob, and vice versa. So she can force either all even or all odd piles. The total is odd, so one of the two groups is larger.

* Time: **O(1)** — the answer is always true.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class StoneGame {

    public boolean stoneGame(int[] piles) {
        return true;
    }
}
''',
test=r'''
class StoneGameTest {

    private final StoneGame solution = new StoneGame();

    @Test
    void examples() {
        assertTrue(solution.stoneGame(new int[]{5, 3, 4, 5}));
        assertTrue(solution.stoneGame(new int[]{3, 7, 2, 3}));
        assertTrue(solution.stoneGame(new int[]{1, 2}));
    }
}
''',
trace=r'''
function run(p) {
  const n = p.length, S = [0, 1].map(k => p.filter((_, i) => i % 2 === k).reduce((a, b) => a + b, 0)), w = S[0] > S[1] ? 0 : 1, N = ['even', 'odd'][w], P = h => Object.fromEntries(p.map((_, i) => [i, i % 2 ? 'alt' : 'sel'])); A.step(`Even indices hold ${S[0]} stones, odd ones ${S[1]}.`, A.arr('piles', p, { hl: P() })); let l = 0, r = n - 1, a = 0, b = 0; while (l < r) { const L = l % 2 === w, i = L ? l : r; a += p[i]; if (L) l++; else r--; A.step(`Alice takes the ${N} index ${i}. Now both ends have ${w ? 'even' : 'odd'} indices.`, A.arr('piles', p, { range: [l, r], hl: { [i]: 'ok' } }), A.vars({ Alice: a, Bob: b })); const j = p[l] >= p[r] ? l : r; b += p[j]; if (j === l) l++; else r--; A.step(`Bob has to take one of them: index ${j}.`, l <= r ? A.arr('piles', p, { range: [l, r], hl: { [j]: 'bad' } }) : A.arr('piles', p, { hl: { [j]: 'bad' } }), A.vars({ Alice: a, Bob: b })); } A.step(`Alice has ${a}, Bob ${b}.`, A.text('Result', true, 'ok'));
}
A.scenario('Four piles', '[3,7,2,3]', () => run([3, 7, 2, 3]));
A.scenario('Six piles', '[5,1,8,2,9,4]', () => run([5, 1, 8, 2, 9, 4]));
'''),

P(num=3195, slug="find-the-minimum-area-to-cover-all-ones-i", title="Find the Minimum Area to Cover All Ones I", diff="Medium", topic="Matrix", cls="AreaCoveringOnes",
idea="The rectangle is determined by the first and last row and column with a one.",
vname="Bounding box",
variants=[dict(
name="Remove empty border lines",
idea="Shrink the grid from all four sides until each side touches a one.",
approach=r'''
**From outside to inside.** Remove empty rows at the top and the bottom, then empty columns at the left and the right. With many ones near the border, only a few cells are read.

* Time: **O(m · n)** — each cell at most twice.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class AreaCoveringOnes {

    public int minimumArea(int[][] grid) {
        int top = 0, bottom = grid.length - 1, left = 0, right = grid[0].length - 1;
        while (empty(grid, top, top, left, right)) top++;
        while (empty(grid, bottom, bottom, left, right)) bottom--;
        while (empty(grid, top, bottom, left, left)) left++;
        while (empty(grid, top, bottom, right, right)) right--;
        return (bottom - top + 1) * (right - left + 1);
    }

    private boolean empty(int[][] grid, int top, int bottom, int left, int right) {
        for (int r = top; r <= bottom; r++)
            for (int c = left; c <= right; c++) if (grid[r][c] == 1) return false;
        return true;
    }
}
''',
trace=r'''
function run(G) {
  let t = 0, b = G.length - 1, l = 0, r = G[0].length - 1; const E = (a, c, d, e) => { for (let i = a; i <= c; i++) for (let j = d; j <= e; j++) if (G[i][j]) return false; return true; }, V = (x, c) => { const h = {}; for (let i = t; i <= b; i++) for (let j = l; j <= r; j++) h[`${i},${j}`] = 'sel'; for (let i = x[0]; i <= x[1]; i++) for (let j = x[2]; j <= x[3]; j++) h[`${i},${j}`] = c; return A.grid('grid', G, { hl: h }); }; A.step('Begin with the whole grid.', A.grid('grid', G)); const S = [['Top row', () => [t, t, l, r], () => t++], ['Bottom row', () => [b, b, l, r], () => b--], ['Left column', () => [t, b, l, l], () => l++], ['Right column', () => [t, b, r, r], () => r--]]; for (const [n, f, g] of S) for (;;) { const x = f(), e = E(...x); A.step(`${n}: ${e ? 'empty, remove it' : 'contains a one, stop'}.`, V(x, e ? 'bad' : 'ok')); if (!e) break; g(); } const a = (b - t + 1) * (r - l + 1); A.step(`${b - t + 1} rows · ${r - l + 1} columns = ${a}.`, A.text('Result', a, 'ok'));
}
A.scenario('Empty border', '4 × 5', () => run([[0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 0, 0]]));
''',
)],
spec=r'''
Return the smallest area of a rectangle with horizontal and vertical sides that contains all ones of the binary grid. There is at least one 1.

**Example**
```
[[0,1,0],[1,0,1]] → 6
[[1,0],[0,0]]     → 1
```

**Constraints**
* up to `1000 × 1000` cells
''',
approach=r'''
**Minimum and maximum.** Each side must reach the outermost one in its direction, and this is also enough. Update four borders at every 1.

* Time: **O(m · n)** — each cell once.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class AreaCoveringOnes {

    public int minimumArea(int[][] grid) {
        int top = grid.length, bottom = -1, left = grid[0].length, right = -1;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 0) continue;
                top = Math.min(top, r);
                bottom = r;
                left = Math.min(left, c);
                right = Math.max(right, c);
            }
        }
        return (bottom - top + 1) * (right - left + 1);
    }
}
''',
test=r'''
class AreaCoveringOnesTest {

    private final AreaCoveringOnes solution = new AreaCoveringOnes();

    @Test
    void examples() {
        assertEquals(6, solution.minimumArea(new int[][]{{0, 1, 0}, {1, 0, 1}}));
        assertEquals(1, solution.minimumArea(new int[][]{{1, 0}, {0, 0}}));
        assertEquals(4, solution.minimumArea(new int[][]{{0, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 0}}));
    }
}
''',
trace=r'''
function run(G) {
  let t = 99, b = -1, l = 99, r = -1; A.step('Go through all cells.', A.grid('grid', G)); G.forEach((q, i) => q.forEach((x, j) => { if (!x) return; t = Math.min(t, i); b = i; l = Math.min(l, j); r = Math.max(r, j); const h = {}; for (let a = t; a <= b; a++) for (let c = l; c <= r; c++) h[`${a},${c}`] = 'sel'; h[`${i},${j}`] = 'cur'; A.step(`A one in row ${i}, column ${j}.`, A.grid('grid', G, { hl: h }), A.vars({ rows: `${t} to ${b}`, columns: `${l} to ${r}` })); })); const a = (b - t + 1) * (r - l + 1); A.step(`${b - t + 1} rows · ${r - l + 1} columns = ${a}.`, A.text('Result', a, 'ok'));
}
A.scenario('Ones on three sides', '2 × 3', () => run([[0, 1, 0], [1, 0, 1]]));
A.scenario('Empty border', '4 × 5', () => run([[0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 0, 0]]));
'''),

P(num=1833, slug="maximum-ice-cream-bars", title="Maximum Ice Cream Bars", diff="Medium", topic="Greedy", cls="IceCreamBars",
idea="Buy the cheapest bars first; count the prices instead of sorting them.",
vname="Counting sort",
variants=[dict(
name="Sort the prices",
idea="Sort and buy until the money is not enough.",
approach=r'''
**Comparison sort.** The same greedy idea; it does not depend on the size of the prices.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class IceCreamBars {

    public int maxIceCream(int[] costs, int coins) {
        int[] sorted = costs.clone();
        Arrays.sort(sorted);
        int bars = 0;
        while (bars < sorted.length && sorted[bars] <= coins) coins -= sorted[bars++];
        return bars;
    }
}
''',
trace=r'''
function run(a, c) {
  const s = a.slice().sort((x, y) => x - y), h = {}; let b = 0; A.step(`${c} coins are available.`, A.arr('costs', a)); A.step('Sort the prices.', A.arr('sorted', s)); while (b < s.length && s[b] <= c) { c -= s[b]; h[b] = 'ok'; A.step(`Buy for ${s[b]}, ${c} left.`, A.arr('sorted', s, { hl: h }), A.vars({ bars: ++b, coins: c })); } if (b < s.length) A.step(`${s[b]} is too expensive.`, A.arr('sorted', s, { hl: { ...h, [b]: 'bad' } })); A.step(`${b} bar${b === 1 ? '' : 's'}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Money runs out', 'coins = 7', () => run([1, 3, 2, 4, 1], 7));
''',
)],
spec=r'''
`costs[i]` is the price of a bar. Return the largest number of bars that can be bought with `coins` coins.

**Example**
```
[1,3,2,4,1], coins = 7    → 4
[10,6,8,7,7,8], coins = 5 → 0
[1,6,3,1,2,5], coins = 20 → 6
```

**Constraints**
* `1 <= costs.length, costs[i] <= 10^5`, `1 <= coins <= 10^8`
''',
approach=r'''
**Greedy.** Replacing a bar by a cheaper one never hurts, so the cheapest ones are always a best choice. Count how often each price occurs. For rising prices, buy as many as possible at once: limited by the number of bars and by the coins left.

* Time: **O(n + P)** — `P` is the highest price.
* Space: **O(P)** — one counter per price.
''',
tc="n", sc="n",
java=r'''
public class IceCreamBars {

    public int maxIceCream(int[] costs, int coins) {
        int highest = 0, bars = 0;
        for (int c : costs) highest = Math.max(highest, c);
        int[] count = new int[highest + 1];
        for (int c : costs) count[c]++;
        for (int price = 1; price <= highest && price <= coins; price++) {
            int buy = Math.min(count[price], coins / price);
            bars += buy;
            coins -= buy * price;
        }
        return bars;
    }
}
''',
test=r'''
class IceCreamBarsTest {

    private final IceCreamBars solution = new IceCreamBars();

    @Test
    void examples() {
        assertEquals(4, solution.maxIceCream(new int[]{1, 3, 2, 4, 1}, 7));
        assertEquals(0, solution.maxIceCream(new int[]{10, 6, 8, 7, 7, 8}, 5));
        assertEquals(6, solution.maxIceCream(new int[]{1, 6, 3, 1, 2, 5}, 20));
    }
}
''',
trace=r'''
function run(a, c) {
  const M = Math.max(...a), C = new Array(M + 1).fill(0); let b = 0; A.step(`${c} coins are available.`, A.arr('costs', a)); a.forEach(x => C[x]++); A.step('Count the prices.', A.arr('count', C)); for (let p = 1; p <= M; p++) { if (!C[p]) continue; const n = Math.min(C[p], Math.floor(c / p)); b += n; c -= n * p; A.step(`Price ${p}: buy ${n} of ${C[p]}, ${c} coin${c === 1 ? '' : 's'} left.`, A.arr('count', C, { hl: { [p]: n === C[p] ? 'ok' : 'bad' } }), A.vars({ bars: b, coins: c })); if (n < C[p]) break; } A.step(`${b} bar${b === 1 ? '' : 's'}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Money runs out', 'coins = 7', () => run([1, 3, 2, 4, 1], 7));
A.scenario('Enough for all', 'coins = 20', () => run([1, 6, 3, 1, 2, 5], 20));
'''),

P(num=1668, slug="maximum-repeating-substring", title="Maximum Repeating Substring", diff="Easy", topic="String Matching", cls="MaximumRepeating",
idea="Find all ends of the word, then count how many of them follow each other at the right distance.",
vname="KMP and run lengths",
variants=[dict(
name="Append and search",
idea="Make the pattern longer as long as it still occurs.",
approach=r'''
**Direct search.** If `k` repetitions occur, fewer do too, so stop at the first failure.

* Time: **O(n³ / m)** — up to `n / m` searches with a pattern of up to `n` letters.
* Space: **O(n)** — the pattern.
''',
tc="n3", sc="n",
java=r'''
public class MaximumRepeating {

    public int maxRepeating(String sequence, String word) {
        int k = 0;
        String pattern = word;
        while (sequence.contains(pattern)) {
            pattern += word;
            k++;
        }
        return k;
    }
}
''',
trace=r'''
function run(s, w) {
  let p = w, k = 0; A.step('Search longer and longer patterns.', A.chars('sequence', s), A.chars('word', w)); for (;;) { const i = s.indexOf(p); A.step(i < 0 ? `"${p}" does not occur.` : `"${p}" occurs at index ${i}.`, A.chars('sequence', s, i < 0 ? {} : { range: [i, i + p.length - 1], hl: Object.fromEntries([...p].map((_, j) => [i + j, 'ok'])) }), A.chars('pattern', p, i < 0 ? { hl: { [p.length - 1]: 'bad' } } : {})); if (i < 0) break; k++; p += w; } A.step(`${k} repetition${k === 1 ? '' : 's'}.`, A.text('Result', k, k ? 'ok' : 'bad'));
}
A.scenario('Three in a row', '"abcababab"', () => run('abcababab', 'ab'));
''',
)],
spec=r'''
Return the largest `k` for which `word` repeated `k` times is a substring of `sequence` (0 if the word does not occur).

**Example**
```
"ababc", "ab" → 2
"ababc", "ba" → 1
"ababc", "ac" → 0
```

**Constraints**
* up to `100` letters each
''',
approach=r'''
**Two steps in one pass.** KMP tells at every index whether the word ends here. If it does, the number of repetitions ending here is one more than the number that ended `word.length()` places earlier.

* Time: **O(n + m)** — `n` letters of the sequence, `m` of the word.
* Space: **O(n + m)** — prefix function and run lengths.
''',
tc="n", sc="n",
java=r'''
public class MaximumRepeating {

    public int maxRepeating(String sequence, String word) {
        int m = word.length(), best = 0;
        int[] border = new int[m], run = new int[sequence.length() + 1];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && word.charAt(i) != word.charAt(k)) k = border[k - 1];
            if (word.charAt(i) == word.charAt(k)) k++;
            border[i] = k;
        }
        for (int end = 1, k = 0; end <= sequence.length(); end++) {
            char c = sequence.charAt(end - 1);
            while (k > 0 && (k == m || c != word.charAt(k))) k = border[k - 1];
            if (c == word.charAt(k)) k++;
            if (k == m) run[end] = run[end - m] + 1;
            best = Math.max(best, run[end]);
        }
        return best;
    }
}
''',
test=r'''
class MaximumRepeatingTest {

    private final MaximumRepeating solution = new MaximumRepeating();

    @Test
    void examples() {
        assertEquals(2, solution.maxRepeating("ababc", "ab"));
        assertEquals(1, solution.maxRepeating("ababc", "ba"));
        assertEquals(0, solution.maxRepeating("ababc", "ac"));
        assertEquals(5, solution.maxRepeating("aaabaaaabaaabaaaabaaaabaaaabaaaaba", "aaaba"));
        assertEquals(3, solution.maxRepeating("baaab", "a"));
    }
}
''',
trace=r'''
function run(s, w) {
  const m = w.length, R = new Array(s.length).fill(0); let b = 0; A.step(`Where does "${w}" end?`, A.chars('sequence', s), A.chars('word', w)); for (let i = 0; i < s.length; i++) { const o = i >= m - 1 && s.slice(i - m + 1, i + 1) === w; if (o) R[i] = (i >= m ? R[i - m] : 0) + 1; b = Math.max(b, R[i]); if (i < m - 1) continue; A.step(o ? `The word ends at ${i}: ${i >= m ? R[i - m] : 0} repetition${(i >= m ? R[i - m] : 0) === 1 ? '' : 's'} before it, so ${R[i]}.` : `No match ends at ${i}.`, A.chars('sequence', s, { range: [i - m + 1, i], hl: o ? Object.fromEntries([...Array(m).keys()].map(k => [i - k, 'ok'])) : { [i]: 'bad' } }), A.arr('run', R, { hl: { [i]: 'cur', [i >= m && o ? i - m : -1]: 'alt' } }), A.vars({ best: b })); } A.step(`${b} repetition${b === 1 ? '' : 's'}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Three in a row', '"abcababab"', () => run('abcababab', 'ab'));
A.scenario('Overlapping matches', '"abaababaab"', () => run('abaababaab', 'aba'));
'''),

P(num=1400, slug="construct-k-palindrome-strings", title="Construct K Palindrome Strings", diff="Medium", topic="Counting", cls="KPalindromeStrings",
idea="Every palindrome can hold at most one letter with an odd count.",
vname="Count odd letters",
variants=[dict(
name="Sort the letters",
idea="After sorting, equal letters stand together and their counts can be read off.",
approach=r'''
**Runs.** Every run of odd length needs its own palindrome.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted letters.
''',
tc="nlogn", sc="n",
java=r'''
public class KPalindromeStrings {

    public boolean canConstruct(String s, int k) {
        char[] letters = s.toCharArray();
        Arrays.sort(letters);
        int odd = 0;
        for (int i = 0, j = 0; i < letters.length; i = j) {
            while (j < letters.length && letters[j] == letters[i]) j++;
            odd += (j - i) % 2;
        }
        return odd <= k && k <= letters.length;
    }
}
''',
trace=r'''
function run(s, k) {
  const t = [...s].sort(); let o = 0; A.step('The letters.', A.chars('s', s)); A.step('Sort them.', A.chars('sorted', t)); for (let i = 0, j = 0; i < t.length; i = j) { while (t[j] === t[i]) j++; const d = (j - i) % 2; o += d; A.step(`${t[i]} occurs ${j - i} time${j - i > 1 ? 's' : ''}: ${d ? 'needs its own middle' : 'only pairs'}.`, A.chars('sorted', t, { range: [i, j - 1], hl: { [i]: d ? 'bad' : 'ok' } }), A.vars({ odd: o })); } const r = o <= k && k <= t.length; A.step(`Odd counts: ${o}. Palindromes: ${k}. Letters: ${t.length}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two palindromes', 'k = 2', () => run('annabelle', 2));
''',
)],
spec=r'''
Return whether all characters of `s` can be used to build exactly `k` non-empty palindromes.

**Example**
```
"annabelle", k = 2 → true    ("anna", "elble")
"leetcode", k = 3  → false
"true", k = 4      → true
```

**Constraints**
* `1 <= s.length, k <= 10^5`
''',
approach=r'''
**Lower and upper limit.** Each letter with an odd count needs its own palindrome with this letter in the middle, so at least `odd` palindromes are necessary. At most `s.length()` are possible. Every number between works: single letters can be split off, and pairs can be added anywhere. A bitmask holds the parity of all letters.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one integer.
''',
tc="n", sc="1",
java=r'''
public class KPalindromeStrings {

    public boolean canConstruct(String s, int k) {
        int odd = 0;
        for (char c : s.toCharArray()) odd ^= 1 << c - 'a';
        return Integer.bitCount(odd) <= k && k <= s.length();
    }
}
''',
test=r'''
class KPalindromeStringsTest {

    private final KPalindromeStrings solution = new KPalindromeStrings();

    @Test
    void examples() {
        assertTrue(solution.canConstruct("annabelle", 2));
        assertFalse(solution.canConstruct("leetcode", 3));
        assertTrue(solution.canConstruct("true", 4));
        assertFalse(solution.canConstruct("aa", 3));
    }
}
''',
trace=r'''
function run(s, k) {
  const O = new Set(); A.step('Switch the parity of a letter each time it occurs.', A.chars('s', s)); [...s].forEach((c, i) => { const o = !O.has(c); if (o) O.add(c); else O.delete(c); A.step(`${c} now occurs an ${o ? 'odd' : 'even'} number of times.`, A.chars('s', s, { hl: { [i]: o ? 'cur' : 'ok' } }), A.arr('odd letters', [...O], { noIdx: true })); }); const r = O.size <= k && k <= s.length; A.step(`Possible are ${Math.max(1, O.size)} to ${s.length} palindromes, asked for ${k}.`, A.vars({ odd: O.size, k, letters: s.length })); A.step(r ? 'It works.' : 'It does not work.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two palindromes', 'k = 2', () => run('annabelle', 2));
A.scenario('Too many odd letters', 'k = 3', () => run('leetcode', 3));
'''),

P(num=464, slug="can-i-win", title="Can I Win", diff="Medium", topic="Bit Manipulation", cls="CanIWin",
idea="The set of used numbers determines the total, so it is the complete state of the game.",
vname="Memory per set of used numbers",
variants=[dict(
name="Plain game search",
idea="The same rules without remembering any position.",
approach=r'''
**Recursion.** The same set of used numbers appears in many different orders and is solved again every time.

* Time: **O(n!)** — all orders of the numbers in the worst case.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class CanIWin {

    public boolean canIWin(int maxChoosableInteger, int desiredTotal) {
        if (desiredTotal <= 0) return true;
        if (maxChoosableInteger * (maxChoosableInteger + 1) / 2 < desiredTotal) return false;
        return wins(new boolean[maxChoosableInteger + 1], desiredTotal);
    }

    private boolean wins(boolean[] used, int missing) {
        for (int x = used.length - 1; x > 0; x--) {
            if (used[x]) continue;
            if (x >= missing) return true;
            used[x] = true;
            boolean win = !wins(used, missing - x);
            used[x] = false;
            if (win) return true;
        }
        return false;
    }
}
''',
trace=r'''
function run(n, t) {
  const O = []; let c = 0; A.step(`Reach ${t} with the numbers 1 to ${n}.`, A.vars({ total: t })); const f = m => { c++; for (let x = n; x; x--) { if (O.includes(x)) continue; if (x >= m) { A.step(`${m} missing: ${x} is enough. This player wins.`, A.arr('chosen so far', [...O, x], { noIdx: true, hl: { [O.length]: 'ok' } }), A.vars({ positions: c })); return true; } O.push(x); const w = !f(m - x); O.pop(); if (w) { A.step(`${m} missing: ${x} leads to a lost position for the other player.`, A.arr('chosen so far', [...O, x], { noIdx: true, hl: { [O.length]: 'ok' } }), A.vars({ positions: c })); return true; } } A.step(`${m} missing: every choice loses.`, A.arr('chosen so far', O, { noIdx: true }), A.vars({ positions: c })); return false; }; const r = f(t); A.step(r ? 'The first player can force a win.' : 'The second player wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('A forced win', 'numbers to 4, total 6', () => run(4, 6));
A.scenario('A lost start', 'numbers to 4, total 5', () => run(4, 5));
''',
)],
spec=r'''
Two players take turns choosing a number from `1` to `maxChoosableInteger`; each number can be used only once. Whoever first brings the sum to `desiredTotal` or more wins. Return whether the first player can force a win.

**Example**
```
10, 11 → false
10, 0  → true
10, 1  → true
```

**Constraints**
* `1 <= maxChoosableInteger <= 20`, `0 <= desiredTotal <= 300`
''',
approach=r'''
**Win and loss positions.** A position is won if some free number reaches the total at once or leads to a lost position for the opponent. Sets of used numbers are bitmasks; each result is stored. If even the sum of all numbers is too small, nobody wins.

* Time: **O(n · 2^n)** — `n` choices for each set.
* Space: **O(2^n)** — one result per set.
''',
tc="exp", sc="exp",
java=r'''
public class CanIWin {

    private Boolean[] memo;
    private int max;

    public boolean canIWin(int maxChoosableInteger, int desiredTotal) {
        max = maxChoosableInteger;
        if (desiredTotal <= 0) return true;
        if (max * (max + 1) / 2 < desiredTotal) return false;
        memo = new Boolean[1 << max];
        return wins(0, desiredTotal);
    }

    private boolean wins(int used, int missing) {
        if (memo[used] != null) return memo[used];
        boolean win = false;
        for (int x = max; x > 0 && !win; x--) {
            int bit = 1 << x - 1;
            if ((used & bit) == 0) win = x >= missing || !wins(used | bit, missing - x);
        }
        return memo[used] = win;
    }
}
''',
test=r'''
class CanIWinTest {

    private final CanIWin solution = new CanIWin();

    @Test
    void examples() {
        assertFalse(solution.canIWin(10, 11));
        assertTrue(solution.canIWin(10, 0));
        assertTrue(solution.canIWin(10, 1));
        assertFalse(solution.canIWin(4, 11));
        assertTrue(solution.canIWin(4, 6));
        assertFalse(solution.canIWin(5, 16));
    }
}
''',
trace=r'''
function run(n, t) {
  const M = {}, U = new Set(), N = [...Array(n).keys()].map(i => i + 1); let h = 0; A.step(`Reach ${t} with the numbers 1 to ${n}. The sum of all is ${n * (n + 1) / 2}.`, A.arr('numbers', N, { noIdx: true })); const V = (x, c) => A.arr('numbers', N, { noIdx: true, hl: { ...Object.fromEntries([...U].map(u => [u - 1, 'sel'])), ...(x ? { [x - 1]: c } : {}) } }); const f = (m, d) => { const k = [...U].sort((a, b) => a - b).join(' ') || 'none'; if (k in M) { h++; return M[k]; } let w = false, y = 0; for (let x = n; x && !w; x--) { if (U.has(x)) continue; if (x >= m) { w = true; y = x; } else { U.add(x); const o = f(m - x, d + 1); U.delete(x); if (!o) { w = true; y = x; } } } M[k] = w; A.step(`${d % 2 ? 'Second' : 'First'} player, ${m} missing, used: ${k}. ${w ? (y >= m ? `Taking ${y} wins at once` : `Taking ${y} leaves a lost position`) : 'Every number lets the other player win'}.`, V(y, 'ok'), A.vars({ position: w ? 'won' : 'lost', 'stored sets': Object.keys(M).length, 'found in memory': h })); return w; }; const r = f(t, 0); A.step(r ? 'The first player can force a win.' : 'The second player wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Total out of reach', 'numbers to 4, total 11', () => { A.step('Even all numbers together give only 10.', A.arr('numbers', [1, 2, 3, 4], { noIdx: true })); A.step('Sum of 1 to 4.', A.vars({ sum: 10, total: 11 })); A.step('The total can never be reached.', A.vars({ missing: 1 })); A.step('So nobody can force a win.', A.vars({ winner: 'nobody' })); A.step('No win.', A.text('Result', false, 'bad')); });
A.scenario('A forced win', 'numbers to 4, total 8', () => run(4, 8));
A.scenario('A lost start', 'numbers to 4, total 5', () => run(4, 5));
'''),

P(num=2946, slug="matrix-similarity-after-cyclic-shifts", title="Matrix Similarity After Cyclic Shifts", diff="Easy", topic="Matrix", cls="CyclicShifts",
idea="A row is unchanged if every element equals the one k places further.",
vname="Compare with the shifted index",
variants=[dict(
name="Simulate all steps",
idea="Really shift the rows k times and compare at the end.",
approach=r'''
**Simulation.** Work on a copy of each row; `System.arraycopy` moves everything by one place.

* Time: **O(k · m · n)** — all cells in each step.
* Space: **O(n)** — one copied row.
''',
tc="n3", sc="n",
java=r'''
public class CyclicShifts {

    public boolean areSimilar(int[][] mat, int k) {
        for (int r = 0; r < mat.length; r++) {
            int[] row = mat[r].clone();
            int last = row.length - 1;
            for (int step = 0; step < k; step++) {
                if (r % 2 == 0) {
                    int first = row[0];
                    System.arraycopy(row, 1, row, 0, last);
                    row[last] = first;
                } else {
                    int end = row[last];
                    System.arraycopy(row, 0, row, 1, last);
                    row[0] = end;
                }
            }
            if (!Arrays.equals(row, mat[r])) return false;
        }
        return true;
    }
}
''',
trace=r'''
function run(M, k) {
  let C = M.map(r => r.slice()); A.step('Even rows go left, odd rows go right.', A.grid('mat', M)); for (let s = 1; s <= k; s++) { C = C.map((r, i) => (i % 2 ? [r.at(-1), ...r.slice(0, -1)] : [...r.slice(1), r[0]])); A.step(`After step ${s}.`, A.grid('mat', M), A.grid('shifted', C)); } const h = {}; let o = true; C.forEach((r, i) => r.forEach((x, j) => { const e = x === M[i][j]; o &&= e; h[`${i},${j}`] = e ? 'ok' : 'bad'; })); A.step('Compare with the original.', A.grid('mat', M), A.grid('shifted', C, { hl: h })); A.step(o ? 'Both are equal.' : 'They differ.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Repeating rows', 'k = 2', () => run([[1, 2, 1, 2], [5, 5, 5, 5], [6, 3, 6, 3]], 2));
A.scenario('Rows change', 'k = 4', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 4));
''',
)],
spec=r'''
In each of `k` steps, every row with an even index is shifted cyclically to the left by one, every row with an odd index to the right. Return whether the matrix equals the original after all steps.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]], k = 4       → false
[[1,2,1,2],[5,5,5,5],[6,3,6,3]], k = 2 → true
```

**Constraints**
* up to `25 × 25` numbers, `1 <= k <= 50`
''',
approach=r'''
**The direction does not matter.** Shifting left by `k` gives the original row exactly if shifting right by `k` does: one undoes the other. So compare each element with the one `k` places further, modulo the length.

* Time: **O(m · n)** — each cell once, independent of `k`.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CyclicShifts {

    public boolean areSimilar(int[][] mat, int k) {
        for (int[] row : mat)
            for (int c = 0; c < row.length; c++) if (row[c] != row[(c + k) % row.length]) return false;
        return true;
    }
}
''',
test=r'''
class CyclicShiftsTest {

    private final CyclicShifts solution = new CyclicShifts();

    @Test
    void examples() {
        assertFalse(solution.areSimilar(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 4));
        assertTrue(solution.areSimilar(new int[][]{{1, 2, 1, 2}, {5, 5, 5, 5}, {6, 3, 6, 3}}, 2));
        assertTrue(solution.areSimilar(new int[][]{{2, 2}, {2, 2}}, 3));
        assertTrue(solution.areSimilar(new int[][]{{1, 2, 3}}, 3));
    }
}
''',
trace=r'''
function run(M, k) {
  const n = M[0].length; A.step(`${k} steps shift each row by ${k % n} place${k % n === 1 ? '' : 's'}, modulo ${n}.`, A.grid('mat', M)); for (let r = 0; r < M.length; r++) for (let c = 0; c < n; c++) { const d = (c + k) % n, o = M[r][c] === M[r][d]; A.step(`Row ${r}: ${M[r][c]} at column ${c}, ${M[r][d]} at column ${d}: ${o ? 'equal' : 'different'}.`, A.grid('mat', M, { hl: { [`${r},${c}`]: o ? 'ok' : 'bad', [`${r},${d}`]: o ? 'ok' : 'bad' } })); if (!o) { A.step('The matrix changes.', A.vars({ row: r })); A.step('Not similar.', A.text('Result', false, 'bad')); return; } } A.step('All rows stay the same.', A.text('Result', true, 'ok'));
}
A.scenario('Repeating rows', 'k = 2', () => run([[1, 2, 1, 2], [5, 5, 5, 5], [6, 3, 6, 3]], 2));
A.scenario('A row changes', 'k = 4', () => run([[7, 7, 7], [4, 5, 6]], 4));
'''),

P(num=3019, slug="number-of-changing-keys", title="Number of Changing Keys", diff="Easy", topic="String", cls="ChangingKeys",
idea="Upper and lower case of a letter differ in exactly one bit.",
vname="Ignore the case bit",
variants=[dict(
name="Convert to lower case",
idea="Convert first, then compare neighbouring letters.",
approach=r'''
**Library method.** Easy to read and independent of bit patterns.

* Time: **O(n)** — conversion and one pass.
* Space: **O(n)** — the converted string.
''',
tc="n", sc="n",
java=r'''
public class ChangingKeys {

    public int countKeyChanges(String s) {
        String keys = s.toLowerCase();
        int changes = 0;
        for (int i = 1; i < keys.length(); i++) if (keys.charAt(i) != keys.charAt(i - 1)) changes++;
        return changes;
    }
}
''',
trace=r'''
function run(s) {
  const t = s.toLowerCase(); let n = 0; A.step('Convert to lower case.', A.chars('s', s), A.chars('keys', t)); for (let i = 1; i < t.length; i++) { const d = t[i] !== t[i - 1]; if (d) n++; A.step(`${t[i - 1]} and ${t[i]}: ${d ? 'different' : 'equal'}.`, A.chars('keys', t, { hl: { [i - 1]: d ? 'bad' : 'ok', [i]: d ? 'bad' : 'ok' } }), A.vars({ changes: n })); } A.step(`${n} change${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Three keys', '"aAbBcC"', () => run('aAbBcC'));
''',
)],
spec=r'''
A user typed the letters of `s`. Return how often the key changed; upper and lower case of the same letter use the same key.

**Example**
```
"aAbBcC"   → 2
"AaAaAaaA" → 0
```

**Constraints**
* `1 <= s.length <= 100`
''',
approach=r'''
**XOR of neighbours.** In ASCII, `a` and `A` differ only in the bit with value 32. The lower five bits are the number of the letter. If the XOR of two neighbours has no bit set there, they use the same key.

* Time: **O(n)** — one comparison per neighbour pair.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ChangingKeys {

    public int countKeyChanges(String s) {
        int changes = 0;
        for (int i = 1; i < s.length(); i++) if (((s.charAt(i) ^ s.charAt(i - 1)) & 31) != 0) changes++;
        return changes;
    }
}
''',
test=r'''
class ChangingKeysTest {

    private final ChangingKeys solution = new ChangingKeys();

    @Test
    void examples() {
        assertEquals(2, solution.countKeyChanges("aAbBcC"));
        assertEquals(0, solution.countKeyChanges("AaAaAaaA"));
        assertEquals(0, solution.countKeyChanges("x"));
    }
}
''',
trace=r'''
function run(s) {
  let n = 0; const B = c => c.charCodeAt(0).toString(2).padStart(8, '0'); A.step('Compare neighbours without the case bit.', A.chars('s', s)); for (let i = 1; i < s.length; i++) { const d = (s.charCodeAt(i) ^ s.charCodeAt(i - 1)) & 31; if (d) n++; A.step(`${s[i - 1]} and ${s[i]}: ${d ? 'different keys' : 'the same key'}.`, A.chars('s', s, { hl: { [i - 1]: d ? 'bad' : 'ok', [i]: d ? 'bad' : 'ok' } }), A.grid('bits', [[...B(s[i - 1])], [...B(s[i])]], { hl: Object.fromEntries([0, 1].map(r => [`${r},2`, 'alt'])) }), A.vars({ changes: n })); } A.step(`${n} change${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Three keys', '"aAbBcC"', () => run('aAbBcC'));
A.scenario('One key only', '"AaAaA"', () => run('AaAaA'));
'''),

P(num=375, slug="guess-number-higher-or-lower-ii", title="Guess Number Higher or Lower II", diff="Medium", topic="Multidimensional DP", cls="GuessNumberTwo",
idea="For each interval, choose the guess whose worst case costs the least.",
vname="Cheapest worst case per interval",
variants=[dict(
name="Plain recursion",
idea="Try each guess and solve both sides again every time.",
approach=r'''
**Definition as code.** Shows the rule directly; the same intervals are solved over and over.

* Time: **O(3^n)** — without a memory, the number of calls triples with each additional number.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class GuessNumberTwo {

    public int getMoneyAmount(int n) {
        return cost(1, n);
    }

    private int cost(int lo, int hi) {
        if (lo >= hi) return 0;
        int best = Integer.MAX_VALUE;
        for (int x = lo; x < hi; x++) best = Math.min(best, x + Math.max(cost(lo, x - 1), cost(x + 1, hi)));
        return best;
    }
}
''',
trace=r'''
function run(n) {
  let c = 0; A.step(`Guess a number from 1 to ${n}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true })); const f = (l, h, d) => { if (l >= h) return 0; c++; let b = Infinity, y = 0; for (let x = l; x < h; x++) { const v = x + Math.max(f(l, x - 1, d + 1), f(x + 1, h, d + 1)); if (v < b) { b = v; y = x; } } A.step(`${l} to ${h}: best guess ${y}, worst case ${b}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true, range: [l - 1, h - 1], hl: { [y - 1]: 'cur' } }), A.vars({ depth: d, 'solved intervals': c })); return b; }; const r = f(1, n, 0); A.step(`${r} is enough.`, A.text('Result', r, 'ok'));
}
A.scenario('Four numbers', 'n = 4', () => run(4));
''',
)],
spec=r'''
A number from `1` to `n` is to be guessed. Each wrong guess `x` costs `x`, and you learn whether the number is higher or lower. Return the amount of money that is enough in every case.

**Example**
```
n = 10 → 16
n = 1  → 0
n = 2  → 1
```

**Constraints**
* `1 <= n <= 200`
''',
approach=r'''
**Minimax interval DP.** With the numbers `lo … hi` left and the guess `x`, the worst case costs `x` plus the larger one of both remaining parts. Take the best `x`. The largest number of an interval never needs to be guessed, except when it is the only one, which is free.

* Time: **O(n³)** — `n²` intervals with up to `n` guesses.
* Space: **O(n²)** — the table.
''',
tc="n3", sc="n2",
java=r'''
public class GuessNumberTwo {

    public int getMoneyAmount(int n) {
        int[][] cost = new int[n + 2][n + 2];
        for (int lo = n - 1; lo > 0; lo--) {
            for (int hi = lo + 1; hi <= n; hi++) {
                cost[lo][hi] = Integer.MAX_VALUE;
                for (int x = lo; x < hi; x++) cost[lo][hi] = Math.min(cost[lo][hi], x + Math.max(cost[lo][x - 1], cost[x + 1][hi]));
            }
        }
        return cost[1][n];
    }
}
''',
test=r'''
class GuessNumberTwoTest {

    private final GuessNumberTwo solution = new GuessNumberTwo();

    @Test
    void examples() {
        assertEquals(16, solution.getMoneyAmount(10));
        assertEquals(0, solution.getMoneyAmount(1));
        assertEquals(1, solution.getMoneyAmount(2));
        assertEquals(10, solution.getMoneyAmount(7));
    }
}
''',
trace=r'''
function run(n) {
  const C = [...Array(n + 2)].map(() => new Array(n + 2).fill(0)), S = () => C.slice(1, n + 1).map((r, i) => r.slice(1, n + 1).map((x, j) => (j < i ? '' : x))); A.step('Row: lowest, column: highest possible number (both start at 1). One number alone is free.', A.grid('cost', S())); for (let l = n - 1; l; l--) for (let h = l + 1; h <= n; h++) { let b = Infinity, y = 0; for (let x = l; x < h; x++) { const c = x + Math.max(C[l][x - 1], C[x + 1][h]); if (c < b) { b = c; y = x; } } C[l][h] = b; A.step(`${l} to ${h}: guess ${y}. Lower costs ${C[l][y - 1]}, higher ${C[y + 1][h]}, so ${y} + ${Math.max(C[l][y - 1], C[y + 1][h])} = ${b}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true, range: [l - 1, h - 1], hl: { [y - 1]: 'cur' } }), A.grid('cost', S(), { hl: { [`${l - 1},${h - 1}`]: 'ok' } })); } A.step(`${C[1][n]} is enough.`, A.text('Result', C[1][n], 'ok'));
}
A.scenario('Six numbers', 'n = 6', () => run(6));
A.scenario('Four numbers', 'n = 4', () => run(4));
'''),

P(num=956, slug="tallest-billboard", title="Tallest Billboard", diff="Hard", topic="Dynamic Programming", cls="TallestBillboard",
idea="Only the difference of both supports matters; for each one, keep the tallest lower support.",
vname="Best height for each difference",
variants=[dict(
name="Three choices per rod",
idea="Put each rod on the left, on the right, or leave it out.",
approach=r'''
**Brute force.** Ways that cannot beat the best height any more are cut off: the rods left must be able to bring both supports above it.

* Time: **O(3^n)** — three choices per rod.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class TallestBillboard {

    private int best;

    public int tallestBillboard(int[] rods) {
        int total = 0;
        for (int r : rods) total += r;
        best = 0;
        place(rods, 0, 0, 0, total);
        return best;
    }

    private void place(int[] rods, int i, int left, int right, int rest) {
        if (left == right) best = Math.max(best, left);
        if (i == rods.length || left + right + rest <= 2 * best) return;
        rest -= rods[i];
        place(rods, i + 1, left + rods[i], right, rest);
        place(rods, i + 1, left, right + rods[i], rest);
        place(rods, i + 1, left, right, rest);
    }
}
''',
trace=r'''
function run(R) {
  let b = 0; const C = []; A.step('Each rod: left, right or unused.', A.arr('rods', R)); const f = (i, l, r, q) => { const n = l === r && l > b; if (n) b = l; if (i === R.length || l + r + q <= 2 * b) { A.step(`${C.join(', ') || 'Nothing'}: ${l} and ${r}${n ? ', a new best height' : i < R.length ? ', cannot get better' : ''}.`, A.arr('rods', R, { hl: Object.fromEntries(C.map((c, j) => [j, c === 'left' ? 'ok' : c === 'right' ? 'alt' : ''])) }), A.vars({ left: l, right: r, best: b })); return; } for (const [c, x, y] of [['left', R[i], 0], ['right', 0, R[i]], ['unused', 0, 0]]) { C.push(c); f(i + 1, l + x, r + y, q - R[i]); C.pop(); } }; f(0, 0, 0, R.reduce((x, y) => x + y)); A.step(`Height ${b}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Two against one', '[3,1,2]', () => run([3, 1, 2]));
''',
)],
spec=r'''
Weld rods together to two supports of equal height; not all rods must be used. Return the largest possible height, or 0.

**Example**
```
[1,2,3,6]     → 6
[1,2,3,4,5,6] → 10
[1,2]         → 0
```

**Constraints**
* up to `20` rods with a total length of at most `5000`
''',
approach=r'''
**DP over differences.** `low[d]` is the largest height of the lower support if the other one is higher by `d`. A new rod can be left out, put on the higher support (`d + rod`), or on the lower one: then the difference is `|d - rod|`, and the lower height grows by `min(d, rod)`. At the end, `low[0]` is the answer.

* Time: **O(n · S)** — `S` is the total length of all rods.
* Space: **O(S)** — two arrays.
''',
tc="n2", sc="n",
java=r'''
public class TallestBillboard {

    public int tallestBillboard(int[] rods) {
        int total = 0;
        for (int r : rods) total += r;
        int[] low = new int[total + 1];
        Arrays.fill(low, -1);
        low[0] = 0;
        for (int rod : rods) {
            int[] before = low.clone();
            for (int d = 0; d + rod <= total; d++) {
                if (before[d] < 0) continue;
                low[d + rod] = Math.max(low[d + rod], before[d]);
                int e = Math.abs(d - rod);
                low[e] = Math.max(low[e], before[d] + Math.min(d, rod));
            }
        }
        return low[0];
    }
}
''',
test=r'''
class TallestBillboardTest {

    private final TallestBillboard solution = new TallestBillboard();

    @Test
    void examples() {
        assertEquals(6, solution.tallestBillboard(new int[]{1, 2, 3, 6}));
        assertEquals(10, solution.tallestBillboard(new int[]{1, 2, 3, 4, 5, 6}));
        assertEquals(0, solution.tallestBillboard(new int[]{1, 2}));
    }
}
''',
trace=r'''
function run(R) {
  let L = { 0: 0 }; A.step('Without rods: difference 0, lower height 0.', A.arr('rods', R), A.map('difference: lower height', L)); R.forEach((r, i) => { const B = { ...L }, C = new Set(); for (const [k, v] of Object.entries(B)) { const d = +k; for (const [e, h] of [[d + r, v], [Math.abs(d - r), v + Math.min(d, r)]]) if (!(e in L) || L[e] < h) { L[e] = h; C.add(e); } } A.step(`Rod ${r}: new or better for the differences ${[...C].sort((a, b) => a - b).join(', ') || 'none'}.`, A.arr('rods', R, { hl: { [i]: 'cur' } }), A.map('difference: lower height', L, { hl: 0 })); }); A.step(`Difference 0 allows height ${L[0]}.`, A.map('difference: lower height', L, { hl: 0 })); A.step(L[0] ? `Height ${L[0]}.` : 'No billboard is possible.', A.text('Result', L[0], L[0] ? 'ok' : 'bad'));
}
A.scenario('One rod against three', '[1,2,3,6]', () => run([1, 2, 3, 6]));
A.scenario('Not possible', '[1,2,4]', () => run([1, 2, 4]));
'''),

P(num=520, slug="detect-capital", title="Detect Capital", diff="Easy", topic="String", cls="DetectCapital",
idea="The number of capitals and the first letter are enough to decide.",
vname="Count the capitals",
variants=[dict(
name="Compare with the second letter",
idea="All letters after the first one must have the same case.",
approach=r'''
**Stop early.** If the first letter is small, the rest must be small too. Otherwise, all others must have the same case as the second letter. The first contradiction ends the search.

* Time: **O(n)** — at most one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DetectCapital {

    public boolean detectCapitalUse(String word) {
        if (word.length() == 1) return true;
        boolean upper = Character.isUpperCase(word.charAt(1));
        if (upper && Character.isLowerCase(word.charAt(0))) return false;
        for (int i = 2; i < word.length(); i++) if (Character.isUpperCase(word.charAt(i)) != upper) return false;
        return true;
    }
}
''',
trace=r'''
function run(w) {
  const U = c => c < 'a', u = U(w[1]); A.step('The second letter sets the case for the rest.', A.chars('word', w, { hl: { 1: 'cur' } })); A.step(`${w[1]} is ${u ? 'a capital' : 'small'}, so the rest must be ${u ? 'capitals' : 'small'}.`, A.chars('word', w, { hl: { 1: 'ok' } }), A.vars({ capitals: u })); const b = u && !U(w[0]); A.step(b ? `${w[0]} is small before a capital: wrong.` : `The first letter ${w[0]} is allowed.`, A.chars('word', w, { hl: { 0: b ? 'bad' : 'ok', 1: 'ok' } })); let o = !b; for (let i = 2; o && i < w.length; i++) { o = U(w[i]) === u; A.step(`${w[i]}: ${o ? 'the same case' : 'the other case'}.`, A.chars('word', w, { hl: { 1: 'ok', [i]: o ? 'ok' : 'bad' } })); } A.step(o ? 'Right.' : 'Wrong.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Only the first letter', '"Google"', () => run('Google'));
A.scenario('Capital at the end', '"FlaG"', () => run('FlaG'));
''',
)],
spec=r'''
The use of capitals is right if all letters are capitals (`USA`), none is (`leetcode`), or only the first one (`Google`). Return whether `word` is written correctly.

**Example**
```
"USA"  → true
"FlaG" → false
```

**Constraints**
* `1 <= word.length <= 100`
''',
approach=r'''
**Three allowed cases.** Count the capitals: all, zero, or exactly one that stands at the beginning.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DetectCapital {

    public boolean detectCapitalUse(String word) {
        int capitals = 0;
        for (char c : word.toCharArray()) if (Character.isUpperCase(c)) capitals++;
        return capitals == 0 || capitals == word.length() || capitals == 1 && Character.isUpperCase(word.charAt(0));
    }
}
''',
test=r'''
class DetectCapitalTest {

    private final DetectCapital solution = new DetectCapital();

    @Test
    void examples() {
        assertTrue(solution.detectCapitalUse("USA"));
        assertFalse(solution.detectCapitalUse("FlaG"));
        assertTrue(solution.detectCapitalUse("leetcode"));
        assertTrue(solution.detectCapitalUse("Google"));
        assertFalse(solution.detectCapitalUse("mL"));
    }
}
''',
trace=r'''
function run(w) {
  let n = 0; const h = {}; A.step('Count the capitals.', A.chars('word', w)); [...w].forEach((c, i) => { const u = c < 'a'; if (u) { n++; h[i] = 'ok'; } A.step(`${c} is a ${u ? 'capital' : 'small letter'}.`, A.chars('word', w, { hl: { ...h, ...(u ? {} : { [i]: 'cur' }) } }), A.vars({ capitals: n })); }); const f = w[0] < 'a', o = !n || n === w.length || (n === 1 && f); A.step(!n ? 'No capitals: right.' : n === w.length ? 'Only capitals: right.' : o ? 'Only the first letter is a capital: right.' : 'None of the three cases.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Only the first letter', '"Google"', () => run('Google'));
A.scenario('Capital at the end', '"FlaG"', () => run('FlaG'));
A.scenario('All capitals', '"USA"', () => run('USA'));
'''),

P(num=2065, slug="maximum-path-quality-of-a-graph", title="Maximum Path Quality of a Graph", diff="Hard", topic="Backtracking", cls="MaximumPathQuality",
idea="Use the shortest ways back to node 0 to cut off hopeless walks early.",
vname="Walk only if there is time to return",
variants=[dict(
name="Walk in all directions",
idea="Follow every edge as long as there is time and check at node 0.",
approach=r'''
**Plain backtracking.** No preparation; the quality only counts when the walk is back at node 0. Many walks end somewhere without having enough time to return.

* Time: **O(4^(T/10))** — at most ten edges with four choices each.
* Space: **O(n + m)** — the graph.
''',
tc="exp", sc="n",
java=r'''
public class MaximumPathQuality {

    private List<List<int[]>> graph;
    private int best;

    public int maximalPathQuality(int[] values, int[][] edges, int maxTime) {
        graph = new ArrayList<>();
        best = 0;
        for (int i = 0; i < values.length; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        walk(values.clone(), 0, maxTime, 0);
        return best;
    }

    private void walk(int[] values, int u, int left, int quality) {
        int value = values[u];
        values[u] = 0; // the value counts only once
        quality += value;
        if (u == 0) best = Math.max(best, quality);
        for (int[] e : graph.get(u)) if (e[1] <= left) walk(values, e[0], left - e[1], quality);
        values[u] = value;
    }
}
''',
trace=r'''
function run(V, E, T, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: `${i}: ${V[i]}`, x, y })), S = []; let b = 0; A.step('Follow every edge as long as there is time.', A.graph('graph', N, E)); const f = (u, l) => { S.push(u); const q = [...new Set(S)].reduce((s, x) => s + V[x], 0); if (!u) b = Math.max(b, q); A.step(`Walk ${S.join(' → ')}: ${l} seconds left. ${u ? 'Not at node 0' : `Back at 0 with quality ${q}`}.`, A.graph('graph', N, E, { hl: { ...Object.fromEntries(S.map(x => [x, 'ok'])), [u]: 'cur' } }), A.vars({ best: b })); for (const [x, y, t] of E) { const v = x === u ? y : y === u ? x : -1; if (v >= 0 && t <= l) f(v, l - t); } S.pop(); }; f(0, T); A.step(`Best quality ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Only one branch fits', 'maxTime = 30', () => run([5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30, [[180, 40], [80, 100], [80, 200], [300, 100]]));
''',
)],
spec=r'''
A path starts and ends at node 0 and takes at most `maxTime` seconds; nodes and edges can be used several times. Its quality is the sum of the values of all different nodes on it. Return the largest quality. Each node has at most four edges, and each edge takes at least 10 seconds.

**Example**
```
values = [0,32,10,43], [[0,1,10],[1,2,15],[0,3,10]], maxTime = 49 → 75
```

**Constraints**
* up to `1000` nodes and `2000` edges, `10 <= time, maxTime <= 100`
''',
approach=r'''
**Backtracking with a return time.** Dijkstra first gives the shortest time from each node back to 0. During the walk, an edge is only taken if afterwards the way home still fits. A counter per node makes sure that values count only at the first visit.

* Time: **O(4^(T/10))** — `T` is `maxTime`: at most ten edges with four choices; plus O(m log n) for Dijkstra.
* Space: **O(n + m)** — graph and distances.
''',
tc="exp", sc="n",
java=r'''
public class MaximumPathQuality {

    private List<List<int[]>> graph;
    private int[] values, home, visits;
    private int best;

    public int maximalPathQuality(int[] values, int[][] edges, int maxTime) {
        int n = values.length;
        this.values = values;
        graph = new ArrayList<>();
        best = 0;
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        home = new int[n];
        Arrays.fill(home, Integer.MAX_VALUE / 2);
        PriorityQueue<int[]> queue = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        queue.add(new int[]{0, 0});
        while (!queue.isEmpty()) {
            int[] top = queue.poll();
            if (home[top[0]] <= top[1]) continue;
            home[top[0]] = top[1];
            for (int[] e : graph.get(top[0])) queue.add(new int[]{e[0], top[1] + e[1]});
        }
        visits = new int[n];
        walk(0, maxTime, 0);
        return best;
    }

    private void walk(int u, int left, int quality) {
        if (visits[u]++ == 0) quality += values[u];
        best = Math.max(best, quality); // the way home always fits
        for (int[] e : graph.get(u)) if (left - e[1] >= home[e[0]]) walk(e[0], left - e[1], quality);
        visits[u]--;
    }
}
''',
test=r'''
class MaximumPathQualityTest {

    private final MaximumPathQuality solution = new MaximumPathQuality();

    @Test
    void examples() {
        assertEquals(75, solution.maximalPathQuality(new int[]{0, 32, 10, 43}, new int[][]{{0, 1, 10}, {1, 2, 15}, {0, 3, 10}}, 49));
        assertEquals(25, solution.maximalPathQuality(new int[]{5, 10, 15, 20}, new int[][]{{0, 1, 10}, {1, 2, 10}, {0, 3, 10}}, 30));
        assertEquals(7, solution.maximalPathQuality(new int[]{1, 2, 3, 4}, new int[][]{{0, 1, 10}, {1, 2, 11}, {2, 3, 12}, {1, 3, 13}}, 50));
        assertEquals(5, solution.maximalPathQuality(new int[]{5}, new int[][]{}, 10));
    }
}
''',
trace=r'''
function run(V, E, T, P) {
  const n = V.length, D = V.map(() => Infinity); D[0] = 0; for (let k = 0; k < n; k++) for (const [a, b, t] of E) { D[b] = Math.min(D[b], D[a] + t); D[a] = Math.min(D[a], D[b] + t); } const N = P.map(([x, y], i) => ({ id: i, label: `${i}: ${V[i]}`, x, y })), S = []; let b = 0; A.step('Each node shows its number and value, each edge its time.', A.graph('graph', N, E)); A.step('Shortest time back to node 0.', A.graph('graph', N, E), A.arr('home', D)); const G = u => A.graph('graph', N, E, { hl: { ...Object.fromEntries(S.map(x => [x, 'ok'])), [u]: 'cur' } }); const f = (u, l) => { S.push(u); const q = [...new Set(S)].reduce((s, x) => s + V[x], 0), w = q > b; b = Math.max(b, q); A.step(`Walk ${S.join(' → ')}: quality ${q}, ${l} seconds left, ${D[u]} needed for the way home.`, G(u), A.vars({ best: b })); for (const [x, y, t] of E) { const v = x === u ? y : y === u ? x : -1; if (v >= 0 && l - t >= D[v]) f(v, l - t); } S.pop(); }; f(0, T); A.step(`Best quality ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two branches fit', 'maxTime = 49', () => run([0, 32, 10, 43], [[0, 1, 10], [1, 2, 15], [0, 3, 10]], 49, [[180, 40], [80, 100], [80, 200], [300, 100]]));
A.scenario('Only one branch fits', 'maxTime = 30', () => run([5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30, [[180, 40], [80, 100], [80, 200], [300, 100]]));
'''),

P(num=2246, slug="longest-path-with-different-adjacent-characters", title="Longest Path With Different Adjacent Characters", diff="Hard", topic="Tree", cls="LongestDifferentPath",
idea="Process children before parents and keep the longest chain of each node.",
vname="Peel off the leaves",
variants=[dict(
name="Depth-first search",
idea="Each call returns the longest chain below and joins the two best ones.",
approach=r'''
**Recursion.** Collect the chains of all children with a different letter. The two longest ones form a path through this node.

* Time: **O(n)** — each node once.
* Space: **O(n)** — child lists and recursion depth (a chain of `10^5` nodes may need a larger stack).
''',
tc="n", sc="n",
java=r'''
public class LongestDifferentPath {

    private List<List<Integer>> children;
    private int best;

    public int longestPath(int[] parent, String s) {
        children = new ArrayList<>();
        best = 0;
        for (int i = 0; i < parent.length; i++) children.add(new ArrayList<>());
        for (int i = 1; i < parent.length; i++) children.get(parent[i]).add(i);
        chain(0, s);
        return best;
    }

    private int chain(int u, String s) {
        int longest = 0, second = 0;
        for (int v : children.get(u)) {
            int length = chain(v, s);
            if (s.charAt(u) == s.charAt(v)) continue;
            if (length > longest) {
                second = longest;
                longest = length;
            } else second = Math.max(second, length);
        }
        best = Math.max(best, longest + second + 1);
        return longest + 1;
    }
}
''',
trace=r'''
function run(p, s, P) {
  const E = p.flatMap((x, i) => (i ? [[x, i]] : [])), D = {}; let b = 0; const G = h => A.graph('node: letter', P.map(([x, y], i) => ({ id: i, label: `${i}: ${s[i]}`, x, y })), E, { hl: { ...D, ...h } }); A.step('Ask every child for its longest chain.', G({})); const f = u => { let a = 0, c = 0; p.forEach((q, v) => { if (q !== u) return; const l = f(v); if (s[u] === s[v]) return; if (l > a) { c = a; a = l; } else c = Math.max(c, l); }); b = Math.max(b, a + c + 1); D[u] = 'ok'; A.step(`Node ${u}: chains ${a} and ${c}, path with ${a + c + 1} node${a + c ? 's' : ''}. Return ${a + 1}.`, G({ [u]: 'cur' }), A.vars({ best: b })); return a + 1; }; f(0); A.step(`Longest path: ${b} nodes.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal neighbours interrupt', '6 nodes', () => run([-1, 0, 0, 1, 1, 2], 'abacbe', [[180, 30], [90, 110], [270, 110], [40, 190], [140, 190], [270, 190]]));
''',
)],
spec=r'''
A tree with root 0 is given by `parent`; `s[i]` is the letter of node `i`. Return the number of nodes on the longest path on which neighbouring nodes have different letters.

**Example**
```
parent = [-1,0,0,1,1,2], s = "abacbe" → 3
parent = [-1,0,0,0], s = "aabc"       → 3
```

**Constraints**
* up to `10^5` nodes
''',
approach=r'''
**Leaves first.** Count the open children of each node. A node without open children is finished: `chain` is the length of the longest downward path that starts there. If its parent has a different letter, this chain can be joined with the best one that arrived there before; the sum is a complete path through the parent. No recursion, so deep trees are no problem.

* Time: **O(n)** — each node once.
* Space: **O(n)** — chains and counters.
''',
tc="n", sc="n",
java=r'''
public class LongestDifferentPath {

    public int longestPath(int[] parent, String s) {
        int n = parent.length, best = 1;
        int[] open = new int[n], chain = new int[n];
        for (int i = 1; i < n; i++) open[parent[i]]++;
        Arrays.fill(chain, 1);
        for (int leaf = 0; leaf < n; leaf++) {
            if (open[leaf] != 0) continue;
            for (int u = leaf; u > 0; u = parent[u]) {
                int p = parent[u];
                open[u] = -1; // done
                if (s.charAt(u) != s.charAt(p)) {
                    best = Math.max(best, chain[p] + chain[u]);
                    chain[p] = Math.max(chain[p], chain[u] + 1);
                }
                if (--open[p] > 0) break;
            }
        }
        return best;
    }
}
''',
test=r'''
class LongestDifferentPathTest {

    private final LongestDifferentPath solution = new LongestDifferentPath();

    @Test
    void examples() {
        assertEquals(3, solution.longestPath(new int[]{-1, 0, 0, 1, 1, 2}, "abacbe"));
        assertEquals(3, solution.longestPath(new int[]{-1, 0, 0, 0}, "aabc"));
        assertEquals(1, solution.longestPath(new int[]{-1}, "z"));
        assertEquals(1, solution.longestPath(new int[]{-1, 0, 1}, "aaa"));
        assertEquals(5, solution.longestPath(new int[]{-1, 0, 1, 0, 3}, "abcde"));
    }
}
''',
trace=r'''
function run(p, s, P) {
  const n = p.length, O = p.map((_, i) => p.filter(x => x === i).length), C = p.map(() => 1), D = {}, E = p.flatMap((x, i) => (i ? [[x, i]] : [])); let b = 1; const G = h => A.graph('node: letter', P.map(([x, y], i) => ({ id: i, label: `${i}: ${s[i]}`, x, y })), E, { hl: { ...D, ...h } }); A.step('Begin with the nodes that have no children.', G({}), A.arr('open children', O)); for (let l = 0; l < n; l++) { if (O[l]) continue; for (let u = l; u > 0; u = p[u]) { const q = p[u], e = s[u] === s[q]; O[u] = -1; D[u] = 'sel'; const c = C[q]; if (!e) { b = Math.max(b, C[q] + C[u]); C[q] = Math.max(C[q], C[u] + 1); } O[q]--; A.step(e ? `Node ${u} and its parent ${q} have the same letter: no connection.` : `Chain of ${C[u]} from node ${u} meets chain of ${c} at ${q}: path with ${c + C[u]} nodes.`, G({ [u]: 'cur', [q]: e ? 'bad' : 'ok' }), A.arr('chain', C, { hl: { [q]: 'cur' } }), A.vars({ best: b })); if (O[q] > 0) break; } } A.step(`Longest path: ${b} nodes.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal neighbours interrupt', '6 nodes', () => run([-1, 0, 0, 1, 1, 2], 'abacbe', [[180, 30], [90, 110], [270, 110], [40, 190], [140, 190], [270, 190]]));
A.scenario('Path through the root', '5 nodes', () => run([-1, 0, 1, 0, 3], 'abcde', [[180, 30], [90, 110], [90, 190], [270, 110], [270, 190]]));
'''),
]
