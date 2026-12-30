PROBLEMS = [
P(num=1888, slug="minimum-number-of-flips-to-make-the-binary-string-alternating", title="Minimum Number of Flips to Make the Binary String Alternating", diff="Medium", topic="Sliding Window", cls="AlternatingRotation",
idea="Moving a character to the end changes the number of wrong places by at most one.",
vname="Rotate the counter, not the string",
variants=[dict(
name="Count for each rotation",
idea="Compare every rotation with the pattern from the start.",
approach=r'''
**Brute force.** `(r + i) mod n` reads the rotated string without building it.

* Time: **O(n²)** — `n` rotations with `n` comparisons each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class AlternatingRotation {

    public int minFlips(String s) {
        int n = s.length(), best = n;
        for (int r = 0; r < n; r++) {
            int wrong = 0;
            for (int i = 0; i < n; i++) if (s.charAt((r + i) % n) - '0' != i % 2) wrong++;
            best = Math.min(best, Math.min(wrong, n - wrong));
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, P = [...s].map((_, i) => i % 2); let b = n; A.step('Compare each rotation with 0101….', A.chars('s', s), A.chars('pattern', P)); for (let r = 0; r < n; r++) { const t = s.slice(r) + s.slice(0, r), w = [...t].filter((c, i) => +c !== i % 2).length; b = Math.min(b, w, n - w); A.step(`${t}: ${w} wrong, or ${n - w} for the opposite pattern.`, A.chars('rotation', t, { hl: Object.fromEntries([...t].map((c, i) => [i, +c !== i % 2 ? 'bad' : 'ok'])) }), A.chars('pattern', P), A.vars({ best: b })); } A.step(`${b} flip${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('A rotation solves it', '"01001"', () => run('01001'));
''',
)],
spec=r'''
Two operations are allowed on the binary string `s`: move the first character to the end (free), or flip any character (cost 1). Return the lowest cost to make `s` alternating.

**Example**
```
"111000" → 2
"010"    → 0
"1110"   → 1
```

**Constraints**
* `1 <= s.length <= 10^5`
''',
approach=r'''
**Window over the doubled string.** Count the characters that differ from `0101…`. The other pattern `1010…` differs at all other places, so its cost is `n - wrong`. A rotation removes index `i` and adds the same character at index `i + n`. For even `n`, nothing changes; for odd `n`, the character now belongs to the other parity.

* Time: **O(n)** — constant work per rotation.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class AlternatingRotation {

    public int minFlips(String s) {
        int n = s.length(), wrong = 0;
        for (int i = 0; i < n; i++) if (s.charAt(i) - '0' != i % 2) wrong++;
        int best = Math.min(wrong, n - wrong);
        for (int i = 0; i < n; i++) {
            int bit = s.charAt(i) - '0';
            if (bit != i % 2) wrong--;
            if (bit != (i + n) % 2) wrong++;
            best = Math.min(best, Math.min(wrong, n - wrong));
        }
        return best;
    }
}
''',
test=r'''
class AlternatingRotationTest {

    private final AlternatingRotation solution = new AlternatingRotation();

    @Test
    void examples() {
        assertEquals(2, solution.minFlips("111000"));
        assertEquals(0, solution.minFlips("010"));
        assertEquals(1, solution.minFlips("1110"));
        assertEquals(0, solution.minFlips("01001"));
        assertEquals(0, solution.minFlips("1"));
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, D = s + s, W = (i, p) => +D[i] !== (i + p) % 2; let b = n; A.step('Rotations of s are windows in s + s.', A.chars('s + s', D)); for (let r = 0; r < n; r++) { const h = {}; let w = 0; for (let i = r; i < r + n; i++) if (W(i, 0)) w++; const q = w <= n - w ? 0 : 1; for (let i = r; i < r + n; i++) h[i] = W(i, q) ? 'bad' : 'ok'; b = Math.min(b, w, n - w); A.step(`Rotation by ${r}: ${w} differ from 0101…, ${n - w} from 1010….`, A.chars('s + s', D, { range: [r, r + n - 1], hl: h }), A.vars({ best: b })); } A.step(`${b} flip${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('A rotation solves it', '"01001"', () => run('01001'));
A.scenario('Even length', '"111000"', () => run('111000'));
'''),

P(num=923, slug="3sum-with-multiplicity", title="3Sum With Multiplicity", diff="Medium", topic="Counting", cls="ThreeSumMultiplicity",
idea="There are only 101 different values; count each and choose triples of values.",
vname="Combine values, not indices",
variants=[dict(
name="Count pair sums on the way",
idea="For each last element, look up how many earlier pairs have the missing sum.",
approach=r'''
**Running table.** `pairs[s]` is the number of pairs among the earlier elements with sum `s`. First use the current element as the third one, then add all pairs that it forms with earlier elements.

* Time: **O(n²)** — every pair is added once.
* Space: **O(1)** — 201 sums.
''',
tc="n2", sc="1",
java=r'''
public class ThreeSumMultiplicity {

    public int threeSumMulti(int[] arr, int target) {
        long[] pairs = new long[201];
        long total = 0;
        for (int k = 0; k < arr.length; k++) {
            int missing = target - arr[k];
            if (missing >= 0 && missing <= 200) total += pairs[missing];
            for (int i = 0; i < k; i++) pairs[arr[i] + arr[k]]++;
        }
        return (int) (total % 1_000_000_007);
    }
}
''',
trace=r'''
function run(a, t) {
  const P = {}; let s = 0; A.step('Table of sums of earlier pairs.', A.arr('arr', a), A.map('pairs', P)); a.forEach((x, k) => { const m = t - x, n = P[m] || 0; s += n; A.step(`${x} as the last one needs the pair sum ${m}: ${n} pair${n === 1 ? '' : 's'}.`, A.arr('arr', a, { hl: { [k]: 'cur' } }), A.map('pairs', P, { hl: m }), A.vars({ total: s })); for (let i = 0; i < k; i++) P[a[i] + x] = (P[a[i] + x] || 0) + 1; }); A.step(`${s} triples.`, A.text('Result', s, 'ok'));
}
A.scenario('Many equal values', 'target = 5', () => run([1, 1, 2, 2, 2, 2], 5));
''',
)],
spec=r'''
Return the number of index triples `i < j < k` with `arr[i] + arr[j] + arr[k] == target`, modulo `10^9 + 7`.

**Example**
```
[1,1,2,2,3,3,4,4,5,5], target = 8 → 20
[1,1,2,2,2,2], target = 5         → 12
```

**Constraints**
* `3 <= arr.length <= 3000`, `0 <= arr[i] <= 100`
''',
approach=r'''
**Combinatorics.** For values `x <= y <= z` with the right sum: three different ones give `c(x) · c(y) · c(z)` triples; a value used twice gives `c(c - 1) / 2` choices for it, one used three times `c(c - 1)(c - 2) / 6`.

* Time: **O(n + V²)** — `V = 101` values; `z` follows from `x` and `y`.
* Space: **O(1)** — 101 counters.
''',
tc="n", sc="1",
java=r'''
public class ThreeSumMultiplicity {

    public int threeSumMulti(int[] arr, int target) {
        long[] count = new long[101];
        for (int a : arr) count[a]++;
        long total = 0;
        for (int x = 0; x <= 100; x++) {
            for (int y = x; y <= 100; y++) {
                int z = target - x - y;
                if (z < y || z > 100) continue;
                if (x == z) total += count[x] * (count[x] - 1) * (count[x] - 2) / 6;
                else if (x == y) total += count[x] * (count[x] - 1) / 2 * count[z];
                else if (y == z) total += count[x] * (count[y] * (count[y] - 1) / 2);
                else total += count[x] * count[y] * count[z];
            }
        }
        return (int) (total % 1_000_000_007);
    }
}
''',
test=r'''
class ThreeSumMultiplicityTest {

    private final ThreeSumMultiplicity solution = new ThreeSumMultiplicity();

    @Test
    void examples() {
        assertEquals(20, solution.threeSumMulti(new int[]{1, 1, 2, 2, 3, 3, 4, 4, 5, 5}, 8));
        assertEquals(12, solution.threeSumMulti(new int[]{1, 1, 2, 2, 2, 2}, 5));
        assertEquals(1, solution.threeSumMulti(new int[]{2, 1, 3}, 6));
        assertEquals(4, solution.threeSumMulti(new int[]{0, 0, 0, 0}, 0));
    }
}
''',
trace=r'''
function run(a, t) {
  const C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); const V = Object.keys(C).map(Number); let s = 0; A.step('Count the values.', A.arr('arr', a), A.map('count', C)); for (const x of V) for (const y of V) { const z = t - x - y; if (y < x || z < y) continue; if (!C[z]) { A.step(`${x} + ${y} needs ${z}, which does not occur.`, A.map('count', C, { hl: x }), A.vars({ total: s })); continue; } let n, m; if (x === z) { n = C[x] * (C[x] - 1) * (C[x] - 2) / 6; m = `three of ${C[x]}`; } else if (x === y) { n = C[x] * (C[x] - 1) / 2 * C[z]; m = `two of ${C[x]}, times ${C[z]}`; } else if (y === z) { n = C[x] * C[y] * (C[y] - 1) / 2; m = `${C[x]} times two of ${C[y]}`; } else { n = C[x] * C[y] * C[z]; m = `${C[x]} · ${C[y]} · ${C[z]}`; } s += n; A.step(`${x} + ${y} + ${z}: ${m} = ${n}.`, A.map('count', C, { hl: z }), A.vars({ total: s })); } A.step(`${s} triples.`, A.text('Result', s, 'ok'));
}
A.scenario('Pairs of values', 'target = 8', () => run([1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 8));
A.scenario('Equal values', 'target = 6', () => run([2, 2, 2, 2, 1, 3, 0], 6));
'''),

P(num=3021, slug="alice-and-bob-playing-flower-game", title="Alice and Bob Playing Flower Game", diff="Medium", topic="Math", cls="FlowerGame",
idea="Alice takes the last flower exactly if the total number of flowers is odd.",
vname="Odd total",
variants=[dict(
name="Test all pairs",
idea="Go through all pairs and count the odd sums.",
approach=r'''
**Brute force.** This confirms the formula for small numbers; for `10^5` each, ten billion pairs are too many.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FlowerGame {

    public long flowerGame(int n, int m) {
        long wins = 0;
        for (int x = 1; x <= n; x++)
            for (int y = 1; y <= m; y++) if ((x + y) % 2 == 1) wins++;
        return wins;
    }
}
''',
trace=r'''
function run(n, m) {
  let w = 0; const G = [...Array(n)].map(() => new Array(m).fill('')), H = {}; A.step('Test every pair.', A.grid('winner', G)); for (let x = 1; x <= n; x++) for (let y = 1; y <= m; y++) { const o = (x + y) % 2 === 1; if (o) w++; G[x - 1][y - 1] = o ? 'A' : 'B'; H[`${x - 1},${y - 1}`] = o ? 'ok' : 'bad'; A.step(`${x} + ${y} = ${x + y} flowers: ${o ? 'Alice' : 'Bob'} takes the last one.`, A.grid('winner', G, { hl: H }), A.vars({ wins: w })); } A.step(`${w} pairs.`, A.text('Result', w, 'ok'));
}
A.scenario('One size even', 'n = 3, m = 4', () => run(3, 4));
''',
)],
spec=r'''
Between two players on a circle there are `x` flowers on one side and `y` on the other. Alice begins; in turns, each takes one flower from either side. Whoever takes the last flower wins. Count the pairs `(x, y)` with `1 <= x <= n`, `1 <= y <= m` for which Alice wins.

**Example**
```
n = 3, m = 2 → 3   ((1,2), (2,1), (3,2))
n = 1, m = 1 → 0
```

**Constraints**
* `1 <= n, m <= 10^5`
''',
approach=r'''
**No decisions matter.** The game lasts exactly `x + y` moves, and Alice makes the odd ones. So `x + y` must be odd: one number even, the other odd. Counting both cases gives half of all pairs, rounded down.

* Time: **O(1)** — one multiplication.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class FlowerGame {

    public long flowerGame(int n, int m) {
        return (long) n * m / 2;
    }
}
''',
test=r'''
class FlowerGameTest {

    private final FlowerGame solution = new FlowerGame();

    @Test
    void examples() {
        assertEquals(3L, solution.flowerGame(3, 2));
        assertEquals(0L, solution.flowerGame(1, 1));
        assertEquals(7L, solution.flowerGame(3, 5));
        assertEquals(50000000L, solution.flowerGame(10000, 10000));
    }
}
''',
trace=r'''
function run(n, m) {
  const G = [...Array(n)].map((_, i) => [...Array(m)].map((_, j) => i + j + 2)), H = f => Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (f(i + 1, j + 1) ? [[`${i},${j}`, 'ok']] : [])))); A.step('Total number of flowers for each pair. Rows: x, columns: y.', A.grid('x + y', G)); A.step('Alice makes the moves 1, 3, 5, …: she needs an odd total.', A.grid('x + y', G, { hl: H((x, y) => (x + y) % 2) })); const o = Math.ceil(n / 2), e = n >> 1, p = Math.ceil(m / 2), q = m >> 1; A.step(`x odd, y even: ${o} · ${q} = ${o * q}.`, A.grid('x + y', G, { hl: H((x, y) => x % 2 && y % 2 === 0) })); A.step(`x even, y odd: ${e} · ${p} = ${e * p}.`, A.grid('x + y', G, { hl: H((x, y) => x % 2 === 0 && y % 2) })); const r = Math.floor(n * m / 2); A.step(`Together ⌊${n} · ${m} / 2⌋ = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Both sizes odd', 'n = 3, m = 5', () => run(3, 5));
A.scenario('One size even', 'n = 3, m = 2', () => run(3, 2));
'''),

P(num=2962, slug="count-subarrays-where-max-element-appears-at-least-k-times", title="Count Subarrays Where Max Element Appears at Least K Times", diff="Medium", topic="Sliding Window", cls="MaximumAtLeastK",
idea="For each end, all starts before the k-th last maximum are valid.",
vname="Count the valid starts",
variants=[dict(
name="List of the positions",
idea="Store where the maximum occurs and read the k-th last position.",
approach=r'''
**Direct access.** If the maximum occurred `c >= k` times up to index `i`, the start must not be after `positions[c - k]`. This gives `positions[c - k] + 1` valid starts.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the positions.
''',
tc="n", sc="n",
java=r'''
public class MaximumAtLeastK {

    public long countSubarrays(int[] nums, int k) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        List<Integer> positions = new ArrayList<>();
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == max) positions.add(i);
            if (positions.size() >= k) total += positions.get(positions.size() - k) + 1;
        }
        return total;
    }
}
''',
trace=r'''
function run(a, k) {
  const M = Math.max(...a), P = []; let t = 0; A.step(`Collect the positions of ${M}.`, A.arr('nums', a), A.arr('positions', P)); a.forEach((x, i) => { if (x === M) P.push(i); const o = P.length >= k, p = P[P.length - k]; if (o) t += p + 1; A.step(`End ${i}: ${o ? `start at ${p} or earlier, ${p + 1} possibilit${p ? 'ies' : 'y'}` : 'not enough maxima yet'}.`, A.arr('nums', a, { hl: { [i]: 'cur', ...(o ? { [p]: 'ok' } : {}) } }), A.arr('positions', P, { hl: { [P.length - k]: 'ok' } }), A.vars({ total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, t ? 'ok' : 'bad'));
}
A.scenario('Two maxima needed', '[1,3,2,3,3]', () => run([1, 3, 2, 3, 3], 2));
''',
)],
spec=r'''
Return the number of subarrays that contain the maximum of the whole array at least `k` times.

**Example**
```
[1,3,2,3,3], k = 2 → 6
[1,4,2,1], k = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**The left border marks the first invalid start.** Move `from` to the right as long as the window has `k` maxima. Afterwards, exactly the starts `0 … from - 1` give subarrays with at least `k` maxima that end here.

* Time: **O(n)** — both pointers only move forward.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumAtLeastK {

    public long countSubarrays(int[] nums, int k) {
        int max = 0, inside = 0, from = 0;
        for (int x : nums) max = Math.max(max, x);
        long total = 0;
        for (int x : nums) {
            if (x == max) inside++;
            while (inside == k) if (nums[from++] == max) inside--;
            total += from;
        }
        return total;
    }
}
''',
test=r'''
class MaximumAtLeastKTest {

    private final MaximumAtLeastK solution = new MaximumAtLeastK();

    @Test
    void examples() {
        assertEquals(6L, solution.countSubarrays(new int[]{1, 3, 2, 3, 3}, 2));
        assertEquals(0L, solution.countSubarrays(new int[]{1, 4, 2, 1}, 3));
        assertEquals(6L, solution.countSubarrays(new int[]{5, 5, 5}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  const M = Math.max(...a); let c = 0, f = 0, t = 0; A.step(`The maximum is ${M}. It must occur ${k} time${k > 1 ? 's' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, x === M ? 'alt' : ''])) })); a.forEach((x, i) => { if (x === M) c++; while (c === k) if (a[f++] === M) c--; t += f; A.step(`End ${i}: ${f ? `the starts 0 to ${f - 1} are valid` : 'no start is valid'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(f).keys()].map(j => [j, 'ok'])), [i]: 'cur' } }), A.vars({ 'valid starts': f, total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, t ? 'ok' : 'bad'));
}
A.scenario('Two maxima needed', '[1,3,2,3,3]', () => run([1, 3, 2, 3, 3], 2));
A.scenario('Longer example', '[4,1,4,4,2,4]', () => run([4, 1, 4, 4, 2, 4], 3));
'''),

P(num=2013, slug="detect-squares", title="Detect Squares", diff="Medium", topic="Design", cls="DetectSquares",
idea="A second corner with the same x fixes the side length; then only two squares are possible.",
vname="Partners in the same column",
variants=[dict(
name="Opposite corner",
idea="Try every added point as the opposite corner of the square.",
approach=r'''
**Diagonals.** A point `(a, b)` lies opposite if `|a - x| = |b - y| > 0`. The other two corners are then `(a, y)` and `(x, b)`. Equal points are stored several times in the list, so only the counts of these two are multiplied.

* Time: **O(p)** — per `count` for `p` added points; `add` takes O(1).
* Space: **O(p)** — the list and the counts.
''',
tc="n", sc="n",
java=r'''
public class DetectSquares {

    private final List<int[]> points = new ArrayList<>();
    private final MyHashMap<Integer, Integer> at = new MyHashMap<>();

    public DetectSquares() {
    }

    public void add(int[] point) {
        points.add(point.clone());
        at.merge(1001 * point[0] + point[1], 1, Integer::sum);
    }

    public int count(int[] point) {
        int total = 0;
        for (int[] p : points) {
            if (p[0] == point[0] || Math.abs(p[0] - point[0]) != Math.abs(p[1] - point[1])) continue;
            total += at.getOrDefault(1001 * p[0] + point[1], 0) * at.getOrDefault(1001 * point[0] + p[1], 0);
        }
        return total;
    }
}
''',
trace=r'''
function run(O) {
  const P = [], L = () => P.map(p => `(${p})`); A.step('No points yet.', A.arr('points', L())); for (const [o, x, y] of O) { if (o === 'add') { P.push([x, y]); A.step(`add(${x}, ${y}).`, A.arr('points', L(), { hl: { [P.length - 1]: 'cur' } })); continue; } const c = (a, b) => P.filter(p => p[0] === a && p[1] === b).length; let t = 0; P.forEach(([a, b], i) => { if (a === x || Math.abs(a - x) !== Math.abs(b - y)) return; const k = c(a, y) * c(x, b); t += k; A.step(`count(${x}, ${y}): (${a}, ${b}) lies opposite. Corners (${a}, ${y}) and (${x}, ${b}): ${c(a, y)} · ${c(x, b)} = ${k}.`, A.arr('points', L(), { hl: { [i]: 'cur', ...Object.fromEntries(P.flatMap((p, j) => ((p[0] === a && p[1] === y) || (p[0] === x && p[1] === b) ? [[j, 'ok']] : []))) } })); }); A.step(`count(${x}, ${y}) = ${t}.`, A.arr('points', L()), A.text('Result', t, t ? 'ok' : 'bad')); }
}
A.scenario('One square, then two', '7 calls', () => run([['add', 3, 10], ['add', 11, 2], ['add', 3, 2], ['count', 11, 10], ['count', 14, 8], ['add', 11, 2], ['count', 11, 10]]));
''',
)],
spec=r'''
`add(point)` adds a point; equal points count several times. `count(point)` returns in how many ways three added points form a square with the given point whose sides are parallel to the axes and longer than 0.

**Example**
```
add (3,10), (11,2), (3,2): count(11,10) → 1, count(14,8) → 0
add (11,2): count(11,10) → 2
```

**Constraints**
* coordinates from 0 to 1000, up to `3000` calls
''',
approach=r'''
**Walk along the column.** A table counts the points at each place. For every `y2` in the column of the query, the side is `|y2 - y|`. The two other corners lie to the left or to the right by that distance; multiply the three counts.

* Time: **O(C)** — per `count`, with `C = 1001` places in the column; `add` takes O(1).
* Space: **O(C²)** — the table.
''',
tc="n", sc="n2",
java=r'''
public class DetectSquares {

    private final int[][] at = new int[1001][1001];

    public DetectSquares() {
    }

    public void add(int[] point) {
        at[point[0]][point[1]]++;
    }

    public int count(int[] point) {
        int x = point[0], y = point[1], total = 0;
        for (int y2 = 0; y2 <= 1000; y2++) {
            int side = Math.abs(y2 - y);
            if (side == 0 || at[x][y2] == 0) continue;
            if (x >= side) total += at[x][y2] * at[x - side][y] * at[x - side][y2];
            if (x + side <= 1000) total += at[x][y2] * at[x + side][y] * at[x + side][y2];
        }
        return total;
    }
}
''',
test=r'''
class DetectSquaresTest {

    @Test
    void examples() {
        DetectSquares d = new DetectSquares();
        d.add(new int[]{3, 10});
        d.add(new int[]{11, 2});
        d.add(new int[]{3, 2});
        assertEquals(1, d.count(new int[]{11, 10}));
        assertEquals(0, d.count(new int[]{14, 8}));
        d.add(new int[]{11, 2});
        assertEquals(2, d.count(new int[]{11, 10}));
        d.add(new int[]{19, 2});
        d.add(new int[]{19, 10});
        assertEquals(4, d.count(new int[]{11, 10}));
        assertEquals(0, new DetectSquares().count(new int[]{0, 0}));
    }
}
''',
trace=r'''
function run(O) {
  const n = 6, G = [...Array(n)].map(() => new Array(n).fill('')); const V = h => A.grid('points (row y, column x)', G, { hl: h }), c = (x, y) => (G[y]?.[x] || 0); A.step('No points yet.', V({})); for (const [o, x, y] of O) { if (o === 'add') { G[y][x] = c(x, y) + 1; A.step(`add(${x}, ${y}).`, V({ [`${y},${x}`]: 'cur' })); continue; } let t = 0, any = false; for (let q = 0; q < n; q++) { if (q === y || !c(x, q)) continue; any = true; const s = Math.abs(q - y); for (const z of [x - s, x + s]) { if (z < 0 || z >= n) continue; const k = c(x, q) * c(z, y) * c(z, q); t += k; A.step(`count(${x}, ${y}): partner (${x}, ${q}), side ${s} to the ${z < x ? 'left' : 'right'}: ${c(x, q)} · ${c(z, y)} · ${c(z, q)} = ${k}.`, V({ [`${y},${x}`]: 'cur', [`${q},${x}`]: 'ok', [`${y},${z}`]: c(z, y) ? 'ok' : 'bad', [`${q},${z}`]: c(z, q) ? 'ok' : 'bad' })); } } A.step(any ? `count(${x}, ${y}) = ${t}.` : `count(${x}, ${y}): no other point in this column.`, V({ [`${y},${x}`]: 'cur' }), A.text('Result', t, t ? 'ok' : 'bad')); }
}
A.scenario('One square, then two', '7 calls', () => run([['add', 1, 4], ['add', 4, 1], ['add', 1, 1], ['count', 4, 4], ['count', 5, 3], ['add', 4, 1], ['count', 4, 4]]));
A.scenario('Squares on both sides', '6 calls', () => run([['add', 2, 0], ['add', 0, 0], ['add', 0, 2], ['add', 4, 0], ['add', 4, 2], ['count', 2, 2]]));
'''),

P(num=801, slug="minimum-swaps-to-make-sequences-increasing", title="Minimum Swaps To Make Sequences Increasing", diff="Hard", topic="Dynamic Programming", cls="SwapsForIncreasing",
idea="For each index, keep the lowest cost for both possibilities: kept and swapped.",
vname="Swapped or not",
variants=[dict(
name="Try both choices",
idea="Decide for each index whether to swap and follow all valid ways.",
approach=r'''
**Recursion.** The last values of both arrays are passed on. At each index there are up to two valid choices.

* Time: **O(2^n)** — two choices per index.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class SwapsForIncreasing {

    public int minSwap(int[] nums1, int[] nums2) {
        return from(nums1, nums2, 0, -1, -1);
    }

    private int from(int[] a, int[] b, int i, int lastA, int lastB) {
        if (i == a.length) return 0;
        int best = a.length + 1;
        if (a[i] > lastA && b[i] > lastB) best = from(a, b, i + 1, a[i], b[i]);
        if (b[i] > lastA && a[i] > lastB) best = Math.min(best, 1 + from(a, b, i + 1, b[i], a[i]));
        return best;
    }
}
''',
trace=r'''
function run(a, b) {
  const n = a.length, C = []; let m = Infinity; A.step('Decide for each index: – keep, ⇅ swap.', A.arr('nums1', a), A.arr('nums2', b)); (function f(i, p, q) { const x = a.map((v, j) => (j < C.length && C[j] === '⇅' ? b[j] : v)), y = b.map((v, j) => (j < C.length && C[j] === '⇅' ? a[j] : v)), k = C.filter(c => c === '⇅').length; if (i === n) { m = Math.min(m, k); A.step(`Valid with ${k} swap${k === 1 ? '' : 's'}.`, A.arr('nums1', x), A.arr('nums2', y), A.arr('choices', C, { hl: Object.fromEntries(C.map((_, j) => [j, 'ok'])) }), A.vars({ best: m })); return; } const o = [a[i] > p && b[i] > q, b[i] > p && a[i] > q]; if (!o[0] && !o[1]) { A.step(`Index ${i}: neither choice works.`, A.arr('nums1', x, { hl: { [i]: 'bad' } }), A.arr('nums2', y, { hl: { [i]: 'bad' } }), A.arr('choices', C)); return; } if (o[0]) { C.push('–'); f(i + 1, a[i], b[i]); C.pop(); } if (o[1]) { C.push('⇅'); f(i + 1, b[i], a[i]); C.pop(); } })(0, -1, -1); A.step(`${m} swap${m === 1 ? '' : 's'}.`, A.text('Result', m, 'ok'));
}
A.scenario('Swap at the end', '4 pairs', () => run([1, 3, 5, 4], [1, 2, 3, 7]));
''',
)],
spec=r'''
One operation swaps `nums1[i]` with `nums2[i]`. Return the fewest operations that make both arrays strictly increasing (always possible).

**Example**
```
[1,3,5,4], [1,2,3,7]       → 1
[0,3,5,8,9], [2,1,4,6,9]   → 1
```

**Constraints**
* `2 <= n <= 10^5`
''',
approach=r'''
**Only the previous index matters.** If both arrays increase directly, index `i` must be treated like `i - 1`: both kept or both swapped. If they increase crosswise (`nums1[i] > nums2[i-1]` and `nums2[i] > nums1[i-1]`), exactly one of the two may be swapped. If both hold, take the cheaper way.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.
''',
tc="n", sc="1",
java=r'''
public class SwapsForIncreasing {

    public int minSwap(int[] nums1, int[] nums2) {
        int keep = 0, swap = 1, n = nums1.length;
        for (int i = 1; i < n; i++) {
            int nextKeep = n, nextSwap = n;
            if (nums1[i] > nums1[i - 1] && nums2[i] > nums2[i - 1]) {
                nextKeep = keep;
                nextSwap = swap + 1;
            }
            if (nums1[i] > nums2[i - 1] && nums2[i] > nums1[i - 1]) {
                nextKeep = Math.min(nextKeep, swap);
                nextSwap = Math.min(nextSwap, keep + 1);
            }
            keep = nextKeep;
            swap = nextSwap;
        }
        return Math.min(keep, swap);
    }
}
''',
test=r'''
class SwapsForIncreasingTest {

    private final SwapsForIncreasing solution = new SwapsForIncreasing();

    @Test
    void examples() {
        assertEquals(1, solution.minSwap(new int[]{1, 3, 5, 4}, new int[]{1, 2, 3, 7}));
        assertEquals(1, solution.minSwap(new int[]{0, 3, 5, 8, 9}, new int[]{2, 1, 4, 6, 9}));
        assertEquals(0, solution.minSwap(new int[]{1, 2}, new int[]{1, 2}));
    }
}
''',
trace=r'''
function run(a, b) {
  const n = a.length, F = x => (x >= n ? '∞' : x); let k = 0, s = 1; const V = (i, h) => [A.arr('nums1', a, { hl: { [i]: h, [i - 1]: 'sel' } }), A.arr('nums2', b, { hl: { [i]: h, [i - 1]: 'sel' } })]; A.step('Index 0: keeping costs 0, swapping 1.', V(0, 'cur'), A.vars({ keep: k, swap: s })); for (let i = 1; i < n; i++) { const d = a[i] > a[i - 1] && b[i] > b[i - 1], c = a[i] > b[i - 1] && b[i] > a[i - 1]; let p = n, q = n; if (d) { p = k; q = s + 1; } if (c) { p = Math.min(p, s); q = Math.min(q, k + 1); } k = p; s = q; A.step(`Index ${i}: ${d && c ? 'increasing directly and crosswise, any choice works' : d ? 'only directly, treat it like the one before' : 'only crosswise, exactly one of both is swapped'}.`, V(i, 'cur'), A.vars({ keep: F(k), swap: F(s) })); } A.step(`${Math.min(k, s)} swap${Math.min(k, s) === 1 ? '' : 's'}.`, A.text('Result', Math.min(k, s), 'ok'));
}
A.scenario('Swap at the end', '4 pairs', () => run([1, 3, 5, 4], [1, 2, 3, 7]));
A.scenario('Swap at the start', '5 pairs', () => run([0, 3, 5, 8, 9], [2, 1, 4, 6, 9]));
'''),

P(num=1463, slug="cherry-pickup-ii", title="Cherry Pickup II", diff="Hard", topic="Multidimensional DP", cls="CherryPickupTwo",
idea="Both robots are always in the same row, so the state is just their two columns.",
vname="Row by row for both robots",
variants=[dict(
name="Recursion with memory",
idea="Ask how much can still be collected from here down.",
approach=r'''
**Top down.** The state is row and both columns; its result is stored at the first computation. Only reachable states are visited, but all rows stay in memory.

* Time: **O(rows · cols²)** — each state once with nine moves.
* Space: **O(rows · cols²)** — the memory.
''',
tc="n3", sc="n3",
java=r'''
public class CherryPickupTwo {

    private int[][] grid;
    private Integer[][][] memo;

    public int cherryPickup(int[][] grid) {
        this.grid = grid;
        int n = grid[0].length;
        memo = new Integer[grid.length][n][n];
        return collect(0, 0, n - 1);
    }

    private int collect(int r, int a, int b) {
        if (r == grid.length) return 0;
        int n = grid[0].length;
        if (a < 0 || b < 0 || a == n || b == n) return -1; // outside: worse than any valid way
        if (memo[r][a][b] != null) return memo[r][a][b];
        int below = 0;
        for (int p = a - 1; p <= a + 1; p++)
            for (int q = b - 1; q <= b + 1; q++) below = Math.max(below, collect(r + 1, p, q));
        return memo[r][a][b] = below + grid[r][a] + (a == b ? 0 : grid[r][b]);
    }
}
''',
trace=r'''
function run(G) {
  const n = G[0].length, M = {}; let c = 0; A.step('What can be collected from the start on?', A.grid('cherries', G, { hl: { '0,0': 'ok', [`0,${n - 1}`]: 'alt' } })); const f = (r, a, b) => { if (r === G.length) return 0; if (a < 0 || b < 0 || a >= n || b >= n) return -1; const k = `${r}: ${a}, ${b}`; if (k in M) { c++; return M[k]; } let m = 0; for (let p = a - 1; p <= a + 1; p++) for (let q = b - 1; q <= b + 1; q++) m = Math.max(m, f(r + 1, p, q)); M[k] = m + G[r][a] + (a === b ? 0 : G[r][b]); if (r < G.length - 1) A.step(`Row ${r}, columns ${a} and ${b}: ${G[r][a] + (a === b ? 0 : G[r][b])} here and ${m} below.`, A.grid('cherries', G, { hl: { [`${r},${a}`]: 'ok', [`${r},${b}`]: a === b ? 'ok' : 'alt' } }), A.vars({ 'stored states': Object.keys(M).length, 'found in memory': c })); return M[k]; }; const r = f(0, 0, n - 1); A.step(`${r} cherries.`, A.text('Result', r, 'ok'));
}
A.scenario('Four rows', '4 × 3', () => run([[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]));
''',
)],
spec=r'''
Two robots start in the upper left and upper right corner and go down one row per step, each to one of the three cells below. Each cell is collected once, also if both stand on it. Return the largest number of cherries.

**Example**
```
[[3,1,1],[2,5,1],[1,5,5],[2,1,1]] → 24
```

**Constraints**
* up to `70 × 70` cells with up to `100` cherries
''',
approach=r'''
**Move together.** `best[a][b]` is the largest number of cherries if the robots are in the columns `a` and `b` of the current row. It comes from the nine combinations of columns in the row above. If `a == b`, the cell counts once. Two tables are enough. The robots never need to cross, so only `a <= b` is computed.

* Time: **O(rows · cols²)** — nine predecessors per state.
* Space: **O(cols²)** — two tables.
''',
tc="n3", sc="n2",
java=r'''
public class CherryPickupTwo {

    public int cherryPickup(int[][] grid) {
        int n = grid[0].length;
        int[][] best = new int[n][n];
        for (int[] row : best) Arrays.fill(row, -1);
        best[0][n - 1] = grid[0][0] + grid[0][n - 1];
        for (int r = 1; r < grid.length; r++) {
            int[][] next = new int[n][n];
            for (int a = 0; a < n; a++) {
                for (int b = 0; b < n; b++) {
                    next[a][b] = -1;
                    if (a > b) continue;
                    for (int p = Math.max(0, a - 1); p <= Math.min(n - 1, a + 1); p++)
                        for (int q = Math.max(0, b - 1); q <= Math.min(n - 1, b + 1); q++) next[a][b] = Math.max(next[a][b], best[p][q]);
                    if (next[a][b] >= 0) next[a][b] += a == b ? grid[r][a] : grid[r][a] + grid[r][b];
                }
            }
            best = next;
        }
        int max = 0;
        for (int[] row : best) for (int x : row) max = Math.max(max, x);
        return max;
    }
}
''',
test=r'''
class CherryPickupTwoTest {

    private final CherryPickupTwo solution = new CherryPickupTwo();

    @Test
    void examples() {
        assertEquals(24, solution.cherryPickup(new int[][]{{3, 1, 1}, {2, 5, 1}, {1, 5, 5}, {2, 1, 1}}));
        assertEquals(28, solution.cherryPickup(new int[][]{{1, 0, 0, 0, 0, 0, 1}, {2, 0, 0, 0, 0, 3, 0}, {2, 0, 9, 0, 0, 0, 0}, {0, 3, 0, 5, 4, 0, 0}, {1, 0, 2, 3, 0, 0, 6}}));
        assertEquals(2, solution.cherryPickup(new int[][]{{1, 1}, {0, 0}}));
    }
}
''',
trace=r'''
function run(G) {
  const n = G[0].length; let B = [...Array(n)].map(() => new Array(n).fill(-1)); B[0][n - 1] = G[0][0] + G[0][n - 1]; const P = [], S = b => b.map(r => r.map(x => (x < 0 ? '' : x))); A.step('Both robots start in the first row.', A.grid('cherries', G, { hl: { '0,0': 'ok', [`0,${n - 1}`]: 'alt' } }), A.grid('best by both columns', S(B))); for (let r = 1; r < G.length; r++) { const N = B.map(q => q.map(() => -1)), W = N.map(q => q.slice()); for (let a = 0; a < n; a++) for (let b = a; b < n; b++) { for (let p = Math.max(0, a - 1); p <= Math.min(n - 1, a + 1); p++) for (let q = Math.max(0, b - 1); q <= Math.min(n - 1, b + 1); q++) if (B[p][q] > N[a][b]) { N[a][b] = B[p][q]; W[a][b] = [p, q]; } if (N[a][b] >= 0) N[a][b] += a === b ? G[r][a] : G[r][a] + G[r][b]; } P.push(W); B = N; const h = {}; const m = Math.max(...B.flat()); B.forEach((q, i) => q.forEach((x, j) => { if (x === m) h[`${i},${j}`] = 'ok'; })); A.step(`Row ${r}: at most ${m} so far.`, A.grid('cherries', G, { hl: Object.fromEntries(G[r].map((_, c) => [`${r},${c}`, 'cur'])) }), A.grid('best by both columns', S(B), { hl: h })); } const m = Math.max(...B.flat()); let a = B.findIndex(q => q.includes(m)), b = B[a].indexOf(m); const h = {}; for (let r = G.length - 1; r >= 0; r--) { h[`${r},${a}`] = 'ok'; h[`${r},${b}`] = a === b ? 'cur' : 'alt'; if (r) [a, b] = P[r - 1][a][b]; } A.step('The ways of both robots.', A.grid('cherries', G, { hl: h })); A.step(`${m} cherries.`, A.text('Result', m, 'ok'));
}
A.scenario('Four rows', '4 × 3', () => run([[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]));
A.scenario('Wider field', '4 × 5', () => run([[1, 0, 0, 0, 2], [0, 7, 0, 1, 0], [3, 0, 4, 9, 0], [0, 2, 8, 0, 5]]));
'''),

P(num=241, slug="different-ways-to-add-parentheses", title="Different Ways to Add Parentheses", diff="Medium", topic="Divide & Conquer", cls="WaysToCompute",
idea="Any operator can be the last one; combine all results of its left and right side.",
vname="Results of every part",
variants=[dict(
name="Cut the text at every operator",
idea="Solve the text on both sides of each operator recursively.",
approach=r'''
**Straight recursion.** A text without an operator is a number. The same parts are evaluated several times; storing them by text would avoid this.

* Time: **O(4^n)** — repeated parts included.
* Space: **O(4^n / √n)** — the results.
''',
tc="exp", sc="exp",
java=r'''
public class WaysToCompute {

    public List<Integer> diffWaysToCompute(String expression) {
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < expression.length(); i++) {
            char op = expression.charAt(i);
            if (Character.isDigit(op)) continue;
            for (int a : diffWaysToCompute(expression.substring(0, i)))
                for (int b : diffWaysToCompute(expression.substring(i + 1))) out.add(op == '+' ? a + b : op == '-' ? a - b : a * b);
        }
        if (out.isEmpty()) out.add(Integer.parseInt(expression));
        return out;
    }
}
''',
trace=r'''
function run(e) {
  const K = []; A.step('Every operator is the last one once.', A.chars('expression', e)); const f = s => { const R = []; K.push(s); [...s].forEach((c, i) => { if (/\d/.test(c)) return; const L = f(s.slice(0, i)), Q = f(s.slice(i + 1)), B = []; for (const a of L) for (const b of Q) B.push(c === '+' ? a + b : c === '-' ? a - b : a * b); R.push(...B); A.step(`${s}: (${L.join(' or ')}) ${c} (${Q.join(' or ')}) = ${B.join(', ')}.`, A.chars('text', s, { hl: { [i]: 'cur' } }), A.stack('open calls', K), A.arr('results of this text', R, { noIdx: true })); }); K.pop(); return R.length ? R : [+s]; }; const r = f(e); A.step(`${r.length} results.`, A.arr('Result', r, { noIdx: true }));
}
A.scenario('Four numbers', '"2*3-4*5"', () => run('2*3-4*5'));
''',
)],
spec=r'''
An expression consists of numbers and the operators `+`, `-`, `*`. Return the results of all possible ways to set parentheses, in any order.

**Example**
```
"2-1-1"   → [0,2]
"2*3-4*5" → [-34,-14,-10,-10,10]
```

**Constraints**
* up to `20` characters
''',
approach=r'''
**Interval DP.** Separate numbers and operators. `ways[i][j]` holds all results of the numbers `i … j`. For each operator between them as the last one, combine every left result with every right one. Short intervals come first, so each is computed only once.

* Time: **O(4^n / √n)** — `n` operators: the number of results is a Catalan number.
* Space: **O(4^n / √n)** — the stored results.
''',
tc="exp", sc="exp",
java=r'''
public class WaysToCompute {

    public List<Integer> diffWaysToCompute(String expression) {
        String[] numbers = expression.split("[-+*]");
        String operators = expression.replaceAll("[0-9]", "");
        int n = numbers.length;
        List<List<List<Integer>>> ways = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            ways.add(new ArrayList<>());
            for (int j = 0; j < n; j++) ways.get(i).add(new ArrayList<>());
            ways.get(i).get(i).add(Integer.parseInt(numbers[i]));
        }
        for (int width = 1; width < n; width++) {
            for (int i = 0; i + width < n; i++) {
                for (int k = i; k < i + width; k++) {
                    for (int a : ways.get(i).get(k)) {
                        for (int b : ways.get(k + 1).get(i + width)) {
                            char op = operators.charAt(k);
                            ways.get(i).get(i + width).add(op == '+' ? a + b : op == '-' ? a - b : a * b);
                        }
                    }
                }
            }
        }
        return ways.get(0).get(n - 1);
    }
}
''',
test=r'''
class WaysToComputeTest {

    private final WaysToCompute solution = new WaysToCompute();

    private List<Integer> sorted(String expression) {
        List<Integer> out = new ArrayList<>(solution.diffWaysToCompute(expression));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of(0, 2), sorted("2-1-1"));
        assertEquals(List.of(-34, -14, -10, -10, 10), sorted("2*3-4*5"));
        assertEquals(List.of(11), sorted("11"));
    }
}
''',
trace=r'''
function run(e) {
  const N = e.split(/[-+*]/).map(Number), O = e.replace(/[0-9]/g, ''), n = N.length, W = N.map((x, i) => N.map((_, j) => (i === j ? [x] : []))), S = () => W.map(r => r.map(x => x.join(' '))); A.step('Each number alone has one result.', A.chars('expression', e), A.grid('results from number i to j', S())); for (let w = 1; w < n; w++) for (let i = 0; i + w < n; i++) { const j = i + w; for (let k = i; k < j; k++) { const B = []; for (const a of W[i][k]) for (const b of W[k + 1][j]) { const v = O[k] === '+' ? a + b : O[k] === '-' ? a - b : a * b; W[i][j].push(v); B.push(v); } A.step(`Numbers ${i} to ${j}, last operator ${O[k]} after number ${k}: ${B.join(', ')}.`, A.grid('results from number i to j', S(), { hl: { [`${i},${j}`]: 'ok', [`${i},${k}`]: 'alt', [`${k + 1},${j}`]: 'alt' } })); } } A.step(`${W[0][n - 1].length} results.`, A.arr('Result', W[0][n - 1], { noIdx: true }));
}
A.scenario('Four numbers', '"2*3-4*5"', () => run('2*3-4*5'));
A.scenario('Three numbers', '"2-1-1"', () => run('2-1-1'));
'''),

P(num=1385, slug="find-the-distance-value-between-two-arrays", title="Find the Distance Value Between Two Arrays", diff="Easy", topic="Binary Search", cls="DistanceValue",
idea="In the sorted second array, only the neighbours of the search position can be close enough.",
vname="Closest element by bisection",
variants=[dict(
name="Compare all pairs",
idea="Look for a close element in the whole second array.",
approach=r'''
**Brute force.** Stop at the first element that is close enough.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class DistanceValue {

    public int findTheDistanceValue(int[] arr1, int[] arr2, int d) {
        int count = 0;
        for (int x : arr1) {
            int j = 0;
            while (j < arr2.length && Math.abs(x - arr2[j]) > d) j++;
            if (j == arr2.length) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(a, b, d) {
  let c = 0; A.step(`Distances up to ${d} are too close.`, A.arr('arr1', a), A.arr('arr2', b)); a.forEach((x, i) => { const j = b.findIndex(y => Math.abs(x - y) <= d), o = j < 0; if (o) c++; A.step(o ? `${x}: every element is more than ${d} away.` : `${x}: ${b[j]} is only ${Math.abs(x - b[j])} away.`, A.arr('arr1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('distance', b.map(y => Math.abs(x - y)), { hl: { [j]: 'bad' } }), A.vars({ count: c })); }); A.step(`Distance value ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('One is too close', 'd = 2', () => run([4, 5, 8], [10, 9, 1, 8], 2));
''',
)],
spec=r'''
Return the number of elements `x` in `arr1` for which no element `y` in `arr2` satisfies `|x - y| <= d`.

**Example**
```
[4,5,8], [10,9,1,8], d = 2         → 2
[1,4,2,3], [-4,-3,6,10,20,30], d = 3 → 2
```

**Constraints**
* up to `500` elements each
''',
approach=r'''
**Lower bound.** Sort `arr2`. For `x`, find the first element that is at least `x - d`. If it does not exist or is above `x + d`, nothing lies in the interval.

* Time: **O((n + m) log m)** — sorting and one search per element.
* Space: **O(m)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class DistanceValue {

    public int findTheDistanceValue(int[] arr1, int[] arr2, int d) {
        int[] sorted = arr2.clone();
        Arrays.sort(sorted);
        int count = 0;
        for (int x : arr1) {
            int lo = 0, hi = sorted.length;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (sorted[mid] >= x - d) hi = mid;
                else lo = mid + 1;
            }
            if (lo == sorted.length || sorted[lo] > x + d) count++;
        }
        return count;
    }
}
''',
test=r'''
class DistanceValueTest {

    private final DistanceValue solution = new DistanceValue();

    @Test
    void examples() {
        assertEquals(2, solution.findTheDistanceValue(new int[]{4, 5, 8}, new int[]{10, 9, 1, 8}, 2));
        assertEquals(2, solution.findTheDistanceValue(new int[]{1, 4, 2, 3}, new int[]{-4, -3, 6, 10, 20, 30}, 3));
        assertEquals(1, solution.findTheDistanceValue(new int[]{2, 1, 100, 3}, new int[]{-5, -2, 10, -3, 7}, 6));
    }
}
''',
trace=r'''
function run(a, b, d) {
  const s = b.slice().sort((x, y) => x - y); let c = 0; A.step('Sort the second array.', A.arr('arr1', a), A.arr('arr2, sorted', s)); a.forEach((x, i) => { let l = 0, h = s.length; while (l < h) { const m = (l + h) >> 1; if (s[m] >= x - d) h = m; else l = m + 1; } const o = l === s.length || s[l] > x + d; if (o) c++; A.step(`${x}: the first element from ${x - d} on is ${l < s.length ? s[l] : 'missing'}${l < s.length ? (o ? `, above ${x + d}` : ', close enough') : ''}.`, A.arr('arr1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('arr2, sorted', s, { hl: { [l]: 'cur' } }), A.vars({ count: c })); }); A.step(`Distance value ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two elements count', 'd = 3', () => run([1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3));
A.scenario('One is too close', 'd = 2', () => run([4, 5, 8], [10, 9, 1, 8], 2));
'''),

P(num=2418, slug="sort-the-people", title="Sort the People", diff="Easy", topic="Sorting", cls="SortPeople",
idea="Sort indices by height, then read the names in this order.",
vname="Sort the indices",
variants=[dict(
name="Count the taller people",
idea="The place of each person is the number of taller people.",
approach=r'''
**Rank by counting.** All heights differ, so every person gets a different place. No sorting is needed.

* Time: **O(n²)** — compare everybody with everybody.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class SortPeople {

    public String[] sortPeople(String[] names, int[] heights) {
        String[] out = new String[names.length];
        for (int i = 0; i < names.length; i++) {
            int taller = 0;
            for (int h : heights) if (h > heights[i]) taller++;
            out[taller] = names[i];
        }
        return out;
    }
}
''',
trace=r'''
function run(N, H) {
  const R = N.map(() => ''); A.step('Count the taller ones for each person.', A.arr('names', N), A.arr('heights', H)); N.forEach((n, i) => { const T = H.flatMap((h, j) => (h > H[i] ? [j] : [])); R[T.length] = n; A.step(`${n}: ${T.length} taller, so place ${T.length}.`, A.arr('heights', H, { hl: { [i]: 'cur', ...Object.fromEntries(T.map(j => [j, 'alt'])) } }), A.arr('out', R, { hl: { [T.length]: 'ok' } })); }); A.step('Sorted.', A.arr('Result', R));
}
A.scenario('Four people', 'different names', () => run(['Mary', 'John', 'Emma', 'Liam'], [180, 165, 170, 177]));
''',
)],
spec=r'''
`names[i]` has the height `heights[i]`; all heights differ. Return the names from tallest to shortest.

**Example**
```
["Mary","John","Emma"], [180,165,170] → ["Mary","Emma","John"]
["Alice","Bob","Bob"], [155,185,150]  → ["Bob","Alice","Bob"]
```

**Constraints**
* up to `1000` people
''',
approach=r'''
**Keep both arrays together.** Sorting indices avoids pairs and leaves the input unchanged. A map from name to height would fail, since names can repeat.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the indices.
''',
tc="nlogn", sc="n",
java=r'''
public class SortPeople {

    public String[] sortPeople(String[] names, int[] heights) {
        Integer[] order = new Integer[names.length];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> -heights[i]));
        String[] out = new String[names.length];
        for (int i = 0; i < out.length; i++) out[i] = names[order[i]];
        return out;
    }
}
''',
test=r'''
class SortPeopleTest {

    private final SortPeople solution = new SortPeople();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"Mary","Emma","John"}, solution.sortPeople(new String[]{"Mary","John","Emma"}, new int[]{180, 165, 170}));
        assertArrayEquals(new String[]{"Bob","Alice","Bob"}, solution.sortPeople(new String[]{"Alice","Bob","Bob"}, new int[]{155, 185, 150}));
    }
}
''',
trace=r'''
function run(N, H) {
  const O = N.map((_, i) => i), R = N.map(() => ''); A.step('Names and heights belong together by index.', A.arr('names', N), A.arr('heights', H)); O.sort((a, b) => H[b] - H[a]); A.step('Sort the indices by falling height.', A.arr('heights', H), A.arr('order', O)); O.forEach((i, k) => { R[k] = N[i]; A.step(`Place ${k}: index ${i}, ${N[i]} with ${H[i]}.`, A.arr('names', N, { hl: { [i]: 'cur' } }), A.arr('order', O, { hl: { [k]: 'cur' } }), A.arr('out', R, { hl: { [k]: 'ok' } })); }); A.step('Sorted.', A.arr('Result', R));
}
A.scenario('Four people', 'different names', () => run(['Mary', 'John', 'Emma', 'Liam'], [180, 165, 170, 177]));
A.scenario('Equal names', 'Bob twice', () => run(['Alice', 'Bob', 'Bob'], [155, 185, 150]));
'''),

P(num=1984, slug="minimum-difference-between-highest-and-lowest-of-k-scores", title="Minimum Difference Between Highest and Lowest of K Scores", diff="Easy", topic="Sliding Window", cls="MinimumScoreDifference",
idea="The best group of k scores stands together in the sorted array.",
vname="Neighbours in sorted order",
variants=[dict(
name="Try all lowest and highest scores",
idea="For each pair of scores, count how many scores lie between them.",
approach=r'''
**Brute force without sorting.** A range from `low` to `high` is possible if at least `k` scores lie in it. The smallest possible range is the answer.

* Time: **O(n³)** — all pairs, each with one counting pass.
* Space: **O(1)**
''',
tc="n3", sc="1",
java=r'''
public class MinimumScoreDifference {

    public int minimumDifference(int[] nums, int k) {
        int best = Integer.MAX_VALUE;
        for (int low : nums) {
            for (int high : nums) {
                if (high < low || high - low >= best) continue;
                int inside = 0;
                for (int x : nums) if (low <= x && x <= high) inside++;
                if (inside >= k) best = high - low;
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = Infinity; A.step(`Search the smallest range with ${k} scores.`, A.arr('nums', a)); a.forEach((l, i) => a.forEach((h, j) => { if (h < l || h - l >= b) return; const I = a.flatMap((x, q) => (l <= x && x <= h ? [q] : [])), o = I.length >= k; if (o) b = h - l; A.step(`${l} to ${h}: ${I.length} score${I.length === 1 ? '' : 's'}${o ? `, difference ${h - l}` : ', too few'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(I.map(q => [q, o ? 'ok' : 'bad'])) } }), A.vars({ low: l, high: h, best: b === Infinity ? '–' : b })); })); A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([9, 4, 1, 7], 2));
A.scenario('Groups of three', 'k = 3', () => run([9, 4, 1, 7], 3));
''',
)],
spec=r'''
Choose `k` scores so that the difference between the highest and the lowest of them is as small as possible. Return this difference.

**Example**
```
[90], k = 1      → 0
[9,4,1,7], k = 2 → 2
```

**Constraints**
* `1 <= k <= n <= 1000`
''',
approach=r'''
**Window of fixed size.** With the lowest and the highest score fixed, any scores between them can be used for free. So it suffices to look at `k` neighbours in sorted order: last minus first.

* Time: **O(n log n)** — sorting; then one pass.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class MinimumScoreDifference {

    public int minimumDifference(int[] nums, int k) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int best = Integer.MAX_VALUE;
        for (int i = k - 1; i < sorted.length; i++) best = Math.min(best, sorted[i] - sorted[i - k + 1]);
        return best;
    }
}
''',
test=r'''
class MinimumScoreDifferenceTest {

    private final MinimumScoreDifference solution = new MinimumScoreDifference();

    @Test
    void examples() {
        assertEquals(0, solution.minimumDifference(new int[]{90}, 1));
        assertEquals(2, solution.minimumDifference(new int[]{9, 4, 1, 7}, 2));
        assertEquals(5, solution.minimumDifference(new int[]{9, 4, 1, 7}, 3));
    }
}
''',
trace=r'''
function run(a, k) {
  A.step(`Choose ${k} scores.`, A.arr('nums', a)); const s = a.slice().sort((x, y) => x - y); let b = Infinity; A.step('Sort them.', A.arr('sorted', s)); for (let i = k - 1; i < s.length; i++) { const d = s[i] - s[i - k + 1]; b = Math.min(b, d); A.step(`${s[i]} − ${s[i - k + 1]} = ${d}.`, A.arr('sorted', s, { range: [i - k + 1, i], hl: { [i]: d === b ? 'ok' : 'cur', [i - k + 1]: d === b ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([9, 4, 1, 7], 2));
A.scenario('Groups of three', 'k = 3', () => run([87, 60, 92, 75, 63, 90], 3));
'''),

P(num=859, slug="buddy-strings", title="Buddy Strings", diff="Easy", topic="Strings", cls="BuddyStrings",
idea="Either exactly two places differ crosswise, or the strings are equal and some letter occurs twice.",
vname="Look at the differences",
variants=[dict(
name="Try every swap",
idea="Swap each pair of indices and compare.",
approach=r'''
**Brute force.** Follows the definition exactly; only for short strings.

* Time: **O(n³)** — `n²` swaps with one comparison of length `n` each.
* Space: **O(n)** — the characters.
''',
tc="n3", sc="n",
java=r'''
public class BuddyStrings {

    public boolean buddyStrings(String s, String goal) {
        char[] a = s.toCharArray(), g = goal.toCharArray();
        for (int i = 0; i < a.length; i++) {
            for (int j = i + 1; j < a.length; j++) {
                swap(a, i, j);
                if (Arrays.equals(a, g)) return true;
                swap(a, i, j);
            }
        }
        return false;
    }

    private void swap(char[] a, int i, int j) {
        char t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
''',
trace=r'''
function run(s, g) {
  const a = [...s]; A.step('Try every swap.', A.chars('s', s), A.chars('goal', g)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { [a[i], a[j]] = [a[j], a[i]]; const o = a.join('') === g; A.step(`Swap ${i} and ${j}: ${a.join('')}${o ? ' is the goal' : ''}.`, A.chars('swapped', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.chars('goal', g)); if (o) { A.step('One swap is enough.', A.text('Result', true, 'ok')); return; } [a[i], a[j]] = [a[j], a[i]]; } A.step('No swap works.', A.text('Result', false, 'bad'));
}
A.scenario('Two crossed differences', '"abcde"', () => run('abcde', 'adcbe'));
''',
)],
spec=r'''
Return whether swapping exactly two letters (at different indices) of `s` gives `goal`.

**Example**
```
"ab", "ba" → true
"ab", "ab" → false
"aa", "aa" → true
```

**Constraints**
* up to `2 * 10^4` lowercase letters
''',
approach=r'''
**Two cases.** Equal strings: the swap must not change anything, so two equal letters are needed. Otherwise: remember the first differing index; at the second one, the letters must be crossed; there must be no third.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 26 marks.
''',
tc="n", sc="1",
java=r'''
public class BuddyStrings {

    public boolean buddyStrings(String s, String goal) {
        if (s.length() != goal.length()) return false;
        int first = -1, different = 0, seen = 0;
        boolean twice = false;
        for (int i = 0; i < s.length(); i++) {
            int bit = 1 << s.charAt(i) - 'a';
            twice |= (seen & bit) != 0;
            seen |= bit;
            if (s.charAt(i) == goal.charAt(i)) continue;
            if (++different == 1) first = i;
            else if (different > 2 || s.charAt(i) != goal.charAt(first) || s.charAt(first) != goal.charAt(i)) return false;
        }
        return different == 2 || different == 0 && twice;
    }
}
''',
test=r'''
class BuddyStringsTest {

    private final BuddyStrings solution = new BuddyStrings();

    @Test
    void examples() {
        assertTrue(solution.buddyStrings("ab", "ba"));
        assertFalse(solution.buddyStrings("ab", "ab"));
        assertTrue(solution.buddyStrings("aa", "aa"));
        assertFalse(solution.buddyStrings("abc", "abd"));
        assertFalse(solution.buddyStrings("abcd", "badc"));
        assertFalse(solution.buddyStrings("a", "ab"));
    }
}
''',
trace=r'''
function run(s, g) {
  const D = [], H = {}; A.step('Compare both strings.', A.chars('s', s), A.chars('goal', g)); for (let i = 0; i < s.length; i++) { const e = s[i] === g[i]; if (!e) D.push(i); H[i] = e ? 'sel' : 'cur'; A.step(e ? `Index ${i}: equal.` : `Index ${i}: ${s[i]} and ${g[i]} differ.`, A.chars('s', s, { hl: H }), A.chars('goal', g, { hl: H }), A.vars({ differences: D.length })); if (D.length > 2) break; } const t = new Set(s).size < s.length; let o, m; if (!D.length) { o = t; m = t ? 'Equal strings with a repeated letter: swap the two equal ones.' : 'Equal strings without a repeated letter: every swap changes something.'; } else if (D.length === 2) { o = s[D[0]] === g[D[1]] && s[D[1]] === g[D[0]]; m = o ? 'The two differences are crossed: one swap solves them.' : 'The two differences are not crossed.'; } else { o = false; m = `${D.length === 1 ? 'One difference' : 'More than two differences'}: one swap cannot solve this.`; } A.step(m, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Two crossed differences', '"abcde"', () => run('abcde', 'adcbe'));
A.scenario('Equal with a repeated letter', '"abca"', () => run('abca', 'abca'));
A.scenario('Too many differences', '"abcd"', () => run('abcd', 'badc'));
'''),

P(num=1626, slug="best-team-with-no-conflicts", title="Best Team With No Conflicts", diff="Medium", topic="Fenwick Tree", cls="BestTeam",
idea="In the order of age, each player extends the best team whose highest score is not above their own.",
vname="Prefix maxima in a Fenwick tree",
variants=[dict(
name="Look at all earlier players",
idea="Like the longest increasing subsequence, but with sums.",
approach=r'''
**Quadratic DP.** In the sorted order, `team[i]` is the score of player `i` plus the best `team[j]` of an earlier player with a score that is not higher.

* Time: **O(n²)** — all earlier players for each one.
* Space: **O(n)** — order and table.
''',
tc="n2", sc="n",
java=r'''
public class BestTeam {

    public int bestTeamScore(int[] scores, int[] ages) {
        int n = scores.length, best = 0;
        int[][] players = new int[n][];
        for (int i = 0; i < n; i++) players[i] = new int[]{ages[i], scores[i]};
        Arrays.sort(players, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        int[] team = new int[n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) if (players[j][1] <= players[i][1]) team[i] = Math.max(team[i], team[j]);
            team[i] += players[i][1];
            best = Math.max(best, team[i]);
        }
        return best;
    }
}
''',
trace=r'''
function run(S, G) {
  const P = S.map((s, i) => [G[i], s]).sort((a, b) => a[0] - b[0] || a[1] - b[1]), L = P.map(p => p.join(': ')), T = P.map(() => ''); let b = 0; A.step('Sort the players by age, then by score.', A.arr('age: score', L)); P.forEach(([g, s], i) => { let k = -1; for (let j = 0; j < i; j++) if (P[j][1] <= s && (k < 0 || T[j] > T[k])) k = j; T[i] = s + (k < 0 ? 0 : T[k]); b = Math.max(b, T[i]); A.step(k < 0 ? `Score ${s}: no earlier player fits.` : `Score ${s}: extend the team of player ${k}: ${T[k]} + ${s} = ${T[i]}.`, A.arr('age: score', L, { hl: { [i]: 'cur', [k]: 'ok' } }), A.arr('team', T, { hl: { [i]: 'cur', [k]: 'ok' } }), A.vars({ best: b })); }); A.step(`Best team: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ages', '4 players', () => run([4, 5, 6, 5], [2, 1, 2, 1]));
''',
)],
spec=r'''
A team must not contain a younger player with a strictly higher score than an older one; equal ages never conflict. Return the largest total score of a team.

**Example**
```
scores = [1,3,5,10,15], ages = [1,2,3,4,5] → 34
scores = [4,5,6,5], ages = [2,1,2,1]       → 16
scores = [1,2,3,5], ages = [8,9,10,1]      → 6
```

**Constraints**
* up to `1000` players, scores up to `10^6`
''',
approach=r'''
**Sort by age, then by score.** A valid team is now a sequence with scores that never fall. The best team that ends with score `s` is `s` plus the best one that ends with a score of at most `s`. A Fenwick tree over the ranks of the scores gives this prefix maximum.

* Time: **O(n log n)** — sorting, then one query and one update per player.
* Space: **O(n)** — order, ranks and tree.
''',
tc="nlogn", sc="n",
java=r'''
public class BestTeam {

    public int bestTeamScore(int[] scores, int[] ages) {
        int n = scores.length;
        int[] sorted = scores.clone(), tree = new int[n + 1];
        Arrays.sort(sorted);
        Integer[] order = new Integer[n];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, (a, b) -> ages[a] != ages[b] ? Integer.compare(ages[a], ages[b]) : Integer.compare(scores[a], scores[b]));
        int best = 0;
        for (int p : order) {
            int rank = Arrays.binarySearch(sorted, scores[p]), team = 0;
            while (rank + 1 < n && sorted[rank + 1] == scores[p]) rank++; // one rank for equal scores
            for (int i = rank + 1; i > 0; i &= i - 1) team = Math.max(team, tree[i]);
            team += scores[p];
            for (int i = rank + 1; i <= n; i += i & -i) tree[i] = Math.max(tree[i], team);
            best = Math.max(best, team);
        }
        return best;
    }
}
''',
test=r'''
class BestTeamTest {

    private final BestTeam solution = new BestTeam();

    @Test
    void examples() {
        assertEquals(34, solution.bestTeamScore(new int[]{1, 3, 5, 10, 15}, new int[]{1, 2, 3, 4, 5}));
        assertEquals(16, solution.bestTeamScore(new int[]{4, 5, 6, 5}, new int[]{2, 1, 2, 1}));
        assertEquals(6, solution.bestTeamScore(new int[]{1, 2, 3, 5}, new int[]{8, 9, 10, 1}));
        assertEquals(20, solution.bestTeamScore(new int[]{5, 5, 5, 5}, new int[]{3, 1, 2, 1}));
    }
}
''',
trace=r'''
function run(S, G) {
  const O = S.map((_, i) => i).sort((a, b) => G[a] - G[b] || S[a] - S[b]), V = [...new Set(S)].sort((a, b) => a - b), B = V.map(() => 0); let b = 0; A.step('Sort the players by age, then by score.', A.arr('age: score', O.map(i => `${G[i]}: ${S[i]}`), { noIdx: true })); A.step('For each score: the best team that ends with it.', A.arr('score', V, { noIdx: true }), A.arr('best team', B, { noIdx: true })); O.forEach((p, k) => { const r = V.indexOf(S[p]), m = Math.max(...B.slice(0, r + 1)), t = m + S[p]; B[r] = Math.max(B[r], t); b = Math.max(b, t); A.step(`Age ${G[p]}, score ${S[p]}: best team up to this score has ${m}, together ${t}.`, A.arr('age: score', O.map(i => `${G[i]}: ${S[i]}`), { noIdx: true, hl: { [k]: 'cur' } }), A.arr('score', V, { noIdx: true, range: [0, r] }), A.arr('best team', B, { noIdx: true, range: [0, r], hl: { [r]: 'ok' } }), A.vars({ best: b })); }); A.step(`Best team: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ages', '4 players', () => run([4, 5, 6, 5], [2, 1, 2, 1]));
A.scenario('Young star or old team', '5 players', () => run([1, 2, 3, 5, 4], [8, 9, 10, 1, 9]));
'''),

P(num=2384, slug="largest-palindromic-number", title="Largest Palindromic Number", diff="Medium", topic="Greedy", cls="LargestPalindrome",
idea="Place pairs from 9 down to 0 on both sides; the largest single digit goes to the center.",
vname="Pairs outside, largest digit in the middle",
variants=[dict(
name="Sort the digits",
idea="In descending order, equal digits are neighbours and form the pairs.",
approach=r'''
**Two neighbours at a time.** Go through the sorted digits. If two neighbours are equal, use them as a pair and move on by two; otherwise the first one is left over, and the first digit left over is the largest candidate for the middle. Pairs of zeros are skipped if nothing stands before them.

* Time: **O(n log n)** — sorting; then one pass.
* Space: **O(n)** — the digits and the result.
''',
tc="nlogn", sc="n",
java=r'''
public class LargestPalindrome {

    public String largestPalindromic(String num) {
        char[] digits = num.toCharArray();
        Arrays.sort(digits);
        StringBuilder half = new StringBuilder();
        String middle = "";
        for (int i = digits.length - 1; i >= 0; i--) {
            if (i > 0 && digits[i] == digits[i - 1]) {
                if (digits[i] != '0' || !half.isEmpty()) half.append(digits[i]);
                i--;
            } else if (middle.isEmpty()) middle = String.valueOf(digits[i]);
        }
        String left = half.toString(), result = left + middle + half.reverse();
        return result.isEmpty() ? "0" : result;
    }
}
''',
trace=r'''
function run(s) {
  const D = [...s].sort().reverse(), H = {}; let h = '', m = ''; A.step('The digits.', A.chars('num', s)); A.step('Sort them in descending order.', A.chars('sorted', D)); for (let i = 0; i < D.length; i++) { const p = D[i] === D[i + 1]; let t; const a = i; if (p) { if (D[i] === '0' && !h) { t = 'A pair of zeros must not be outside.'; H[a] = H[a + 1] = 'bad'; } else { h += D[i]; t = `Two times ${D[i]}: a pair.`; H[a] = H[a + 1] = 'ok'; } i++; } else if (!m) { m = D[i]; t = `${m} is left over: use it as the middle.`; H[a] = 'alt'; } else { t = `${D[i]} is left over and not needed.`; H[a] = 'bad'; } A.step(t, A.chars('sorted', D, { hl: { ...H } }), A.text('palindrome', `${h} ${m || '·'} ${[...h].reverse().join('')}`)); } const r = h + m + [...h].reverse().join('') || '0'; A.step(`Largest palindrome: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Pairs and a middle', '"444947137"', () => run('444947137'));
A.scenario('Zeros must not lead', '"0000910"', () => run('0000910'));
''',
)],
spec=r'''
Form the largest possible palindrome from some digits of `num`, without a leading zero.

**Example**
```
"444947137" → "7449447"
"00009"     → "9"
```

**Constraints**
* `1 <= num.length <= 10^5`
''',
approach=r'''
**Length first, then size.** Every pair makes the number longer, so use all of them, the largest outside. Pairs of zeros are only allowed if another digit stands before them. Among the digits left over, the largest is the middle. If nothing can be used, only zeros exist: the answer is `"0"`.

* Time: **O(n)** — counting and building.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class LargestPalindrome {

    public String largestPalindromic(String num) {
        int[] count = new int[10];
        for (char c : num.toCharArray()) count[c - '0']++;
        StringBuilder half = new StringBuilder();
        int middle = -1;
        for (int d = 9; d >= 0; d--) {
            if (middle < 0 && count[d] % 2 == 1) middle = d;
            if (d > 0 || !half.isEmpty()) half.append(String.valueOf(d).repeat(count[d] / 2));
        }
        String left = half.toString(), right = half.reverse().toString();
        String result = left + (middle < 0 ? "" : middle) + right;
        return result.isEmpty() ? "0" : result;
    }
}
''',
test=r'''
class LargestPalindromeTest {

    private final LargestPalindrome solution = new LargestPalindrome();

    @Test
    void examples() {
        assertEquals("7449447", solution.largestPalindromic("444947137"));
        assertEquals("9", solution.largestPalindromic("00009"));
        assertEquals("0", solution.largestPalindromic("0000"));
        assertEquals("1001", solution.largestPalindromic("0011"));
        assertEquals("0", solution.largestPalindromic("0"));
    }
}
''',
trace=r'''
function run(s) {
  const C = new Array(10).fill(0); [...s].forEach(c => C[c]++); let h = '', m = ''; A.step('Count the digits.', A.chars('num', s), A.arr('count', C)); for (let d = 9; d >= 0; d--) { if (!C[d]) continue; const p = C[d] >> 1, z = d === 0 && !h, n = m === '' && C[d] % 2; if (n) m = String(d); if (!z) h += String(d).repeat(p); A.step(`${d} occurs ${C[d]} time${C[d] > 1 ? 's' : ''}: ${p ? (z ? 'pairs of zeros must not be outside' : `${p} pair${p > 1 ? 's' : ''}`) : 'no pair'}${n ? '; largest single digit, take it for the middle' : ''}.`, A.arr('count', C, { hl: { [d]: 'cur' } }), A.text('palindrome', `${h} ${m || '·'} ${[...h].reverse().join('')}`)); } const r = h + m + [...h].reverse().join('') || '0'; A.step(`Largest palindrome: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Pairs and a middle', '"444947137"', () => run('444947137'));
A.scenario('Zeros must not lead', '"0000910"', () => run('0000910'));
A.scenario('Only zeros and one digit', '"00009"', () => run('00009'));
'''),

P(num=2269, slug="find-the-k-beauty-of-a-number", title="Find the K-Beauty of a Number", diff="Easy", topic="Math", cls="KBeauty",
idea="The last k digits are a remainder; dropping one digit gives the next window.",
vname="Cut windows with modulo",
variants=[dict(
name="Cut substrings",
idea="Take each substring and convert it to a number.",
approach=r'''
**Direct translation.** `parseInt` ignores leading zeros.

* Time: **O(k · log num)** — `k` digits per window.
* Space: **O(log num)** — the text.
''',
tc="logn", sc="logn",
java=r'''
public class KBeauty {

    public int divisorSubstrings(int num, int k) {
        String s = String.valueOf(num);
        int beauty = 0;
        for (int i = 0; i + k <= s.length(); i++) {
            long part = Long.parseLong(s.substring(i, i + k));
            if (part != 0 && num % part == 0) beauty++;
        }
        return beauty;
    }
}
''',
trace=r'''
function run(n, k) {
  const s = String(n); let b = 0; A.step(`All substrings of length ${k}.`, A.chars('num', s)); for (let i = 0; i + k <= s.length; i++) { const p = +s.slice(i, i + k), o = p > 0 && n % p === 0; if (o) b++; A.step(`"${s.slice(i, i + k)}" is ${p}: ${p ? (o ? 'a divisor' : 'not a divisor') : 'not allowed'}.`, A.chars('num', s, { range: [i, i + k - 1], hl: Object.fromEntries([...Array(k).keys()].map(j => [i + j, o ? 'ok' : 'bad'])) }), A.vars({ beauty: b })); } A.step(`Beauty ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Zeros inside', 'num = 430043, k = 2', () => run(430043, 2));
''',
)],
spec=r'''
Return how many substrings of length `k` of the number `num` are divisors of `num`. Leading zeros are allowed, 0 is not a divisor.

**Example**
```
num = 240, k = 2    → 2   (24, 40)
num = 430043, k = 2 → 2   (43 twice)
```

**Constraints**
* `1 <= num <= 10^9`, `1 <= k <= number of digits`
''',
approach=r'''
**No strings.** `rest % 10^k` is the window at the end of `rest`; `rest / 10` moves it to the left. The last window is reached when `rest` has only `k` digits, that is, below `10^k`.

* Time: **O(log num)** — one step per digit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class KBeauty {

    public int divisorSubstrings(int num, int k) {
        long size = 1;
        while (k-- > 0) size *= 10;
        int beauty = 0;
        for (long rest = num; ; rest /= 10) {
            long part = rest % size;
            if (part > 0 && num % part == 0) beauty++;
            if (rest < size) return beauty;
        }
    }
}
''',
test=r'''
class KBeautyTest {

    private final KBeauty solution = new KBeauty();

    @Test
    void examples() {
        assertEquals(2, solution.divisorSubstrings(240, 2));
        assertEquals(2, solution.divisorSubstrings(430043, 2));
        assertEquals(1, solution.divisorSubstrings(7, 1));
        assertEquals(1, solution.divisorSubstrings(1000000000, 10));
    }
}
''',
trace=r'''
function run(n, k) {
  const s = String(n), z = 10 ** k; let r = n, b = 0, e = s.length; A.step(`Windows of ${k} digits from the right.`, A.chars('num', s)); for (;;) { const p = r % z, o = p > 0 && n % p === 0; if (o) b++; A.step(`${r} mod ${z} = ${p}: ${p ? `${n} mod ${p} = ${n % p}` : '0 is not a divisor'}.`, A.chars('num', s, { range: [e - k, e - 1], hl: Object.fromEntries([...Array(k).keys()].map(i => [e - 1 - i, o ? 'ok' : 'bad'])) }), A.vars({ beauty: b })); if (r < z) break; r = Math.floor(r / 10); e--; } A.step(`Beauty ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Zeros inside', 'num = 430043, k = 2', () => run(430043, 2));
A.scenario('Single digits', 'num = 1248, k = 1', () => run(1248, 1));
'''),

P(num=2081, slug="sum-of-k-mirror-numbers", title="Sum of k-Mirror Numbers", diff="Hard", topic="Enumeration", cls="MirrorNumbers",
idea="Build only numbers that are palindromes in base 10 and test them in base k.",
vname="Generate decimal palindromes",
variants=[dict(
name="Test every number",
idea="Count up and test both bases.",
approach=r'''
**Brute force.** Testing base `k` first is just as good. For the largest inputs, the numbers reach billions.

* Time: **O(V log V)** — all numbers up to the largest one found.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MirrorNumbers {

    public long kMirror(int k, int n) {
        long sum = 0;
        for (long number = 1; n > 0; number++) {
            if (!isMirror(number, 10) || !isMirror(number, k)) continue;
            sum += number;
            n--;
        }
        return sum;
    }

    private boolean isMirror(long number, int base) {
        long reversed = 0;
        for (long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
}
''',
trace=r'''
function run(k, n) {
  const F = []; let s = 0; const P = t => t === [...t].reverse().join(''); A.step('Count up from 1.', A.vars({ k, n })); for (let x = 1; F.length < n; x++) { const b = x.toString(k), p = P(String(x)), q = P(b); if (p && q) { F.push(x); s += x; } A.step(`${x} and ${b}: ${p && q ? 'both are palindromes' : p ? `only in base 10` : q ? `only in base ${k}` : 'neither'}.`, A.arr('found', F, { noIdx: true, hl: p && q ? { [F.length - 1]: 'ok' } : {} }), A.vars({ sum: s })); } A.step(`Sum ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Base 2', 'n = 5', () => run(2, 5));
''',
)],
spec=r'''
A `k`-mirror number is a palindrome both in base 10 and in base `k`. Return the sum of the `n` smallest ones.

**Example**
```
k = 2, n = 5  → 25   (1, 3, 5, 7, 9)
k = 3, n = 7  → 499  (1, 2, 4, 8, 121, 151, 212)
```

**Constraints**
* `2 <= k <= 9`, `1 <= n <= 30`
''',
approach=r'''
**Mirror a half.** For each length, take all first halves in rising order and append their mirror image, without the middle digit if the length is odd. This gives all decimal palindromes in rising order. Test each by reversing it in base `k`.

* Time: **O(√V · log V)** — `V` is the largest number found; there are about `2√V` palindromes up to it.
* Space: **O(1)**
''',
tc="n", sc="logn",
java=r'''
public class MirrorNumbers {

    public long kMirror(int k, int n) {
        long sum = 0;
        for (long from = 1; ; from *= 10) {
            for (int odd = 1; odd >= 0; odd--) {
                for (long half = from; half < 10 * from; half++) {
                    long number = half;
                    for (long rest = odd == 1 ? half / 10 : half; rest > 0; rest /= 10) number = 10 * number + rest % 10;
                    if (!isMirror(number, k)) continue;
                    sum += number;
                    if (--n == 0) return sum;
                }
            }
        }
    }

    private boolean isMirror(long number, int base) {
        long reversed = 0;
        for (long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
}
''',
test=r'''
class MirrorNumbersTest {

    private final MirrorNumbers solution = new MirrorNumbers();

    @Test
    void examples() {
        assertEquals(25L, solution.kMirror(2, 5));
        assertEquals(499L, solution.kMirror(3, 7));
        assertEquals(20379000L, solution.kMirror(7, 17));
        assertEquals(227L, solution.kMirror(9, 9));
    }
}
''',
trace=r'''
function run(k, n) {
  const F = []; let s = 0; A.step(`Decimal palindromes, tested in base ${k}.`, A.vars({ k, n })); for (let L = 1; ; L++) { const h = Math.ceil(L / 2), a = 10 ** (h - 1); for (let q = a; q < 10 * a; q++) { const t = String(q), x = +(t + [...t].reverse().slice(L % 2).join('')), b = x.toString(k), o = b === [...b].reverse().join(''); if (o) { F.push(x); s += x; } if (o || L < 3) A.step(`${x} is ${b} in base ${k}: ${o ? 'a mirror number' : 'not a palindrome'}.`, A.chars('base 10', String(x)), A.chars(`base ${k}`, b, { hl: Object.fromEntries([...b].map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.arr('found', F, { noIdx: true }), A.vars({ sum: s })); if (F.length === n) { A.step(`Sum ${s}.`, A.text('Result', s, 'ok')); return; } } } }
A.scenario('Base 2', 'n = 5', () => run(2, 5));
A.scenario('Base 3', 'n = 7', () => run(3, 7));
'''),

P(num=2451, slug="odd-string-difference", title="Odd String Difference", diff="Easy", topic="Strings", cls="OddString",
idea="Among three words, at least two share the common pattern.",
vname="The first three decide",
variants=[dict(
name="Group by differences",
idea="Write the differences as a text key and look for the key that occurs once.",
approach=r'''
**Hash map.** The map stores the last index and the count for each key. The key with count 1 belongs to the answer.

* Time: **O(n · m)** — one key per word.
* Space: **O(m)** — only two different keys, of length `m`.
''',
tc="n", sc="n",
java=r'''
public class OddString {

    public String oddString(String[] words) {
        MyHashMap<String, int[]> groups = new MyHashMap<>(); // differences -> count, last index
        for (int i = 0; i < words.length; i++) {
            StringBuilder key = new StringBuilder();
            for (int j = 1; j < words[i].length(); j++) key.append(words[i].charAt(j) - words[i].charAt(j - 1)).append(',');
            int[] group = groups.computeIfAbsent(key.toString(), k -> new int[2]);
            group[0]++;
            group[1] = i;
        }
        for (int[] group : groups.values()) if (group[0] == 1) return words[group[1]];
        throw new IllegalArgumentException("no odd word");
    }
}
''',
trace=r'''
function run(W) {
  const D = w => [...w].slice(1).map((c, i) => c.charCodeAt(0) - w.charCodeAt(i)).join(', '), M = {}; A.step('Group the words by their differences.', A.arr('words', W)); W.forEach((w, i) => { (M[D(w)] ??= []).push(w); A.step(`${w} has the differences ${D(w)}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.map('groups', Object.fromEntries(Object.entries(M).map(([k, v]) => [k, v.join(' ')])), { hl: D(w) })); }); const [k, v] = Object.entries(M).find(e => e[1].length === 1); A.step(`Only ${v[0]} is alone.`, A.map('groups', Object.fromEntries(Object.entries(M).map(([a, b]) => [a, b.join(' ')])), { hl: k }), A.text('Result', v[0], 'ok'));
}
A.scenario('Second word is odd', '4 words', () => run(['aaa', 'bob', 'ccc', 'ddd']));
''',
)],
spec=r'''
All words have equal length. The differences between neighbouring letters are the same for all words except one. Return this word.

**Example**
```
["adc","wzy","abc"]       → "abc"
["aaa","bob","ccc","ddd"] → "bob"
```

**Constraints**
* `3 <= words.length <= 100`, words of `2` to `20` letters
''',
approach=r'''
**Compare with the first word.** Two words have the same differences if the distance between their letters is the same at every index. If the first two agree, the odd one comes later: find it. If not, one of these two is odd, and the third word tells which.

* Time: **O(n · m)** — each word is compared once; `m` is the word length.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class OddString {

    public String oddString(String[] words) {
        if (!same(words[0], words[1])) return same(words[0], words[2]) ? words[1] : words[0];
        int i = 2;
        while (same(words[0], words[i])) i++;
        return words[i];
    }

    private boolean same(String a, String b) {
        int shift = a.charAt(0) - b.charAt(0);
        for (int i = 1; i < a.length(); i++) if (a.charAt(i) - b.charAt(i) != shift) return false;
        return true;
    }
}
''',
test=r'''
class OddStringTest {

    private final OddString solution = new OddString();

    @Test
    void examples() {
        assertEquals("abc", solution.oddString(new String[]{"adc","wzy","abc"}));
        assertEquals("bob", solution.oddString(new String[]{"aaa","bob","ccc","ddd"}));
        assertEquals("ba", solution.oddString(new String[]{"ba","ab","cd"}));
    }
}
''',
trace=r'''
function run(W) {
  const D = w => [...w].slice(1).map((c, i) => c.charCodeAt(0) - w.charCodeAt(i)).join(' '), s = (i, j) => D(W[i]) === D(W[j]), V = h => A.arr('words', W, { hl: h }); A.step('Compare the differences of the first two words.', V({ 0: 'cur', 1: 'cur' })); const E = s(0, 1); A.step(`${W[0]}: ${D(W[0])}. ${W[1]}: ${D(W[1])}. ${E ? 'Equal' : 'Different'}.`, V({ 0: E ? 'ok' : 'bad', 1: E ? 'ok' : 'bad' })); let r; if (!E) { const q = s(0, 2); r = q ? 1 : 0; A.step(`The third word decides. ${W[2]}: ${D(W[2])}, like ${W[1 - r]}.`, V({ 2: 'cur', [1 - r]: 'ok', [r]: 'bad' })); } else for (r = 2; ; r++) { const q = s(0, r); A.step(`${W[r]}: ${D(W[r])}, ${q ? 'equal' : 'different'}.`, V({ 0: 'ok', [r]: q ? 'ok' : 'bad' })); if (!q) break; } A.step(`The odd word is at index ${r}.`, V({ [r]: 'bad' })); A.step(`${W[r]}.`, A.text('Result', W[r], 'ok'));
}
A.scenario('Second word is odd', '4 words', () => run(['aaa', 'bob', 'ccc', 'ddd']));
A.scenario('Later word is odd', '5 words', () => run(['adc', 'wzy', 'bed', 'cfe', 'abc']));
'''),

P(num=838, slug="push-dominoes", title="Push Dominoes", diff="Medium", topic="Two Pointers", cls="PushDominoes",
idea="What happens between two pushed dominoes depends only on these two.",
vname="Fill between two pushes",
variants=[dict(
name="Second by second",
idea="Simulate the falling until nothing changes.",
approach=r'''
**Simulation.** In each second, an upright domino falls if exactly one neighbour that is falling pushes it. All changes happen at once, so read from the old state and write to a new one.

* Time: **O(n²)** — up to `n` seconds.
* Space: **O(n)** — two states.
''',
tc="n2", sc="n",
java=r'''
public class PushDominoes {

    public String pushDominoes(String dominoes) {
        char[] now = dominoes.toCharArray();
        for (boolean changed = true; changed; ) {
            changed = false;
            char[] next = now.clone();
            for (int i = 0; i < now.length; i++) {
                if (now[i] != '.') continue;
                boolean fromLeft = i > 0 && now[i - 1] == 'R', fromRight = i + 1 < now.length && now[i + 1] == 'L';
                if (fromLeft == fromRight) continue;
                next[i] = fromLeft ? 'R' : 'L';
                changed = true;
            }
            now = next;
        }
        return new String(now);
    }
}
''',
trace=r'''
function run(s) {
  let d = [...s]; A.step('The pushes at the beginning.', A.chars('dominoes', d)); for (let t = 1; ; t++) { const n = d.slice(), h = {}; d.forEach((c, i) => { if (c !== '.') return; const a = d[i - 1] === 'R', b = d[i + 1] === 'L'; if (a && b) h[i] = 'bad'; if (a === b) return; n[i] = a ? 'R' : 'L'; h[i] = 'ok'; }); const c = Object.values(h).filter(x => x === 'ok').length; if (!c) break; d = n; A.step(`Second ${t}: ${c} fall${c === 1 ? 's' : ''}.`, A.chars('dominoes', d, { hl: h })); } A.step('Nothing moves any more.', A.chars('dominoes', d)); A.step('Final state.', A.text('Result', d.join(''), 'ok'));
}
A.scenario('Longer gap', '"R......L.L..R"', () => run('R......L.L..R'));
''',
)],
spec=r'''
`L` and `R` are dominoes pushed to the left or right at the same time, `.` stands upright. Falling dominoes push their neighbours second by second; if one is hit from both sides at once, it stays upright. Return the final state.

**Example**
```
"RR.L"           → "RR.L"
".L.R...LR..L.." → "LL.RR.LLRRLL.."
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Four cases.** Imagine an `L` before the start and an `R` after the end. Between equal pushes, everything falls in this direction. Between `L … R`, nothing happens. Between `R … L`, both halves fall towards each other; with an odd number, the middle one stays.

* Time: **O(n)** — each gap is filled once.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class PushDominoes {

    public String pushDominoes(String dominoes) {
        char[] d = dominoes.toCharArray();
        int n = d.length;
        for (int left = -1, i = 0; i <= n; i++) {
            if (i < n && d[i] == '.') continue;
            char a = left < 0 ? 'L' : d[left], b = i == n ? 'R' : d[i];
            if (a == b) Arrays.fill(d, left + 1, i, a);
            else if (a == 'R') {
                for (int l = left + 1, r = i - 1; l < r; l++, r--) {
                    d[l] = 'R';
                    d[r] = 'L';
                }
            }
            left = i;
        }
        return new String(d);
    }
}
''',
test=r'''
class PushDominoesTest {

    private final PushDominoes solution = new PushDominoes();

    @Test
    void examples() {
        assertEquals("RR.L", solution.pushDominoes("RR.L"));
        assertEquals("LL.RR.LLRRLL..", solution.pushDominoes(".L.R...LR..L.."));
        assertEquals("...", solution.pushDominoes("..."));
        assertEquals("RRR", solution.pushDominoes("R.."));
    }
}
''',
trace=r'''
function run(s) {
  const d = [...s], n = d.length; let l = -1; A.step('Look at the gaps between pushed dominoes.', A.chars('dominoes', d)); for (let i = 0; i <= n; i++) { if (d[i] === '.') continue; const a = l < 0 ? 'L' : d[l], b = i === n ? 'R' : d[i], g = i - l - 1, h = {}; if (g) { let t; if (a === b) { for (let j = l + 1; j < i; j++) { d[j] = a; h[j] = 'ok'; } t = `Between ${a} and ${b}: all fall to the ${a === 'L' ? 'left' : 'right'}`; } else if (a === 'R') { for (let p = l + 1, q = i - 1; p < q; p++, q--) { d[p] = 'R'; d[q] = 'L'; h[p] = 'ok'; h[q] = 'alt'; } if (g % 2) h[(l + i) / 2] = 'bad'; t = `Between R and L: both sides fall inwards${g % 2 ? ', the middle one stays' : ''}`; } else { for (let j = l + 1; j < i; j++) h[j] = 'bad'; t = 'Between L and R: nobody pushes'; } A.step(`${t}.`, A.chars('dominoes', d, { hl: { ...h, [l]: 'cur', [i]: 'cur' } })); } l = i; } A.step('Final state.', A.text('Result', d.join(''), 'ok'));
}
A.scenario('All cases', '".L.R...LR..L.."', () => run('.L.R...LR..L..'));
A.scenario('Ends fall outwards', '"..L..R...R."', () => run('..L..R...R.'));
'''),

P(num=887, slug="super-egg-drop", title="Super Egg Drop", diff="Hard", topic="Dynamic Programming", cls="SuperEggDrop",
idea="Ask the opposite question: how many floors can be checked with m moves and e eggs?",
vname="Floors that m moves can cover",
variants=[dict(
name="Moves for each number of floors",
idea="Choose the best floor for every building height and search it with bisection.",
approach=r'''
**The direct DP.** `moves[e][f] = 1 + min over x of max(moves[e-1][x-1], moves[e][f-x])`. With growing `x`, the first part rises and the second falls, so the best `x` is where they cross. Only the row for one egg less is needed.

* Time: **O(k · n · log n)** — a binary search for each state.
* Space: **O(n)** — two rows.
''',
tc="n2", sc="n",
java=r'''
public class SuperEggDrop {

    public int superEggDrop(int k, int n) {
        int[] moves = new int[n + 1];
        for (int f = 0; f <= n; f++) moves[f] = f; // one egg: floor by floor
        for (int e = 2; e <= k; e++) {
            int[] fewer = moves;
            moves = new int[n + 1];
            for (int f = 1; f <= n; f++) {
                int lo = 1, hi = f; // first floor where breaking is at least as bad
                while (lo < hi) {
                    int x = (lo + hi) >>> 1;
                    if (fewer[x - 1] >= moves[f - x]) hi = x;
                    else lo = x + 1;
                }
                int best = Math.max(fewer[lo - 1], moves[f - lo]);
                if (lo > 1) best = Math.min(best, Math.max(fewer[lo - 2], moves[f - lo + 1]));
                moves[f] = 1 + best;
            }
        }
        return moves[n];
    }
}
''',
trace=r'''
function run(k, n) {
  let M = [...Array(n + 1).keys()]; A.step('With one egg, go up floor by floor.', A.arr('1 egg: moves by floors', M)); for (let e = 2; e <= k; e++) { const P = M; M = [0]; for (let f = 1; f <= n; f++) { let b = Infinity, y = 0; for (let x = 1; x <= f; x++) { const w = Math.max(P[x - 1], M[f - x]); if (w < b) { b = w; y = x; } } M[f] = b + 1; A.step(`${e} eggs, ${f} floor${f > 1 ? 's' : ''}: drop from ${y}. Broken: ${P[y - 1]}, whole: ${M[f - y]}, so ${M[f]}.`, A.arr(`${e - 1} egg${e > 2 ? 's' : ''}`, P, { hl: { [y - 1]: 'alt' } }), A.arr(`${e} eggs`, M, { hl: { [f - y]: 'alt', [f]: 'ok' } })); } } A.step(`${M[n]} moves.`, A.text('Result', M[n], 'ok'));
}
A.scenario('Two eggs', 'n = 10', () => run(2, 10));
''',
)],
spec=r'''
With `k` eggs, find the highest floor (from 0 to `n`) from which an egg survives a fall. Broken eggs are lost, others can be reused. Return the fewest moves that are sufficient in every case.

**Example**
```
k = 1, n = 2  → 2
k = 2, n = 6  → 3
k = 3, n = 14 → 4
```

**Constraints**
* `1 <= k <= 100`, `1 <= n <= 10^4`
''',
approach=r'''
**Reverse the DP.** `floors[e]` is the number of floors that can be decided with the moves so far and `e` eggs. One more move on some floor: if the egg breaks, `floors[e - 1]` floors below can still be decided; if not, `floors[e]` above. Together with the floor itself: `floors[e] + floors[e - 1] + 1`. Stop as soon as `n` floors are covered.

* Time: **O(k · m)** — `m` is the answer: at most `n` with one egg, about `log n` with many.
* Space: **O(k)** — one number per egg.
''',
tc="n", sc="n",
java=r'''
public class SuperEggDrop {

    public int superEggDrop(int k, int n) {
        int[] floors = new int[k + 1];
        int moves = 0;
        for (; floors[k] < n; moves++)
            for (int e = k; e > 0; e--) floors[e] += floors[e - 1] + 1;
        return moves;
    }
}
''',
test=r'''
class SuperEggDropTest {

    private final SuperEggDrop solution = new SuperEggDrop();

    @Test
    void examples() {
        assertEquals(2, solution.superEggDrop(1, 2));
        assertEquals(3, solution.superEggDrop(2, 6));
        assertEquals(4, solution.superEggDrop(3, 14));
        assertEquals(14, solution.superEggDrop(2, 100));
        assertEquals(14, solution.superEggDrop(100, 10000));
    }
}
''',
trace=r'''
function run(k, n) {
  const F = new Array(k + 1).fill(0); let m = 0; A.step(`How many moves are needed to cover ${n} floors?`, A.arr('floors by eggs', F)); while (F[k] < n) { const O = F.slice(); m++; for (let e = k; e; e--) F[e] += F[e - 1] + 1; A.step(`Move ${m}: with ${k} egg${k > 1 ? 's' : ''}, ${O[k]} above + ${O[k - 1]} below + 1 = ${F[k]}.`, A.arr('before', O), A.arr('floors by eggs', F, { hl: { [k]: F[k] >= n ? 'ok' : 'cur' } }), A.vars({ moves: m })); } A.step(`${F[k]} floors are at least ${n}.`, A.vars({ moves: m })); A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('Three eggs', 'n = 14', () => run(3, 14));
A.scenario('Two eggs', 'n = 36', () => run(2, 36));
'''),

P(num=993, slug="cousins-in-binary-tree", title="Cousins in Binary Tree", diff="Easy", topic="Binary Tree BFS", cls="CousinsInTree",
idea="Cousins appear in the same level but not as children of the same node.",
vname="Level by level", helpers=["TreeNode"],
variants=[dict(
name="Depth and parent of both",
idea="Find each node by depth-first search and remember its parent and depth.",
approach=r'''
**Two facts per node.** One recursion passes parent and depth down and stores them when `x` or `y` is reached. Then compare.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
''',
tc="n", sc="n",
java=r'''
public class CousinsInTree {

    private TreeNode parentX, parentY;
    private int depthX, depthY;

    public boolean isCousins(TreeNode root, int x, int y) {
        search(root, null, 0, x, y);
        return depthX == depthY && parentX != parentY;
    }

    private void search(TreeNode node, TreeNode parent, int depth, int x, int y) {
        if (node == null) return;
        if (node.val == x) {
            parentX = parent;
            depthX = depth;
        }
        if (node.val == y) {
            parentY = parent;
            depthY = depth;
        }
        search(node.left, node, depth + 1, x, y);
        search(node.right, node, depth + 1, x, y);
    }
}
''',
trace=r'''
function run(a, x, y) {
  const R = A.mkTree(a), I = {}, S = {}; A.step(`Search ${x} and ${y}.`, A.tree('tree', R)); const f = (n, p, d) => { if (!n) return; const h = n.val === x || n.val === y; if (h) I[n.val] = { p: p ? p.val : '–', d }; S[n.id] = h ? 'ok' : 'sel'; A.step(h ? `${n.val} found: depth ${d}, parent ${I[n.val].p}.` : `Visit ${n.val} at depth ${d}.`, A.tree('tree', R, { hl: { ...S, ...(h ? {} : { [n.id]: 'cur' }) } }), A.map('found', Object.fromEntries(Object.entries(I).map(([k, v]) => [k, `depth ${v.d}, parent ${v.p}`])))); f(n.left, n, d + 1); f(n.right, n, d + 1); }; f(R, null, 0); const o = I[x].d === I[y].d && I[x].p !== I[y].p; A.step(o ? 'Same depth, different parents: cousins.' : I[x].d !== I[y].d ? 'Different depths: no cousins.' : 'Same parent: siblings, no cousins.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Cousins', 'x = 5, y = 4', () => run([1, 2, 3, null, 4, null, 5], 5, 4));
A.scenario('Different depths', 'x = 4, y = 3', () => run([1, 2, 3, 4], 4, 3));
''',
)],
spec=r'''
Two nodes are cousins if they have the same depth but different parents. All values are different. Return whether the nodes with the values `x` and `y` are cousins.

**Example**
```
[1,2,3,4], x = 4, y = 3             → false
[1,2,3,null,4,null,5], x = 5, y = 4 → true
[1,2,3,null,4], x = 2, y = 3        → false
```

**Constraints**
* `2` to `100` nodes
''',
approach=r'''
**Breadth-first search.** For each node, check whether its two children are exactly `x` and `y`: then they are siblings. At the end of a level, both must have been found, or none; if only one was, the depths differ.

* Time: **O(n)** — each node at most once.
* Space: **O(n)** — the widest level.
''',
tc="n", sc="n",
java=r'''
public class CousinsInTree {

    public boolean isCousins(TreeNode root, int x, int y) {
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            int found = 0;
            for (int left = queue.size(); left > 0; left--) {
                TreeNode node = queue.poll();
                int children = 0;
                for (TreeNode child : new TreeNode[]{node.left, node.right}) {
                    if (child == null) continue;
                    queue.add(child);
                    if (child.val == x || child.val == y) children++;
                }
                if (children == 2) return false;
                found += children;
            }
            if (found > 0) return found == 2;
        }
        return false;
    }
}
''',
test=r'''
class CousinsInTreeTest {

    private final CousinsInTree solution = new CousinsInTree();

    @Test
    void examples() {
        assertFalse(solution.isCousins(TreeNode.of(1, 2, 3, 4), 4, 3));
        assertTrue(solution.isCousins(TreeNode.of(1, 2, 3, null, 4, null, 5), 5, 4));
        assertFalse(solution.isCousins(TreeNode.of(1, 2, 3, null, 4), 2, 3));
        assertFalse(solution.isCousins(TreeNode.of(1, 2), 1, 2));
    }
}
''',
trace=r'''
function run(a, x, y) {
  const R = A.mkTree(a); let q = [R]; const T = {}; A.step(`Are ${x} and ${y} cousins?`, A.tree('tree', R)); for (let d = 1; q.length; d++) { const n = []; let f = 0; for (const u of q) { const C = [u.left, u.right].filter(Boolean), h = C.filter(c => c.val === x || c.val === y); n.push(...C); f += h.length; if (h.length) h.forEach(c => (T[c.id] = 'ok')); if (C.length) A.step(`Children of ${u.val}: ${C.map(c => c.val).join(' and ')}${h.length === 2 ? ', these are siblings' : h.length ? `, ${h[0].val} is found` : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(C.map(c => [c.id, 'sel'])), ...T, [u.id]: 'cur' } }), A.vars({ depth: d, found: f })); if (h.length === 2) { A.step('No cousins.', A.text('Result', false, 'bad')); return; } } if (f) { A.step(f === 2 ? `Both have depth ${d} and different parents.` : `Only one of them has depth ${d}.`, A.tree('tree', R, { hl: T })); A.step(f === 2 ? 'Cousins.' : 'No cousins.', A.text('Result', f === 2, f === 2 ? 'ok' : 'bad')); return; } q = n; } A.step('No cousins.', A.text('Result', false, 'bad'));
}
A.scenario('Cousins', 'x = 5, y = 4', () => run([1, 2, 3, null, 4, null, 5], 5, 4));
A.scenario('Different depths', 'x = 4, y = 3', () => run([1, 2, 3, 4], 4, 3));
A.scenario('Siblings', 'x = 6, y = 7', () => run([1, 2, 3, 4, 5, 6, 7], 6, 7));
'''),
]
