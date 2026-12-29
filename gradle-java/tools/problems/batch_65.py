PROBLEMS = [
P(num=507, slug="perfect-number", title="Perfect Number", diff="Easy", topic="Number Theory", cls="PerfectNumber",
idea="Every even perfect number has the form 2^(p-1) · (2^p - 1) with a prime 2^p - 1.",
vname="Euclid's formula",
variants=[dict(
name="Add up divisor pairs",
idea="Each divisor d up to the square root brings its partner num / d.",
approach=r'''
**Square root.** Start with 1. For every `d` from 2 with `d · d <= num` that divides the number, add `d` and `num / d`, but a square root only once.

* Time: **O(√num)** — at most 10^4 steps.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PerfectNumber {

    public boolean checkPerfectNumber(int num) {
        int sum = 1;
        for (int d = 2; d * d <= num; d++) {
            if (num % d != 0) continue;
            sum += d;
            if (d * d != num) sum += num / d;
        }
        return num > 1 && sum == num;
    }
}
''',
trace=r'''
function run(n) {
  let s = 1; const D = [1]; A.step('1 divides every number.', A.arr('divisors', D, { noIdx: true }), A.vars({ sum: s })); for (let d = 2; d * d <= n; d++) { const o = n % d === 0; if (o) { s += d; D.push(d); if (d * d !== n) { s += n / d; D.push(n / d); } } A.step(o ? `${d} divides ${n}: add ${d}${d * d !== n ? ` and ${n / d}` : ''}.` : `${d} does not divide ${n}.`, A.arr('divisors', D, { noIdx: true }), A.vars({ sum: s })); } A.step(`The sum is ${s}: ${s === n ? 'perfect' : 'not perfect'}.`, A.text('Result', s === n, s === n ? 'ok' : 'bad'));
}
A.scenario('Perfect', '28', () => run(28));
A.scenario('Sum too large', '36', () => run(36));
''',
)],
spec=r'''
Return whether `num` equals the sum of its positive divisors without the number itself.

**Example**
```
28 → true   (1 + 2 + 4 + 7 + 14)
7  → false
```

**Constraints**
* `1 <= num <= 10^8`
''',
approach=r'''
**Known form.** Euclid and Euler proved that the even perfect numbers are exactly those of this form; no odd one exists below 10^1500. For the primes 2, 3, 5, 7 and 13, `2^p - 1` is prime, and larger exponents exceed the limit.

* Time: **O(log num)** — one test per exponent.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class PerfectNumber {

    public boolean checkPerfectNumber(int num) {
        for (int p : new int[]{2, 3, 5, 7, 13})
            if ((1 << p - 1) * ((1 << p) - 1) == num) return true;
        return false;
    }
}
''',
test=r'''
class PerfectNumberTest {

    private final PerfectNumber solution = new PerfectNumber();

    @Test
    void examples() {
        assertTrue(solution.checkPerfectNumber(28));
        assertFalse(solution.checkPerfectNumber(7));
        assertTrue(solution.checkPerfectNumber(6));
        assertFalse(solution.checkPerfectNumber(1));
        assertTrue(solution.checkPerfectNumber(33550336));
        assertFalse(solution.checkPerfectNumber(99999999));
    }
}
''',
trace=r'''
function run(n) {
  A.step(`Is ${n} of the form 2^(p−1) · (2^p − 1)?`, A.arr('p', [2, 3, 5, 7, 13], { noIdx: true })); const P = [2, 3, 5, 7, 13]; for (let i = 0; i < 5; i++) { const p = P[i], v = 2 ** (p - 1) * (2 ** p - 1), o = v === n; A.step(`p = ${p}: ${2 ** (p - 1)} × ${2 ** p - 1} = ${v}${o ? ', a match' : ''}.`, A.arr('p', P, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step(`${n} is perfect.`, A.text('Result', true, 'ok')); return; } } A.step(`${n} is not perfect.`, A.text('Result', false, 'bad'));
}
A.scenario('A large perfect number', '8128', () => run(8128));
A.scenario('Not perfect', '100', () => run(100));
'''),

P(num=2939, slug="maximum-xor-product", title="Maximum Xor Product", diff="Medium", topic="Bit Manipulation", cls="MaximumXorProduct",
idea="Equal bits can both become 1; different bits go to the smaller number.",
vname="Decide bit by bit",
variants=[dict(
name="Try every x",
idea="Compute the product for all 2^n values.",
approach=r'''
**Brute force.** The products can have up to 100 bits, so they are compared as `BigInteger`. Only usable for small `n`.

* Time: **O(2^n)** — all values of `x`.
* Space: **O(1)**
''',
tc="exp", sc="1",
java=r'''
public class MaximumXorProduct {

    public int maximumXorProduct(long a, long b, int n) {
        java.math.BigInteger best = java.math.BigInteger.ZERO;
        for (long x = 0; x < 1L << n; x++)
            best = best.max(java.math.BigInteger.valueOf(a ^ x).multiply(java.math.BigInteger.valueOf(b ^ x)));
        return best.mod(java.math.BigInteger.valueOf(1_000_000_007)).intValue();
    }
}
''',
trace=r'''
function run(a, b, n) {
  let m = -1; A.step(`Try x from 0 to ${2 ** n - 1}.`, A.vars({ a, b })); const T = []; for (let x = 0; x < 1 << n; x++) { const v = (a ^ x) * (b ^ x), w = v > m; m = Math.max(m, v); T.push(v); A.step(`x = ${x}: ${a ^ x} × ${b ^ x} = ${v}${w ? ', best so far' : ''}.`, A.arr('product for x', T, { hl: { [x]: w ? 'ok' : 'cur' } }), A.vars({ best: m })); } A.step(`Largest product: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three bits', 'a = 1, b = 6', () => run(1, 6, 3));
''',
)],
spec=r'''
Return the largest value of `(a XOR x) * (b XOR x)` for `0 <= x < 2^n`, modulo `10^9 + 7`.

**Example**
```
a = 12, b = 5, n = 4 → 98
a = 6, b = 7, n = 5  → 930
a = 1, b = 6, n = 3  → 12
```

**Constraints**
* `0 <= a, b < 2^50`, `0 <= n <= 50`
''',
approach=r'''
**Fixed sum, small difference.** Only the lowest `n` bits can be changed. Where both bits are equal, `x` can turn both into 1. Where they differ, exactly one number keeps a 1. The sum of the two results is then fixed, and the product is largest when they are as close as possible: from the highest bit down, give the 1 to the number that is smaller so far.

* Time: **O(n)** — one step per bit.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumXorProduct {

    public int maximumXorProduct(long a, long b, int n) {
        long p = a >> n << n, q = b >> n << n;
        for (int i = n - 1; i >= 0; i--) {
            long bit = 1L << i;
            if ((a & bit) == (b & bit)) {
                p |= bit;
                q |= bit;
            } else if (p < q) p |= bit;
            else q |= bit;
        }
        int mod = 1_000_000_007;
        return (int) (p % mod * (q % mod) % mod);
    }
}
''',
test=r'''
class MaximumXorProductTest {

    private final MaximumXorProduct solution = new MaximumXorProduct();

    @Test
    void examples() {
        assertEquals(98, solution.maximumXorProduct(12, 5, 4));
        assertEquals(930, solution.maximumXorProduct(6, 7, 5));
        assertEquals(12, solution.maximumXorProduct(1, 6, 3));
        assertEquals(30, solution.maximumXorProduct(5, 6, 0));
    }
}
''',
trace=r'''
function run(a, b, n) {
  const W = Math.max(n, a.toString(2).length, b.toString(2).length), B = x => x.toString(2).padStart(W, '0'); let p = a >> n << n, q = b >> n << n; A.step(`Only the lowest ${n} bits can be changed. The others stay.`, A.chars('a', B(a)), A.chars('b', B(b)), A.vars({ p, q })); for (let i = n - 1; i >= 0; i--) { const x = a >> i & 1, y = b >> i & 1, h = c => ({ hl: { [W - 1 - i]: c } }); let t; if (x === y) { p |= 1 << i; q |= 1 << i; t = `Bit ${i} is equal (${x}): both get 1.`; } else if (p < q) { t = `Bit ${i} differs: the smaller first number (${p} < ${q}) gets the 1.`; p |= 1 << i; } else { t = `Bit ${i} differs: the second number gets the 1, as it is not larger (${q} ≤ ${p}).`; q |= 1 << i; } A.step(t, A.chars('a', B(a), h('cur')), A.chars('b', B(b), h('cur')), A.chars('first result', B(p), h('ok')), A.chars('second result', B(q), h('ok')), A.vars({ p, q })); } A.step(`${p} × ${q} = ${p * q}.`, A.text('Result', p * q, 'ok'));
}
A.scenario('Four bits', 'a = 12, b = 5', () => run(12, 5, 4));
A.scenario('High bits stay', 'a = 25, b = 6, n = 3', () => run(25, 6, 3));
'''),

P(num=2381, slug="shifting-letters-ii", title="Shifting Letters II", diff="Medium", topic="Prefix Sum", cls="ShiftingLetters",
idea="Each range changes only two entries; a running sum gives the shift of every letter.",
vname="Difference array",
variants=[dict(
name="Shift letter by letter",
idea="Carry out every shift on the whole range.",
approach=r'''
**Direct simulation.** Change each letter of the range by one step.

* Time: **O(n · q)** — `q` shifts, up to `n` letters each.
* Space: **O(n)** — the character array.
''',
tc="n2", sc="n",
java=r'''
public class ShiftingLetters {

    public String shiftingLetters(String s, int[][] shifts) {
        char[] a = s.toCharArray();
        for (int[] q : shifts) {
            for (int i = q[0]; i <= q[1]; i++) {
                if (q[2] == 1) a[i] = a[i] == 'z' ? 'a' : (char) (a[i] + 1);
                else a[i] = a[i] == 'a' ? 'z' : (char) (a[i] - 1);
            }
        }
        return new String(a);
    }
}
''',
trace=r'''
function run(s, Q) {
  const o = [...s]; A.step('Carry out the shifts one after another.', A.chars('s', o)); for (const [a, b, k] of Q) for (let i = a; i <= b; i++) { const c = o[i]; o[i] = String.fromCharCode(97 + (c.charCodeAt(0) - 97 + (k ? 1 : 25)) % 26); A.step(`Range ${a} to ${b} ${k ? 'forward' : 'backward'}: ${c} becomes ${o[i]}.`, A.chars('s', o, { range: [a, b], hl: { [i]: 'ok' } })); } A.step('Done.', A.text('Result', o.join(''), 'ok'));
}
A.scenario('Overlapping ranges', '"abc"', () => run('abc', [[0, 1, 0], [1, 2, 1], [0, 2, 1]]));
''',
)],
spec=r'''
`shifts[i] = [start, end, direction]` moves the letters from `start` to `end` (inclusive) one step forward (1) or backward (0) in the alphabet, wrapping around. Return the final string.

**Example**
```
"abc", [[0,1,0],[1,2,1],[0,2,1]] → "ace"
"dztz", [[0,0,0],[1,1,1]]        → "catz"
```

**Constraints**
* up to `5 * 10^4` letters and shifts
''',
approach=r'''
**Mark the borders.** Add ±1 at `start` and take it back at `end + 1`. The prefix sum up to `i` is the total shift of letter `i`; reduce it modulo 26 to a number from 0 to 25.

* Time: **O(n + q)** — `q` shifts, one pass over the string.
* Space: **O(n)** — the difference array.
''',
tc="n", sc="n",
java=r'''
public class ShiftingLetters {

    public String shiftingLetters(String s, int[][] shifts) {
        int[] change = new int[s.length() + 1];
        for (int[] q : shifts) {
            int by = q[2] == 1 ? 1 : -1;
            change[q[0]] += by;
            change[q[1] + 1] -= by;
        }
        char[] out = s.toCharArray();
        int shift = 0;
        for (int i = 0; i < out.length; i++) {
            shift += change[i];
            out[i] = (char) ('a' + Math.floorMod(out[i] - 'a' + shift, 26));
        }
        return new String(out);
    }
}
''',
test=r'''
class ShiftingLettersTest {

    private final ShiftingLetters solution = new ShiftingLetters();

    @Test
    void examples() {
        assertEquals("ace", solution.shiftingLetters("abc", new int[][]{{0, 1, 0}, {1, 2, 1}, {0, 2, 1}}));
        assertEquals("catz", solution.shiftingLetters("dztz", new int[][]{{0, 0, 0}, {1, 1, 1}}));
        assertEquals("za", solution.shiftingLetters("az", new int[][]{{0, 0, 0}, {1, 1, 1}}));
    }
}
''',
trace=r'''
function run(s, Q) {
  const d = new Array(s.length + 1).fill(0), o = [...s]; A.step('Record only where each shift begins and ends.', A.chars('s', s), A.arr('change', d)); for (const [a, b, k] of Q) { const x = k ? 1 : -1; d[a] += x; d[b + 1] -= x; A.step(`Letters ${a} to ${b} ${k ? 'forward' : 'backward'}: ${x > 0 ? '+1' : '−1'} at ${a}, ${x > 0 ? '−1' : '+1'} at ${b + 1}.`, A.chars('s', s, { range: [a, b] }), A.arr('change', d, { hl: { [a]: 'cur', [b + 1]: 'alt' } })); } let t = 0; for (let i = 0; i < s.length; i++) { t += d[i]; o[i] = String.fromCharCode(97 + ((s.charCodeAt(i) - 97 + t) % 26 + 26) % 26); A.step(`Total shift ${t}: ${s[i]} becomes ${o[i]}.`, A.arr('change', d, { hl: { [i]: 'cur' } }), A.chars('result', o, { hl: { [i]: 'ok' } }), A.vars({ shift: t })); } A.step('Done.', A.text('Result', o.join(''), 'ok'));
}
A.scenario('Overlapping ranges', '"abc"', () => run('abc', [[0, 1, 0], [1, 2, 1], [0, 2, 1]]));
A.scenario('Around the end of the alphabet', '"zaby"', () => run('zaby', [[0, 1, 1], [1, 1, 0], [1, 1, 0], [3, 3, 1]]));
'''),

P(num=1524, slug="number-of-sub-arrays-with-odd-sum", title="Number of Sub-arrays With Odd Sum", diff="Medium", topic="Prefix Sum", cls="OddSumSubarrays",
idea="A subarray sum is odd if exactly one of its two prefix sums is odd.",
vname="Count prefix parities",
variants=[dict(
name="Add up from each start",
idea="Extend every subarray and test its sum.",
approach=r'''
**Brute force.** Only the parity is needed, so flip a flag for each odd number.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class OddSumSubarrays {

    public int numOfSubarrays(int[] arr) {
        long total = 0;
        for (int i = 0; i < arr.length; i++) {
            int parity = 0;
            for (int j = i; j < arr.length; j++) {
                parity = (parity + arr[j]) % 2;
                total += parity;
            }
        }
        return (int) (total % 1_000_000_007);
    }
}
''',
trace=r'''
function run(a) {
  let t = 0; A.step('Extend subarrays from every start.', A.arr('arr', a)); a.forEach((_, i) => { let s = 0; const S = a.map((x, j) => (j < i ? '' : (s += x))), n = S.filter(x => x !== '' && x % 2).length; t += n; A.step(`From index ${i}: ${n} odd sum${n === 1 ? '' : 's'}.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('sum up to here', S, { hl: Object.fromEntries(S.map((x, j) => [j, x !== '' && x % 2 ? 'ok' : ''])) }), A.vars({ total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Mixed numbers', '[2,1,4,3,6]', () => run([2, 1, 4, 3, 6]));
''',
)],
spec=r'''
Return the number of subarrays with an odd sum, modulo `10^9 + 7`.

**Example**
```
[1,3,5]         → 4
[2,4,6]         → 0
[1,2,3,4,5,6,7] → 16
```

**Constraints**
* `1 <= arr.length <= 10^5`
''',
approach=r'''
**Two counters.** Count how many prefix sums so far are even and odd (the empty prefix is even). If the current one is odd, each even one before it gives an odd subarray, and vice versa.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
''',
tc="n", sc="1",
java=r'''
public class OddSumSubarrays {

    public int numOfSubarrays(int[] arr) {
        long total = 0;
        int[] seen = {1, 0};
        int parity = 0;
        for (int x : arr) {
            parity = (parity + x) % 2;
            total += seen[1 - parity];
            seen[parity]++;
        }
        return (int) (total % 1_000_000_007);
    }
}
''',
test=r'''
class OddSumSubarraysTest {

    private final OddSumSubarrays solution = new OddSumSubarrays();

    @Test
    void examples() {
        assertEquals(4, solution.numOfSubarrays(new int[]{1, 3, 5}));
        assertEquals(0, solution.numOfSubarrays(new int[]{2, 4, 6}));
        assertEquals(16, solution.numOfSubarrays(new int[]{1, 2, 3, 4, 5, 6, 7}));
    }
}
''',
trace=r'''
function run(a) {
  let e = 1, o = 0, s = 0, t = 0; A.step('The empty prefix has the even sum 0.', A.arr('arr', a), A.vars({ 'even prefixes': 1, 'odd prefixes': 0 })); a.forEach((x, i) => { s += x; const d = s % 2, g = d ? e : o; t += g; if (d) o++; else e++; A.step(`Prefix sum ${s} is ${d ? 'odd' : 'even'}: with ${g} ${d ? 'even' : 'odd'} prefix${g === 1 ? '' : 'es'} before it, add ${g}.`, A.arr('arr', a, { range: [0, i], hl: { [i]: 'cur' } }), A.vars({ 'even prefixes': e, 'odd prefixes': o, total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Only odd numbers', '[1,3,5]', () => run([1, 3, 5]));
A.scenario('Mixed numbers', '[2,1,4,3,6]', () => run([2, 1, 4, 3, 6]));
'''),

P(num=1043, slug="partition-array-for-maximum-sum", title="Partition Array for Maximum Sum", diff="Medium", topic="1D DP", cls="PartitionForMaximumSum",
idea="The best sum of a prefix ends with a part of length 1 to k.",
vname="DP over the last part",
variants=[dict(
name="Try every division",
idea="Choose the length of the first part and solve the rest recursively.",
approach=r'''
**Plain recursion.** The same rest is solved again and again; storing these results leads to the DP.

* Time: **O(2^n)** — up to `2^(n-1)` divisions if `k` is large.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class PartitionForMaximumSum {

    public int maxSumAfterPartitioning(int[] arr, int k) {
        return best(arr, k, 0);
    }

    private int best(int[] arr, int k, int from) {
        int max = 0, result = 0;
        for (int to = from; to < Math.min(arr.length, from + k); to++) {
            max = Math.max(max, arr[to]);
            result = Math.max(result, max * (to - from + 1) + best(arr, k, to + 1));
        }
        return result;
    }
}
''',
trace=r'''
function run(a, k) {
  let c = 0; A.step('Try every length for the first part.', A.arr('arr', a), A.vars({ k })); const f = s => { if (s === a.length) return 0; let m = 0, r = 0, w = s; for (let t = s; t < Math.min(a.length, s + k); t++) { m = Math.max(m, a[t]); const x = m * (t - s + 1) + f(t + 1); if (x > r) { r = x; w = t; } } c++; A.step(`From index ${s}: the best is ${r} with the first part ${a.slice(s, w + 1).join(', ')}.`, A.arr('arr', a, { range: [s, a.length - 1], hl: Object.fromEntries([...Array(w - s + 1).keys()].map(j => [s + j, 'ok'])) }), A.vars({ 'solved parts': c })); return r; }; const r = f(0); A.step(`Largest sum: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Pairs at most', 'k = 2', () => run([4, 1, 6, 3, 8], 2));
''',
)],
spec=r'''
Divide `arr` into consecutive parts of length at most `k`; every element becomes the maximum of its part. Return the largest possible sum.

**Example**
```
[1,15,7,9,2,5,10], k = 3 → 84   (15,15,15,9,10,10,10)
[1], k = 1               → 1
```

**Constraints**
* `1 <= k <= n <= 500`
''',
approach=r'''
**Prefix DP.** `best[i]` is the result for the first `i` elements. Try each length of the last part while keeping its maximum: `best[i - length] + max · length`.

* Time: **O(n · k)** — `k` lengths per prefix.
* Space: **O(n)** — one value per prefix.
''',
tc="n2", sc="n",
java=r'''
public class PartitionForMaximumSum {

    public int maxSumAfterPartitioning(int[] arr, int k) {
        int[] best = new int[arr.length + 1];
        for (int i = 1; i <= arr.length; i++) {
            int max = 0;
            for (int length = 1; length <= Math.min(k, i); length++) {
                max = Math.max(max, arr[i - length]);
                best[i] = Math.max(best[i], best[i - length] + max * length);
            }
        }
        return best[arr.length];
    }
}
''',
test=r'''
class PartitionForMaximumSumTest {

    private final PartitionForMaximumSum solution = new PartitionForMaximumSum();

    @Test
    void examples() {
        assertEquals(84, solution.maxSumAfterPartitioning(new int[]{1, 15, 7, 9, 2, 5, 10}, 3));
        assertEquals(83, solution.maxSumAfterPartitioning(new int[]{1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3}, 4));
        assertEquals(1, solution.maxSumAfterPartitioning(new int[]{1}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  const b = [0]; A.step('best[i]: result for the first i elements.', A.arr('arr', a), A.arr('best', b)); for (let i = 1; i <= a.length; i++) { let m = 0, v = 0, w = 1; const t = []; for (let l = 1; l <= Math.min(k, i); l++) { m = Math.max(m, a[i - l]); const x = b[i - l] + m * l; t.push(`${b[i - l]} + ${l} × ${m} = ${x}`); if (x > v) { v = x; w = l; } } b[i] = v; A.step(`First ${i}: ${t.join('; ')}.`, A.arr('arr', a, { range: [i - w, i - 1], hl: Object.fromEntries([...Array(w).keys()].map(j => [i - w + j, 'ok'])) }), A.arr('best', b, { hl: { [i]: 'ok', [i - w]: 'alt' } })); } A.step(`Largest sum: ${b.at(-1)}.`, A.text('Result', b.at(-1), 'ok'));
}
A.scenario('Seven numbers', 'k = 3', () => run([1, 15, 7, 9, 2, 5, 10], 3));
A.scenario('Pairs at most', 'k = 2', () => run([4, 1, 6, 3, 8], 2));
'''),

P(num=1827, slug="minimum-operations-to-make-the-array-increasing", title="Minimum Operations to Make the Array Increasing", diff="Easy", topic="Greedy", cls="MakeArrayIncreasing",
idea="Each element needs to be at least one more than the final value before it.",
vname="Raise only what is necessary",
variants=[dict(
name="Compute the final value directly",
idea="The final value at i is the largest nums[j] + (i - j) among all j up to i.",
approach=r'''
**Prefix maximum.** Every earlier element forces at least its own value plus the distance. So keep the maximum of `nums[j] - j`; the final value is this maximum plus `i`. This removes the dependence on the changed neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MakeArrayIncreasing {

    public int minOperations(int[] nums) {
        int operations = 0, max = Integer.MIN_VALUE;
        for (int i = 0; i < nums.length; i++) {
            max = Math.max(max, nums[i] - i);
            operations += max + i - nums[i];
        }
        return operations;
    }
}
''',
trace=r'''
function run(a) {
  let m = -Infinity, c = 0; const d = a.map((x, i) => x - i); A.step('Subtract the index from every value.', A.arr('nums', a), A.arr('nums[i] − i', d)); a.forEach((x, i) => { m = Math.max(m, d[i]); c += m + i - x; A.step(`Largest difference ${m}: the final value is ${m} + ${i} = ${m + i}, so add ${m + i - x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('nums[i] − i', d, { hl: { [d.indexOf(m)]: 'ok' } }), A.vars({ operations: c })); }); A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('Falling parts', '[1,5,2,4,1]', () => run([1, 5, 2, 4, 1]));
''',
)],
spec=r'''
One operation adds 1 to an element. Return the smallest number of operations that make `nums` strictly increasing.

**Example**
```
[1,1,1]     → 3
[1,5,2,4,1] → 14
```

**Constraints**
* `1 <= nums.length <= 5000`
''',
approach=r'''
**From left to right.** Keep the final value of the previous element. The current one becomes `max(value, previous + 1)`; more would only make the rest harder.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MakeArrayIncreasing {

    public int minOperations(int[] nums) {
        int operations = 0, last = 0;
        for (int x : nums) {
            last = Math.max(x, last + 1);
            operations += last - x;
        }
        return operations;
    }
}
''',
test=r'''
class MakeArrayIncreasingTest {

    private final MakeArrayIncreasing solution = new MakeArrayIncreasing();

    @Test
    void examples() {
        assertEquals(3, solution.minOperations(new int[]{1, 1, 1}));
        assertEquals(14, solution.minOperations(new int[]{1, 5, 2, 4, 1}));
        assertEquals(0, solution.minOperations(new int[]{8}));
    }
}
''',
trace=r'''
function run(a) {
  let l = 0, c = 0; const o = a.slice(); A.step('Go from left to right.', A.arr('nums', o)); a.forEach((x, i) => { const n = Math.max(x, l + 1); c += n - x; o[i] = n; A.step(n > x ? `${x} must be larger than ${l}: raise it to ${n} with ${n - x} operation${n - x > 1 ? 's' : ''}.` : `${x} is large enough.`, A.arr('nums', o, { hl: { [i]: n > x ? 'cur' : 'ok' } }), A.vars({ operations: c })); l = n; }); A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('Equal numbers', '[1,1,1]', () => run([1, 1, 1]));
A.scenario('Falling parts', '[1,5,2,4,1]', () => run([1, 5, 2, 4, 1]));
'''),

P(num=1002, slug="find-common-characters", title="Find Common Characters", diff="Easy", topic="Counting", cls="CommonCharacters",
idea="A letter is common as often as it occurs in the word where it is rarest.",
vname="Minimum of the letter counts",
variants=[dict(
name="Cross out letters",
idea="Take each letter of the first word and cross it out in all others.",
approach=r'''
**Like on paper.** A letter of the first word is common if it can still be found in every other word; the found copies are removed, so that repetitions are counted correctly.

* Time: **O(m · L)** — for each of the `m` letters of the first word, a search in all words.
* Space: **O(L)** — the changeable copies.
''',
tc="n2", sc="n",
java=r'''
public class CommonCharacters {

    public List<String> commonChars(String[] words) {
        StringBuilder[] rest = new StringBuilder[words.length];
        for (int i = 0; i < words.length; i++) rest[i] = new StringBuilder(words[i]);
        List<String> out = new ArrayList<>();
        for (char c : words[0].toCharArray()) {
            String letter = String.valueOf(c);
            boolean everywhere = true;
            for (StringBuilder r : rest) {
                int at = r.indexOf(letter);
                if (at < 0) everywhere = false;
                else r.deleteCharAt(at);
            }
            if (everywhere) out.add(letter);
        }
        return out;
    }
}
''',
trace=r'''
function run(W) {
  const R = W.map(w => [...w]), o = []; A.step('Take the letters of the first word one by one.', R.map((r, i) => A.chars(`word ${i + 1}`, r))); for (const c of W[0]) { const f = R.map(r => r.indexOf(c)), all = f.every(x => x >= 0); if (all) o.push(c); A.step(all ? `${c} is in every word: cross it out everywhere.` : `${c} is missing in "${W[f.findIndex(x => x < 0)]}"${f.filter(x => x < 0).length > 1 ? ' and others' : ''}.`, R.map((r, i) => A.chars(`word ${i + 1}`, r, { hl: { [f[i]]: all ? 'ok' : 'bad' } })), A.arr('common', o, { noIdx: true })); R.forEach((r, i) => { if (f[i] >= 0) r[f[i]] = '·'; }); } A.step(`${o.length} common letters.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Repeated letter', 'bella, label, roller', () => run(['bella', 'label', 'roller']));
''',
)],
spec=r'''
Return all letters that occur in every word, including repetitions, in any order.

**Example**
```
["bella","label","roller"] → ["e","l","l"]
["cool","lock","cook"]     → ["c","o"]
```

**Constraints**
* up to `100` words with up to `100` lowercase letters
''',
approach=r'''
**26 counters.** Count the letters of each word and keep the smallest count per letter over all words.

* Time: **O(L)** — `L` is the total number of letters, plus 26 per word.
* Space: **O(1)** — two arrays of 26 counters.
''',
tc="n", sc="1",
java=r'''
public class CommonCharacters {

    public List<String> commonChars(String[] words) {
        int[] common = new int[26];
        Arrays.fill(common, Integer.MAX_VALUE);
        for (String w : words) {
            int[] count = new int[26];
            for (char c : w.toCharArray()) count[c - 'a']++;
            for (int i = 0; i < 26; i++) common[i] = Math.min(common[i], count[i]);
        }
        List<String> out = new ArrayList<>();
        for (int i = 0; i < 26; i++)
            for (int k = 0; k < common[i]; k++) out.add(String.valueOf((char) ('a' + i)));
        return out;
    }
}
''',
test=r'''
class CommonCharactersTest {

    private final CommonCharacters solution = new CommonCharacters();

    private void check(String[] words, String... expected) {
        List<String> out = new ArrayList<>(solution.commonChars(words));
        Collections.sort(out);
        assertEquals(List.of(expected), out);
    }

    @Test
    void examples() {
        check(new String[]{"bella","label","roller"}, "e", "l", "l");
        check(new String[]{"cool","lock","cook"}, "c", "o");
        check(new String[]{"a","b"});
        check(new String[]{"aab"}, "a", "a", "b");
    }
}
''',
trace=r'''
function run(W) {
  const C = w => { const c = {}; [...w].sort().forEach(x => (c[x] = (c[x] || 0) + 1)); return c; }; let m = C(W[0]); A.step(`Letters of "${W[0]}".`, A.map('common', m)); for (const w of W.slice(1)) { const c = C(w); A.step(`Count the letters of "${w}".`, A.map('this word', c), A.map('common', m)); m = Object.fromEntries(Object.entries(m).map(([k, v]) => [k, Math.min(v, c[k] || 0)]).filter(e => e[1])); A.step('Keep the smaller count of each letter.', A.map('common', m)); } const o = Object.entries(m).flatMap(([k, v]) => new Array(v).fill(k)); A.step(`${o.length} common letters.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Repeated letter', 'bella, label, roller', () => run(['bella', 'label', 'roller']));
A.scenario('Two common letters', 'cool, lock, cook', () => run(['cool', 'lock', 'cook']));
'''),

P(num=1674, slug="minimum-moves-to-make-array-complementary", title="Minimum Moves to Make Array Complementary", diff="Medium", topic="Prefix Sum", cls="MakeComplementary",
idea="For each pair, the number of moves is constant on a few ranges of the target sum.",
vname="Difference array over the target sum",
variants=[dict(
name="Test every target sum",
idea="Add up the moves of all pairs for each possible sum.",
approach=r'''
**Brute force.** For a target, a pair costs 0, 1 or 2 moves according to the same rules.

* Time: **O(n · limit)** — all pairs for all targets.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MakeComplementary {

    public int minMoves(int[] nums, int limit) {
        int n = nums.length, best = n;
        for (int target = 2; target <= 2 * limit; target++) {
            int moves = 0;
            for (int i = 0; i < n / 2; i++) {
                int a = nums[i], b = nums[n - 1 - i];
                if (a + b == target) continue;
                boolean one = target > Math.min(a, b) && target <= Math.max(a, b) + limit;
                moves += one ? 1 : 2;
            }
            best = Math.min(best, moves);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, L) {
  const n = a.length, P = [...Array(n / 2).keys()].map(i => [a[i], a[n - 1 - i]]); let b = n; A.step('Try every target sum.', A.arr('pairs', P.map(p => p.join(' + ')), { noIdx: true })); for (let t = 2; t <= 2 * L; t++) { const c = P.map(([x, y]) => (x + y === t ? 0 : t > Math.min(x, y) && t <= Math.max(x, y) + L ? 1 : 2)), s = c.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Target ${t}: ${c.join(' + ')} = ${s}.`, A.arr('pairs', P.map(p => p.join(' + ')), { noIdx: true, hl: Object.fromEntries(c.map((x, i) => [i, ['ok', 'cur', 'bad'][x]])) }), A.arr('moves', c, { noIdx: true }), A.vars({ best: b })); } A.step(`${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('One move is enough', 'limit = 4', () => run([1, 2, 4, 3], 4));
''',
)],
spec=r'''
`n` is even. One move replaces an element with any number from 1 to `limit`. All sums `nums[i] + nums[n - 1 - i]` must become equal. Return the smallest number of moves.

**Example**
```
[1,2,4,3], limit = 4 → 1
[1,2,2,1], limit = 2 → 2
[1,2,1,2], limit = 2 → 0
```

**Constraints**
* `2 <= n <= 10^5`, `limit <= 10^5`
''',
approach=r'''
**Cost of a pair by target.** For a pair `a <= b`, the target `a + b` costs 0 moves. With one move, any target from `a + 1` to `b + limit` can be reached. All others need 2. Enter these changes into a difference array over the targets `2 … 2 · limit`; the smallest prefix sum is the answer.

* Time: **O(n + limit)** — four entries per pair, then one pass.
* Space: **O(limit)** — the difference array.
''',
tc="n", sc="n",
java=r'''
public class MakeComplementary {

    public int minMoves(int[] nums, int limit) {
        int n = nums.length;
        int[] change = new int[2 * limit + 2];
        for (int i = 0; i < n / 2; i++) {
            int a = Math.min(nums[i], nums[n - 1 - i]), b = Math.max(nums[i], nums[n - 1 - i]);
            change[a + 1]--;         // from 2 moves to 1
            change[a + b]--;         // to 0
            change[a + b + 1]++;     // back to 1
            change[b + limit + 1]++; // back to 2
        }
        int moves = n, best = n;
        for (int target = 2; target <= 2 * limit; target++) {
            moves += change[target];
            best = Math.min(best, moves);
        }
        return best;
    }
}
''',
test=r'''
class MakeComplementaryTest {

    private final MakeComplementary solution = new MakeComplementary();

    @Test
    void examples() {
        assertEquals(1, solution.minMoves(new int[]{1, 2, 4, 3}, 4));
        assertEquals(2, solution.minMoves(new int[]{1, 2, 2, 1}, 2));
        assertEquals(0, solution.minMoves(new int[]{1, 2, 1, 2}, 2));
    }
}
''',
trace=r'''
function run(a, L) {
  const n = a.length, d = new Array(2 * L + 2).fill(0), H = d.map((_, i) => i); A.step(`Without any information, each of the ${n / 2} pairs costs 2 moves.`, A.arr('nums', a), A.arr('change by target sum', d)); for (let i = 0; i < n / 2; i++) { const x = Math.min(a[i], a[n - 1 - i]), y = Math.max(a[i], a[n - 1 - i]); d[x + 1]--; d[x + y]--; d[x + y + 1]++; d[y + L + 1]++; A.step(`Pair ${a[i]}, ${a[n - 1 - i]}: 0 moves for ${x + y}, 1 move from ${x + 1} to ${y + L}.`, A.arr('nums', a, { hl: { [i]: 'cur', [n - 1 - i]: 'cur' } }), A.arr('change by target sum', d, { hl: { [x + 1]: 'sel', [x + y + 1]: 'alt', [y + L + 1]: 'bad', [x + y]: 'ok' } })); } let m = n, b = n; const M = H.map(() => ''); for (let t = 2; t <= 2 * L; t++) { m += d[t]; b = Math.min(b, m); M[t] = m; } A.step('The running sum gives the moves for every target.', A.arr('change by target sum', d), A.arr('moves by target sum', M, { hl: { [M.indexOf(b)]: 'ok' } })); A.step(`Best target ${M.indexOf(b)}: ${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('One move is enough', 'limit = 4', () => run([1, 2, 4, 3], 4));
A.scenario('Three pairs', 'limit = 5', () => run([5, 1, 3, 3, 2, 4], 5));
'''),

P(num=1727, slug="largest-submatrix-with-rearrangements", title="Largest Submatrix With Rearrangements", diff="Medium", topic="Matrix", cls="LargestRearrangedSubmatrix",
idea="Columns whose run of ones goes on stay in front, in their old order.",
vname="Keep the columns ordered by height",
variants=[dict(
name="Sort the heights of each row",
idea="Compute the heights and sort them for every row.",
approach=r'''
**Greedy by height.** With the heights in falling order, the first `k` columns have at least the height of the `k`-th.

* Time: **O(m · n log n)** — sorting per row.
* Space: **O(n)** — heights and their sorted copy.
''',
tc="n2", sc="n",
java=r'''
public class LargestRearrangedSubmatrix {

    public int largestSubmatrix(int[][] matrix) {
        int n = matrix[0].length, best = 0;
        int[] height = new int[n];
        for (int[] row : matrix) {
            for (int c = 0; c < n; c++) height[c] = row[c] == 0 ? 0 : height[c] + 1;
            int[] sorted = height.clone();
            Arrays.sort(sorted);
            for (int i = 0; i < n; i++) best = Math.max(best, sorted[i] * (n - i));
        }
        return best;
    }
}
''',
trace=r'''
function run(M) {
  let b = 0; const h = M[0].map(() => 0); A.step('Compute the height of the ones above each cell.', A.grid('matrix', M)); M.forEach((r, i) => { r.forEach((x, j) => (h[j] = x ? h[j] + 1 : 0)); A.step(`Heights at row ${i}.`, A.grid('matrix', M, { hl: Object.fromEntries(r.map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('height', h)); const s = h.slice().sort((x, y) => y - x), a = s.map((x, j) => x * (j + 1)), m = Math.max(...a); b = Math.max(b, m); A.step(`Sorted: the best area here is ${m}.`, A.arr('sorted heights', s, { noIdx: true, hl: m ? Object.fromEntries([...Array(a.indexOf(m) + 1).keys()].map(j => [j, 'ok'])) : {} }), A.vars({ best: b })); }); A.step(`Largest area: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three rows', '3 × 3', () => run([[0, 0, 1], [1, 1, 1], [1, 0, 1]]));
''',
)],
spec=r'''
The columns of a binary matrix may be put into any order. Return the largest area of a rectangle that contains only ones.

**Example**
```
[[0,0,1],[1,1,1],[1,0,1]] → 4
[[1,0,1,0,1]]             → 3
[[1,1,0],[1,0,1]]         → 2
```

**Constraints**
* `1 <= m * n <= 10^5`
''',
approach=r'''
**Heights in falling order without sorting.** The height of a cell is the number of ones directly above, including itself. In a row, the `k` highest columns form a rectangle with the smallest of these heights. From one row to the next, all surviving columns grow by one, so their order stays the same; columns with a new run of height 1 follow at the end. So the list of columns can be rebuilt in linear time.

* Time: **O(m · n)** — two passes per row.
* Space: **O(n)** — the column list with heights.
''',
tc="n2", sc="n",
java=r'''
public class LargestRearrangedSubmatrix {

    public int largestSubmatrix(int[][] matrix) {
        int best = 0;
        List<int[]> columns = new ArrayList<>(); // column and height, highest first
        for (int[] row : matrix) {
            List<int[]> next = new ArrayList<>();
            boolean[] kept = new boolean[row.length];
            for (int[] c : columns) {
                if (row[c[0]] == 0) continue;
                next.add(new int[]{c[0], c[1] + 1});
                kept[c[0]] = true;
            }
            for (int c = 0; c < row.length; c++) if (row[c] == 1 && !kept[c]) next.add(new int[]{c, 1});
            for (int i = 0; i < next.size(); i++) best = Math.max(best, (i + 1) * next.get(i)[1]);
            columns = next;
        }
        return best;
    }
}
''',
test=r'''
class LargestRearrangedSubmatrixTest {

    private final LargestRearrangedSubmatrix solution = new LargestRearrangedSubmatrix();

    @Test
    void examples() {
        assertEquals(4, solution.largestSubmatrix(new int[][]{{0, 0, 1}, {1, 1, 1}, {1, 0, 1}}));
        assertEquals(3, solution.largestSubmatrix(new int[][]{{1, 0, 1, 0, 1}}));
        assertEquals(2, solution.largestSubmatrix(new int[][]{{1, 1, 0}, {1, 0, 1}}));
        assertEquals(0, solution.largestSubmatrix(new int[][]{{0}}));
    }
}
''',
trace=r'''
function run(M) {
  let b = 0, C = []; A.step('For every row, keep the columns ordered by the height of their ones.', A.grid('matrix', M)); M.forEach((r, i) => { const o = C.length, k = C.filter(c => r[c[0]]).map(c => [c[0], c[1] + 1]), n = r.map((x, j) => j).filter(j => r[j] && !k.some(c => c[0] === j)).map(j => [j, 1]); C = [...k, ...n]; A.step(`Row ${i}: ${k.length} of ${o} column${o === 1 ? '' : 's'} continue${n.length ? `, new at the end: ${n.map(c => c[0]).join(', ')}` : ''}.`, A.grid('matrix', M, { hl: Object.fromEntries(r.map((x, j) => [`${i},${j}`, x ? 'cur' : ''])) }), A.arr('columns', C.map(c => `col ${c[0]}`), { noIdx: true }), A.arr('height', C.map(c => c[1]), { noIdx: true })); const a = C.map((c, j) => (j + 1) * c[1]), m = Math.max(0, ...a); b = Math.max(b, m); A.step(C.length ? `Areas with 1, 2, … columns: ${a.join(', ')}.` : 'No ones in this row.', A.arr('height', C.map(c => c[1]), { noIdx: true, hl: Object.fromEntries([...Array(a.indexOf(m) + 1).keys()].map(j => [j, 'ok'])) }), A.vars({ best: b })); }); A.step(`Largest area: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three rows', '3 × 3', () => run([[0, 0, 1], [1, 1, 1], [1, 0, 1]]));
A.scenario('Columns come and go', '4 × 4', () => run([[1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 0, 1], [0, 1, 1, 1]]));
'''),

P(num=657, slug="robot-return-to-origin", title="Robot Return to Origin", diff="Easy", topic="Simulation", cls="RobotReturnToOrigin",
idea="The robot is back if both coordinates are 0 again.",
vname="Follow the position",
variants=[dict(
name="Compare letter counts",
idea="There must be as many U as D and as many L as R.",
approach=r'''
**The order does not matter.** Count the four letters and compare the opposite ones.

* Time: **O(n)** — one pass.
* Space: **O(1)** — four counters.
''',
tc="n", sc="1",
java=r'''
public class RobotReturnToOrigin {

    public boolean judgeCircle(String moves) {
        int[] count = new int[128];
        for (char c : moves.toCharArray()) count[c]++;
        return count['U'] == count['D'] && count['L'] == count['R'];
    }
}
''',
trace=r'''
function run(m) {
  const c = { U: 0, D: 0, L: 0, R: 0 }; A.step('Count the moves in every direction.', A.chars('moves', m), A.map('count', c)); [...m].forEach((x, i) => { c[x]++; A.step(`Another ${x}.`, A.chars('moves', m, { hl: { [i]: 'cur' } }), A.map('count', c, { hl: x })); }); const o = c.U === c.D && c.L === c.R; A.step(`U ${c.U}, D ${c.D}; L ${c.L}, R ${c.R}: ${o ? 'balanced' : 'not balanced'}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Round trip', '"URDDLU"', () => run('URDDLU'));
''',
)],
spec=r'''
A robot starts at (0, 0) and moves by `U`, `D`, `L`, `R`. Return whether it ends at (0, 0).

**Example**
```
"UD" → true
"LL" → false
```

**Constraints**
* `1 <= moves.length <= 2 * 10^4`
''',
approach=r'''
**Two coordinates.** Change `x` or `y` with every move and compare with the start at the end.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RobotReturnToOrigin {

    public boolean judgeCircle(String moves) {
        int x = 0, y = 0;
        for (int i = 0; i < moves.length(); i++) {
            switch (moves.charAt(i)) {
                case 'U' -> y++;
                case 'D' -> y--;
                case 'R' -> x++;
                default -> x--;
            }
        }
        return x == 0 && y == 0;
    }
}
''',
test=r'''
class RobotReturnToOriginTest {

    private final RobotReturnToOrigin solution = new RobotReturnToOrigin();

    @Test
    void examples() {
        assertTrue(solution.judgeCircle("UD"));
        assertFalse(solution.judgeCircle("LL"));
        assertTrue(solution.judgeCircle("URDL"));
        assertFalse(solution.judgeCircle("UDL"));
    }
}
''',
trace=r'''
function run(m) {
  let x = 0, y = 0; const T = {}; const V = () => A.grid('map (start in the middle)', [...Array(5)].map((_, r) => [...Array(5)].map((_, c) => (c - 2 === x && 2 - r === y ? '●' : r === 2 && c === 2 ? '○' : ''))), { hl: { ...T, [`${2 - y},${x + 2}`]: 'cur' } }); A.step('Start in the middle.', V(), A.chars('moves', m)); [...m].forEach((c, i) => { T[`${2 - y},${x + 2}`] = 'sel'; if (c === 'U') y++; else if (c === 'D') y--; else if (c === 'R') x++; else x--; A.step(`${c}: now at (${x}, ${y}).`, V(), A.chars('moves', m, { hl: { [i]: 'cur' } })); }); const o = !x && !y; A.step(o ? 'Back at the start.' : 'Not at the start.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Round trip', '"URDDLU"', () => run('URDDLU'));
A.scenario('Ends elsewhere', '"LUR"', () => run('LUR'));
'''),

P(num=1005, slug="maximize-sum-of-array-after-k-negations", title="Maximize Sum Of Array After K Negations", diff="Easy", topic="Greedy", cls="SumAfterNegations",
idea="Flip the smallest negative numbers first; a remaining odd flip costs the smallest absolute value.",
vname="Counting sort by value",
variants=[dict(
name="Sort and flip",
idea="Sort the array and flip from the left while the numbers are negative.",
approach=r'''
**Direct version.** Flip the first `k` negative numbers. If an odd number of flips remains, subtract twice the smallest absolute value.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
''',
tc="nlogn", sc="n",
java=r'''
public class SumAfterNegations {

    public int largestSumAfterKNegations(int[] nums, int k) {
        int[] a = nums.clone();
        Arrays.sort(a);
        for (int i = 0; i < a.length && k > 0 && a[i] < 0; i++, k--) a[i] = -a[i];
        int sum = 0, smallest = Integer.MAX_VALUE;
        for (int x : a) {
            sum += x;
            smallest = Math.min(smallest, x < 0 ? -x : x);
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); A.step('Sort the numbers.', A.arr('nums', a), A.vars({ k })); const h = {}; for (let i = 0; i < a.length && k && a[i] < 0; i++) { a[i] = -a[i]; k--; h[i] = 'ok'; A.step(`Flip ${-a[i]} to ${a[i]}.`, A.arr('nums', a, { hl: h }), A.vars({ k })); } let s = a.reduce((x, y) => x + y); A.step(`Sum ${s}.`, A.arr('nums', a), A.vars({ k })); if (k % 2) { const m = Math.min(...a.map(Math.abs)); s -= 2 * m; A.step(`An odd number of flips is left: negate the smallest, ${m}.`, A.arr('nums', a, { hl: { [a.findIndex(x => Math.abs(x) === m)]: 'bad' } })); } A.step(`Largest sum: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Flips are left', '5 flips', () => run([4, -2, 3, -5, 1], 5));
''',
)],
spec=r'''
Choose an element and negate it, exactly `k` times (the same one may be chosen repeatedly). Return the largest possible sum.

**Example**
```
[4,2,3], k = 1       → 5
[3,-1,0,2], k = 3    → 6
[2,-3,-1,5,-4], k = 2 → 13
```

**Constraints**
* `1 <= nums.length <= 10^4`, `-100 <= nums[i] <= 100`
''',
approach=r'''
**Buckets for values.** Go through the values from -100 to -1 and flip as many copies as `k` allows. If flips are left, all numbers are non-negative now: an even number of flips cancels out; an odd one makes the smallest number negative, which lowers the sum by twice its value.

* Time: **O(n)** — plus 201 buckets.
* Space: **O(1)** — 201 counters.
''',
tc="n", sc="1",
java=r'''
public class SumAfterNegations {

    public int largestSumAfterKNegations(int[] nums, int k) {
        int[] count = new int[201];
        int sum = 0, smallest = 100;
        for (int x : nums) {
            count[x + 100]++;
            sum += x;
            smallest = Math.min(smallest, Math.abs(x));
        }
        for (int x = -100; x < 0 && k > 0; x++) {
            int flips = Math.min(k, count[x + 100]);
            sum -= 2 * x * flips;
            k -= flips;
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
}
''',
test=r'''
class SumAfterNegationsTest {

    private final SumAfterNegations solution = new SumAfterNegations();

    @Test
    void examples() {
        assertEquals(5, solution.largestSumAfterKNegations(new int[]{4, 2, 3}, 1));
        assertEquals(6, solution.largestSumAfterKNegations(new int[]{3, -1, 0, 2}, 3));
        assertEquals(13, solution.largestSumAfterKNegations(new int[]{2, -3, -1, 5, -4}, 2));
        assertEquals(3, solution.largestSumAfterKNegations(new int[]{-2, -3, 2}, 3));
    }
}
''',
trace=r'''
function run(a, k) {
  const c = {}; a.slice().sort((x, y) => x - y).forEach(x => (c[x] = (c[x] || 0) + 1)); const K = [...new Set(a)].sort((x, y) => x - y), M = () => A.arr('value × count, in order', K.map(x => `${x} × ${c[x]}`), { noIdx: true }); let s = a.reduce((x, y) => x + y); const m = Math.min(...a.map(Math.abs)); A.step('Count the values and compute the sum.', A.arr('nums', a), M(), A.vars({ sum: s, k, 'smallest absolute value': m })); K.forEach((x, i) => { if (x >= 0 || !k) return; const f = Math.min(k, c[x]); s -= 2 * x * f; k -= f; A.step(`Flip ${f === 1 ? '' : `${f} times `}${x} to ${-x}: the sum rises by ${-2 * x * f}.`, A.arr('value × count, in order', K.map(y => `${y} × ${c[y]}`), { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ sum: s, k })); }); if (k % 2) { s -= 2 * m; A.step(`${k} flip${k > 1 ? 's' : ''} left, an odd number: the smallest value ${m} becomes negative.`, A.vars({ sum: s, k: 0 })); } else A.step(k ? `${k} flips left: an even number cancels out.` : 'No flips are left.', A.vars({ sum: s })); A.step(`Largest sum: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Two negative numbers', 'k = 2', () => run([2, -3, -1, 5, -4], 2));
A.scenario('Flips are left', 'k = 5', () => run([4, -2, 3, -5, 1], 5));
'''),

P(num=689, slug="maximum-sum-of-3-non-overlapping-subarrays", title="Maximum Sum of 3 Non-Overlapping Subarrays", diff="Hard", topic="Sliding Window", cls="ThreeSubarrays",
idea="Slide three neighbouring windows and remember the best one, best two and best three.",
vname="Three windows side by side",
variants=[dict(
name="Best window on the left and right",
idea="Fix the middle window and look up the best one on each side.",
approach=r'''
**Prefix and suffix tables.** First compute all window sums. `left[i]` is the start of the best window among `0..i`, `right[i]` the one among `i..`. For every middle start `m`, combine `left[m - k]`, `m` and `right[m + k]`. In case of ties, prefer the smaller index.

* Time: **O(n)** — four passes.
* Space: **O(n)** — sums and two tables.
''',
tc="n", sc="n",
java=r'''
public class ThreeSubarrays {

    public int[] maxSumOfThreeSubarrays(int[] nums, int k) {
        int w = nums.length - k + 1, sum = 0;
        int[] sums = new int[w], left = new int[w], right = new int[w];
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            if (i >= k) sum -= nums[i - k];
            if (i >= k - 1) sums[i - k + 1] = sum;
        }
        for (int i = 1; i < w; i++) left[i] = sums[i] > sums[left[i - 1]] ? i : left[i - 1];
        right[w - 1] = w - 1;
        for (int i = w - 2; i >= 0; i--) right[i] = sums[i] >= sums[right[i + 1]] ? i : right[i + 1];
        int[] best = null;
        int most = 0;
        for (int m = k; m + k < w; m++) {
            int l = left[m - k], r = right[m + k], total = sums[l] + sums[m] + sums[r];
            if (total <= most) continue;
            most = total;
            best = new int[]{l, m, r};
        }
        return best;
    }
}
''',
trace=r'''
function run(n, k) {
  const w = n.length - k + 1, S = [...Array(w).keys()].map(i => n.slice(i, i + k).reduce((x, y) => x + y)), L = [0], R = []; A.step(`Compute the sum of every window of length ${k}.`, A.arr('nums', n), A.arr('window sum by start', S)); for (let i = 1; i < w; i++) L[i] = S[i] > S[L[i - 1]] ? i : L[i - 1]; A.step('Best start up to each position.', A.arr('window sum by start', S), A.arr('left', L)); R[w - 1] = w - 1; for (let i = w - 2; i >= 0; i--) R[i] = S[i] >= S[R[i + 1]] ? i : R[i + 1]; A.step('Best start from each position on.', A.arr('window sum by start', S), A.arr('right', R)); let b = 0, q; for (let m = k; m + k < w; m++) { const l = L[m - k], r = R[m + k], t = S[l] + S[m] + S[r], z = t > b; if (z) { b = t; q = [l, m, r]; } A.step(`Middle ${m}: ${S[l]} + ${S[m]} + ${S[r]} = ${t}${z ? ', best so far' : ''}.`, A.arr('window sum by start', S, { hl: { [l]: 'alt', [r]: 'sel', [m]: z ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Start indices ${q.join(', ')}.`, A.arr('Result', q));
}
A.scenario('Large values in the middle', 'k = 2', () => run([1, 2, 1, 2, 6, 7, 5, 1], 2));
''',
)],
spec=r'''
Find three non-overlapping subarrays of length `k` with the largest total sum and return their start indices. For equal sums, return the lexicographically smallest answer.

**Example**
```
[1,2,1,2,6,7,5,1], k = 2   → [0,3,5]
[1,2,1,2,1,2,1,2,1], k = 2 → [0,2,4]
```

**Constraints**
* `1 <= k <= n / 3`
''',
approach=r'''
**Best so far in three stages.** Window A runs at the front, B directly behind, C behind B. At each step: update the best single window with A, the best pair with `best single + B`, and the best triple with `best pair + C`. Strict comparisons keep the earliest indices in case of ties.

* Time: **O(n)** — one pass, three window sums.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ThreeSubarrays {

    public int[] maxSumOfThreeSubarrays(int[] nums, int k) {
        int a = 0, b = 0, c = 0, one = 0, two = 0, three = 0;
        int[] first = {0}, pair = {0, k}, all = {0, k, 2 * k};
        for (int i = 0; i + 2 * k < nums.length; i++) {
            a += nums[i];
            b += nums[i + k];
            c += nums[i + 2 * k];
            if (i < k - 1) continue;
            int s = i - k + 1;
            if (a > one) {
                one = a;
                first = new int[]{s};
            }
            if (one + b > two) {
                two = one + b;
                pair = new int[]{first[0], s + k};
            }
            if (two + c > three) {
                three = two + c;
                all = new int[]{pair[0], pair[1], s + 2 * k};
            }
            a -= nums[s];
            b -= nums[s + k];
            c -= nums[s + 2 * k];
        }
        return all;
    }
}
''',
test=r'''
class ThreeSubarraysTest {

    private final ThreeSubarrays solution = new ThreeSubarrays();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 3, 5}, solution.maxSumOfThreeSubarrays(new int[]{1, 2, 1, 2, 6, 7, 5, 1}, 2));
        assertArrayEquals(new int[]{0, 2, 4}, solution.maxSumOfThreeSubarrays(new int[]{1, 2, 1, 2, 1, 2, 1, 2, 1}, 2));
        assertArrayEquals(new int[]{1, 3, 4}, solution.maxSumOfThreeSubarrays(new int[]{1, 9, 2, 8, 7}, 1));
    }
}
''',
trace=r'''
function run(n, k) {
  const S = i => n.slice(i, i + k).reduce((x, y) => x + y, 0); let o = 0, t = 0, r = 0, f = [], p = [], q = []; A.step(`Three windows of length ${k} start side by side.`, A.arr('nums', n)); for (let s = 0; s + 3 * k <= n.length; s++) { const a = S(s), b = S(s + k), c = S(s + 2 * k), u = []; if (a > o) { o = a; f = [s]; u.push('single'); } if (o + b > t) { t = o + b; p = [f[0], s + k]; u.push('pair'); } if (t + c > r) { r = t + c; q = [...p, s + 2 * k]; u.push('triple'); } const h = {}; for (let j = 0; j < k; j++) { h[s + j] = 'cur'; h[s + k + j] = 'alt'; h[s + 2 * k + j] = 'sel'; } A.step(`Sums ${a}, ${b}, ${c}. ${u.length ? `New best ${u.join(', ')}.` : 'Nothing is better.'}`, A.arr('nums', n, { hl: h }), A.vars({ 'best single': `${o} at ${f}`, 'best pair': `${t} at ${p.join(', ')}`, 'best triple': `${r} at ${q.join(', ')}` })); } A.step(`Largest sum: ${r}.`, A.arr('nums', n, { hl: Object.fromEntries(q.flatMap(s => [...Array(k).keys()].map(j => [s + j, 'ok']))) })); A.step(`Start indices ${q.join(', ')}.`, A.arr('Result', q));
}
A.scenario('Large values in the middle', 'k = 2', () => run([1, 2, 1, 2, 6, 7, 5, 1], 2));
A.scenario('Many equal sums', 'k = 2', () => run([1, 2, 1, 2, 1, 2, 1, 2, 1], 2));
'''),

P(num=2874, slug="maximum-value-of-an-ordered-triplet-ii", title="Maximum Value of an Ordered Triplet II", diff="Medium", topic="Array", cls="OrderedTripletValue",
idea="Treat each element as k, then as j, then as i, using the best values before it.",
vname="Three running maxima",
variants=[dict(
name="Maxima on both sides",
idea="For each middle element, take the largest one before and the largest one after it.",
approach=r'''
**Fix the middle.** Precompute the largest element to the right of each index, and keep the largest one on the left while going through the array.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the maxima on the right.
''',
tc="n", sc="n",
java=r'''
public class OrderedTripletValue {

    public long maximumTripletValue(int[] nums) {
        int n = nums.length;
        int[] after = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) after[i] = Math.max(after[i + 1], nums[i]);
        long best = 0;
        int before = nums[0];
        for (int j = 1; j < n - 1; j++) {
            best = Math.max(best, (long) (before - nums[j]) * after[j + 1]);
            before = Math.max(before, nums[j]);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, R = []; for (let i = n - 1; i >= 0; i--) R[i] = Math.max(R[i + 1] || 0, a[i]); A.step('Largest element from each index on.', A.arr('nums', a), A.arr('from here on', R)); let b = 0, m = a[0]; for (let j = 1; j < n - 1; j++) { const v = (m - a[j]) * R[j + 1]; b = Math.max(b, v); A.step(`Middle ${a[j]}: (${m} − ${a[j]}) × ${R[j + 1]} = ${v}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'alt', [j]: 'cur', [a.lastIndexOf(R[j + 1])]: 'ok' } }), A.arr('from here on', R, { hl: { [j + 1]: 'ok' } }), A.vars({ best: b })); m = Math.max(m, a[j]); } A.step(`Largest value: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Large first element', '[12,6,1,2,7]', () => run([12, 6, 1, 2, 7]));
''',
)],
spec=r'''
Return the largest value of `(nums[i] - nums[j]) * nums[k]` for `i < j < k`, or 0 if all are negative.

**Example**
```
[12,6,1,2,7]   → 77
[1,10,3,4,19]  → 133
[1,2,3]        → 0
```

**Constraints**
* `3 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^6`
''',
approach=r'''
**Update in reverse order.** Keep the largest element and the largest difference `nums[i] - nums[j]` so far. For each `x`: as the third element, it gives `difference · x`; as the second one, it may improve the difference; as the first one, the maximum. This order ensures that the indices are different.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class OrderedTripletValue {

    public long maximumTripletValue(int[] nums) {
        long best = 0;
        int max = 0, difference = 0;
        for (int x : nums) {
            best = Math.max(best, (long) difference * x);
            difference = Math.max(difference, max - x);
            max = Math.max(max, x);
        }
        return best;
    }
}
''',
test=r'''
class OrderedTripletValueTest {

    private final OrderedTripletValue solution = new OrderedTripletValue();

    @Test
    void examples() {
        assertEquals(77L, solution.maximumTripletValue(new int[]{12, 6, 1, 2, 7}));
        assertEquals(133L, solution.maximumTripletValue(new int[]{1, 10, 3, 4, 19}));
        assertEquals(0L, solution.maximumTripletValue(new int[]{1, 2, 3}));
        assertEquals(999999000000L, solution.maximumTripletValue(new int[]{1000000, 1, 1000000}));
    }
}
''',
trace=r'''
function run(a) {
  let b = 0, m = 0, d = 0; A.step('Keep the largest element and the largest difference so far.', A.arr('nums', a)); a.forEach((x, i) => { const v = d * x, t = `As third: ${d} × ${x} = ${v}. As second: ${m} − ${x} = ${m - x}.`; b = Math.max(b, v); d = Math.max(d, m - x); m = Math.max(m, x); A.step(i ? t : `${x} is the first element.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ 'largest element': m, 'largest difference': d, best: b })); }); A.step(`Largest value: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Large first element', '[12,6,1,2,7]', () => run([12, 6, 1, 2, 7]));
A.scenario('Large last element', '[1,10,3,4,19]', () => run([1, 10, 3, 4, 19]));
'''),

P(num=1028, slug="recover-a-tree-from-preorder-traversal", title="Recover a Tree From Preorder Traversal", diff="Hard", topic="Binary Tree DFS", cls="RecoverTree",
idea="The number of dashes says how long the path to the parent is.",
vname="Stack of the current path", helpers=["TreeNode"],
variants=[dict(
name="Recursion with a position",
idea="A call for depth d reads one node only if exactly d dashes follow.",
approach=r'''
**Let the recursion hold the path.** The call counts the dashes at the current position without moving on. If the number is not its depth, there is no such child. Otherwise it reads the value and calls itself for the left and the right child.

* Time: **O(n)** — the dashes in front of a node are counted by the calls on the way up, which adds up to the total length for typical inputs; at most O(n · h).
* Space: **O(h)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class RecoverTree {

    private String s;
    private int at;

    public TreeNode recoverFromPreorder(String traversal) {
        s = traversal;
        at = 0;
        return read(0);
    }

    private TreeNode read(int depth) {
        int dashes = 0;
        while (at + dashes < s.length() && s.charAt(at + dashes) == '-') dashes++;
        if (dashes != depth || at == s.length()) return null;
        at += dashes;
        int value = 0;
        while (at < s.length() && s.charAt(at) != '-') value = 10 * value + s.charAt(at++) - '0';
        TreeNode node = new TreeNode(value);
        node.left = read(depth + 1);
        node.right = read(depth + 1);
        return node;
    }
}
''',
trace=r'''
function run(t) {
  let i = 0, r = null; A.step('A call for depth d expects exactly d dashes.', A.chars('traversal', t)); (function f(d, q, side) { let k = 0; while (t[i + k] === '-') k++; if (k !== d || i === t.length) { A.step(`Depth ${d}: ${i === t.length ? 'the text is finished' : `${k} dash${k === 1 ? '' : 'es'} follow`}, so ${q.val} has no ${side} child.`, A.chars('traversal', t, { hl: { [i]: 'bad' } }), A.tree('tree', r, { hl: { [q.id]: 'cur' } })); return; } const a = i; i += k; let v = ''; while (/\d/.test(t[i] || '')) v += t[i++]; const n = A.node(+v); if (q) q[side] = n; else r = n; A.step(`Depth ${d}: read ${v}${q ? `, the ${side} child of ${q.val}` : ', the root'}.`, A.chars('traversal', t, { range: [a, i - 1] }), A.tree('tree', r, { hl: { [n.id]: 'ok' } })); f(d + 1, n, 'left'); f(d + 1, n, 'right'); })(0, null, ''); A.step('The tree is complete.', A.tree('Result', r));
}
A.scenario('Single children', '"1-2--3---4-5--6"', () => run('1-2--3---4-5--6'));
''',
)],
spec=r'''
The string lists the nodes of a binary tree in preorder; each value has as many dashes in front of it as its depth. A single child is always a left child. Return the tree.

**Example**
```
"1-2--3--4-5--6--7"    → [1,2,5,3,4,6,7]
"1-2--3---4-5--6---7"  → [1,2,5,3,null,6,null,4,null,7]
```

**Constraints**
* `1 <= nodes <= 1000`
''',
approach=r'''
**Path as a stack.** For each node, read the dashes and the number. Pop the stack until its size equals the depth; then the top is the parent. The node becomes its left child, or the right one if the left place is taken.

* Time: **O(n)** — each character is read once; each node is pushed and popped at most once.
* Space: **O(h)** — the path, up to the height.
''',
tc="n", sc="n",
java=r'''
public class RecoverTree {

    public TreeNode recoverFromPreorder(String traversal) {
        Deque<TreeNode> path = new ArrayDeque<>();
        for (int i = 0; i < traversal.length(); ) {
            int depth = 0, value = 0;
            for (; traversal.charAt(i) == '-'; i++) depth++;
            for (; i < traversal.length() && traversal.charAt(i) != '-'; i++) value = 10 * value + traversal.charAt(i) - '0';
            TreeNode node = new TreeNode(value);
            while (path.size() > depth) path.pop();
            if (depth > 0) {
                TreeNode parent = path.peek();
                if (parent.left == null) parent.left = node;
                else parent.right = node;
            }
            path.push(node);
        }
        return path.peekLast();
    }
}
''',
test=r'''
class RecoverTreeTest {

    private final RecoverTree solution = new RecoverTree();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(1, 2, 5, 3, 4, 6, 7)), TreeNode.toList(solution.recoverFromPreorder("1-2--3--4-5--6--7")));
        assertEquals(TreeNode.toList(TreeNode.of(1, 2, 5, 3, null, 6, null, 4, null, 7)), TreeNode.toList(solution.recoverFromPreorder("1-2--3---4-5--6---7")));
        assertEquals(TreeNode.toList(TreeNode.of(1, 401, null, 349, 88, 90)), TreeNode.toList(solution.recoverFromPreorder("1-401--349---90--88")));
        assertEquals(TreeNode.toList(TreeNode.of(9)), TreeNode.toList(solution.recoverFromPreorder("9")));
    }
}
''',
trace=r'''
function run(t) {
  const T = [...t.matchAll(/(-*)(\d+)/g)], p = []; let r = null; A.step('Read dashes and numbers. The dashes give the depth.', A.chars('traversal', t)); for (const m of T) { const d = m[1].length, n = A.node(+m[2]), k = p.length; while (p.length > d) p.pop(); let s = 'the root'; if (d) { const q = p.at(-1); if (!q.left) { q.left = n; s = `left child of ${q.val}`; } else { q.right = n; s = `right child of ${q.val}`; } } else r = n; const o = k - p.length; p.push(n); A.step(`${n.val} has depth ${d}: ${o ? `go up ${o} level${o > 1 ? 's' : ''}; it is` : 'it is'} the ${s.replace('the ', '')}.`, A.chars('traversal', t, { range: [m.index, m.index + m[0].length - 1] }), A.tree('tree', r, { hl: { ...Object.fromEntries(p.map(x => [x.id, 'sel'])), [n.id]: 'cur' } }), A.stack('path', p.map(x => x.val))); } A.step('The tree is complete.', A.tree('Result', r));
}
A.scenario('Full tree', '"1-2--3--4-5--6--7"', () => run('1-2--3--4-5--6--7'));
A.scenario('Single children', '"1-2--3---4-5--6---7"', () => run('1-2--3---4-5--6---7'));
'''),

P(num=462, slug="minimum-moves-to-equal-array-elements-ii", title="Minimum Moves to Equal Array Elements II", diff="Medium", topic="Sorting", cls="EqualElementsBySteps",
idea="The best common value is the median, which can be found without sorting everything.",
vname="Quickselect the median",
variants=[dict(
name="Sort and pair the ends",
idea="In sorted order, the smallest and the largest number have to meet somewhere between them.",
approach=r'''
**No median needed.** Bringing the outer pair together costs their difference, wherever they meet in between. The same holds for the next pair, and all can meet in the middle.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class EqualElementsBySteps {

    public int minMoves2(int[] nums) {
        Arrays.sort(nums);
        int moves = 0;
        for (int l = 0, r = nums.length - 1; l < r; l++, r--) moves += nums[r] - nums[l];
        return moves;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let s = 0; A.step('Sort the numbers.', A.arr('nums', a)); for (let l = 0, r = a.length - 1; l < r; l++, r--) { s += a[r] - a[l]; A.step(`${a[l]} and ${a[r]} meet after ${a[r] - a[l]} moves in total.`, A.arr('nums', a, { hl: { [l]: 'cur', [r]: 'cur' } }), A.vars({ moves: s })); } A.step('All pairs can meet at the median.', A.arr('nums', a, { hl: { [a.length >> 1]: 'ok' } })); A.step(`${s} moves.`, A.text('Result', s, 'ok'));
}
A.scenario('Five numbers', '[1,0,0,8,6]', () => run([1, 0, 0, 8, 6]));
''',
)],
spec=r'''
One move adds or subtracts 1 from an element. Return the fewest moves that make all elements equal.

**Example**
```
[1,2,3]    → 2
[1,10,2,9] → 16
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`
''',
approach=r'''
**Why the median.** Moving the target by 1 changes the distance to every number by 1. As long as more numbers lie on one side, it pays to move there. Quickselect partitions the array around a pivot (into smaller, equal, larger) and continues only on the side with the middle position.

* Time: **O(n)** — expected, with a random pivot.
* Space: **O(1)** — in place.
''',
tc="n", sc="1",
java=r'''
public class EqualElementsBySteps {

    public int minMoves2(int[] nums) {
        int middle = nums.length / 2, lo = 0, hi = nums.length - 1;
        Random random = new Random(1);
        while (lo < hi) {
            int pivot = nums[lo + random.nextInt(hi - lo + 1)], less = lo, more = hi;
            for (int i = lo; i <= more; ) {
                if (nums[i] < pivot) swap(nums, i++, less++);
                else if (nums[i] > pivot) swap(nums, i, more--);
                else i++;
            }
            if (middle < less) hi = less - 1;
            else if (middle > more) lo = more + 1;
            else break;
        }
        int median = nums[middle];
        long moves = 0;
        for (int x : nums) moves += Math.abs((long) x - median);
        return (int) moves;
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
''',
test=r'''
class EqualElementsByStepsTest {

    private final EqualElementsBySteps solution = new EqualElementsBySteps();

    @Test
    void examples() {
        assertEquals(2, solution.minMoves2(new int[]{1, 2, 3}));
        assertEquals(16, solution.minMoves2(new int[]{1, 10, 2, 9}));
        assertEquals(0, solution.minMoves2(new int[]{5}));
        assertEquals(14, solution.minMoves2(new int[]{1, 0, 0, 8, 6}));
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const m = a.length >> 1; let l = 0, h = a.length - 1; A.step(`The element at index ${m} of the sorted order is wanted.`, A.arr('nums', a, { hl: { [m]: 'alt' } })); while (l < h) { const p = a[(l + h) >> 1], x = a.slice(l, h + 1), s = x.filter(y => y < p), e = x.filter(y => y === p), g = x.filter(y => y > p); a.splice(l, x.length, ...s, ...e, ...g); const u = l + s.length, v = u + e.length - 1; A.step(`Pivot ${p}: smaller numbers to the left, larger ones to the right.`, A.arr('nums', a, { range: [l, h], hl: Object.fromEntries(e.map((_, i) => [u + i, 'ok'])) })); if (m < u) h = u - 1; else if (m > v) l = v + 1; else break; A.step(`Index ${m} is in the ${m < u ? 'left' : 'right'} part: go on there.`, A.arr('nums', a, { range: [l, h], hl: { [m]: 'alt' } })); } const t = a[m], d = a.map(x => Math.abs(x - t)); A.step(`The median is ${t}.`, A.arr('nums', a, { hl: { [m]: 'ok' } }), A.arr('distance', d)); const r = d.reduce((x, y) => x + y); A.step(`${d.join(' + ')} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five numbers', '[1,0,0,8,6]', () => run([1, 0, 0, 8, 6]));
A.scenario('Even number of elements', '[1,10,2,9]', () => run([1, 10, 2, 9]));
'''),

P(num=1122, slug="relative-sort-array", title="Relative Sort Array", diff="Easy", topic="Sorting", cls="RelativeSortArray",
idea="Count the values, write them in the order of arr2, and then the rest in increasing order.",
vname="Counting sort",
variants=[dict(
name="Sort with a rank map",
idea="Compare by the position in arr2 first, then by value.",
approach=r'''
**Comparator.** The map stores the position of every value of `arr2`; all others get the same rank behind them, so that the value decides. Works for any range of values.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — map and boxed copy.
''',
tc="nlogn", sc="n",
java=r'''
public class RelativeSortArray {

    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        MyHashMap<Integer, Integer> rank = new MyHashMap<>();
        for (int i = 0; i < arr2.length; i++) rank.put(arr2[i], i);
        List<Integer> list = new ArrayList<>();
        for (int x : arr1) list.add(x);
        list.sort((a, b) -> {
            int p = rank.getOrDefault(a, arr2.length), q = rank.getOrDefault(b, arr2.length);
            return p != q ? p - q : a - b;
        });
        int[] out = new int[arr1.length];
        for (int i = 0; i < out.length; i++) out[i] = list.get(i);
        return out;
    }
}
''',
trace=r'''
function run(a, b) {
  const R = x => (b.includes(x) ? b.indexOf(x) : b.length), s = a.slice(); A.step('The rank is the position in arr2; unknown values rank last.', A.arr('arr1', a), A.arr('arr2', b), A.arr('rank', a.map(R))); const c = (x, y) => R(x) - R(y) || x - y; for (let i = 1; i < s.length; i++) { const x = s[i]; let j = i; while (j && c(x, s[j - 1]) < 0) { s[j] = s[j - 1]; j--; } s[j] = x; A.step(`Insert ${x} with rank ${R(x)}.`, A.arr('sorted part', s, { range: [0, i], hl: { [j]: 'ok' } }), A.arr('rank', s.map(R), { range: [0, i], hl: { [j]: 'ok' } })); } A.step('Sorted by rank, then by value.', A.arr('Result', s));
}
A.scenario('No repetitions', '6 numbers', () => run([28, 6, 22, 8, 44, 17], [22, 28, 8, 6]));
''',
)],
spec=r'''
Sort `arr1` so that its elements follow the order of `arr2` (different values, all contained in `arr1`); the others come at the end in ascending order.

**Example**
```
[2,3,1,3,2,4,6,7,9,2,19], [2,1,4,3,9,6] → [2,2,2,1,4,3,3,9,6,7,19]
[28,6,22,8,44,17], [22,28,8,6]          → [22,28,8,6,17,44]
```

**Constraints**
* up to `1000` elements, values from 0 to 1000
''',
approach=r'''
**Buckets for 0 to 1000.** After counting, take the values of `arr2` in order and write all copies. What is left in the counters is written from small to large.

* Time: **O(n + V)** — `V = 1000`, the largest value.
* Space: **O(V)** — the counters, a fixed size.
''',
tc="n", sc="1",
java=r'''
public class RelativeSortArray {

    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        int[] count = new int[1001], out = new int[arr1.length];
        for (int x : arr1) count[x]++;
        int at = 0;
        for (int x : arr2) for (; count[x] > 0; count[x]--) out[at++] = x;
        for (int x = 0; x <= 1000; x++) for (; count[x] > 0; count[x]--) out[at++] = x;
        return out;
    }
}
''',
test=r'''
class RelativeSortArrayTest {

    private final RelativeSortArray solution = new RelativeSortArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19}, solution.relativeSortArray(new int[]{2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19}, new int[]{2, 1, 4, 3, 9, 6}));
        assertArrayEquals(new int[]{22, 28, 8, 6, 17, 44}, solution.relativeSortArray(new int[]{28, 6, 22, 8, 44, 17}, new int[]{22, 28, 8, 6}));
        assertArrayEquals(new int[]{5, 1, 3}, solution.relativeSortArray(new int[]{3, 1, 5}, new int[]{5}));
    }
}
''',
trace=r'''
function run(a, b) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); const o = []; A.step('Count the values of arr1.', A.arr('arr1', a), A.arr('arr2', b), A.map('count', c)); b.forEach((x, i) => { const n = c[x]; for (let k = 0; k < n; k++) o.push(x); delete c[x]; A.step(`Write ${n === 1 ? '' : `${n} times `}${x}.`, A.arr('arr2', b, { hl: { [i]: 'cur' } }), A.map('count', c), A.arr('result', o, { hl: Object.fromEntries([...Array(n).keys()].map(k => [o.length - 1 - k, 'ok'])) })); }); const r = Object.keys(c).map(Number); r.forEach(x => { for (let k = 0; k < c[x]; k++) o.push(x); }); A.step(r.length ? `The rest in ascending order: ${r.join(', ')}.` : 'Nothing is left.', A.arr('Result', o));
}
A.scenario('Two values not in arr2', '11 numbers', () => run([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]));
A.scenario('No repetitions', '6 numbers', () => run([28, 6, 22, 8, 44, 17], [22, 28, 8, 6]));
'''),

P(num=474, slug="ones-and-zeroes", title="Ones and Zeroes", diff="Medium", topic="Multidimensional DP", cls="OnesAndZeroes",
idea="Each string is an item with two weights; go through the table backwards so that it is used only once.",
vname="Knapsack with two limits",
variants=[dict(
name="Memoized choice",
idea="Take or skip each string and store the results.",
approach=r'''
**Top down.** The state is the next string and the remaining zeros and ones. Only the states that can really occur are computed, but the memory grows with the number of strings.

* Time: **O(s · m · n)** — each state once.
* Space: **O(s · m · n)** — the stored states.
''',
tc="n3", sc="n3",
java=r'''
public class OnesAndZeroes {

    private int[][] weight;
    private Integer[][][] memo;

    public int findMaxForm(String[] strs, int m, int n) {
        weight = new int[strs.length][2];
        for (int i = 0; i < strs.length; i++) for (char c : strs[i].toCharArray()) weight[i][c - '0']++;
        memo = new Integer[strs.length][m + 1][n + 1];
        return best(0, m, n);
    }

    private int best(int i, int zeros, int ones) {
        if (i == weight.length) return 0;
        if (memo[i][zeros][ones] != null) return memo[i][zeros][ones];
        int result = best(i + 1, zeros, ones);
        if (weight[i][0] <= zeros && weight[i][1] <= ones)
            result = Math.max(result, 1 + best(i + 1, zeros - weight[i][0], ones - weight[i][1]));
        return memo[i][zeros][ones] = result;
    }
}
''',
trace=r'''
function run(S, m, n) {
  const W = S.map(s => [[...s].filter(c => c === '0').length, [...s].filter(c => c === '1').length]), M = {}; A.step('Decide for every string: take it or skip it.', A.arr('strs', S, { noIdx: true }), A.vars({ zeros: m, ones: n })); const f = (i, z, o) => { if (i === S.length) return 0; const k = `${i}: ${z}, ${o}`; if (M[k] !== undefined) return M[k]; let r = f(i + 1, z, o), t = 'skip'; if (W[i][0] <= z && W[i][1] <= o) { const x = 1 + f(i + 1, z - W[i][0], o - W[i][1]); if (x > r) { r = x; t = 'take'; } } else t = 'too large, skip'; M[k] = r; A.step(`"${S[i]}" with ${z} zeros and ${o} ones left: ${t}, best ${r}.`, A.arr('strs', S, { noIdx: true, hl: { [i]: t === 'take' ? 'ok' : 'cur' } }), A.vars({ 'zeros left': z, 'ones left': o, 'stored states': Object.keys(M).length })); return r; }; const r = f(0, m, n); A.step(`Result ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five strings', 'm = 5, n = 3', () => run(['10', '0001', '111001', '1', '0'], 5, 3));
''',
)],
spec=r'''
Return the size of the largest subset of the binary strings `strs` that has at most `m` zeros and `n` ones in total.

**Example**
```
["10","0001","111001","1","0"], m = 5, n = 3 → 4
["10","0","1"], m = 1, n = 1                 → 2
```

**Constraints**
* up to `600` strings with up to `100` characters, `1 <= m, n <= 100`
''',
approach=r'''
**0/1 knapsack.** `best[i][j]` is the largest number of strings with at most `i` zeros and `j` ones. For a string with `z` zeros and `o` ones, compare with `best[i - z][j - o] + 1`. Going from large to small indices makes sure that the entries used do not contain this string yet.

* Time: **O(s · m · n)** — a pass over the table for each of the `s` strings.
* Space: **O(m · n)** — one table.
''',
tc="n3", sc="n2",
java=r'''
public class OnesAndZeroes {

    public int findMaxForm(String[] strs, int m, int n) {
        int[][] best = new int[m + 1][n + 1];
        for (String s : strs) {
            int zeros = 0;
            for (char c : s.toCharArray()) if (c == '0') zeros++;
            int ones = s.length() - zeros;
            for (int i = m; i >= zeros; i--)
                for (int j = n; j >= ones; j--) best[i][j] = Math.max(best[i][j], best[i - zeros][j - ones] + 1);
        }
        return best[m][n];
    }
}
''',
test=r'''
class OnesAndZeroesTest {

    private final OnesAndZeroes solution = new OnesAndZeroes();

    @Test
    void examples() {
        assertEquals(4, solution.findMaxForm(new String[]{"10","0001","111001","1","0"}, 5, 3));
        assertEquals(2, solution.findMaxForm(new String[]{"10","0","1"}, 1, 1));
        assertEquals(0, solution.findMaxForm(new String[]{"000"}, 1, 1));
    }
}
''',
trace=r'''
function run(S, m, n) {
  const b = [...Array(m + 1)].map(() => new Array(n + 1).fill(0)); A.step('Row: allowed zeros. Column: allowed ones.', A.arr('strs', S, { noIdx: true }), A.grid('best', b)); S.forEach((s, k) => { const z = [...s].filter(c => c === '0').length, o = s.length - z, h = {}; for (let i = m; i >= z; i--) for (let j = n; j >= o; j--) if (b[i - z][j - o] + 1 > b[i][j]) { b[i][j] = b[i - z][j - o] + 1; h[`${i},${j}`] = 'ok'; } A.step(`"${s}" has ${z} zero${z === 1 ? '' : 's'} and ${o} one${o === 1 ? '' : 's'}: ${Object.keys(h).length} entries improve.`, A.arr('strs', S, { noIdx: true, hl: { [k]: 'cur' } }), A.grid('best', b, { hl: h })); }); A.step(`With ${m} zeros and ${n} ones: ${b[m][n]} strings.`, A.grid('best', b, { hl: { [`${m},${n}`]: 'ok' } })); A.step(`Result ${b[m][n]}.`, A.text('Result', b[m][n], 'ok'));
}
A.scenario('Five strings', 'm = 5, n = 3', () => run(['10', '0001', '111001', '1', '0'], 5, 3));
A.scenario('Small limits', 'm = 1, n = 1', () => run(['10', '0', '1'], 1, 1));
'''),

P(num=3010, slug="divide-an-array-into-subarrays-with-minimum-cost-i", title="Divide an Array Into Subarrays With Minimum Cost I", diff="Easy", topic="Array", cls="ThreePartsMinimumCost",
idea="The first element is fixed; the other two parts can begin anywhere after it.",
vname="Two smallest after the first",
variants=[dict(
name="Try all divisions",
idea="Choose the start of the second and third part with two loops.",
approach=r'''
**Brute force.** Fast enough for 50 elements.

* Time: **O(n²)** — all pairs of starts.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ThreePartsMinimumCost {

    public int minimumCost(int[] nums) {
        int best = Integer.MAX_VALUE;
        for (int i = 1; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) best = Math.min(best, nums[0] + nums[i] + nums[j]);
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = Infinity; A.step('Try all starts for the second and third part.', A.arr('nums', a, { hl: { 0: 'ok' } })); for (let i = 1; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const s = a[0] + a[i] + a[j]; b = Math.min(b, s); A.step(`Parts start with ${a[0]}, ${a[i]}, ${a[j]}: cost ${s}.`, A.arr('nums', a, { hl: { 0: 'sel', [i]: 'cur', [j]: 'alt' } }), A.vars({ best: b })); } A.step(`Smallest cost: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Small numbers at the end', '[10,3,1,1]', () => run([10, 3, 1, 1]));
''',
)],
spec=r'''
Divide `nums` into three consecutive non-empty parts. The cost of a part is its first element. Return the smallest total cost.

**Example**
```
[1,2,3,12] → 6
[5,4,3]    → 12
[10,3,1,1] → 12
```

**Constraints**
* `3 <= n <= 50`, `1 <= nums[i] <= 50`
''',
approach=r'''
**Choose two starts.** Any two different positions after index 0 can be the starts of the second and third part. So add the two smallest of these elements.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ThreePartsMinimumCost {

    public int minimumCost(int[] nums) {
        int first = Integer.MAX_VALUE, second = Integer.MAX_VALUE;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] < first) {
                second = first;
                first = nums[i];
            } else second = Math.min(second, nums[i]);
        }
        return nums[0] + first + second;
    }
}
''',
test=r'''
class ThreePartsMinimumCostTest {

    private final ThreePartsMinimumCost solution = new ThreePartsMinimumCost();

    @Test
    void examples() {
        assertEquals(6, solution.minimumCost(new int[]{1, 2, 3, 12}));
        assertEquals(12, solution.minimumCost(new int[]{5, 4, 3}));
        assertEquals(12, solution.minimumCost(new int[]{10, 3, 1, 1}));
    }
}
''',
trace=r'''
function run(a) {
  let p = Infinity, q = Infinity; const S = x => (x === Infinity ? '–' : x); A.step(`The first part starts with ${a[0]} in any case.`, A.arr('nums', a, { hl: { 0: 'ok' } })); for (let i = 1; i < a.length; i++) { const x = a[i]; let t; if (x < p) { q = p; p = x; t = 'the new smallest'; } else if (x < q) { q = x; t = 'the new second smallest'; } else t = 'not needed'; A.step(`${x} is ${t}.`, A.arr('nums', a, { hl: { 0: 'ok', [i]: t === 'not needed' ? 'bad' : 'cur' } }), A.vars({ smallest: S(p), second: S(q) })); } A.step(`${a[0]} + ${p} + ${q} = ${a[0] + p + q}.`, A.text('Result', a[0] + p + q, 'ok'));
}
A.scenario('Small numbers at the end', '[10,3,1,1]', () => run([10, 3, 1, 1]));
A.scenario('Six numbers', '[4,9,2,7,3,5]', () => run([4, 9, 2, 7, 3, 5]));
'''),

P(num=867, slug="transpose-matrix", title="Transpose Matrix", diff="Easy", topic="Matrix", cls="TransposeMatrix",
idea="The element at row r and column c moves to row c and column r.",
vname="Swap row and column",
variants=[dict(
name="Block by block",
idea="Copy small squares so that both matrices stay in the processor cache.",
approach=r'''
**Same work, better order.** Writing column by column jumps through the memory of a large result. Working in blocks of 32 × 32 touches only a few rows at a time, which is faster for big matrices.

* Time: **O(m · n)** — each element once.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class TransposeMatrix {

    public int[][] transpose(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, block = 32;
        int[][] out = new int[n][m];
        for (int top = 0; top < m; top += block)
            for (int left = 0; left < n; left += block)
                for (int r = top; r < Math.min(m, top + block); r++)
                    for (int c = left; c < Math.min(n, left + block); c++) out[c][r] = matrix[r][c];
        return out;
    }
}
''',
trace=r'''
function run(M, b) {
  const m = M.length, n = M[0].length, o = [...Array(n)].map(() => new Array(m).fill('')); A.step(`Copy blocks of ${b} × ${b} (32 × 32 in the program).`, A.grid('matrix', M), A.grid('result', o)); for (let t = 0; t < m; t += b) for (let l = 0; l < n; l += b) { const h = {}, g = {}; for (let r = t; r < Math.min(m, t + b); r++) for (let c = l; c < Math.min(n, l + b); c++) { o[c][r] = M[r][c]; h[`${r},${c}`] = 'cur'; g[`${c},${r}`] = 'ok'; } A.step(`Block at (${t}, ${l}) goes to (${l}, ${t}).`, A.grid('matrix', M, { hl: h }), A.grid('result', o, { hl: g })); } A.step('Rows have become columns.', A.grid('Result', o));
}
A.scenario('Six blocks', '4 × 6', () => run([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12], [13, 14, 15, 16, 17, 18], [19, 20, 21, 22, 23, 24]], 2));
''',
)],
spec=r'''
Return the transpose of `matrix`: rows become columns.

**Example**
```
[[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]]
```

**Constraints**
* `1 <= m * n <= 10^5`
''',
approach=r'''
**New matrix.** The result has `n` rows and `m` columns. Copy each element to its mirrored place.

* Time: **O(m · n)** — each element once.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class TransposeMatrix {

    public int[][] transpose(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[][] out = new int[n][m];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) out[c][r] = matrix[r][c];
        return out;
    }
}
''',
test=r'''
class TransposeMatrixTest {

    private final TransposeMatrix solution = new TransposeMatrix();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{1, 4, 7}, {2, 5, 8}, {3, 6, 9}}, solution.transpose(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
        assertArrayEquals(new int[][]{{1, 4}, {2, 5}, {3, 6}}, solution.transpose(new int[][]{{1, 2, 3}, {4, 5, 6}}));
        assertArrayEquals(new int[][]{{7}}, solution.transpose(new int[][]{{7}}));
    }
}
''',
trace=r'''
function run(M) {
  const m = M.length, n = M[0].length, o = [...Array(n)].map(() => new Array(m).fill('')); A.step(`${m} × ${n} becomes ${n} × ${m}.`, A.grid('matrix', M), A.grid('result', o)); M.forEach((r, i) => r.forEach((x, j) => { o[j][i] = x; A.step(`${x}: from (${i}, ${j}) to (${j}, ${i}).`, A.grid('matrix', M, { hl: { [`${i},${j}`]: 'cur' } }), A.grid('result', o, { hl: { [`${j},${i}`]: 'ok' } })); })); A.step('Rows have become columns.', A.grid('Result', o));
}
A.scenario('Two rows', '2 × 3', () => run([[1, 2, 3], [4, 5, 6]]));
A.scenario('Square', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
'''),

P(num=164, slug="maximum-gap", title="Maximum Gap", diff="Medium", topic="Sorting", cls="MaximumGap",
idea="With buckets of the average gap size, the largest gap never lies inside a bucket.",
vname="Buckets smaller than the gap",
variants=[dict(
name="Sort with the library",
idea="Sort a copy and compare neighbours.",
approach=r'''
**Simplest version.** Slightly more than linear time, but only a few lines.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
''',
tc="nlogn", sc="n",
java=r'''
public class MaximumGap {

    public int maximumGap(int[] nums) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int gap = 0;
        for (int i = 1; i < a.length; i++) gap = Math.max(gap, a[i] - a[i - 1]);
        return gap;
    }
}
''',
trace=r'''
function run(a) {
  const x = a.slice().sort((p, q) => p - q); let g = 0; A.step('Sort a copy.', A.arr('nums', a), A.arr('sorted', x)); for (let i = 1; i < x.length; i++) { const d = x[i] - x[i - 1], w = d > g; g = Math.max(g, d); A.step(`${x[i]} − ${x[i - 1]} = ${d}.`, A.arr('sorted', x, { hl: { [i - 1]: w ? 'ok' : 'cur', [i]: w ? 'ok' : 'cur' } }), A.vars({ 'largest gap': g })); } A.step(`Largest gap: ${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Two digits', '6 numbers', () => run([15, 1, 24, 3, 6, 2]));
''',
), dict(
name="Radix sort",
idea="Sort digit by digit in linear time and compare neighbours.",
approach=r'''
**Two passes of 16 bits.** Counting sort by the lower half of the bits, then by the upper half; since it is stable, the array is sorted afterwards. Numbers up to 10^9 fit into 30 bits.

* Time: **O(n)** — two passes with 65536 counters.
* Space: **O(n)** — the second array and the counters.
''',
tc="n", sc="n",
java=r'''
public class MaximumGap {

    public int maximumGap(int[] nums) {
        int[] a = nums.clone();
        for (int shift = 0; shift < 32; shift += 16) {
            int[] start = new int[(1 << 16) + 1], out = new int[a.length];
            for (int x : a) start[(x >> shift & 0xFFFF) + 1]++;
            for (int i = 1; i < start.length; i++) start[i] += start[i - 1];
            for (int x : a) out[start[x >> shift & 0xFFFF]++] = x;
            a = out;
        }
        int gap = 0;
        for (int i = 1; i < a.length; i++) gap = Math.max(gap, a[i] - a[i - 1]);
        return gap;
    }
}
''',
trace=r'''
function run(a) {
  let x = a.slice(); const D = String(Math.max(...a)).length; A.step('Sort by one digit after another, starting with the last one. (The program uses 16 bits at a time.)', A.arr('nums', x)); for (let d = 0; d < D; d++) { const q = v => Math.floor(v / 10 ** d) % 10, B = [...Array(10)].map(() => []); x.forEach(v => B[q(v)].push(v)); A.step(`Distribute by the ${['ones', 'tens', 'hundreds'][d]} digit.`, A.arr('nums', x), A.arr('digit 0 to 9', B.map(b => b.join(', ')))); x = B.flat(); A.step('Collect them in order.', A.arr('nums', x)); } let g = 0, at = 1; for (let i = 1; i < x.length; i++) if (x[i] - x[i - 1] > g) { g = x[i] - x[i - 1]; at = i; } A.step(`Sorted. The largest gap is between ${x[at - 1]} and ${x[at]}.`, A.arr('nums', x, { hl: { [at - 1]: 'ok', [at]: 'ok' } })); A.step(`Largest gap: ${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Two digits', '6 numbers', () => run([15, 1, 24, 3, 6, 2]));
''',
)],
spec=r'''
Return the largest difference between two neighbours in the sorted order of `nums`, or 0 for fewer than two elements. Linear time and space are required.

**Example**
```
[3,6,9,1] → 3
[10]      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^9`
''',
approach=r'''
**Pigeonhole.** `n` numbers between `min` and `max` have a largest gap of at least `(max - min) / (n - 1)`. Choose this (rounded down, at least 1) as the bucket width. Numbers in the same bucket are closer than that or equal to at most width - 1 apart, so only gaps between buckets matter: store the minimum and maximum of each and compare the maximum of one with the minimum of the next non-empty one.

* Time: **O(n)** — one pass over the numbers, one over at most about 2n buckets.
* Space: **O(n)** — two values per bucket.
''',
tc="n", sc="n",
java=r'''
public class MaximumGap {

    public int maximumGap(int[] nums) {
        int min = Integer.MAX_VALUE, max = 0;
        for (int x : nums) {
            min = Math.min(min, x);
            max = Math.max(max, x);
        }
        if (min == max) return 0;
        int width = Math.max(1, (max - min) / (nums.length - 1)), buckets = (max - min) / width + 1;
        int[] low = new int[buckets], high = new int[buckets];
        Arrays.fill(low, -1);
        for (int x : nums) {
            int b = (x - min) / width;
            low[b] = low[b] < 0 ? x : Math.min(low[b], x);
            high[b] = Math.max(high[b], x);
        }
        int gap = 0, last = min;
        for (int b = 0; b < buckets; b++) {
            if (low[b] < 0) continue;
            gap = Math.max(gap, low[b] - last);
            last = high[b];
        }
        return gap;
    }
}
''',
test=r'''
class MaximumGapTest {

    private final MaximumGap solution = new MaximumGap();

    @Test
    void examples() {
        assertEquals(3, solution.maximumGap(new int[]{3, 6, 9, 1}));
        assertEquals(0, solution.maximumGap(new int[]{10}));
        assertEquals(0, solution.maximumGap(new int[]{5, 5, 5}));
        assertEquals(999999999, solution.maximumGap(new int[]{1, 1000000000}));
        assertEquals(9, solution.maximumGap(new int[]{15, 1, 24, 3, 6, 2}));
    }
}
''',
trace=r'''
function run(a) {
  const mn = Math.min(...a), mx = Math.max(...a), w = Math.max(1, Math.floor((mx - mn) / (a.length - 1))), k = Math.floor((mx - mn) / w) + 1, B = [...Array(k)].map(() => []); const T = B.map((_, i) => `${mn + i * w}–${mn + i * w + w - 1}`), V = h => [A.arr('bucket range', T, { noIdx: true, hl: h }), A.arr('min … max', B.map(b => (b.length ? `${Math.min(...b)} … ${Math.max(...b)}` : '')), { noIdx: true, hl: h })]; A.step(`From ${mn} to ${mx}: the largest gap is at least ${w}. Use buckets of this width.`, A.arr('nums', a), V({})); a.forEach((x, i) => { const b = Math.floor((x - mn) / w); B[b].push(x); A.step(`${x} goes to bucket ${T[b]}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), V({ [b]: 'ok' })); }); let g = 0, l = 0; for (let i = 1; i < k; i++) { if (!B[i].length) continue; const p = Math.max(...B[l]), q = Math.min(...B[i]); g = Math.max(g, q - p); A.step(`Gap from ${p} to ${q}: ${q - p}.`, V({ [l]: 'alt', [i]: 'cur' }), A.vars({ 'largest gap': g })); l = i; } A.step(`Largest gap: ${g}.`, A.text('Result', g, 'ok'));
}
A.scenario('Four numbers', '[3,6,9,1]', () => run([3, 6, 9, 1]));
A.scenario('Empty buckets', '6 numbers', () => run([15, 1, 24, 3, 6, 2]));
'''),
]
