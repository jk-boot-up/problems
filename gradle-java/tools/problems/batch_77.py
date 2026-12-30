PROBLEMS = [
P(num=835, slug="image-overlap", title="Image Overlap", diff="Medium", topic="Bit Manipulation", cls="ImageOverlap",
idea="Store each row as an integer; shifting and comparing a whole row then takes one step.",
vname="Rows as bitmasks",
variants=[dict(
name="Move cell by cell",
idea="Try each translation and compare every cell.",
approach=r'''
**Brute force.** For each translation, go through all cells that stay inside.

* Time: **O(n⁴)** — about `4n²` translations with up to `n²` cells.
* Space: **O(1)**
''',
tc="exp", sc="1",
java=r'''
public class ImageOverlap {

    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length, best = 0;
        for (int dy = -n + 1; dy < n; dy++) {
            for (int dx = -n + 1; dx < n; dx++) {
                int overlap = 0;
                for (int r = Math.max(0, -dy); r < Math.min(n, n - dy); r++)
                    for (int c = Math.max(0, -dx); c < Math.min(n, n - dx); c++) overlap += img1[r][c] & img2[r + dy][c + dx];
                best = Math.max(best, overlap);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(P, Q) {
  const n = P.length; let m = 0; A.step('Try every translation of the first image.', A.grid('img1', P), A.grid('img2', Q)); for (let dy = 1 - n; dy < n; dy++) for (let dx = 1 - n; dx < n; dx++) { let o = 0; const h = {}, S = P.map(r => r.map(() => '')); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { const y = r + dy, x = c + dx; if (S[y]?.[x] === undefined) continue; S[y][x] = P[r][c]; if (P[r][c] && Q[y][x]) { o++; h[`${y},${x}`] = 'ok'; } } m = Math.max(m, o); A.step(`Rows ${dy}, columns ${dx}: overlap ${o}.`, A.grid('moved img1', S, { hl: h }), A.grid('img2', Q, { hl: h }), A.vars({ best: m })); } A.step(`Largest overlap ${m}.`, A.text('Result', m, m ? 'ok' : 'bad'));
}
A.scenario('One step down and right', '3 × 3', () => run([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]));
''',
), dict(
name="Count the difference vectors",
idea="Each pair of ones asks for one translation; count which one is asked for most.",
approach=r'''
**Pairs of ones.** To put the 1 at `p` onto the 1 at `q`, the image must move by `q - p`. All pairs with the same vector fit at the same time. This is fast if there are only a few ones.

* Time: **O(n² + k₁ · k₂)** — `k₁` and `k₂` ones; O(n⁴) if the images are full.
* Space: **O(n²)** — the lists of ones and the counters.
''',
tc="exp", sc="n2",
java=r'''
public class ImageOverlap {

    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length, best = 0;
        List<int[]> a = ones(img1), b = ones(img2);
        int[][] count = new int[2 * n][2 * n];
        for (int[] p : a) for (int[] q : b) best = Math.max(best, ++count[q[0] - p[0] + n][q[1] - p[1] + n]);
        return best;
    }

    private List<int[]> ones(int[][] image) {
        List<int[]> cells = new ArrayList<>();
        for (int r = 0; r < image.length; r++)
            for (int c = 0; c < image.length; c++) if (image[r][c] == 1) cells.add(new int[]{r, c});
        return cells;
    }
}
''',
trace=r'''
function run(P, Q) {
  const O = I => I.flatMap((r, i) => r.flatMap((x, j) => (x ? [[i, j]] : []))), a = O(P), b = O(Q), C = {}; let m = 0; A.step('Collect the ones of both images.', A.grid('img1', P), A.grid('img2', Q)); for (const p of a) for (const q of b) { const k = `${q[0] - p[0]}, ${q[1] - p[1]}`; C[k] = (C[k] || 0) + 1; m = Math.max(m, C[k]); A.step(`From (${p}) to (${q}): move by ${k}.`, A.grid('img1', P, { hl: { [p.join()]: 'cur' } }), A.grid('img2', Q, { hl: { [q.join()]: 'cur' } }), A.map('count of moves', C, { hl: k }), A.vars({ best: m })); } A.step(`Largest overlap ${m}.`, A.text('Result', m, m ? 'ok' : 'bad'));
}
A.scenario('One step down and right', '3 × 3', () => run([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]));
''',
)],
spec=r'''
Two binary images have the size `n × n`. Move one of them by any number of cells in both directions, without rotating it; ones that leave the image disappear. Return the largest number of places where both images have a 1.

**Example**
```
[[1,1,0],[0,1,0],[0,1,0]], [[0,0,0],[0,1,1],[0,0,1]] → 3
[[0]], [[0]] → 0
```

**Constraints**
* `1 <= n <= 30`
''',
approach=r'''
**Bit parallel.** There are `(2n - 1)²` translations. For each one, shift all rows of the first image by `dx` bits, take the row that is `dy` places away, and count the common ones with AND and `bitCount`. The mask removes bits that leave the image.

* Time: **O(n³)** — `4n²` translations with `n` rows; a row fits into one `int`.
* Space: **O(n)** — one integer per row.
''',
tc="n3", sc="n",
java=r'''
public class ImageOverlap {

    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length, mask = (1 << n) - 1, best = 0;
        int[] a = rows(img1), b = rows(img2);
        for (int dy = -n + 1; dy < n; dy++) {
            for (int dx = -n + 1; dx < n; dx++) {
                int overlap = 0;
                for (int r = Math.max(0, -dy); r < Math.min(n, n - dy); r++) {
                    int shifted = dx < 0 ? a[r] << -dx & mask : a[r] >> dx;
                    overlap += Integer.bitCount(shifted & b[r + dy]);
                }
                best = Math.max(best, overlap);
            }
        }
        return best;
    }

    private int[] rows(int[][] image) {
        int[] rows = new int[image.length];
        for (int r = 0; r < rows.length; r++) for (int cell : image[r]) rows[r] = rows[r] << 1 | cell;
        return rows;
    }
}
''',
test=r'''
class ImageOverlapTest {

    private final ImageOverlap solution = new ImageOverlap();

    @Test
    void examples() {
        assertEquals(3, solution.largestOverlap(new int[][]{{1, 1, 0}, {0, 1, 0}, {0, 1, 0}}, new int[][]{{0, 0, 0}, {0, 1, 1}, {0, 0, 1}}));
        assertEquals(1, solution.largestOverlap(new int[][]{{1}}, new int[][]{{1}}));
        assertEquals(0, solution.largestOverlap(new int[][]{{0}}, new int[][]{{0}}));
        assertEquals(2, solution.largestOverlap(new int[][]{{1, 0, 0}, {0, 0, 0}, {0, 1, 0}}, new int[][]{{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
    }
}
''',
trace=r'''
function run(P, Q) {
  const n = P.length, M = (1 << n) - 1, R = I => I.map(r => parseInt(r.join(''), 2)), a = R(P), b = R(Q), B = x => [...x.toString(2).padStart(n, '0')]; let m = 0; A.step('Each row is a binary number.', A.grid('img1', P), A.grid('img2', Q), A.arr('rows of img1', a), A.arr('rows of img2', b)); for (let dy = 1 - n; dy < n; dy++) for (let dx = 1 - n; dx < n; dx++) { let o = 0; const h = {}, S = [...Array(n)].map(() => 0); for (let r = Math.max(0, -dy); r < Math.min(n, n - dy); r++) { S[r + dy] = dx < 0 ? (a[r] << -dx) & M : a[r] >> dx; B(S[r + dy] & b[r + dy]).forEach((c, i) => { if (c === '1') { o++; h[`${r + dy},${i}`] = 'ok'; } }); } const w = o > m; m = Math.max(m, o); if (o) A.step(`Move by ${dy} row${Math.abs(dy) === 1 ? '' : 's'} and ${dx} column${Math.abs(dx) === 1 ? '' : 's'}: ${o} common one${o > 1 ? 's' : ''}${w ? ', the best so far' : ''}.`, A.grid('moved img1', S.map(B), { hl: h }), A.grid('img2', Q, { hl: h }), A.vars({ best: m })); } A.step(`Largest overlap ${m}.`, A.text('Result', m, m ? 'ok' : 'bad'));
}
A.scenario('One step down and right', '3 × 3', () => run([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]));
A.scenario('Few ones', '3 × 3', () => run([[1, 0, 0], [0, 0, 0], [0, 1, 0]], [[0, 1, 0], [0, 0, 0], [0, 0, 1]]));
'''),

P(num=3432, slug="count-partitions-with-even-sum-difference", title="Count Partitions with Even Sum Difference", diff="Easy", topic="Math", cls="EvenPartitions",
idea="Left minus right has the same parity as left plus right, which is always the total.",
vname="Parity of the total",
variants=[dict(
name="Add up both sides",
idea="Compute both sums for each partition.",
approach=r'''
**Brute force.** Add the left numbers and subtract the right ones.

* Time: **O(n²)** — `n - 1` partitions with `n` numbers.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class EvenPartitions {

    public int countPartitions(int[] nums) {
        int count = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            int difference = 0;
            for (int j = 0; j < nums.length; j++) difference += j <= i ? nums[j] : -nums[j];
            if (difference % 2 == 0) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(a) {
  let c = 0; const S = (x, y) => a.slice(x, y).reduce((p, q) => p + q, 0); A.step('Look at each partition.', A.arr('nums', a)); for (let i = 0; i < a.length - 1; i++) { const l = S(0, i + 1), r = S(i + 1), e = (l - r) % 2 === 0; if (e) c++; A.step(`${l} − ${r} = ${l - r}: ${e ? 'even' : 'odd'}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, j <= i ? 'ok' : 'alt'])) }), A.vars({ count: c })); } A.step(`${c} partition${c === 1 ? '' : 's'}.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Even total', '[10,10,3,7,6]', () => run([10, 10, 3, 7, 6]));
''',
)],
spec=r'''
A partition index `i` (`0 <= i < n - 1`) splits `nums` into two non-empty parts. Return for how many of them the difference of both sums is even.

**Example**
```
[10,10,3,7,6] → 4
[1,2,2]       → 0
[2,4,6,8]     → 3
```

**Constraints**
* `2 <= n <= 100`
''',
approach=r'''
**The position does not matter.** `L - R = (L + R) - 2R`, so the difference is even exactly if the total is even. Then all `n - 1` partitions count, otherwise none.

* Time: **O(n)** — one sum.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class EvenPartitions {

    public int countPartitions(int[] nums) {
        int total = 0;
        for (int x : nums) total += x;
        return total % 2 == 0 ? nums.length - 1 : 0;
    }
}
''',
test=r'''
class EvenPartitionsTest {

    private final EvenPartitions solution = new EvenPartitions();

    @Test
    void examples() {
        assertEquals(4, solution.countPartitions(new int[]{10, 10, 3, 7, 6}));
        assertEquals(0, solution.countPartitions(new int[]{1, 2, 2}));
        assertEquals(3, solution.countPartitions(new int[]{2, 4, 6, 8}));
    }
}
''',
trace=r'''
function run(a) {
  let t = 0; A.step('Add up all numbers.', A.arr('nums', a)); a.forEach((x, i) => { t += x; A.step(`+ ${x} = ${t}, ${t % 2 ? 'odd' : 'even'}.`, A.arr('nums', a, { hl: { [i]: x % 2 ? 'bad' : 'ok' } }), A.vars({ total: t })); }); const r = t % 2 ? 0 : a.length - 1; A.step(t % 2 ? 'An odd total can never be split into two sums of equal parity.' : `Every one of the ${r} partitions has an even difference.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Even total', '[10,10,3,7,6]', () => run([10, 10, 3, 7, 6]));
A.scenario('Odd total', '[1,2,2]', () => run([1, 2, 2]));
'''),

P(num=1903, slug="largest-odd-number-in-string", title="Largest Odd Number in String", diff="Easy", topic="Greedy", cls="LargestOddNumber",
idea="The best substring starts at the beginning and ends at the last odd digit.",
vname="Last odd digit",
variants=[dict(
name="Test all substrings",
idea="Go through every substring and keep the largest odd one.",
approach=r'''
**Brute force.** Compare numbers as texts: first by length, then by digits. Substrings with a leading zero are skipped; they never win.

* Time: **O(n³)** — `n²` substrings, copied and compared.
* Space: **O(n)** — the best substring.
''',
tc="n3", sc="n",
java=r'''
public class LargestOddNumber {

    public String largestOddNumber(String num) {
        String best = "";
        for (int i = 0; i < num.length(); i++) {
            if (num.charAt(i) == '0') continue;
            for (int j = i; j < num.length(); j++) {
                if ((num.charAt(j) - '0') % 2 == 0) continue;
                String part = num.substring(i, j + 1);
                if (part.length() > best.length() || part.length() == best.length() && part.compareTo(best) > 0) best = part;
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  let b = ''; A.step('Look at all substrings with an odd last digit.', A.chars('num', s)); for (let i = 0; i < s.length; i++) for (let j = i; j < s.length; j++) { if (+s[j] % 2 === 0 || s[i] === '0') continue; const p = s.slice(i, j + 1), w = p.length > b.length || (p.length === b.length && p > b); if (w) b = p; A.step(`${p}${w ? ' is the largest so far' : ' is smaller'}.`, A.chars('num', s, { range: [i, j], hl: { [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(b ? `${b}.` : 'No odd number.', A.text('Result', b || '""', b ? 'ok' : 'bad'));
}
A.scenario('Even digits at the end', '"73542"', () => run('73542'));
''',
)],
spec=r'''
Return the largest odd number that is a non-empty substring of `num`, or `""` if there is none.

**Example**
```
"52"    → "5"
"4206"  → ""
"35427" → "35427"
```

**Constraints**
* `1 <= num.length <= 10^5`, no leading zeros
''',
approach=r'''
**Search from the end.** A number is odd exactly if its last digit is odd. Among all substrings with an odd end, the longest is the largest, since there are no leading zeros. So remove even digits from the end.

* Time: **O(n)** — at most one pass.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class LargestOddNumber {

    public String largestOddNumber(String num) {
        int end = num.length();
        while (end > 0 && (num.charAt(end - 1) - '0') % 2 == 0) end--;
        return num.substring(0, end);
    }
}
''',
test=r'''
class LargestOddNumberTest {

    private final LargestOddNumber solution = new LargestOddNumber();

    @Test
    void examples() {
        assertEquals("5", solution.largestOddNumber("52"));
        assertEquals("", solution.largestOddNumber("4206"));
        assertEquals("35427", solution.largestOddNumber("35427"));
    }
}
''',
trace=r'''
function run(s) {
  let e = s.length; const h = {}; A.step('Only the last digit decides whether a number is odd.', A.chars('num', s)); while (e) { const o = +s[e - 1] % 2; if (!o) h[e - 1] = 'bad'; A.step(`${s[e - 1]} is ${o ? 'odd: stop' : 'even: leave it out'}.`, A.chars('num', s, { hl: { ...h, ...(o ? { [e - 1]: 'ok' } : {}) } })); if (o) break; e--; } A.step(e ? `Everything up to index ${e - 1} belongs to the answer.` : 'All digits are even.', A.chars('num', s, { hl: Object.fromEntries([...s].map((_, i) => [i, i < e ? 'ok' : 'bad'])) })); A.step(e ? `${s.slice(0, e)}.` : 'No odd number.', A.text('Result', e ? s.slice(0, e) : '""', e ? 'ok' : 'bad'));
}
A.scenario('Even digits at the end', '"735420"', () => run('735420'));
A.scenario('No odd digit', '"4206"', () => run('4206'));
'''),

P(num=2197, slug="replace-non-coprime-numbers-in-array", title="Replace Non-Coprime Numbers in Array", diff="Hard", topic="Stack", cls="ReplaceNonCoprimes",
idea="After each merge, the new value may also fit to the number before it, so keep merging with the stack.",
vname="Merge with the stack top",
variants=[dict(
name="Search from the beginning",
idea="Look for a pair, replace it, and start again.",
approach=r'''
**Simulation.** After each replacement, the search begins at the start of the list.

* Time: **O(n² · log V)** — up to `n` merges with one search each.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class ReplaceNonCoprimes {

    public List<Integer> replaceNonCoprimes(int[] nums) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        for (int i = 0; i + 1 < list.size(); i++) {
            int gcd = gcd(list.get(i), list.get(i + 1));
            if (gcd == 1) continue;
            list.set(i, list.get(i) / gcd * list.remove(i + 1));
            i = -1;
        }
        return list;
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const g = (x, y) => (y ? g(y, x % y) : x); let c = 0; A.step('Search the first pair with a common divisor.', A.arr('list', a)); for (let i = 0; i + 1 < a.length; i++) { c++; const d = g(a[i], a[i + 1]); if (d === 1) continue; const l = a[i] / d * a[i + 1]; A.step(`${a[i]} and ${a[i + 1]} share ${d}: replace them by ${l}.`, A.arr('list', a, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.vars({ 'tested pairs': c })); a.splice(i, 2, l); A.step('Search again from the beginning.', A.arr('list', a, { hl: { [i]: 'ok' } }), A.vars({ 'tested pairs': c })); i = -1; } A.step('No pair is left.', A.arr('Result', a));
}
A.scenario('Several merges', '7 numbers', () => run([6, 4, 3, 2, 7, 6, 2]));
''',
)],
spec=r'''
As long as two neighbours have a common divisor greater than 1, replace them by their least common multiple. The order does not change the result. Return the final array.

**Example**
```
[6,4,3,2,7,6,2] → [12,7,6]
[2,2,1,1,3,3,3] → [2,1,1,3]
```

**Constraints**
* `1 <= n <= 10^5`; final values are at most `10^8`
''',
approach=r'''
**Finished part on a stack.** The stack never holds two neighbours that could be merged. For a new number: while it has a common divisor with the top, remove the top and continue with the LCM. Then push. Dividing before multiplying keeps the values small.

* Time: **O(n log V)** — each number is pushed and popped at most once; `log V` for Euclid's algorithm.
* Space: **O(n)** — the stack.
''',
tc="nlogn", sc="n",
java=r'''
public class ReplaceNonCoprimes {

    public List<Integer> replaceNonCoprimes(int[] nums) {
        List<Integer> stack = new ArrayList<>();
        for (int x : nums) {
            while (!stack.isEmpty()) {
                int gcd = gcd(stack.getLast(), x);
                if (gcd == 1) break;
                x = stack.removeLast() / gcd * x;
            }
            stack.add(x);
        }
        return stack;
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
''',
test=r'''
class ReplaceNonCoprimesTest {

    private final ReplaceNonCoprimes solution = new ReplaceNonCoprimes();

    @Test
    void examples() {
        assertEquals(List.of(12, 7, 6), solution.replaceNonCoprimes(new int[]{6, 4, 3, 2, 7, 6, 2}));
        assertEquals(List.of(2, 1, 1, 3), solution.replaceNonCoprimes(new int[]{2, 2, 1, 1, 3, 3, 3}));
        assertEquals(List.of(5), solution.replaceNonCoprimes(new int[]{5}));
        assertEquals(List.of(60), solution.replaceNonCoprimes(new int[]{4, 3, 5, 60}));
    }
}
''',
trace=r'''
function run(a) {
  const S = [], g = (x, y) => (y ? g(y, x % y) : x); A.step('The stack holds the finished part.', A.arr('nums', a), A.arr('stack', S, { noIdx: true })); a.forEach((x, i) => { let v = x; while (S.length) { const t = S.at(-1), d = g(t, v); if (d === 1) break; S.pop(); const l = t / d * v; A.step(`${t} and ${v} share the divisor ${d}: replace them by ${l}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('stack', [...S, l], { noIdx: true, hl: { [S.length]: 'alt' } })); v = l; } S.push(v); A.step(`Push ${v}${S.length > 1 ? `; it has no common divisor with ${S.at(-2)}` : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('stack', S, { noIdx: true, hl: { [S.length - 1]: 'ok' } })); }); A.step('Nothing can be merged any more.', A.arr('Result', S));
}
A.scenario('Several merges', '7 numbers', () => run([6, 4, 3, 2, 7, 6, 2]));
A.scenario('One number absorbs all', '4 numbers', () => run([4, 3, 5, 60]));
'''),

P(num=1406, slug="stone-game-iii", title="Stone Game III", diff="Hard", topic="Dynamic Programming", cls="StoneGameThree",
idea="For each position, compute how far ahead the player to move can get.",
vname="Best lead from the end",
variants=[dict(
name="Plain recursion",
idea="Try all three moves at every position without storing anything.",
approach=r'''
**Game tree.** The same rule as code; equal positions are computed again and again.

* Time: **O(3^n)** — three moves per position.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class StoneGameThree {

    public String stoneGameIII(int[] stoneValue) {
        int lead = lead(stoneValue, 0);
        return lead > 0 ? "Alice" : lead < 0 ? "Bob" : "Tie";
    }

    private int lead(int[] v, int i) {
        if (i == v.length) return 0;
        int best = Integer.MIN_VALUE, taken = 0;
        for (int j = i; j < Math.min(i + 3, v.length); j++) {
            taken += v[j];
            best = Math.max(best, taken - lead(v, j + 1));
        }
        return best;
    }
}
''',
trace=r'''
function run(v) {
  let c = 0; A.step('Try all moves from the first stone on.', A.arr('values', v)); const f = (i, d) => { if (i === v.length) return 0; c++; let b = -Infinity, y = i, t = 0; for (let j = i; j < Math.min(i + 3, v.length); j++) { t += v[j]; const x = t - f(j + 1, d + 1); if (x > b) { b = x; y = j; } } A.step(`${d % 2 ? 'Bob' : 'Alice'} at stone ${i}: best is to take ${y - i + 1}, lead ${b}.`, A.arr('values', v, { range: [i, y], hl: { [i]: 'cur' } }), A.vars({ depth: d, 'computed positions': c })); return b; }; const l = f(0, 0), r = l > 0 ? 'Alice' : l < 0 ? 'Bob' : 'Tie'; A.step(`Alice's best lead is ${l}.`, A.text('Result', r, 'ok'));
}
A.scenario('A tie', '[1,2,3,6]', () => run([1, 2, 3, 6]));
''',
)],
spec=r'''
Stones with values (also negative ones) lie in a row. Alice and Bob take turns, Alice first; each takes 1, 2 or 3 stones from the front. Both play as well as possible. Return `"Alice"`, `"Bob"` or `"Tie"`.

**Example**
```
[1,2,3,7]  → "Bob"
[1,2,3,-9] → "Alice"
[1,2,3,6]  → "Tie"
```

**Constraints**
* `1 <= n <= 5 * 10^4`
''',
approach=r'''
**Difference instead of two scores.** `lead(i)` is the best difference for the player who moves at stone `i`. After taking some stones, the opponent has `lead(j)`, which counts against you: `taken - lead(j)`. Only the next three values are needed.

* Time: **O(n)** — three choices per position.
* Space: **O(1)** — three values.
''',
tc="n", sc="1",
java=r'''
public class StoneGameThree {

    public String stoneGameIII(int[] stoneValue) {
        int[] lead = new int[4]; // lead[j % 4] for the next three positions
        for (int i = stoneValue.length - 1; i >= 0; i--) {
            int best = Integer.MIN_VALUE, taken = 0;
            for (int j = i; j < Math.min(i + 3, stoneValue.length); j++) {
                taken += stoneValue[j];
                int rest = j + 1 == stoneValue.length ? 0 : lead[(j + 1) % 4];
                best = Math.max(best, taken - rest);
            }
            lead[i % 4] = best;
        }
        return lead[0] > 0 ? "Alice" : lead[0] < 0 ? "Bob" : "Tie";
    }
}
''',
test=r'''
class StoneGameThreeTest {

    private final StoneGameThree solution = new StoneGameThree();

    @Test
    void examples() {
        assertEquals("Bob", solution.stoneGameIII(new int[]{1, 2, 3, 7}));
        assertEquals("Alice", solution.stoneGameIII(new int[]{1, 2, 3, -9}));
        assertEquals("Tie", solution.stoneGameIII(new int[]{1, 2, 3, 6}));
        assertEquals("Alice", solution.stoneGameIII(new int[]{1, 2, 3, -1, -2, -3, 7}));
    }
}
''',
trace=r'''
function run(v) {
  const n = v.length, L = [...v.map(() => ''), 0]; A.step('Behind the last stone, nobody is ahead.', A.arr('values', v), A.arr('lead', L, { hl: { [n]: 'ok' } })); for (let i = n - 1; i >= 0; i--) { let b = -Infinity, y = 0, t = 0; const T = []; for (let j = i; j < Math.min(n, i + 3); j++) { t += v[j]; const x = t - L[j + 1]; T.push(`${j - i + 1}: ${t} − (${L[j + 1]}) = ${x}`); if (x > b) { b = x; y = j; } } L[i] = b; A.step(`Stone ${i}. Take ${T.join('; ')}.`, A.arr('values', v, { range: [i, y], hl: { [i]: 'cur' } }), A.arr('lead', L, { hl: { [i]: 'cur', [y + 1]: 'ok' } })); } const r = L[0] > 0 ? 'Alice' : L[0] < 0 ? 'Bob' : 'Tie'; A.step(`Alice's best lead is ${L[0]}.`, A.text('Result', r, 'ok'));
}
A.scenario('Bob wins', '[1,2,3,7]', () => run([1, 2, 3, 7]));
A.scenario('Negative stone', '[1,2,3,-9]', () => run([1, 2, 3, -9]));
'''),

P(num=3483, slug="unique-3-digit-even-numbers", title="Unique 3-Digit Even Numbers", diff="Easy", topic="Enumeration", cls="ThreeDigitEven",
idea="Only 450 numbers are possible; check whether the digits are sufficient for each one.",
vname="Test all even numbers",
variants=[dict(
name="Choose three places",
idea="Form all numbers with three nested loops and collect them in a set.",
approach=r'''
**Set against duplicates.** Three different indices give the digits. If a digit occurs twice, the same number is formed several times, so a set is needed.

* Time: **O(n³)** — all ordered triples.
* Space: **O(1)** — at most 450 numbers in the set.
''',
tc="n3", sc="1",
java=r'''
public class ThreeDigitEven {

    public int totalNumbers(int[] digits) {
        MyHashSet<Integer> found = new MyHashSet<>();
        int n = digits.length;
        for (int a = 0; a < n; a++) {
            for (int b = 0; b < n; b++) {
                for (int c = 0; c < n; c++) {
                    if (a == b || b == c || a == c || digits[a] == 0 || digits[c] % 2 == 1) continue;
                    found.add(100 * digits[a] + 10 * digits[b] + digits[c]);
                }
            }
        }
        return found.size();
    }
}
''',
trace=r'''
function run(D) {
  const F = new Set(), n = D.length; A.step('The first digit is not 0, the last one is even.', A.arr('digits', D)); for (let a = 0; a < n; a++) for (let b = 0; b < n; b++) for (let c = 0; c < n; c++) { if (a === b || b === c || a === c || !D[a] || D[c] % 2) continue; const x = 100 * D[a] + 10 * D[b] + D[c], o = !F.has(x); F.add(x); A.step(`${x}${o ? '' : ' is already in the set'}.`, A.arr('digits', D, { hl: { [a]: 'cur', [b]: 'alt', [c]: 'ok' } }), A.arr('found', [...F], { noIdx: true, hl: { [[...F].indexOf(x)]: o ? 'ok' : 'sel' } })); } A.step(`${F.size} number${F.size === 1 ? '' : 's'}.`, A.text('Result', F.size, F.size ? 'ok' : 'bad'));
}
A.scenario('Four different digits', '[1,2,3,4]', () => run([1, 2, 3, 4]));
A.scenario('Equal digits', '[0,2,2]', () => run([0, 2, 2]));
''',
)],
spec=r'''
Return how many different even three-digit numbers can be formed from the given digits. Each digit can be used as often as it occurs; no leading zero.

**Example**
```
[1,2,3,4] → 12
[0,2,2]   → 2   (202, 220)
[6,6,6]   → 1
```

**Constraints**
* `3` to `10` digits
''',
approach=r'''
**Turn the question around.** Count the available digits. For each even number from 100 to 998, take its digits from the stock and test that nothing becomes negative. Each number is tested once, so no duplicates are possible.

* Time: **O(1)** — 450 numbers, plus one pass over the digits.
* Space: **O(1)** — ten counters.
''',
tc="1", sc="1",
java=r'''
public class ThreeDigitEven {

    public int totalNumbers(int[] digits) {
        int[] stock = new int[10];
        for (int d : digits) stock[d]++;
        int count = 0;
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            stock[a]--;
            stock[b]--;
            stock[c]--;
            if (stock[a] >= 0 && stock[b] >= 0 && stock[c] >= 0) count++;
            stock[a]++;
            stock[b]++;
            stock[c]++;
        }
        return count;
    }
}
''',
test=r'''
class ThreeDigitEvenTest {

    private final ThreeDigitEven solution = new ThreeDigitEven();

    @Test
    void examples() {
        assertEquals(12, solution.totalNumbers(new int[]{1, 2, 3, 4}));
        assertEquals(2, solution.totalNumbers(new int[]{0, 2, 2}));
        assertEquals(1, solution.totalNumbers(new int[]{6, 6, 6}));
        assertEquals(0, solution.totalNumbers(new int[]{1, 3, 5}));
    }
}
''',
trace=r'''
function run(D) {
  const S = new Array(10).fill(0); D.forEach(d => S[d]++); const F = []; A.step('Count the digits.', A.arr('digits', D, { noIdx: true }), A.arr('stock', S)); for (let h = 1; h < 10; h++) { const G = []; for (let x = 100 * h; x < 100 * h + 100; x += 2) { const T = S.slice(); [...String(x)].forEach(c => T[c]--); if (T.every(c => c >= 0)) G.push(x); } F.push(...G); if (S[h] || h === 9) A.step(S[h] ? `${100 * h} to ${100 * h + 98}: ${G.length ? G.join(', ') : 'nothing fits'}.` : `${100 * h} to ${100 * h + 98}: there is no ${h}.`, A.arr('stock', S, { hl: { [h]: S[h] ? 'cur' : 'bad' } }), A.arr('found', F, { noIdx: true })); } A.step('All even numbers were tested.', A.arr('found', F, { noIdx: true })); A.step(`${F.length} number${F.length === 1 ? '' : 's'}.`, A.text('Result', F.length, F.length ? 'ok' : 'bad'));
}
A.scenario('Four different digits', '[1,2,3,4]', () => run([1, 2, 3, 4]));
A.scenario('With a zero', '[0,2,2]', () => run([0, 2, 2]));
'''),

P(num=1541, slug="minimum-insertions-to-balance-a-parentheses-string", title="Minimum Insertions to Balance a Parentheses String", diff="Medium", topic="Greedy", cls="BalanceDoubleParentheses",
idea="Keep track of how many closing brackets are still needed.",
vname="Count the missing brackets",
variants=[dict(
name="Stack of open brackets",
idea="Look at closing brackets in pairs and match them with a stack.",
approach=r'''
**Matching.** For a `)`, check whether the next character is one too. If not, one must be inserted. Then the pair needs an open bracket from the stack; if it is empty, insert one. At the end, each remaining `(` needs two closing brackets.

* Time: **O(n)** — each character once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class BalanceDoubleParentheses {

    public int minInsertions(String s) {
        Deque<Character> open = new ArrayDeque<>();
        int inserted = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') {
                open.push('(');
                continue;
            }
            if (i + 1 < s.length() && s.charAt(i + 1) == ')') i++;
            else inserted++;
            if (open.isEmpty()) inserted++;
            else open.pop();
        }
        return inserted + 2 * open.size();
    }
}
''',
trace=r'''
function run(s) {
  const O = []; let n = 0; A.step('Closing brackets are read in pairs.', A.chars('s', s), A.stack('open', O)); for (let i = 0; i < s.length; i++) { const k = i; if (s[i] === '(') { O.push('('); A.step('Push (.', A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('open', O), A.vars({ inserted: n })); continue; } const T = []; if (s[i + 1] === ')') { i++; T.push('A complete pair'); } else { n++; T.push('A single ), insert the second one'); } if (O.length) { O.pop(); T.push('it closes the top'); } else { n++; T.push('nothing is open, insert ('); } A.step(`${T.join('; ')}.`, A.chars('s', s, { hl: { [k]: 'cur', [i]: 'cur' } }), A.stack('open', O), A.vars({ inserted: n })); } n += 2 * O.length; A.step(`${O.length} open bracket${O.length === 1 ? ' is' : 's are'} left, each needs two.`, A.stack('open', O), A.vars({ inserted: n })); A.step(`${n} insertion${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Missing at both ends', '"))())("', () => run('))())('));
''',
)],
spec=r'''
Each `(` must be closed by two consecutive `))`. Return the smallest number of brackets that must be inserted to make `s` balanced.

**Example**
```
"(()))"  → 1
"())"    → 0
"))())(" → 3
```

**Constraints**
* `1 <= s.length <= 10^5`
''',
approach=r'''
**Demand of closing brackets.** Each `(` adds 2 to `needed`. If `needed` is odd at this moment, a pair `))` was interrupted: insert one `)` first. Each `)` reduces the demand by 1. If it becomes -1, there was no opening bracket: insert `(`, then one more `)` is needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BalanceDoubleParentheses {

    public int minInsertions(String s) {
        int inserted = 0, needed = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') {
                if (needed % 2 == 1) {
                    inserted++;
                    needed--;
                }
                needed += 2;
            } else if (--needed < 0) {
                inserted++;
                needed = 1;
            }
        }
        return inserted + needed;
    }
}
''',
test=r'''
class BalanceDoubleParenthesesTest {

    private final BalanceDoubleParentheses solution = new BalanceDoubleParentheses();

    @Test
    void examples() {
        assertEquals(1, solution.minInsertions("(()))"));
        assertEquals(0, solution.minInsertions("())"));
        assertEquals(3, solution.minInsertions("))())("));
        assertEquals(5, solution.minInsertions(")))))))"));
    }
}
''',
trace=r'''
function run(s) {
  let i = 0, n = 0; A.step('Each ( needs two closing brackets.', A.chars('s', s)); [...s].forEach((c, k) => { let t; const b = i; if (c === '(') { const o = n % 2; if (o) { i++; n--; } n += 2; t = o ? 'a pair was interrupted, insert ) first; then two more are needed' : 'two more closing brackets are needed'; } else if (--n < 0) { i++; n = 1; t = 'nothing is open, insert ( before it; one more ) is needed'; } else t = 'one less is needed'; A.step(`${c}: ${t}.`, A.chars('s', s, { hl: { [k]: i > b ? 'bad' : 'ok' } }), A.vars({ inserted: i, needed: n })); }); A.step(n ? `Append ${n} missing closing bracket${n > 1 ? 's' : ''}.` : 'Nothing is open at the end.', A.vars({ inserted: i, needed: n })); A.step(`${i + n} insertion${i + n === 1 ? '' : 's'}.`, A.text('Result', i + n, 'ok'));
}
A.scenario('Missing at both ends', '"))())("', () => run('))())('));
A.scenario('One closing bracket is missing', '"(()))"', () => run('(()))'));
'''),

P(num=840, slug="magic-squares-in-grid", title="Magic Squares In Grid", diff="Medium", topic="Matrix", cls="MagicSquares",
idea="All 3 × 3 magic squares are rotations or reflections of one, so the ring around the center is always the same cycle.",
vname="Known ring around the 5",
variants=[dict(
name="Check the definition",
idea="Test the numbers and all eight sums for each part.",
approach=r'''
**Direct test.** A bitmask makes sure that 1 to 9 occur once each. Then all rows, columns and diagonals must have the sum 15, because the total is 45.

* Time: **O(m · n)** — a constant number of steps for each part.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MagicSquares {

    public int numMagicSquaresInside(int[][] grid) {
        int count = 0;
        for (int r = 0; r + 2 < grid.length; r++)
            for (int c = 0; c + 2 < grid[0].length; c++) if (isMagic(grid, r, c)) count++;
        return count;
    }

    private boolean isMagic(int[][] g, int r, int c) {
        int seen = 0, diagonal = 0, other = 0;
        for (int i = 0; i < 3; i++) {
            int row = 0, column = 0;
            for (int j = 0; j < 3; j++) {
                seen |= 1 << g[r + i][c + j];
                row += g[r + i][c + j];
                column += g[r + j][c + i];
            }
            if (row != 15 || column != 15) return false;
            diagonal += g[r + i][c + i];
            other += g[r + i][c + 2 - i];
        }
        return seen == 0b1111111110 && diagonal == 15 && other == 15;
    }
}
''',
trace=r'''
function run(G) {
  let n = 0; const T = [0, 1, 2], L = [...T.map(i => [`row ${i}`, T.map(j => [i, j])]), ...T.map(i => [`column ${i}`, T.map(j => [j, i])]), ['diagonal', T.map(i => [i, i])], ['other diagonal', T.map(i => [i, 2 - i])]]; A.step('All eight sums must be 15.', A.grid('grid', G)); for (let r = 0; r + 2 < G.length; r++) for (let c = 0; c + 2 < G[0].length; c++) { const V = T.flatMap(i => T.map(j => G[r + i][c + j])), d = new Set(V).size === 9 && V.every(x => x > 0 && x < 10); A.step(`Part at row ${r}, column ${c}: ${d ? 'contains 1 to 9' : 'does not contain exactly 1 to 9'}.`, A.grid('grid', G, { hl: Object.fromEntries(T.flatMap(i => T.map(j => [`${r + i},${c + j}`, d ? 'ok' : 'bad']))) })); if (!d) continue; let o = true; for (const [t, P] of L) { const s = P.reduce((x, [i, j]) => x + G[r + i][c + j], 0); o &&= s === 15; A.step(`Sum of ${t}: ${s}.`, A.grid('grid', G, { hl: Object.fromEntries(P.map(([i, j]) => [`${r + i},${c + j}`, s === 15 ? 'ok' : 'bad'])) })); if (!o) break; } if (o) n++; } A.step(`${n} magic square${n === 1 ? '' : 's'}.`, A.text('Result', n, n ? 'ok' : 'bad'));
}
A.scenario('One of two parts', '3 × 4', () => run([[4, 3, 8, 4], [9, 5, 1, 9], [2, 7, 6, 2]]));
''',
)],
spec=r'''
A 3 × 3 magic square contains the numbers 1 to 9 once each, and all rows, columns and both diagonals have the same sum. Return how many 3 × 3 parts of the grid are magic squares. The grid can also contain other numbers from 0 to 15.

**Example**
```
[[4,3,8,4],[9,5,1,9],[2,7,6,2]] → 1
[[8]]                           → 0
```

**Constraints**
* up to `10 × 10` numbers
''',
approach=r'''
**Use the structure.** The center must be 5 and the corners are even. Read clockwise around the center, the numbers form the cycle `8 1 6 7 2 9 4 3`, or the same backwards. So take the ring as a text and search it in the doubled cycle, in both directions. An odd start would mean odd corners, so the ring begins with a corner that must be even.

* Time: **O(m · n)** — a constant number of steps for each part.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MagicSquares {

    private static final String CYCLE = "8167294381672943", BACKWARDS = "3492761834927618";
    private static final int[][] RING = {{0, 0}, {0, 1}, {0, 2}, {1, 2}, {2, 2}, {2, 1}, {2, 0}, {1, 0}};

    public int numMagicSquaresInside(int[][] grid) {
        int count = 0;
        for (int r = 0; r + 2 < grid.length; r++) {
            for (int c = 0; c + 2 < grid[0].length; c++) {
                if (grid[r + 1][c + 1] != 5 || grid[r][c] % 2 == 1) continue;
                StringBuilder ring = new StringBuilder();
                for (int[] d : RING) ring.append(grid[r + d[0]][c + d[1]]);
                if (ring.length() == 8 && (CYCLE.contains(ring) || BACKWARDS.contains(ring))) count++;
            }
        }
        return count;
    }
}
''',
test=r'''
class MagicSquaresTest {

    private final MagicSquares solution = new MagicSquares();

    @Test
    void examples() {
        assertEquals(1, solution.numMagicSquaresInside(new int[][]{{4, 3, 8, 4}, {9, 5, 1, 9}, {2, 7, 6, 2}}));
        assertEquals(0, solution.numMagicSquaresInside(new int[][]{{8}}));
        assertEquals(0, solution.numMagicSquaresInside(new int[][]{{5, 5, 5}, {5, 5, 5}, {5, 5, 5}}));
        assertEquals(1, solution.numMagicSquaresInside(new int[][]{{8, 1, 6}, {3, 5, 7}, {4, 9, 2}}));
        assertEquals(0, solution.numMagicSquaresInside(new int[][]{{1, 8, 3}, {6, 5, 4}, {7, 2, 9}}));
    }
}
''',
trace=r'''
function run(G) {
  const C = '8167294381672943', B = [...C].reverse().join(''), K = [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [2, 1], [2, 0], [1, 0]]; let n = 0; A.step('The ring of every magic square is part of this doubled cycle.', A.grid('grid', G), A.chars('cycle', C)); for (let r = 0; r + 2 < G.length; r++) for (let c = 0; c + 2 < G[0].length; c++) { const h = k => Object.fromEntries([...K, [1, 1]].map(d => [`${r + d[0]},${c + d[1]}`, k])), m = G[r + 1][c + 1]; if (m !== 5) { A.step(`Center ${m} is not 5.`, A.grid('grid', G, { hl: { ...h('sel'), [`${r + 1},${c + 1}`]: 'bad' } })); continue; } const s = K.map(d => G[r + d[0]][c + d[1]]).join(''), f = C.includes(s), b = B.includes(s), o = s.length === 8 && G[r][c] % 2 === 0 && (f || b); if (o) n++; const i = f ? C.indexOf(s) : B.indexOf(s); A.step(`Center 5, ring ${s}: ${o ? `found ${f ? 'forwards' : 'backwards'}` : 'not in the cycle'}.`, A.grid('grid', G, { hl: h(o ? 'ok' : 'bad') }), A.chars(f || !o ? 'cycle' : 'cycle backwards', f || !o ? C : B, o ? { range: [i, i + 7] } : {}), A.vars({ count: n })); } A.step('All parts were tested.', A.vars({ count: n })); A.step(`${n} magic square${n === 1 ? '' : 's'}.`, A.text('Result', n, n ? 'ok' : 'bad'));
}
A.scenario('One of two parts', '3 × 4', () => run([[4, 3, 8, 4], [9, 5, 1, 9], [2, 7, 6, 2]]));
A.scenario('Backwards', '4 × 4', () => run([[8, 1, 6, 3], [3, 5, 7, 2], [4, 9, 2, 5], [5, 5, 5, 1]]));
'''),

P(num=945, slug="minimum-increment-to-make-array-unique", title="Minimum Increment to Make Array Unique", diff="Medium", topic="Counting", cls="IncrementToUnique",
idea="Count each value; everything beyond one copy moves on to the next value.",
vname="Push the surplus upwards",
variants=[dict(
name="Sort and raise",
idea="In sorted order, each number must be at least one more than the number before it.",
approach=r'''
**Greedy.** `next` is the smallest value that is still free. A smaller number is raised to it. Keeping the order never costs more.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class IncrementToUnique {

    public int minIncrementForUnique(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int moves = 0, next = 0;
        for (int x : sorted) {
            next = Math.max(next, x);
            moves += next - x;
            next++;
        }
        return moves;
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y), R = s.map(() => ''); let m = 0, n = 0; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them.', A.arr('sorted', s)); s.forEach((x, i) => { n = Math.max(n, x); m += n - x; R[i] = n; A.step(n > x ? `${x} is raised to ${n}: ${n - x} move${n - x > 1 ? 's' : ''}.` : `${x} can stay.`, A.arr('sorted', s, { hl: { [i]: 'cur' } }), A.arr('unique', R, { hl: { [i]: n > x ? 'alt' : 'ok' } }), A.vars({ moves: m })); n++; }); A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('A free place in between', '[3,2,1,2,1,7]', () => run([3, 2, 1, 2, 1, 7]));
''',
)],
spec=r'''
One move increases a number by 1. Return the smallest number of moves until all numbers are different.

**Example**
```
[1,2,2]       → 1
[3,2,1,2,1,7] → 6
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^5`
''',
approach=r'''
**Surplus.** Go through the values from small to large. At each value, one copy may stay; all others are carried to the next value, which costs one move each. Behind the largest value, the rest `r` spreads out and costs `1 + 2 + … + (r - 1)` more.

* Time: **O(n + V)** — `V` is the largest value.
* Space: **O(V)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class IncrementToUnique {

    public int minIncrementForUnique(int[] nums) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1];
        for (int x : nums) count[x]++;
        int carried = 0, moves = 0;
        for (int c : count) {
            carried = Math.max(0, carried + c - 1);
            moves += carried;
        }
        return moves + carried * (carried - 1) / 2;
    }
}
''',
test=r'''
class IncrementToUniqueTest {

    private final IncrementToUnique solution = new IncrementToUnique();

    @Test
    void examples() {
        assertEquals(1, solution.minIncrementForUnique(new int[]{1, 2, 2}));
        assertEquals(6, solution.minIncrementForUnique(new int[]{3, 2, 1, 2, 1, 7}));
        assertEquals(0, solution.minIncrementForUnique(new int[]{5}));
        assertEquals(6, solution.minIncrementForUnique(new int[]{4, 4, 4, 4}));
    }
}
''',
trace=r'''
function run(a) {
  const M = Math.max(...a), C = new Array(M + 1).fill(0); a.forEach(x => C[x]++); let k = 0, m = 0; A.step('Count the values.', A.arr('nums', a), A.arr('count', C)); C.forEach((c, v) => { const h = k + c; k = Math.max(0, h - 1); m += k; A.step(h ? `Value ${v}: ${h} number${h > 1 ? 's' : ''} here, one stays${k ? `, ${k} move${k > 1 ? '' : 's'} on` : ''}.` : `Value ${v}: nobody is here.`, A.arr('count', C, { hl: { [v]: k ? 'bad' : 'ok' } }), A.vars({ carried: k, moves: m })); }); const r = m + k * (k - 1) / 2; A.step(k > 1 ? `The last ${k} spread out behind ${M}: ${k * (k - 1) / 2} more.` : 'Behind the largest value, there are no more collisions.', A.vars({ moves: r })); A.step(`${r} moves.`, A.text('Result', r, 'ok'));
}
A.scenario('A free place in between', '[3,2,1,2,1,7]', () => run([3, 2, 1, 2, 1, 7]));
A.scenario('Equal numbers', '[4,4,4,4]', () => run([4, 4, 4, 4]));
'''),

P(num=2169, slug="count-operations-to-obtain-zero", title="Count Operations to Obtain Zero", diff="Easy", topic="Math", cls="OperationsToZero",
idea="Subtracting the same number again and again is a division.",
vname="Euclid's algorithm",
variants=[dict(
name="Subtract step by step",
idea="Carry out every operation.",
approach=r'''
**Simulation.** With `num2 = 1`, every step only subtracts 1.

* Time: **O(max(a, b))** — at most this many subtractions.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class OperationsToZero {

    public int countOperations(int num1, int num2) {
        int operations = 0;
        while (num1 > 0 && num2 > 0) {
            if (num1 >= num2) num1 -= num2;
            else num2 -= num1;
            operations++;
        }
        return operations;
    }
}
''',
trace=r'''
function run(a, b) {
  let o = 0; A.step(`Begin with ${a} and ${b}.`, A.vars({ num1: a, num2: b })); while (a && b) { const f = a >= b, x = f ? a : b, y = f ? b : a; if (f) a -= b; else b -= a; o++; A.step(`${x} − ${y} = ${x - y}.`, A.vars({ num1: a, num2: b, operations: o })); } A.step('One number is 0.', A.vars({ num1: a, num2: b })); A.step(`${o} operations.`, A.text('Result', o, 'ok'));
}
A.scenario('Several rounds', '7 and 24', () => run(7, 24));
A.scenario('Small numbers', '2 and 3', () => run(2, 3));
''',
)],
spec=r'''
In each operation, subtract the smaller number from the larger one (`num2` from `num1` if they are equal). Return the number of operations until one of them is 0.

**Example**
```
2, 3   → 3
10, 10 → 1
```

**Constraints**
* `0 <= num1, num2 <= 10^5`
''',
approach=r'''
**Whole blocks.** The smaller number can be subtracted `a / b` times before the roles change; `a % b` is left. This is exactly the algorithm for the greatest common divisor, with the quotients added up.

* Time: **O(log min(a, b))** — the smaller number is at least halved every two steps.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class OperationsToZero {

    public int countOperations(int num1, int num2) {
        int operations = 0;
        while (num1 > 0 && num2 > 0) {
            operations += num1 / num2;
            int rest = num1 % num2;
            num1 = num2;
            num2 = rest;
        }
        return operations;
    }
}
''',
test=r'''
class OperationsToZeroTest {

    private final OperationsToZero solution = new OperationsToZero();

    @Test
    void examples() {
        assertEquals(3, solution.countOperations(2, 3));
        assertEquals(1, solution.countOperations(10, 10));
        assertEquals(0, solution.countOperations(0, 5));
        assertEquals(100000, solution.countOperations(100000, 1));
    }
}
''',
trace=r'''
function run(a, b) {
  let o = 0; A.step(`Begin with ${a} and ${b}.`, A.vars({ num1: a, num2: b })); while (a && b) { const q = Math.floor(a / b), r = a % b; o += q; A.step(q ? `${b} fits ${q} time${q > 1 ? 's' : ''} into ${a}: ${q} operation${q > 1 ? 's' : ''} at once.` : `${a} is smaller than ${b}: only swap.`, A.vars({ num1: a, num2: b, operations: o })); a = b; b = r; A.step(`Continue with ${a} and ${b}.`, A.vars({ num1: a, num2: b, operations: o })); } A.step('One number is 0.', A.vars({ operations: o })); A.step(`${o} operations.`, A.text('Result', o, 'ok'));
}
A.scenario('Several rounds', '7 and 24', () => run(7, 24));
A.scenario('One is a multiple', '3 and 12', () => run(3, 12));
'''),

P(num=889, slug="construct-binary-tree-from-preorder-and-postorder-traversal", title="Construct Binary Tree from Preorder and Postorder Traversal", diff="Medium", topic="Divide & Conquer", cls="TreeFromPrePost",
idea="The value after the root in the preorder is the root of the left subtree; its place in the postorder gives the size.",
vname="Map of positions", helpers=["TreeNode"],
variants=[dict(
name="Search each time",
idea="Find the left child in the postorder with a loop.",
approach=r'''
**Copies of the ranges.** The same rule with `Arrays.copyOfRange` and a linear search. This is easier to read, but each level copies its values.

* Time: **O(n²)** — search and copies in every call, if the tree is a chain.
* Space: **O(n²)** — the copied arrays of all open calls, if the tree is a chain.
''',
tc="n2", sc="n",
java=r'''
public class TreeFromPrePost {

    public TreeNode constructFromPrePost(int[] preorder, int[] postorder) {
        int n = preorder.length;
        if (n == 0) return null;
        TreeNode root = new TreeNode(preorder[0]);
        if (n == 1) return root;
        int left = 1;
        while (postorder[left - 1] != preorder[1]) left++;
        root.left = constructFromPrePost(Arrays.copyOfRange(preorder, 1, left + 1), Arrays.copyOfRange(postorder, 0, left));
        root.right = constructFromPrePost(Arrays.copyOfRange(preorder, left + 1, n), Arrays.copyOfRange(postorder, left, n - 1));
        return root;
    }
}
''',
trace=r'''
function run(P, Q) {
  let T = null; A.step('Cut both arrays into parts.', A.arr('preorder', P), A.arr('postorder', Q)); const f = (a, b, p, k) => { if (!a.length) return; const x = A.node(a[0]); if (p) p[k] = x; else T = x; const l = a.length > 1 ? b.indexOf(a[1]) + 1 : 0; A.step(a.length > 1 ? `Root ${a[0]}. Search ${a[1]}: found after ${l} step${l > 1 ? 's' : ''}.` : `${a[0]} is a leaf.`, A.arr('preorder part', a, { hl: { 0: 'cur', [a.length > 1 ? 1 : -1]: 'ok' } }), A.arr('postorder part', b, { hl: Object.fromEntries([...Array(l).keys()].map(i => [i, i === l - 1 ? 'ok' : 'sel'])) }), A.tree('tree', T, { hl: { [x.id]: 'cur' } })); f(a.slice(1, l + 1), b.slice(0, l), x, 'left'); f(a.slice(l + 1), b.slice(l, -1), x, 'right'); }; f(P, Q, null); A.step('All nodes are placed.', A.tree('Result', T));
}
A.scenario('Complete tree', '7 nodes', () => run([1, 2, 4, 5, 3, 6, 7], [4, 5, 2, 6, 7, 3, 1]));
''',
)],
spec=r'''
All values are different. Build a binary tree from its `preorder` and `postorder` traversal. If several trees are possible, any of them is accepted.

**Example**
```
[1,2,4,5,3,6,7], [4,5,2,6,7,3,1] → [1,2,3,4,5,6,7]
```

**Constraints**
* `1 <= n <= 30`
''',
approach=r'''
**Sizes from the postorder.** The first value of a range is the root. The next one is the root of the left subtree. In the postorder, the left subtree ends exactly at this value, which gives its size. If a node has only one child, both sides are possible; here it always becomes the left one. A table stores the position of each value.

* Time: **O(n)** — constant work per node.
* Space: **O(n)** — the table and the recursion.
''',
tc="n", sc="n",
java=r'''
public class TreeFromPrePost {

    private int[] preorder, place;

    public TreeNode constructFromPrePost(int[] preorder, int[] postorder) {
        this.preorder = preorder;
        place = new int[preorder.length + 1];
        for (int i = 0; i < postorder.length; i++) place[postorder[i]] = i;
        return build(0, 0, preorder.length);
    }

    private TreeNode build(int pre, int post, int size) {
        if (size == 0) return null;
        TreeNode root = new TreeNode(preorder[pre]);
        if (size == 1) return root;
        int left = place[preorder[pre + 1]] - post + 1;
        root.left = build(pre + 1, post, left);
        root.right = build(pre + 1 + left, post + left, size - 1 - left);
        return root;
    }
}
''',
test=r'''
class TreeFromPrePostTest {

    private final TreeFromPrePost solution = new TreeFromPrePost();

    private void orders(TreeNode n, List<Integer> pre, List<Integer> post) {
        if (n == null) return;
        pre.add(n.val);
        orders(n.left, pre, post);
        orders(n.right, pre, post);
        post.add(n.val);
    }

    private void check(int[] pre, int[] post) {
        List<Integer> a = new ArrayList<>(), b = new ArrayList<>();
        orders(solution.constructFromPrePost(pre, post), a, b);
        assertArrayEquals(pre, a.stream().mapToInt(x -> x).toArray());
        assertArrayEquals(post, b.stream().mapToInt(x -> x).toArray());
    }

    @Test
    void examples() {
        check(new int[]{1, 2, 4, 5, 3, 6, 7}, new int[]{4, 5, 2, 6, 7, 3, 1});
        check(new int[]{1}, new int[]{1});
        check(new int[]{2, 1, 3}, new int[]{3, 1, 2});
        check(new int[]{1, 2, 3, 4, 5}, new int[]{3, 4, 2, 5, 1});
    }
}
''',
trace=r'''
function run(P, Q) {
  let T = null; const n = P.length; A.step('Preorder begins with the root, postorder ends with it.', A.arr('preorder', P), A.arr('postorder', Q)); const f = (a, b, s, p, k) => { if (!s) return; const x = A.node(P[a]); if (p) p[k] = x; else T = x; const l = s > 1 ? Q.indexOf(P[a + 1]) - b + 1 : 0; A.step(s > 1 ? `${P[a]} is the root of ${s} nodes. The left child is ${P[a + 1]}, its subtree has ${l} node${l > 1 ? 's' : ''}.` : `${P[a]} is a leaf.`, A.arr('preorder', P, { range: [a, a + s - 1], hl: { [a]: 'cur', [s > 1 ? a + 1 : -1]: 'ok' } }), A.arr('postorder', Q, { range: [b, b + s - 1], hl: { [s > 1 ? b + l - 1 : -1]: 'ok' } }), A.tree('tree', T, { hl: { [x.id]: 'cur' } })); f(a + 1, b, l, x, 'left'); f(a + 1 + l, b + l, s - 1 - l, x, 'right'); }; f(0, 0, n, null); A.step('All nodes are placed.', A.tree('Result', T));
}
A.scenario('Complete tree', '7 nodes', () => run([1, 2, 4, 5, 3, 6, 7], [4, 5, 2, 6, 7, 3, 1]));
A.scenario('A node with one child', '4 nodes', () => run([1, 2, 3, 4], [3, 2, 4, 1]));
'''),

P(num=757, slug="set-intersection-size-at-least-two", title="Set Intersection Size At Least Two", diff="Hard", topic="Intervals", cls="IntersectionSizeTwo",
idea="In the order of the ends, always choose points as far to the right as possible.",
vname="Remember the two largest points",
variants=[dict(
name="Go backwards by start",
idea="Count how many points each interval still needs, from the last start to the first.",
approach=r'''
**Open demand.** Sort by start, falling. Each interval still needs a number of points (0, 1 or 2). Take the smallest integers from its start on, as many as needed, and reduce the demand of all remaining intervals that contain them.

* Time: **O(n²)** — every chosen interval looks at all remaining ones.
* Space: **O(n)** — the demands.
''',
tc="n2", sc="n",
java=r'''
public class IntersectionSizeTwo {

    public int intersectionSizeTwo(int[][] intervals) {
        int[][] sorted = intervals.clone();
        Arrays.sort(sorted, (a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(a[1], b[1]));
        int[] needed = new int[sorted.length];
        Arrays.fill(needed, 2);
        int size = 0;
        for (int i = 0; i < sorted.length; i++) {
            int amount = needed[i];
            size += amount;
            for (int point = sorted[i][0]; point < sorted[i][0] + amount; point++)
                for (int j = i; j < sorted.length; j++) if (needed[j] > 0 && point <= sorted[j][1]) needed[j]--;
        }
        return size;
    }
}
''',
trace=r'''
function run(I) {
  const S = I.slice().sort((a, b) => b[0] - a[0] || a[1] - b[1]), L = S.map(x => x.join('–')), N = S.map(() => 2), P = []; A.step('Sort by start, the last one first.', A.arr('sorted', L, { noIdx: true }), A.arr('still needed', N, { noIdx: true })); S.forEach(([a], i) => { const k = N[i], Q = []; for (let p = a; p < a + k; p++) { P.push(p); Q.push(p); for (let j = i; j < S.length; j++) if (N[j] && p <= S[j][1]) N[j]--; } A.step(k ? `${L[i]} needs ${k}: take ${Q.join(' and ')}.` : `${L[i]} is satisfied.`, A.arr('sorted', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('still needed', N, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('points', P, { noIdx: true })); }); A.step(`${P.length} points.`, A.text('Result', P.length, 'ok'));
}
A.scenario('One shared point', '3 intervals', () => run([[1, 3], [3, 7], [8, 9]]));
''',
)],
spec=r'''
Return the smallest size of a set of integers that contains at least two numbers from each interval `[start, end]`.

**Example**
```
[[1,3],[3,7],[8,9]]       → 5
[[1,3],[1,4],[2,5],[3,5]] → 3
[[1,2],[2,3],[2,4],[4,5]] → 5
```

**Constraints**
* up to `3000` intervals
''',
approach=r'''
**Greedy by end.** Sort by end; for equal ends, larger starts first, since they are harder to satisfy. Only the two largest chosen points matter for later intervals. If both lie inside, nothing is needed. If one does, add the end. If none does, add `end - 1` and `end`: these help the following intervals most.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class IntersectionSizeTwo {

    public int intersectionSizeTwo(int[][] intervals) {
        int[][] sorted = intervals.clone();
        Arrays.sort(sorted, (a, b) -> a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(b[0], a[0]));
        int size = 0, second = -1, last = -1;
        for (int[] interval : sorted) {
            if (interval[0] <= second) continue;
            if (interval[0] <= last) {
                size++;
                second = last;
            } else {
                size += 2;
                second = interval[1] - 1;
            }
            last = interval[1];
        }
        return size;
    }
}
''',
test=r'''
class IntersectionSizeTwoTest {

    private final IntersectionSizeTwo solution = new IntersectionSizeTwo();

    @Test
    void examples() {
        assertEquals(5, solution.intersectionSizeTwo(new int[][]{{1, 3}, {3, 7}, {8, 9}}));
        assertEquals(3, solution.intersectionSizeTwo(new int[][]{{1, 3}, {1, 4}, {2, 5}, {3, 5}}));
        assertEquals(5, solution.intersectionSizeTwo(new int[][]{{1, 2}, {2, 3}, {2, 4}, {4, 5}}));
        assertEquals(2, solution.intersectionSizeTwo(new int[][]{{0, 1}}));
    }
}
''',
trace=r'''
function run(I) {
  const S = I.slice().sort((a, b) => a[1] - b[1] || b[0] - a[0]), L = S.map(x => x.join('–')), P = []; A.step('The intervals.', A.arr('intervals', I.map(x => x.join('–')), { noIdx: true })); A.step('Sort by end; for equal ends, larger starts first.', A.arr('sorted', L, { noIdx: true })); S.forEach(([a, b], i) => { const n = P.filter(p => p >= a).length, k = P.length; if (n === 1) P.push(b); else if (!n) P.push(b - 1, b); A.step(n > 1 ? `${L[i]} already contains two points.` : n ? `${L[i]} contains only ${P[k - 1]}: add ${b}.` : `${L[i]} contains no point: add ${b - 1} and ${b}.`, A.arr('sorted', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('points', P, { noIdx: true, hl: Object.fromEntries(P.map((p, j) => [j, j >= k ? 'ok' : p >= a ? 'alt' : ''])) })); }); A.step(`${P.length} points.`, A.text('Result', P.length, 'ok'));
}
A.scenario('One shared point', '3 intervals', () => run([[1, 3], [3, 7], [8, 9]]));
A.scenario('Many overlaps', '4 intervals', () => run([[1, 3], [1, 4], [2, 5], [3, 5]]));
'''),

P(num=1886, slug="determine-whether-matrix-can-be-obtained-by-rotation", title="Determine Whether Matrix Can Be Obtained By Rotation", diff="Easy", topic="Matrix", cls="MatrixRotation",
idea="Compute the target place of each cell for all four rotations in a single pass.",
vname="Four comparisons at once",
variants=[dict(
name="Rotate and compare",
idea="Build the rotated matrix up to three times.",
approach=r'''
**Simulation.** Compare, then rotate by 90 degrees, four times in total.

* Time: **O(n²)** — four rounds over all cells.
* Space: **O(n²)** — the rotated copy.
''',
tc="n2", sc="n2",
java=r'''
public class MatrixRotation {

    public boolean findRotation(int[][] mat, int[][] target) {
        int n = mat.length;
        for (int turn = 0; turn < 4; turn++) {
            if (Arrays.deepEquals(mat, target)) return true;
            int[][] rotated = new int[n][n];
            for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) rotated[c][n - 1 - r] = mat[r][c];
            mat = rotated;
        }
        return false;
    }
}
''',
trace=r'''
function run(M, T) {
  const n = M.length; A.step('Compare, then rotate by 90 degrees.', A.grid('mat', M), A.grid('target', T)); for (let t = 0; t < 4; t++) { const h = {}; let o = true; M.forEach((r, i) => r.forEach((x, j) => { const e = x === T[i][j]; o &&= e; h[`${i},${j}`] = e ? 'ok' : 'bad'; })); A.step(`After ${90 * t}°: ${o ? 'equal' : 'different'}.`, A.grid('rotated', M, { hl: h }), A.grid('target', T)); if (o) { A.step(`${t} turn${t === 1 ? '' : 's'} ${t === 1 ? 'was' : 'were'} necessary.`, A.vars({ turns: t })); A.step('Possible.', A.text('Result', true, 'ok')); return; } M = M.map((r, i) => r.map((_, j) => M[n - 1 - j][i])); } A.step('Not possible.', A.text('Result', false, 'bad'));
}
A.scenario('Half a turn', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[1, 1, 1], [0, 1, 0], [0, 0, 0]]));
A.scenario('Not possible', '2 × 2', () => run([[0, 1], [1, 1]], [[1, 0], [0, 1]]));
''',
)],
spec=r'''
Return whether the binary matrix `mat` becomes equal to `target` by rotating it by 0, 90, 180 or 270 degrees.

**Example**
```
[[0,1],[1,0]], [[1,0],[0,1]] → true
[[0,1],[1,1]], [[1,0],[0,1]] → false
```

**Constraints**
* `1 <= n <= 10`
''',
approach=r'''
**Index formulas.** Turning clockwise, the cell `(r, c)` goes to `(c, n-1-r)`, then to `(n-1-r, n-1-c)`, then to `(n-1-c, r)`. One flag per rotation stays true as long as no cell contradicts it.

* Time: **O(n²)** — four comparisons per cell.
* Space: **O(1)** — four flags.
''',
tc="n2", sc="1",
java=r'''
public class MatrixRotation {

    public boolean findRotation(int[][] mat, int[][] target) {
        int last = mat.length - 1;
        boolean by0 = true, by90 = true, by180 = true, by270 = true;
        for (int r = 0; r <= last; r++) {
            for (int c = 0; c <= last; c++) {
                by0 &= mat[r][c] == target[r][c];
                by90 &= mat[r][c] == target[c][last - r];
                by180 &= mat[r][c] == target[last - r][last - c];
                by270 &= mat[r][c] == target[last - c][r];
            }
        }
        return by0 || by90 || by180 || by270;
    }
}
''',
test=r'''
class MatrixRotationTest {

    private final MatrixRotation solution = new MatrixRotation();

    @Test
    void examples() {
        assertTrue(solution.findRotation(new int[][]{{0, 1}, {1, 0}}, new int[][]{{1, 0}, {0, 1}}));
        assertFalse(solution.findRotation(new int[][]{{0, 1}, {1, 1}}, new int[][]{{1, 0}, {0, 1}}));
        assertTrue(solution.findRotation(new int[][]{{0, 0, 0}, {0, 1, 0}, {1, 1, 1}}, new int[][]{{1, 1, 1}, {0, 1, 0}, {0, 0, 0}}));
    }
}
''',
trace=r'''
function run(M, T) {
  const l = M.length - 1, O = [true, true, true, true], N = ['0°', '90°', '180°', '270°']; A.step('One flag for each rotation.', A.grid('mat', M), A.grid('target', T)); for (let r = 0; r <= l; r++) for (let c = 0; c <= l; c++) { const P = [[r, c], [c, l - r], [l - r, l - c], [l - c, r]], X = []; P.forEach(([y, x], i) => { if (O[i] && T[y][x] !== M[r][c]) { O[i] = false; X.push(N[i]); } }); A.step(`Cell (${r}, ${c}) is ${M[r][c]}: ${X.length ? `${X.join(' and ')} no longer possible` : 'no contradiction'}.`, A.grid('mat', M, { hl: { [`${r},${c}`]: 'cur' } }), A.grid('target', T, { hl: Object.fromEntries(P.map(([y, x]) => [`${y},${x}`, T[y][x] === M[r][c] ? 'ok' : 'bad'])) }), A.vars(Object.fromEntries(N.map((n, i) => [n, O[i]])))); } const o = O.includes(true); A.step(o ? `Rotation by ${N[O.indexOf(true)]} fits.` : 'No rotation fits.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Half a turn', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[1, 1, 1], [0, 1, 0], [0, 0, 0]]));
A.scenario('Not possible', '2 × 2', () => run([[0, 1], [1, 1]], [[1, 0], [0, 1]]));
'''),

P(num=2680, slug="maximum-or", title="Maximum OR", diff="Medium", topic="Bit Manipulation", cls="MaximumOr",
idea="Two masks are enough to know the OR of all other numbers.",
vname="Bits that occur more than once",
variants=[dict(
name="Prefix and suffix OR",
idea="Combine everything before and everything behind each number.",
approach=r'''
**Two directions.** OR has no inverse operation, so the OR of all others is composed of a prefix and a suffix.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the suffix values.
''',
tc="n", sc="n",
java=r'''
public class MaximumOr {

    public long maximumOr(int[] nums, int k) {
        int n = nums.length;
        int[] suffix = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suffix[i] = suffix[i + 1] | nums[i];
        long best = 0;
        int prefix = 0;
        for (int i = 0; i < n; i++) {
            best = Math.max(best, prefix | (long) nums[i] << k | suffix[i + 1]);
            prefix |= nums[i];
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, S = new Array(n + 1).fill(0); let p = 0, b = 0; A.step('First the OR from each index to the end.', A.arr('nums', a)); for (let i = n - 1; i >= 0; i--) { S[i] = S[i + 1] | a[i]; A.step(`From index ${i}: ${S[i]}.`, A.arr('nums', a, { range: [i, n - 1] }), A.arr('suffix', S, { hl: { [i]: 'cur' } })); } a.forEach((x, i) => { const v = p | (x << k) | S[i + 1]; b = Math.max(b, v); A.step(`${p} | ${x << k} | ${S[i + 1]} = ${v}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('suffix', S, { hl: { [i + 1]: 'ok' } }), A.vars({ prefix: p, best: b })); p |= x; }); A.step(`Largest OR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three numbers', 'k = 2', () => run([8, 1, 2], 2));
''',
)],
spec=r'''
In one operation, multiply a number by 2. Return the largest possible OR of all numbers after at most `k` operations.

**Example**
```
[12,9], k = 1  → 30
[8,1,2], k = 2 → 35
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= nums[i] <= 10^9`, `1 <= k <= 15`
''',
approach=r'''
**All operations on one number.** The highest bit of the result decides, and it gets highest if one number takes all shifts. Try each number. The OR of the others consists of the bits that occur at least twice (`twice`) and the bits of the total OR that are not in this number.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two masks.
''',
tc="n", sc="1",
java=r'''
public class MaximumOr {

    public long maximumOr(int[] nums, int k) {
        long all = 0, twice = 0, best = 0;
        for (int x : nums) {
            twice |= all & x;
            all |= x;
        }
        for (long x : nums) best = Math.max(best, twice | all ^ x | x << k);
        return best;
    }
}
''',
test=r'''
class MaximumOrTest {

    private final MaximumOr solution = new MaximumOr();

    @Test
    void examples() {
        assertEquals(30L, solution.maximumOr(new int[]{12, 9}, 1));
        assertEquals(35L, solution.maximumOr(new int[]{8, 1, 2}, 2));
        assertEquals(32768000000000L, solution.maximumOr(new int[]{1000000000}, 15));
    }
}
''',
trace=r'''
function run(a, k) {
  const W = (Math.max(...a) << k).toString(2).length, B = x => [...x.toString(2).padStart(W, '0')]; let o = 0, t = 0, b = 0; A.step(`${k} shift${k > 1 ? 's' : ''} to the left, all for one number.`, A.arr('nums', a), A.grid('in binary', a.map(B))); for (const x of a) { t |= o & x; o |= x; } A.step('Which bits occur, and which at least twice?', A.grid('in binary', a.map(B)), A.chars('all', B(o)), A.chars('twice', B(t))); a.forEach((x, i) => { const r = t | (o ^ x), v = r | (x << k); const n = v > b; b = Math.max(b, v); A.step(`Shift ${x} to ${x << k}. The others give ${r}, together ${v}${n ? ', the best so far' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.grid('shifted, others, OR', [B(x << k), B(r), B(v)], { hl: Object.fromEntries(B(v).flatMap((c, j) => (c === '1' ? [[`2,${j}`, n ? 'ok' : 'sel']] : []))) }), A.vars({ best: b })); }); A.step(`Largest OR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Smaller number is better', 'k = 1', () => run([12, 9], 1));
A.scenario('Three numbers', 'k = 2', () => run([8, 1, 2], 2));
'''),

P(num=1436, slug="destination-city", title="Destination City", diff="Easy", topic="Hash Map", cls="DestinationCity",
idea="The destination is the only city from which no path begins.",
vname="Set of start cities",
variants=[dict(
name="Follow the paths",
idea="Go from city to city and search the next path each time.",
approach=r'''
**No extra memory.** Begin with the first target. As long as a path begins there, move on to its target.

* Time: **O(n²)** — one search per step.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class DestinationCity {

    public String destCity(List<List<String>> paths) {
        String city = paths.get(0).get(1);
        for (int i = 0; i < paths.size(); i++) {
            if (!paths.get(i).get(0).equals(city)) continue;
            city = paths.get(i).get(1);
            i = -1; // search again from the beginning
        }
        return city;
    }
}
''',
trace=r'''
function run(P) {
  const L = P.map(p => p.join(' → ')); let c = P[0][1], n = 0; A.step(`Begin with the first target ${c}.`, A.arr('paths', L, { noIdx: true, hl: { 0: 'cur' } }), A.vars({ city: c })); for (let i = 0; i < P.length; i++) { n++; const o = P[i][0] === c; A.step(o ? `A path begins in ${c}: go on to ${P[i][1]}.` : `This path does not begin in ${c}.`, A.arr('paths', L, { noIdx: true, hl: { [i]: o ? 'ok' : 'cur' } }), A.vars({ city: o ? P[i][1] : c, comparisons: n })); if (o) { c = P[i][1]; i = -1; } } A.step(`No path begins in ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Paths in mixed order', '3 paths', () => run([['B', 'C'], ['D', 'B'], ['C', 'A']]));
''',
)],
spec=r'''
Each entry `[a, b]` is a direct path from city `a` to city `b`; together they form one line without a loop. Return the city where the line ends.

**Example**
```
[["London","New York"],["New York","Lima"],["Lima","Sao Paulo"]] → "Sao Paulo"
```

**Constraints**
* up to `100` paths
''',
approach=r'''
**Two passes.** Put all starting cities into a set. The target city that is not in the set is the answer.

* Time: **O(n)** — two passes, for names of limited length.
* Space: **O(n)** — the set.
''',
tc="n", sc="n",
java=r'''
public class DestinationCity {

    public String destCity(List<List<String>> paths) {
        MyHashSet<String> starts = new MyHashSet<>();
        for (List<String> path : paths) starts.add(path.get(0));
        for (List<String> path : paths) if (!starts.contains(path.get(1))) return path.get(1);
        return "";
    }
}
''',
test=r'''
class DestinationCityTest {

    private final DestinationCity solution = new DestinationCity();

    @Test
    void examples() {
        assertEquals("Sao Paulo", solution.destCity(List.of(List.of("London", "New York"), List.of("New York", "Lima"), List.of("Lima", "Sao Paulo"))));
        assertEquals("A", solution.destCity(List.of(List.of("B", "C"), List.of("D", "B"), List.of("C", "A"))));
        assertEquals("Z", solution.destCity(List.of(List.of("A", "Z"))));
    }
}
''',
trace=r'''
function run(P) {
  const L = P.map(p => p.join(' → ')), S = new Set(); A.step('Collect all cities where a path begins.', A.arr('paths', L, { noIdx: true })); P.forEach(([a], i) => { S.add(a); A.step(`${a} is a start.`, A.arr('paths', L, { noIdx: true, hl: { [i]: 'cur' } }), A.hashTable('starts', S, { hl: a })); }); for (let i = 0; i < P.length; i++) { const b = P[i][1], o = !S.has(b); A.step(o ? `${b} is not a start: this is the end.` : `${b} is also a start.`, A.arr('paths', L, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable('starts', S, { hl: b })); if (o) { A.step(`${b}.`, A.text('Result', b, 'ok')); return; } } }
A.scenario('Paths in order', '3 paths', () => run([['London', 'New York'], ['New York', 'Lima'], ['Lima', 'Sao Paulo']]));
A.scenario('Paths in mixed order', '3 paths', () => run([['B', 'C'], ['D', 'B'], ['C', 'A']]));
'''),

P(num=1792, slug="maximum-average-pass-ratio", title="Maximum Average Pass Ratio", diff="Medium", topic="Heap", cls="AveragePassRatio",
idea="Each extra student goes to the class where the ratio grows the most.",
vname="Heap by gain",
variants=[dict(
name="Compare all classes each time",
idea="Search the largest gain in a loop for every student.",
approach=r'''
**Without a heap.** The same greedy choice, but every student looks at all classes.

* Time: **O(n · e)** — one search per extra student.
* Space: **O(n)** — copies of the class values.
''',
tc="n2", sc="n",
java=r'''
public class AveragePassRatio {

    public double maxAverageRatio(int[][] classes, int extraStudents) {
        int n = classes.length;
        double[] pass = new double[n], total = new double[n];
        for (int i = 0; i < n; i++) {
            pass[i] = classes[i][0];
            total[i] = classes[i][1];
        }
        while (extraStudents-- > 0) {
            int best = 0;
            double most = -1;
            for (int i = 0; i < n; i++) {
                double gain = (pass[i] + 1) / (total[i] + 1) - pass[i] / total[i];
                if (gain > most) {
                    most = gain;
                    best = i;
                }
            }
            pass[best]++;
            total[best]++;
        }
        double sum = 0;
        for (int i = 0; i < n; i++) sum += pass[i] / total[i];
        return sum / n;
    }
}
''',
trace=r'''
function run(C, e) {
  C = C.map(c => c.slice()); const g = ([p, t]) => (p + 1) / (t + 1) - p / t, f = x => +x.toFixed(4); A.step('Compute the gain of every class for each student.', A.arr('classes: pass/total', C.map(c => c.join('/')))); for (let s = 1; s <= e; s++) { const G = C.map(g), i = G.indexOf(Math.max(...G)); A.step(`The largest gain is ${f(G[i])} in class ${i}.`, A.arr('classes: pass/total', C.map(c => c.join('/')), { hl: { [i]: 'cur' } }), A.arr('gain', G.map(f), { hl: { [i]: 'ok' } })); C[i][0]++; C[i][1]++; A.step(`One more student for class ${i}.`, A.arr('classes: pass/total', C.map(c => c.join('/')), { hl: { [i]: 'ok' } }), A.vars({ left: e - s })); } const v = f(C.reduce((s, c) => s + c[0] / c[1], 0) / C.length); A.step(`Average ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Three classes', '2 extra students', () => run([[1, 2], [3, 5], [2, 2]], 2));
''',
)],
spec=r'''
Class `i` has `total` students, of whom `pass` will pass. Assign `extraStudents` additional students who surely pass, so that the average pass ratio of all classes is as large as possible. Return this average.

**Example**
```
[[1,2],[3,5],[2,2]], extra = 2 → 0.78333
[[2,4],[3,9],[4,5],[2,10]], extra = 4 → 0.53485
```

**Constraints**
* up to `10^5` classes and extra students
''',
approach=r'''
**Greedy with falling gains.** One more student raises the ratio of a class by `(p+1)/(t+1) - p/t`. This gain gets smaller with every student in the same class, so always taking the largest gain is the best choice. A heap finds this class and takes it back with its new values.

* Time: **O((n + e) log n)** — `e` extra students.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class AveragePassRatio {

    public double maxAverageRatio(int[][] classes, int extraStudents) {
        PriorityQueue<double[]> heap = new PriorityQueue<>((a, b) -> Double.compare(b[0], a[0])); // gain, pass, total
        for (int[] c : classes) heap.add(entry(c[0], c[1]));
        while (extraStudents-- > 0) {
            double[] best = heap.poll();
            heap.add(entry(best[1] + 1, best[2] + 1));
        }
        double sum = 0;
        for (double[] c : heap) sum += c[1] / c[2];
        return sum / classes.length;
    }

    private double[] entry(double pass, double total) {
        return new double[]{(pass + 1) / (total + 1) - pass / total, pass, total};
    }
}
''',
test=r'''
class AveragePassRatioTest {

    private final AveragePassRatio solution = new AveragePassRatio();

    @Test
    void examples() {
        assertEquals(0.78333, solution.maxAverageRatio(new int[][]{{1, 2}, {3, 5}, {2, 2}}, 2), 1e-5);
        assertEquals(0.53485, solution.maxAverageRatio(new int[][]{{2, 4}, {3, 9}, {4, 5}, {2, 10}}, 4), 1e-5);
        assertEquals(1.0, solution.maxAverageRatio(new int[][]{{3, 3}}, 5), 1e-5);
    }
}
''',
trace=r'''
function run(C, e) {
  C = C.map(c => c.slice()); const g = ([p, t]) => (p + 1) / (t + 1) - p / t, f = x => +x.toFixed(4), avg = () => C.reduce((s, c) => s + c[0] / c[1], 0) / C.length; const V = i => { const H = C.map((c, j) => [g(c), j]).sort((a, b) => b[0] - a[0]); return [A.arr('classes: pass/total', C.map(c => c.join('/')), { hl: { [i]: 'ok' } }), A.arr('heap: gain of class', H.map(h => `${f(h[0])} of ${h[1]}`), { noIdx: true, hl: { 0: 'cur' } }), A.vars({ average: f(avg()) })]; }; A.step(`${e} extra student${e > 1 ? 's' : ''}. The heap is ordered by gain.`, V(-1)); for (let s = 1; s <= e; s++) { const G = C.map(g), i = G.indexOf(Math.max(...G)), o = C[i].join('/'); C[i][0]++; C[i][1]++; A.step(`Class ${i} gains the most: ${o} becomes ${C[i].join('/')}.`, V(i)); } A.step('Add up all ratios.', A.arr('ratios', C.map(c => f(c[0] / c[1])))); A.step(`Average ${f(avg())}.`, A.text('Result', f(avg()), 'ok'));
}
A.scenario('Three classes', '2 extra students', () => run([[1, 2], [3, 5], [2, 2]], 2));
A.scenario('Four classes', '4 extra students', () => run([[2, 4], [3, 9], [4, 5], [2, 10]], 4));
'''),

P(num=3020, slug="find-the-maximum-number-of-elements-in-subset", title="Find the Maximum Number of Elements in Subset", diff="Medium", topic="Hash Map", cls="SquarePattern",
idea="Begin with each number and go from square to square as long as there are two of each.",
vname="Follow the squares",
variants=[dict(
name="Count by scanning",
idea="The same steps, but count the copies with a loop.",
approach=r'''
**Without a map.** Each question "how many x are there?" goes through the whole array.

* Time: **O(n²)** — at most five scans for each number.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SquarePattern {

    public int maximumLength(int[] nums) {
        int best = 0;
        for (int start : nums) {
            if (start == 1) {
                int ones = count(nums, 1);
                best = Math.max(best, ones % 2 == 1 ? ones : ones - 1);
                continue;
            }
            int length = 0, copies;
            long x = start;
            for (; (copies = count(nums, x)) >= 2; x *= x) length += 2;
            best = Math.max(best, copies == 1 ? length + 1 : length - 1);
        }
        return best;
    }

    private int count(int[] nums, long x) {
        int copies = 0;
        for (int y : nums) if (x == y) copies++;
        return copies;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0, w = 0; const c = x => { w += a.length; return a.filter(y => y === x).length; }; A.step('Try each number as the start.', A.arr('nums', a)); a.forEach((s, i) => { if (s === 1) { const o = c(1), u = o % 2 ? o : o - 1; b = Math.max(b, u); A.step(`${o} one${o > 1 ? 's' : ''}: ${u} usable.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((y, j) => [j, y === 1 ? 'ok' : ''])) }), A.vars({ best: b, 'compared numbers': w })); return; } let x = s, l = 0, k; const S = new Set(); while ((k = c(x)) >= 2) { S.add(x); l += 2; x *= x; } if (k) S.add(x); const u = k ? l + 1 : l - 1; b = Math.max(b, u); A.step(`Start ${s}: size ${u}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((y, j) => [j, S.has(y) ? 'ok' : ''])), [i]: 'cur' } }), A.vars({ best: b, 'compared numbers': w })); }); A.step(`Largest size ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One square', '[5,4,1,2,2]', () => run([5, 4, 1, 2, 2]));
''',
)],
spec=r'''
Choose a subset that can be arranged as `x, x², x⁴, …, x^k, …, x⁴, x², x`: the middle occurs once, all others twice. Return its largest size.

**Example**
```
[5,4,1,2,2] → 3   (2, 4, 2)
[1,3,2,4]   → 1
```

**Constraints**
* `2 <= n <= 10^5`, numbers up to `10^9`
''',
approach=r'''
**Counts.** Starting from `x`, two copies are needed to go on to `x²`. Squares grow so fast that at most five steps are possible. At the end, one copy is enough for the middle; if there is none, the last pair gives back one. The number 1 is its own square: take an odd number of ones.

* Time: **O(n)** — at most five steps for each different number.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class SquarePattern {

    public int maximumLength(int[] nums) {
        MyHashMap<Long, Integer> count = new MyHashMap<>();
        for (int x : nums) count.merge((long) x, 1, Integer::sum);
        int ones = count.getOrDefault(1L, 0), best = ones % 2 == 1 ? ones : ones - 1;
        for (long start : count.keys()) {
            if (start == 1) continue;
            int length = 0;
            long x = start;
            for (; count.getOrDefault(x, 0) >= 2; x *= x) length += 2;
            best = Math.max(best, count.containsKey(x) ? length + 1 : length - 1);
        }
        return best;
    }
}
''',
test=r'''
class SquarePatternTest {

    private final SquarePattern solution = new SquarePattern();

    @Test
    void examples() {
        assertEquals(3, solution.maximumLength(new int[]{5, 4, 1, 2, 2}));
        assertEquals(1, solution.maximumLength(new int[]{1, 3, 2, 4}));
        assertEquals(5, solution.maximumLength(new int[]{1, 1, 1, 1, 1, 1}));
        assertEquals(5, solution.maximumLength(new int[]{2, 2, 4, 4, 16, 16}));
        assertEquals(1, solution.maximumLength(new int[]{1000000000, 1000000000}));
    }
}
''',
trace=r'''
function run(a) {
  const C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); const o = C[1] || 0; let b = o % 2 ? o : Math.max(0, o - 1); A.step('Count the numbers.', A.arr('nums', a), A.map('count', C)); A.step(o ? `Ones: ${o}, usable ${b}.` : 'There are no ones.', A.map('count', C, { hl: 1 }), A.vars({ best: b })); for (const s of Object.keys(C).map(Number)) { if (s === 1) continue; let x = s, l = 0; const P = []; while ((C[x] || 0) >= 2) { P.push(x); l += 2; x *= x; } const m = C[x] > 0; const S = m ? [...P, x, ...P.slice().reverse()] : [...P, ...P.slice(0, -1).reverse()]; b = Math.max(b, S.length); A.step(`Start ${s}: ${P.length ? `pairs of ${P.join(', ')}; ` : ''}${m ? `${x} is the middle` : `there is no ${x}, so ${P.at(-1)} is the middle`}.`, A.map('count', C, { hl: s }), A.arr('pattern', S, { noIdx: true, hl: { [S.length >> 1]: 'ok' } }), A.vars({ best: b })); } A.step(`Largest size ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One square', '[5,4,1,2,2]', () => run([5, 4, 1, 2, 2]));
A.scenario('Last pair gives the middle', '[2,2,4,4,16,16,1,1]', () => run([2, 2, 4, 4, 16, 16, 1, 1]));
'''),

P(num=2785, slug="sort-vowels-in-a-string", title="Sort Vowels in a String", diff="Medium", topic="Strings", cls="SortVowels",
idea="There are only ten different vowels; count them and write them back in order.",
vname="Counting sort",
variants=[dict(
name="Sort the vowels",
idea="Take out all vowels, sort them, and put them back.",
approach=r'''
**Library sort.** Sorting characters uses their ASCII values, so capitals come first automatically.

* Time: **O(n log n)** — sorting the vowels.
* Space: **O(n)** — vowels and the new string.
''',
tc="nlogn", sc="n",
java=r'''
public class SortVowels {

    public String sortVowels(String s) {
        char[] out = s.toCharArray(), vowels = new char[out.length];
        int size = 0, next = 0;
        for (char c : out) if (isVowel(c)) vowels[size++] = c;
        Arrays.sort(vowels, 0, size);
        for (int i = 0; i < out.length; i++) if (isVowel(out[i])) out[i] = vowels[next++];
        return new String(out);
    }

    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }
}
''',
trace=r'''
function run(s) {
  const I = [...s].flatMap((c, i) => ('aeiouAEIOU'.includes(c) ? [i] : [])), v = I.map(i => s[i]), o = [...s]; A.step('Take out the vowels.', A.chars('s', s, { hl: Object.fromEntries(I.map(i => [i, 'alt'])) }), A.arr('vowels', v)); v.sort(); A.step('Sort them.', A.arr('vowels', v)); I.forEach((i, k) => { o[i] = v[k]; A.step(`Write ${v[k]} to index ${i}.`, A.chars('out', o, { hl: { [i]: 'ok' } }), A.arr('vowels', v, { hl: { [k]: 'cur' } })); }); A.step(`${o.join('')}.`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Capitals first', '"lEetcOde"', () => run('lEetcOde'));
''',
)],
spec=r'''
Consonants keep their places. The vowels (`a e i o u`, in lower and upper case) are rearranged by ascending ASCII value; capitals come first. Return the new string.

**Example**
```
"lEetcOde" → "lEOtcede"
"lYmpH"    → "lYmpH"
```

**Constraints**
* `1 <= s.length <= 10^5`, only letters
''',
approach=r'''
**Ten counters.** Count each vowel. Go through the string again: whenever a vowel stands there, write the smallest one that is left.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the new string.
''',
tc="n", sc="n",
java=r'''
public class SortVowels {

    public String sortVowels(String s) {
        final String vowels = "AEIOUaeiou";
        int[] count = new int[10];
        for (char c : s.toCharArray()) if (vowels.indexOf(c) >= 0) count[vowels.indexOf(c)]++;
        char[] out = s.toCharArray();
        int next = 0;
        for (int i = 0; i < out.length; i++) {
            if (vowels.indexOf(out[i]) < 0) continue;
            while (count[next] == 0) next++;
            out[i] = vowels.charAt(next);
            count[next]--;
        }
        return new String(out);
    }
}
''',
test=r'''
class SortVowelsTest {

    private final SortVowels solution = new SortVowels();

    @Test
    void examples() {
        assertEquals("lEOtcede", solution.sortVowels("lEetcOde"));
        assertEquals("lYmpH", solution.sortVowels("lYmpH"));
        assertEquals("Aaeu", solution.sortVowels("uaeA"));
    }
}
''',
trace=r'''
function run(s) {
  const V = [...'AEIOUaeiou'], C = V.map(v => [...s].filter(c => c === v).length), o = [...s]; const M = h => A.map('left', Object.fromEntries(V.map((v, i) => [v, C[i]]).filter(e => e[1])), { hl: h }); A.step('Count the vowels.', A.chars('s', s, { hl: Object.fromEntries([...s].flatMap((c, i) => (V.includes(c) ? [[i, 'alt']] : []))) }), M()); let n = 0; o.forEach((c, i) => { if (!V.includes(c)) { A.step(`${c} is a consonant and stays.`, A.chars('out', o, { hl: { [i]: 'sel' } }), M()); return; } while (!C[n]) n++; o[i] = V[n]; C[n]--; A.step(`Place of a vowel: write ${V[n]}.`, A.chars('out', o, { hl: { [i]: 'ok' } }), M(V[n])); }); A.step(`${o.join('')}.`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Capitals first', '"lEetcOde"', () => run('lEetcOde'));
A.scenario('No vowels', '"lYmpH"', () => run('lYmpH'));
'''),

P(num=3477, slug="fruits-into-baskets-ii", title="Fruits Into Baskets II", diff="Easy", topic="Segment Tree", cls="FruitsIntoBaskets",
idea="A segment tree over the capacities finds the first fitting basket on the way down.",
vname="Leftmost basket that is large enough",
variants=[dict(
name="Look at each basket",
idea="Search the first free and sufficient basket from the left.",
approach=r'''
**Simulation.** With at most 100 baskets, two loops are completely sufficient.

* Time: **O(n²)** — all baskets for each type.
* Space: **O(n)** — a mark per basket.
''',
tc="n2", sc="n",
java=r'''
public class FruitsIntoBaskets {

    public int numOfUnplacedFruits(int[] fruits, int[] baskets) {
        boolean[] used = new boolean[baskets.length];
        int unplaced = 0;
        for (int fruit : fruits) {
            int b = 0;
            while (b < baskets.length && (used[b] || baskets[b] < fruit)) b++;
            if (b == baskets.length) unplaced++;
            else used[b] = true;
        }
        return unplaced;
    }
}
''',
trace=r'''
function run(F, B) {
  const U = {}; let u = 0; A.step('Place the fruits from left to right.', A.arr('fruits', F), A.arr('baskets', B)); F.forEach((f, k) => { let b = 0; for (; b < B.length; b++) { const o = !U[b] && B[b] >= f; A.step(`Fruit ${f}, basket ${b}: ${U[b] ? 'already used' : o ? 'fits' : 'too small'}.`, A.arr('fruits', F, { hl: { [k]: 'cur' } }), A.arr('baskets', B, { hl: { ...U, [b]: o ? 'ok' : 'bad' } }), A.vars({ unplaced: u })); if (o) break; } if (b === B.length) { u++; A.step(`Fruit ${f} remains.`, A.arr('fruits', F, { hl: { [k]: 'bad' } }), A.vars({ unplaced: u })); } else U[b] = 'sel'; }); A.step(`${u} type${u === 1 ? '' : 's'} without a basket.`, A.text('Result', u, u ? 'bad' : 'ok'));
}
A.scenario('One type is left', '3 baskets', () => run([4, 2, 5], [3, 5, 4]));
''',
)],
spec=r'''
Each fruit type is placed from left to right into the leftmost free basket with at least its quantity; each basket holds only one type. Return how many types remain without a basket.

**Example**
```
fruits = [4,2,5], baskets = [3,5,4] → 1
fruits = [3,6,1], baskets = [6,4,7] → 0
```

**Constraints**
* `1 <= n <= 100`
''',
approach=r'''
**Maximum of each range.** Every node stores the largest free capacity of its range. If the root is too small, no basket fits. Otherwise, go down: to the left child if its maximum is sufficient, else to the right one. The leaf reached is the leftmost fitting basket; set it to 0 and update the way up.

* Time: **O(n log n)** — one way down and up per fruit.
* Space: **O(n)** — the tree.
''',
tc="nlogn", sc="n",
java=r'''
public class FruitsIntoBaskets {

    public int numOfUnplacedFruits(int[] fruits, int[] baskets) {
        int size = 1;
        while (size < baskets.length) size *= 2;
        int[] max = new int[2 * size];
        System.arraycopy(baskets, 0, max, size, baskets.length);
        for (int i = size - 1; i > 0; i--) max[i] = Math.max(max[2 * i], max[2 * i + 1]);
        int unplaced = 0;
        for (int fruit : fruits) {
            if (max[1] < fruit) {
                unplaced++;
                continue;
            }
            int node = 1;
            while (node < size) node = max[2 * node] >= fruit ? 2 * node : 2 * node + 1;
            max[node] = 0;
            while ((node /= 2) > 0) max[node] = Math.max(max[2 * node], max[2 * node + 1]);
        }
        return unplaced;
    }
}
''',
test=r'''
class FruitsIntoBasketsTest {

    private final FruitsIntoBaskets solution = new FruitsIntoBaskets();

    @Test
    void examples() {
        assertEquals(1, solution.numOfUnplacedFruits(new int[]{4, 2, 5}, new int[]{3, 5, 4}));
        assertEquals(0, solution.numOfUnplacedFruits(new int[]{3, 6, 1}, new int[]{6, 4, 7}));
        assertEquals(1, solution.numOfUnplacedFruits(new int[]{9}, new int[]{8}));
    }
}
''',
trace=r'''
function run(F, B) {
  let z = 1, u = 0; while (z < B.length) z *= 2; const M = new Array(2 * z).fill(0); B.forEach((b, i) => (M[z + i] = b)); for (let i = z - 1; i; i--) M[i] = Math.max(M[2 * i], M[2 * i + 1]); const T = P => { const h = {}, b = i => { if (i >= 2 * z) return null; const n = A.node(M[i]); if (P && i in P) h[n.id] = P[i]; n.left = b(2 * i); n.right = b(2 * i + 1); return n; }; const r = b(1); return A.tree('largest free capacity', r, { hl: h }); }; A.step('Leaves are the baskets, inner nodes the maximum below.', A.arr('fruits', F), A.arr('baskets', B), T()); F.forEach((f, k) => { if (M[1] < f) { u++; A.step(`Fruit ${f}: even the largest capacity ${M[1]} is too small.`, A.arr('fruits', F, { hl: { [k]: 'bad' } }), T({ 1: 'bad' }), A.vars({ unplaced: u })); return; } let n = 1; const P = { 1: 'cur' }; while (n < z) { n = M[2 * n] >= f ? 2 * n : 2 * n + 1; P[n] = 'cur'; } P[n] = 'ok'; A.step(`Fruit ${f}: go left whenever the maximum there is sufficient. Basket ${n - z} is found.`, A.arr('fruits', F, { hl: { [k]: 'cur' } }), T(P)); M[n] = 0; while ((n >>= 1)) M[n] = Math.max(M[2 * n], M[2 * n + 1]); A.step('Mark the basket as used and update the maxima above.', A.arr('fruits', F, { hl: { [k]: 'ok' } }), T(P), A.vars({ unplaced: u })); }); A.step(`${u} type${u === 1 ? '' : 's'} without a basket.`, A.text('Result', u, u ? 'bad' : 'ok'));
}
A.scenario('One type is left', '3 baskets', () => run([4, 2, 5], [3, 5, 4]));
A.scenario('Everything fits', '4 baskets', () => run([3, 6, 1, 2], [6, 4, 7, 2]));
'''),

P(num=2210, slug="count-hills-and-valleys-in-an-array", title="Count Hills and Valleys in an Array", diff="Easy", topic="Array", cls="HillsAndValleys",
idea="Skip equal neighbours and keep the last value that was different.",
vname="Remember the last different value",
variants=[dict(
name="Search both neighbours",
idea="For the first element of each group, go left and right to the next different value.",
approach=r'''
**Definition as code.** Equal values are skipped on both sides with loops. Only the first element of a group counts.

* Time: **O(n²)** — both searches can go through the whole array.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class HillsAndValleys {

    public int countHillValley(int[] nums) {
        int count = 0;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] == nums[i - 1]) continue;
            int right = i;
            while (right < nums.length && nums[right] == nums[i]) right++;
            if (right == nums.length) break;
            if (nums[i - 1] < nums[i] == nums[right] < nums[i]) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(a) {
  let c = 0; A.step('Find the next different value on both sides.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { if (a[i] === a[i - 1]) { A.step(`Index ${i} belongs to the group before it.`, A.arr('nums', a, { hl: { [i]: 'sel' } }), A.vars({ count: c })); continue; } let r = i; while (r < a.length && a[r] === a[i]) r++; if (r === a.length) { A.step(`${a[i]} has no different value on the right.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.vars({ count: c })); break; } const h = a[i - 1] < a[i] && a[r] < a[i], v = a[i - 1] > a[i] && a[r] > a[i]; if (h || v) c++; A.step(`${a[i]} between ${a[i - 1]} and ${a[r]}: ${h ? 'a hill' : v ? 'a valley' : 'neither'}.`, A.arr('nums', a, { hl: { [i - 1]: 'cur', [r]: 'cur', [i]: h || v ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} hills and valleys.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Hills and a valley', '[2,4,1,1,6,5]', () => run([2, 4, 1, 1, 6, 5]));
''',
)],
spec=r'''
Equal neighbours form one group. A group is a hill if the closest different values on both sides are smaller, and a valley if both are larger. Groups at the border do not count. Return the number of hills and valleys.

**Example**
```
[2,4,1,1,6,5] → 3
[6,6,5,5,4,1] → 0
```

**Constraints**
* `3 <= n <= 100`
''',
approach=r'''
**Test at the end of a group.** At index `i` with `nums[i] != nums[i + 1]`, a group ends. Its right neighbour is `nums[i + 1]`, its left neighbour is the last different value `left`. Both must be on the same side. Afterwards, this group becomes the new left neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class HillsAndValleys {

    public int countHillValley(int[] nums) {
        int count = 0, left = nums[0];
        for (int i = 1; i < nums.length - 1; i++) {
            int x = nums[i], right = nums[i + 1];
            if (x == right) continue;
            if (left < x && right < x || left > x && right > x) count++;
            left = x;
        }
        return count;
    }
}
''',
test=r'''
class HillsAndValleysTest {

    private final HillsAndValleys solution = new HillsAndValleys();

    @Test
    void examples() {
        assertEquals(3, solution.countHillValley(new int[]{2, 4, 1, 1, 6, 5}));
        assertEquals(0, solution.countHillValley(new int[]{6, 6, 5, 5, 4, 1}));
        assertEquals(0, solution.countHillValley(new int[]{1, 1, 1}));
    }
}
''',
trace=r'''
function run(a) {
  let c = 0, l = a[0]; A.step('Look at each group of equal values once.', A.arr('nums', a), A.vars({ left: l })); for (let i = 1; i < a.length - 1; i++) { const x = a[i], r = a[i + 1]; if (x === r) { A.step(`${x} is followed by the same value: wait for the end of the group.`, A.arr('nums', a, { hl: { [i]: 'sel', [i + 1]: 'sel' } }), A.vars({ left: l, count: c })); continue; } const h = l < x && r < x, v = l > x && r > x; if (h || v) c++; A.step(`${l}, ${x}, ${r}: ${h ? 'a hill' : v ? 'a valley' : 'neither'}.`, A.arr('nums', a, { hl: { [i]: h ? 'ok' : v ? 'alt' : 'bad', [i + 1]: 'cur' } }), A.vars({ left: l, count: c })); l = x; } A.step(`${c} hills and valleys.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Hills and a valley', '[2,4,1,1,6,5]', () => run([2, 4, 1, 1, 6, 5]));
A.scenario('Only downwards', '[6,6,5,5,4,1]', () => run([6, 6, 5, 5, 4, 1]));
'''),
]
