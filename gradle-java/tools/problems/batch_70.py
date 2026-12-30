PROBLEMS = [
P(num=826, slug="most-profit-assigning-work", title="Most Profit Assigning Work", diff="Medium", topic="Greedy", cls="MostProfitAssignment",
idea="A table tells for every ability the most profitable job that is not too difficult.",
vname="Best profit for each ability",
variants=[dict(
name="Sort jobs and workers",
idea="Go through the workers by rising ability and add the jobs they can do.",
approach=r'''
**Two pointers.** For a stronger worker, all jobs of the weaker ones stay possible. The job pointer only moves forward and keeps the best profit so far.

* Time: **O(n log n + m log m)** — sorting.
* Space: **O(n + m)** — sorted copies.
''',
tc="nlogn", sc="n",
java=r'''
public class MostProfitAssignment {

    public int maxProfitAssignment(int[] difficulty, int[] profit, int[] worker) {
        int n = profit.length, total = 0, best = 0, next = 0;
        int[][] jobs = new int[n][];
        for (int i = 0; i < n; i++) jobs[i] = new int[]{difficulty[i], profit[i]};
        Arrays.sort(jobs, Comparator.comparingInt(j -> j[0]));
        int[] abilities = worker.clone();
        Arrays.sort(abilities);
        for (int w : abilities) {
            while (next < n && jobs[next][0] <= w) best = Math.max(best, jobs[next++][1]);
            total += best;
        }
        return total;
    }
}
''',
trace=r'''
function run(D, P, W) {
  const J = D.map((d, i) => [d, P[i]]).sort((a, b) => a[0] - b[0]), w = W.slice().sort((a, b) => a - b), L = J.map(j => j.join(' → ')); let k = 0, b = 0, t = 0; A.step('Sort the jobs (difficulty → profit) and the workers.', A.arr('jobs', L, { noIdx: true }), A.arr('worker', w)); w.forEach((x, i) => { const o = k; while (k < J.length && J[k][0] <= x) b = Math.max(b, J[k++][1]); t += b; A.step(`Ability ${x}: ${k - o ? `${k - o} more job${k - o > 1 ? 's' : ''}` : 'no more jobs'}, best profit ${b}.`, A.arr('jobs', L, { noIdx: true, hl: Object.fromEntries([...Array(k).keys()].map(j => [j, J[j][1] === b ? 'ok' : 'sel'])) }), A.arr('worker', w, { hl: { [i]: 'cur' } }), A.vars({ total: t })); }); A.step(`Total profit ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('An easy job pays best', '3 jobs, 3 workers', () => run([5, 3, 6], [10, 60, 20], [9, 4, 2]));
''',
)],
spec=r'''
Job `i` has `difficulty[i]` and `profit[i]`. A worker can do one job whose difficulty is at most their ability `worker[j]`; the same job can be done by several workers. Return the largest total profit.

**Example**
```
difficulty = [2,4,6,8,10], profit = [10,20,30,40,50], worker = [4,5,6,7] → 100
difficulty = [85,47,57], profit = [24,66,99], worker = [40,25,25]        → 0
```

**Constraints**
* up to `10^4` jobs and workers, values up to `10^5`
''',
approach=r'''
**Prefix maximum.** Workers do not compete for jobs, so each takes the best one they can do. `best[d]` first holds the highest profit of the jobs with difficulty exactly `d`; the running maximum turns it into "at most `d`".

* Time: **O(n + m + V)** — `V` is the largest ability.
* Space: **O(V)** — the table.
''',
tc="n", sc="n",
java=r'''
public class MostProfitAssignment {

    public int maxProfitAssignment(int[] difficulty, int[] profit, int[] worker) {
        int max = 0;
        for (int w : worker) max = Math.max(max, w);
        int[] best = new int[max + 1];
        for (int i = 0; i < profit.length; i++)
            if (difficulty[i] <= max) best[difficulty[i]] = Math.max(best[difficulty[i]], profit[i]);
        for (int d = 1; d <= max; d++) best[d] = Math.max(best[d], best[d - 1]);
        int total = 0;
        for (int w : worker) total += best[w];
        return total;
    }
}
''',
test=r'''
class MostProfitAssignmentTest {

    private final MostProfitAssignment solution = new MostProfitAssignment();

    @Test
    void examples() {
        assertEquals(100, solution.maxProfitAssignment(new int[]{2, 4, 6, 8, 10}, new int[]{10, 20, 30, 40, 50}, new int[]{4, 5, 6, 7}));
        assertEquals(0, solution.maxProfitAssignment(new int[]{85, 47, 57}, new int[]{24, 66, 99}, new int[]{40, 25, 25}));
        assertEquals(120, solution.maxProfitAssignment(new int[]{5, 3, 5}, new int[]{10, 60, 20}, new int[]{9, 4, 2}));
    }
}
''',
trace=r'''
function run(D, P, W) {
  const m = Math.max(...W), B = new Array(m + 1).fill(0); A.step('Jobs and workers.', A.arr('difficulty', D), A.arr('profit', P), A.arr('worker', W)); D.forEach((d, i) => { if (d <= m) B[d] = Math.max(B[d], P[i]); }); A.step(`Enter the profit of each job at its difficulty. Jobs above ${m} are too hard for everybody.`, A.arr('best', B, { hl: Object.fromEntries(D.map(d => [d, 'cur'])) })); for (let d = 1; d <= m; d++) B[d] = Math.max(B[d], B[d - 1]); A.step('Running maximum: an easier job may pay more.', A.arr('best', B)); let t = 0; W.forEach((w, i) => { t += B[w]; A.step(`Ability ${w}: profit ${B[w]}.`, A.arr('worker', W, { hl: { [i]: 'cur' } }), A.arr('best', B, { hl: { [w]: 'ok' } }), A.vars({ total: t })); }); A.step(`Total profit ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Harder jobs pay more', '5 jobs, 4 workers', () => run([2, 4, 6, 8, 10], [10, 20, 30, 40, 50], [4, 5, 6, 7]));
A.scenario('An easy job pays best', '3 jobs, 3 workers', () => run([5, 3, 6], [10, 60, 20], [9, 4, 2]));
'''),

P(num=2918, slug="minimum-equal-sum-of-two-arrays-after-replacing-zeros", title="Minimum Equal Sum of Two Arrays After Replacing Zeros", diff="Medium", topic="Greedy", cls="MinimumEqualSum",
idea="Replace each zero by 1 first; whoever has the smaller sum needs a zero to catch up.",
vname="Compare the smallest sums",
variants=[dict(
name="Really fill in the numbers",
idea="Write ones for all zeros, then give the missing amount to one former zero.",
approach=r'''
**Construction.** Copy both arrays with ones instead of zeros and compare the sums. The smaller side adds the difference to the position of its last zero. If there is no zero, it cannot be raised. This also shows how the arrays look in the end.

* Time: **O(n + m)** — a few passes.
* Space: **O(n + m)** — the copies.
''',
tc="n", sc="n",
java=r'''
public class MinimumEqualSum {

    public long minSum(int[] nums1, int[] nums2) {
        long[] a = fill(nums1), b = fill(nums2);
        long sumA = Arrays.stream(a).sum(), sumB = Arrays.stream(b).sum();
        int[] nums = sumA < sumB ? nums1 : nums2;
        long[] smaller = sumA < sumB ? a : b;
        long missing = Math.abs(sumA - sumB);
        int zero = nums.length - 1;
        while (zero >= 0 && nums[zero] != 0) zero--;
        if (missing > 0 && zero < 0) return -1;
        if (missing > 0) smaller[zero] += missing;
        return Arrays.stream(smaller).sum();
    }

    private long[] fill(int[] nums) {
        long[] filled = new long[nums.length];
        for (int i = 0; i < nums.length; i++) filled[i] = nums[i] == 0 ? 1 : nums[i];
        return filled;
    }
}
''',
trace=r'''
function run(a, b) {
  const F = v => v.map(x => x || 1), Z = v => Object.fromEntries(v.map((x, i) => [i, x ? '' : 'cur'])), s = v => v.reduce((x, y) => x + y); const p = F(a), q = F(b); A.step('The arrays.', A.arr('nums1', a, { hl: Z(a) }), A.arr('nums2', b, { hl: Z(b) })); A.step(`Write ones: the sums are ${s(p)} and ${s(q)}.`, A.arr('nums1', p, { hl: Z(a) }), A.arr('nums2', q, { hl: Z(b) })); const f = s(p) < s(q), n = f ? a : b, w = f ? p : q, d = Math.abs(s(p) - s(q)), z = n.lastIndexOf(0); A.step(d ? `nums${f ? 1 : 2} needs ${d} more.` : 'The sums are already equal.', A.arr(`nums${f ? 1 : 2}`, w), A.vars({ missing: d })); if (d && z < 0) { A.step('There was no zero: nothing can be raised.', A.arr(`nums${f ? 1 : 2}`, w, { hl: Object.fromEntries(w.map((_, i) => [i, 'bad'])) })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } if (d) { w[z] += d; A.step(`The last former zero becomes ${w[z]}.`, A.arr('nums1', p, { hl: f ? { [z]: 'ok' } : {} }), A.arr('nums2', q, { hl: f ? {} : { [z]: 'ok' } })); } A.step(`Both sums are ${s(w)}.`, A.text('Result', s(w), 'ok'));
}
A.scenario('Both have zeros', '[3,2,0,1,0] and [6,5,0]', () => run([3, 2, 0, 1, 0], [6, 5, 0]));
A.scenario('Fixed sum too small', '[2,0,2,0] and [1,4]', () => run([2, 0, 2, 0], [1, 4]));
''',
)],
spec=r'''
Replace every 0 in both arrays by a positive integer so that both have the same sum. Return the smallest possible sum or -1.

**Example**
```
[3,2,0,1,0] and [6,5,0] → 12
[2,0,2,0] and [1,4]     → -1
```

**Constraints**
* up to `10^5` elements, values up to `10^6`
''',
approach=r'''
**Lower bounds.** With ones in place of all zeros, each array has its smallest possible sum. No common sum can be below the larger of both. The array with the smaller sum can be raised to any higher value if it has at least one zero; otherwise its sum is fixed.

* Time: **O(n + m)** — one pass over each array.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinimumEqualSum {

    public long minSum(int[] nums1, int[] nums2) {
        long a = smallest(nums1), b = smallest(nums2);
        if (a < b && !hasZero(nums1) || b < a && !hasZero(nums2)) return -1;
        return Math.max(a, b);
    }

    private long smallest(int[] nums) {
        long sum = 0;
        for (int x : nums) sum += Math.max(x, 1);
        return sum;
    }

    private boolean hasZero(int[] nums) {
        for (int x : nums) if (x == 0) return true;
        return false;
    }
}
''',
test=r'''
class MinimumEqualSumTest {

    private final MinimumEqualSum solution = new MinimumEqualSum();

    @Test
    void examples() {
        assertEquals(12L, solution.minSum(new int[]{3, 2, 0, 1, 0}, new int[]{6, 5, 0}));
        assertEquals(-1L, solution.minSum(new int[]{2, 0, 2, 0}, new int[]{1, 4}));
        assertEquals(5L, solution.minSum(new int[]{1, 4}, new int[]{5}));
        assertEquals(8L, solution.minSum(new int[]{0, 1}, new int[]{8}));
    }
}
''',
trace=r'''
function run(a, b) {
  A.step('Replace the zeros so that both sums are equal.', A.arr('nums1', a), A.arr('nums2', b)); const S = [a, b].map((v, k) => { const z = v.filter(x => !x).length, w = v.map(x => Math.max(x, 1)), s = w.reduce((x, y) => x + y); A.step(`nums${k + 1}: ${z} zero${z === 1 ? '' : 's'}, smallest sum ${s}.`, A.arr(`nums${k + 1} with ones`, w, { hl: Object.fromEntries(v.map((x, i) => [i, x ? '' : 'cur'])) })); return { s, z, v, w }; }); const [x, y] = S, l = x.s < y.s ? 0 : 1, L = S[l], H = S[1 - l]; if (x.s === y.s) A.step('Both smallest sums are equal.', A.vars({ 'sum 1': x.s, 'sum 2': y.s })); else { A.step(`nums${l + 1} must be raised by ${H.s - L.s}.`, A.vars({ 'sum 1': x.s, 'sum 2': y.s })); if (!L.z) { A.step('It has no zero, so its sum is fixed.', A.arr(`nums${l + 1}`, L.v)); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } const i = L.v.indexOf(0), w = L.w.slice(); w[i] += H.s - L.s; A.step(`One of its zeros takes the difference: ${w[i]} instead of 1.`, A.arr(`nums${l + 1}`, w, { hl: { [i]: 'ok' } })); } A.step(`Smallest equal sum: ${H.s}.`, A.text('Result', Math.max(x.s, y.s), 'ok'));
}
A.scenario('Both have zeros', '[3,2,0,1,0] and [6,5,0]', () => run([3, 2, 0, 1, 0], [6, 5, 0]));
A.scenario('Fixed sum too small', '[2,0,2,0] and [1,4]', () => run([2, 0, 2, 0], [1, 4]));
'''),

P(num=3202, slug="find-the-maximum-length-of-valid-subsequence-ii", title="Find the Maximum Length of Valid Subsequence II", diff="Medium", topic="Multidimensional DP", cls="ValidSubsequenceTwo",
idea="Decide first which remainder all neighbouring sums shall have; then one pass is enough.",
vname="Fix the common remainder",
variants=[dict(
name="Table of the last two remainders",
idea="In a valid subsequence the remainders alternate, so the last two describe it completely.",
approach=r'''
**State = last two.** If all neighbouring sums agree, the remainders are `a, b, a, b, …`. `length[a][b]` is the longest one that ends with `a, b`. A new number with remainder `x` extends every sequence that ends with `x, a` to one that ends with `a, x`.

* Time: **O(n · k)** — all `k` partners for each number.
* Space: **O(k²)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class ValidSubsequenceTwo {

    public int maximumLength(int[] nums, int k) {
        int[][] length = new int[k][k];
        int longest = 0;
        for (int num : nums) {
            int x = num % k;
            for (int a = 0; a < k; a++) {
                length[a][x] = length[x][a] + 1;
                longest = Math.max(longest, length[a][x]);
            }
        }
        return longest;
    }
}
''',
trace=r'''
function run(a, k) {
  const L = [...Array(k)].map(() => new Array(k).fill(0)); let m = 0; A.step('Row: remainder before the last one. Column: last remainder.', A.arr('nums', a), A.grid('length', L)); a.forEach((v, i) => { const x = v % k; for (let p = 0; p < k; p++) { L[p][x] = L[x][p] + 1; m = Math.max(m, L[p][x]); } A.step(`${v} has the remainder ${x}: update column ${x} from row ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.grid('length', L, { hl: { ...Object.fromEntries(L.map((_, p) => [`${x},${p}`, 'alt'])), ...Object.fromEntries(L.map((_, p) => [`${p},${x}`, 'ok'])) } }), A.vars({ longest: m })); }); A.step(`Longest: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three remainders', 'k = 3', () => run([1, 4, 2, 3, 1, 4], 3));
''',
)],
spec=r'''
A subsequence is valid if the sums of all pairs of neighbours have the same remainder when divided by `k`. Return the length of the longest one.

**Example**
```
[1,2,3,4,5], k = 2   → 5
[1,4,2,3,1,4], k = 3 → 4   ([1,4,1,4])
```

**Constraints**
* `2 <= nums.length <= 1000`, `1 <= k <= 1000`
''',
approach=r'''
**One pass per remainder.** For the remainder `r`, a number with remainder `x` can only follow one with `(r - x) mod k`. `best[x]` is the longest valid subsequence that ends with remainder `x`; with a new number it becomes `best[(r - x) mod k] + 1`.

* Time: **O(n · k)** — one pass for each of the `k` remainders.
* Space: **O(k)** — one array.
''',
tc="n2", sc="n",
java=r'''
public class ValidSubsequenceTwo {

    public int maximumLength(int[] nums, int k) {
        int longest = 0;
        for (int r = 0; r < k; r++) {
            int[] best = new int[k];
            for (int num : nums) {
                int x = num % k;
                best[x] = best[(r - x + k) % k] + 1;
                longest = Math.max(longest, best[x]);
            }
        }
        return longest;
    }
}
''',
test=r'''
class ValidSubsequenceTwoTest {

    private final ValidSubsequenceTwo solution = new ValidSubsequenceTwo();

    @Test
    void examples() {
        assertEquals(5, solution.maximumLength(new int[]{1, 2, 3, 4, 5}, 2));
        assertEquals(4, solution.maximumLength(new int[]{1, 4, 2, 3, 1, 4}, 3));
        assertEquals(3, solution.maximumLength(new int[]{7, 9, 2}, 1));
        assertEquals(2, solution.maximumLength(new int[]{1, 2}, 10));
    }
}
''',
trace=r'''
function run(a, k) {
  let m = 0; const X = a.map(x => x % k); A.step(`Only the remainders modulo ${k} matter.`, A.arr('nums', a), A.arr('remainder', X)); for (let r = 0; r < k; r++) { const b = new Array(k).fill(0); X.forEach((x, i) => { const p = (r - x + k) % k; b[x] = b[p] + 1; m = Math.max(m, b[x]); A.step(`Sum remainder ${r}: ${x} follows ${p}, length ${b[x]}.`, A.arr('remainder', X, { hl: { [i]: 'cur' } }), A.arr('best by last remainder', b, { hl: { ...(p !== x ? { [p]: 'alt' } : {}), [x]: 'ok' } }), A.vars({ longest: m })); }); } A.step(`Longest: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three remainders', 'k = 3', () => run([1, 4, 2, 3, 1, 4], 3));
A.scenario('Alternating', 'k = 2', () => run([1, 2, 3, 4, 5], 2));
'''),

P(num=967, slug="numbers-with-same-consecutive-differences", title="Numbers With Same Consecutive Differences", diff="Medium", topic="Backtracking", cls="SameDifferences",
idea="From the last digit, only two next digits are possible.",
vname="Append digit by digit",
variants=[dict(
name="Level by level",
idea="Extend all numbers of one length to the next length.",
approach=r'''
**Breadth-first.** The list starts with 1 to 9. In every round, each number is replaced by its extensions. No recursion is needed, and the order stays ascending.

* Time: **O(2^n)** — the lists at most double.
* Space: **O(2^n)** — the current list.
''',
tc="exp", sc="exp",
java=r'''
public class SameDifferences {

    public int[] numsSameConsecDiff(int n, int k) {
        List<Integer> level = List.of(1, 2, 3, 4, 5, 6, 7, 8, 9);
        for (int length = 2; length <= n; length++) {
            List<Integer> next = new ArrayList<>();
            for (int number : level) {
                int last = number % 10;
                if (last >= k) next.add(10 * number + last - k);
                if (k > 0 && last + k <= 9) next.add(10 * number + last + k);
            }
            level = next;
        }
        return level.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
trace=r'''
function run(n, k) {
  let L = [1, 2, 3, 4, 5, 6, 7, 8, 9]; A.step('All first digits.', A.arr('numbers', L, { noIdx: true })); for (let l = 2; l <= n; l++) { const N = []; const D = {}; L.forEach((x, i) => { const d = x % 10, e = [...new Set([d - k, d + k])].filter(y => y >= 0 && y <= 9); if (!e.length) D[i] = 'bad'; e.forEach(y => N.push(10 * x + y)); }); A.step(`Length ${l}: ${Object.keys(D).length || 'none'} of them cannot be extended.`, A.arr('numbers', L, { noIdx: true, hl: D })); L = N; A.step(`${L.length} numbers with ${l} digits.`, A.arr('numbers', L, { noIdx: true })); } A.step(`${L.length} numbers.`, A.arr('Result', L, { noIdx: true }));
}
A.scenario('Large difference', 'n = 3, k = 7', () => run(3, 7));
''',
)],
spec=r'''
Return all numbers with `n` digits in which neighbouring digits differ by exactly `k`. Leading zeros are not allowed; any order will do.

**Example**
```
n = 3, k = 7 → [181,292,707,818,929]
n = 2, k = 1 → [10,12,21,23,32,34,43,45,54,56,65,67,76,78,87,89,98]
```

**Constraints**
* `2 <= n <= 9`, `0 <= k <= 9`
''',
approach=r'''
**Depth-first search.** Start with each digit from 1 to 9 and append `last - k` and `last + k` if they are digits. For `k = 0` both are the same, so only one may be used.

* Time: **O(2^n)** — at most two choices per digit.
* Space: **O(2^n)** — the result; the recursion is only `n` deep.
''',
tc="exp", sc="exp",
java=r'''
public class SameDifferences {

    public int[] numsSameConsecDiff(int n, int k) {
        List<Integer> out = new ArrayList<>();
        for (int first = 1; first <= 9; first++) extend(first, n - 1, k, out);
        return out.stream().mapToInt(Integer::intValue).toArray();
    }

    private void extend(int number, int left, int k, List<Integer> out) {
        if (left == 0) {
            out.add(number);
            return;
        }
        int last = number % 10;
        if (last - k >= 0) extend(10 * number + last - k, left - 1, k, out);
        if (k > 0 && last + k <= 9) extend(10 * number + last + k, left - 1, k, out);
    }
}
''',
test=r'''
class SameDifferencesTest {

    private final SameDifferences solution = new SameDifferences();

    private int[] sorted(int[] a) {
        Arrays.sort(a);
        return a;
    }

    @Test
    void examples() {
        assertArrayEquals(new int[]{181, 292, 707, 818, 929}, sorted(solution.numsSameConsecDiff(3, 7)));
        assertArrayEquals(new int[]{10, 12, 21, 23, 32, 34, 43, 45, 54, 56, 65, 67, 76, 78, 87, 89, 98}, sorted(solution.numsSameConsecDiff(2, 1)));
        assertArrayEquals(new int[]{11, 22, 33, 44, 55, 66, 77, 88, 99}, sorted(solution.numsSameConsecDiff(2, 0)));
        assertArrayEquals(new int[]{90}, sorted(solution.numsSameConsecDiff(2, 9)));
    }
}
''',
trace=r'''
function run(n, k) {
  const O = []; A.step(`Numbers with ${n} digits and the difference ${k}.`, A.vars({ n, k })); const f = s => { if (s.length === n) { O.push(+s); A.step(`${s} is complete.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, 'ok'])) }), A.arr('found', O, { noIdx: true })); return; } const l = +s.at(-1), N = [...new Set([l - k, l + k])].filter(x => x >= 0 && x <= 9); A.step(N.length ? `After ${l} can follow ${N.join(' or ')}.` : `After ${l}, no digit is possible.`, A.chars('number', s, { hl: { [s.length - 1]: N.length ? 'cur' : 'bad' } }), A.arr('found', O, { noIdx: true })); N.forEach(x => f(s + x)); }; for (let d = 1; d <= 9; d++) f(String(d)); A.step(`${O.length} numbers.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Large difference', 'n = 3, k = 7', () => run(3, 7));
A.scenario('Mostly dead ends', 'n = 3, k = 8', () => run(3, 8));
'''),

P(num=941, slug="valid-mountain-array", title="Valid Mountain Array", diff="Easy", topic="Array", cls="ValidMountain",
idea="One climber starts on the left, one on the right; they must meet at the same peak.",
vname="Climb from both sides",
variants=[dict(
name="Walk up, then down",
idea="A single pointer climbs to the peak and descends on the other side.",
approach=r'''
**One walk.** After climbing, the pointer must have left the start and not reached the end. After the descent, it must stand at the last index.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ValidMountain {

    public boolean validMountainArray(int[] arr) {
        int i = 0, last = arr.length - 1;
        while (i < last && arr[i] < arr[i + 1]) i++;
        if (i == 0 || i == last) return false;
        while (i < last && arr[i] > arr[i + 1]) i++;
        return i == last;
    }
}
''',
trace=r'''
function run(a) {
  let i = 0; const e = a.length - 1, V = c => A.arr('arr', a, { hl: { [i]: c || 'cur' } }); A.step('Start on the left.', V()); while (i < e && a[i] < a[i + 1]) { i++; A.step(`Up to ${a[i]}.`, V()); } const p = i; A.step(p === 0 || p === e ? 'There is no way up and down.' : `Peak ${a[p]}.`, V('ok')); let o = p > 0 && p < e; if (o) { while (i < e && a[i] > a[i + 1]) { i++; A.step(`Down to ${a[i]}.`, V()); } o = i === e; if (!o) A.step(`${a[i + 1]} is not lower than ${a[i]}.`, V('bad')); } A.step(o ? 'A mountain.' : 'Not a mountain.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Mountain', '[0,3,5,2,1]', () => run([0, 3, 5, 2, 1]));
A.scenario('Two peaks', '[1,3,2,4,1]', () => run([1, 3, 2, 4, 1]));
''',
)],
spec=r'''
An array is a mountain if it has at least 3 elements, first rises strictly and then falls strictly, both at least once. Return whether `arr` is one.

**Example**
```
[2,1]     → false
[3,5,5]   → false
[0,3,2,1] → true
```

**Constraints**
* `1 <= arr.length <= 10^4`
''',
approach=r'''
**Two pointers.** Both go up as long as the next value is larger. In a mountain, they stop at the same index, and it is not one of the ends.

* Time: **O(n)** — each pointer passes the array at most once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ValidMountain {

    public boolean validMountainArray(int[] arr) {
        int left = 0, right = arr.length - 1;
        while (left + 1 < arr.length && arr[left] < arr[left + 1]) left++;
        while (right > 0 && arr[right - 1] > arr[right]) right--;
        return left == right && left > 0 && right < arr.length - 1;
    }
}
''',
test=r'''
class ValidMountainTest {

    private final ValidMountain solution = new ValidMountain();

    @Test
    void examples() {
        assertFalse(solution.validMountainArray(new int[]{2, 1}));
        assertFalse(solution.validMountainArray(new int[]{3, 5, 5}));
        assertTrue(solution.validMountainArray(new int[]{0, 3, 2, 1}));
        assertFalse(solution.validMountainArray(new int[]{1, 2, 3}));
        assertFalse(solution.validMountainArray(new int[]{5}));
        assertFalse(solution.validMountainArray(new int[]{1, 3, 2, 4, 1}));
    }
}
''',
trace=r'''
function run(a) {
  let l = 0, r = a.length - 1; const V = () => A.arr('arr', a, { hl: { [r]: 'alt', [l]: l === r ? 'ok' : 'cur' } }); A.step('Two climbers at both ends.', V()); while (l + 1 < a.length && a[l] < a[l + 1]) { l++; A.step(`The left one climbs to ${a[l]}.`, V()); } while (r > 0 && a[r - 1] > a[r]) { r--; A.step(`The right one climbs to ${a[r]}.`, V()); } const o = l === r && l > 0 && r < a.length - 1; A.step(l !== r ? `They stop at different places, ${l} and ${r}.` : o ? `They meet at index ${l}.` : `They meet at the end of the array.`, V()); A.step(o ? 'A mountain.' : 'Not a mountain.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Mountain', '[0,3,5,2,1]', () => run([0, 3, 5, 2, 1]));
A.scenario('Two peaks', '[1,3,2,4,1]', () => run([1, 3, 2, 4, 1]));
A.scenario('Only rising', '[1,2,3,4]', () => run([1, 2, 3, 4]));
'''),

P(num=925, slug="long-pressed-name", title="Long Pressed Name", diff="Easy", topic="Two Pointers", cls="LongPressedName",
idea="Each typed character is either the next one of the name or a repetition of the one before it.",
vname="Match or repeat",
variants=[dict(
name="Compare groups",
idea="Write both texts as groups of equal characters and compare group by group.",
approach=r'''
**Run lengths.** Both must have the same characters in the same order of groups, and each typed group must be at least as long.

* Time: **O(n + m)** — building and comparing the groups.
* Space: **O(n + m)** — the groups.
''',
tc="n", sc="n",
java=r'''
public class LongPressedName {

    public boolean isLongPressedName(String name, String typed) {
        List<int[]> a = groups(name), b = groups(typed);
        if (a.size() != b.size()) return false;
        for (int i = 0; i < a.size(); i++)
            if (a.get(i)[0] != b.get(i)[0] || a.get(i)[1] > b.get(i)[1]) return false;
        return true;
    }

    private List<int[]> groups(String s) {
        List<int[]> out = new ArrayList<>(); // character, length
        for (char c : s.toCharArray()) {
            if (out.isEmpty() || out.getLast()[0] != c) out.add(new int[]{c, 0});
            out.getLast()[1]++;
        }
        return out;
    }
}
''',
trace=r'''
function run(n, t) {
  const G = s => [...s.matchAll(/(.)\1*/g)].map(m => [m[1], m[0].length]), a = G(n), b = G(t), L = g => g.map(x => `${x[0]} × ${x[1]}`); A.step('Two texts.', A.chars('name', n), A.chars('typed', t)); A.step('Groups of equal characters.', A.arr('name', L(a)), A.arr('typed', L(b))); if (a.length !== b.length) A.step('The number of groups differs.', A.vars({ name: a.length, typed: b.length })); let o = a.length === b.length; for (let i = 0; o && i < a.length; i++) { o = a[i][0] === b[i][0] && a[i][1] <= b[i][1]; A.step(`Group ${i}: ${L(a)[i]} and ${L(b)[i]}${o ? ' fit' : ' do not fit'}.`, A.arr('name', L(a), { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('typed', L(b), { hl: { [i]: o ? 'ok' : 'bad' } })); } A.step(o ? 'All groups fit.' : 'Not possible.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('A character is missing', '"saeed"', () => run('saeed', 'ssaaedd'));
A.scenario('Keys held too long', '"alex"', () => run('alex', 'aaleex'));
''',
)],
spec=r'''
While typing `name`, some keys may have been pressed too long, so that a character appears several times. Return whether `typed` can be the result.

**Example**
```
name = "alex", typed = "aaleex"   → true
name = "saeed", typed = "ssaaedd" → false
```

**Constraints**
* `1 <= name.length, typed.length <= 1000`
''',
approach=r'''
**Two pointers.** If the characters are equal, both move on. Otherwise the typed character must equal the previous typed one; it is skipped. In the end, the whole name must have been matched.

* Time: **O(n + m)** — one pass over both.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongPressedName {

    public boolean isLongPressedName(String name, String typed) {
        int i = 0;
        for (int j = 0; j < typed.length(); j++) {
            if (i < name.length() && name.charAt(i) == typed.charAt(j)) i++;
            else if (j == 0 || typed.charAt(j) != typed.charAt(j - 1)) return false;
        }
        return i == name.length();
    }
}
''',
test=r'''
class LongPressedNameTest {

    private final LongPressedName solution = new LongPressedName();

    @Test
    void examples() {
        assertTrue(solution.isLongPressedName("alex", "aaleex"));
        assertFalse(solution.isLongPressedName("saeed", "ssaaedd"));
        assertTrue(solution.isLongPressedName("aab", "aaabb"));
        assertFalse(solution.isLongPressedName("alex", "aaleexa"));
        assertFalse(solution.isLongPressedName("alexd", "ale"));
    }
}
''',
trace=r'''
function run(n, t) {
  let i = 0; A.step('Follow the typed text.', A.chars('name', n), A.chars('typed', t)); for (let j = 0; j < t.length; j++) { const m = n[i] === t[j], r = !m && j > 0 && t[j] === t[j - 1]; A.step(m ? `${t[j]} is the next character of the name.` : r ? `${t[j]} repeats the character before it.` : `${t[j]} fits neither.`, A.chars('name', n, { hl: { ...Object.fromEntries([...Array(i).keys()].map(k => [k, 'sel'])), [i]: m ? 'ok' : r ? '' : 'bad' } }), A.chars('typed', t, { hl: { [j]: m ? 'ok' : r ? 'alt' : 'bad' } })); if (m) i++; else if (!r) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } const o = i === n.length; A.step(o ? 'The whole name was typed.' : `${n.slice(i)} is missing.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Keys held too long', '"alex"', () => run('alex', 'aaleex'));
A.scenario('A character is missing', '"saeed"', () => run('saeed', 'ssaaedd'));
'''),

P(num=1749, slug="maximum-absolute-sum-of-any-subarray", title="Maximum Absolute Sum of Any Subarray", diff="Medium", topic="Prefix Sum", cls="MaximumAbsoluteSum",
idea="Every subarray sum is the difference of two prefix sums, and the absolute value ignores their order.",
vname="Highest minus lowest prefix",
variants=[dict(
name="Extend from each start",
idea="Compute the sums of all subarrays.",
approach=r'''
**Brute force.** The sum grows with each step to the right, so no inner summation is needed.

* Time: **O(n²)** — all pairs of borders.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumAbsoluteSum {

    public int maxAbsoluteSum(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                best = Math.max(best, Math.abs(sum));
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, i) => { let s = 0; const S = a.map((x, j) => (j < i ? '' : (s += x))); const m = Math.max(...S.filter(x => x !== '').map(Math.abs)); b = Math.max(b, m); A.step(`From index ${i}: the largest absolute sum is ${m}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('sum up to here', S, { hl: { [S.findIndex(x => x !== '' && Math.abs(x) === m)]: 'ok' } }), A.vars({ best: b })); }); A.step(`Largest absolute sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Positive sum wins', '[1,-3,2,3,-4]', () => run([1, -3, 2, 3, -4]));
''',
), dict(
name="Kadane in both directions",
idea="Follow the largest and the smallest sum that end at each position.",
approach=r'''
**Two running sums.** `high` is the largest sum of a subarray that ends here, or 0; `low` is the smallest one, or 0. The answer is the largest of all `high` and `-low`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumAbsoluteSum {

    public int maxAbsoluteSum(int[] nums) {
        int high = 0, low = 0, best = 0;
        for (int x : nums) {
            high = Math.max(0, high + x);
            low = Math.min(0, low + x);
            best = Math.max(best, Math.max(high, -low));
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let h = 0, l = 0, b = 0; A.step('Two running sums.', A.arr('nums', a), A.vars({ high: 0, low: 0 })); a.forEach((x, i) => { const p = h + x, q = l + x; h = Math.max(0, p); l = Math.min(0, q); b = Math.max(b, h, -l); A.step(`Add ${x}: ${p < 0 ? 'the high sum restarts at 0' : q > 0 ? 'the low sum restarts at 0' : 'both sums continue'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ high: h, low: l, best: b })); }); A.step(`Largest absolute sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Negative sum wins', '[2,-5,1,-4,3,-2]', () => run([2, -5, 1, -4, 3, -2]));
''',
)],
spec=r'''
Return the largest absolute value of the sum of any (possibly empty) subarray.

**Example**
```
[1,-3,2,3,-4]    → 5   ([2,3])
[2,-5,1,-4,3,-2] → 8   ([-5,1,-4])
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Extremes.** The largest difference between two prefix sums is maximum minus minimum. Whichever comes first only decides the sign. The empty prefix 0 counts too.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumAbsoluteSum {

    public int maxAbsoluteSum(int[] nums) {
        int prefix = 0, min = 0, max = 0;
        for (int x : nums) {
            prefix += x;
            min = Math.min(min, prefix);
            max = Math.max(max, prefix);
        }
        return max - min;
    }
}
''',
test=r'''
class MaximumAbsoluteSumTest {

    private final MaximumAbsoluteSum solution = new MaximumAbsoluteSum();

    @Test
    void examples() {
        assertEquals(5, solution.maxAbsoluteSum(new int[]{1, -3, 2, 3, -4}));
        assertEquals(8, solution.maxAbsoluteSum(new int[]{2, -5, 1, -4, 3, -2}));
        assertEquals(0, solution.maxAbsoluteSum(new int[]{0}));
        assertEquals(3, solution.maxAbsoluteSum(new int[]{-1, -2}));
    }
}
''',
trace=r'''
function run(a) {
  const P = [0]; A.step('Start with the empty prefix.', A.arr('nums', a), A.arr('prefix sum', P)); a.forEach((x, i) => { P.push(P.at(-1) + x); const m = Math.min(...P), M = Math.max(...P); A.step(`Add ${x}: ${P.at(-1)}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('prefix sum', P, { hl: { [P.indexOf(M)]: 'ok', [P.indexOf(m)]: 'alt' } }), A.vars({ lowest: m, highest: M })); }); const m = Math.min(...P), M = Math.max(...P), i = Math.min(P.indexOf(m), P.indexOf(M)), j = Math.max(P.indexOf(m), P.indexOf(M)); A.step(`${M} − ${m < 0 ? `(${m})` : m} = ${M - m}.`, A.arr('nums', a, { hl: Object.fromEntries([...Array(j - i).keys()].map(k => [i + k, 'ok'])) }), A.text('Result', M - m, 'ok'));
}
A.scenario('Positive sum wins', '[1,-3,2,3,-4]', () => run([1, -3, 2, 3, -4]));
A.scenario('Negative sum wins', '[2,-5,1,-4,3,-2]', () => run([2, -5, 1, -4, 3, -2]));
'''),

P(num=2747, slug="count-zero-request-servers", title="Count Zero Request Servers", diff="Medium", topic="Sliding Window", cls="ZeroRequestServers",
idea="Sort logs and queries; the time window then only moves forward.",
vname="Queries in order of time",
variants=[dict(
name="Scan all logs per query",
idea="Mark the servers with a request in the window for each query.",
approach=r'''
**Direct.** Each query starts with empty marks and reads all logs.

* Time: **O(q · (l + n))** — all logs for each query.
* Space: **O(n)** — the marks.
''',
tc="n2", sc="n",
java=r'''
public class ZeroRequestServers {

    public int[] countServers(int n, int[][] logs, int x, int[] queries) {
        int[] answer = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            boolean[] active = new boolean[n + 1];
            answer[i] = n;
            for (int[] l : logs) {
                if (l[1] < queries[i] - x || l[1] > queries[i] || active[l[0]]) continue;
                active[l[0]] = true;
                answer[i]--;
            }
        }
        return answer;
    }
}
''',
trace=r'''
function run(n, L, x, Q) {
  const R = Q.map(() => ''), T = L.map(l => `${l[1]}: s${l[0]}`); A.step('Read all logs (time: server) for each query.', A.arr('logs', T, { noIdx: true }), A.arr('queries', Q)); Q.forEach((q, i) => { const o = L.map(l => l[1] >= q - x && l[1] <= q), S = new Set(L.filter((_, k) => o[k]).map(l => l[0])); R[i] = n - S.size; A.step(`Query ${q}: ${o.filter(Boolean).length} log${o.filter(Boolean).length === 1 ? ' lies' : 's lie'} between ${q - x} and ${q}.`, A.arr('logs', T, { noIdx: true, hl: Object.fromEntries(o.map((y, k) => [k, y ? 'ok' : ''])) }), A.arr('servers', [...Array(n).keys()].map(k => k + 1), { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(k => [k, S.has(k + 1) ? 'ok' : 'bad'])) }), A.arr('answers', R, { hl: { [i]: 'ok' } })); }); A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Queries out of order', '4 servers', () => run(4, [[1, 3], [2, 6], [1, 5], [4, 9]], 3, [10, 5, 8]));
''',
)],
spec=r'''
`logs[i] = [server, time]` is a request. For each query time `q`, return how many of the servers `1 … n` received no request from `q - x` to `q` inclusive.

**Example**
```
n = 3, logs = [[1,3],[2,6],[1,5]], x = 5, queries = [10,11]      → [1,2]
n = 3, logs = [[2,4],[2,1],[1,2],[3,1]], x = 2, queries = [3,4]  → [0,1]
```

**Constraints**
* up to `10^5` servers, logs and queries
''',
approach=r'''
**Offline.** The order in which queries are answered is free. With rising times, both borders of the window over the sorted logs only move to the right. A counter per server and the number of servers with a counter above 0 give each answer directly.

* Time: **O(l log l + q log q + n)** — sorting logs and queries.
* Space: **O(n + l + q)** — counters and sorted copies.
''',
tc="nlogn", sc="n",
java=r'''
public class ZeroRequestServers {

    public int[] countServers(int n, int[][] logs, int x, int[] queries) {
        int[][] byTime = logs.clone();
        Arrays.sort(byTime, Comparator.comparingInt(l -> l[1]));
        Integer[] order = new Integer[queries.length];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> queries[i]));
        int[] count = new int[n + 1], answer = new int[queries.length];
        int from = 0, to = 0, active = 0;
        for (int i : order) {
            for (; to < byTime.length && byTime[to][1] <= queries[i]; to++) if (count[byTime[to][0]]++ == 0) active++;
            for (; from < to && byTime[from][1] < queries[i] - x; from++) if (--count[byTime[from][0]] == 0) active--;
            answer[i] = n - active;
        }
        return answer;
    }
}
''',
test=r'''
class ZeroRequestServersTest {

    private final ZeroRequestServers solution = new ZeroRequestServers();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2}, solution.countServers(3, new int[][]{{1, 3}, {2, 6}, {1, 5}}, 5, new int[]{10, 11}));
        assertArrayEquals(new int[]{0, 1}, solution.countServers(3, new int[][]{{2, 4}, {2, 1}, {1, 2}, {3, 1}}, 2, new int[]{3, 4}));
        assertArrayEquals(new int[]{1, 2, 0}, solution.countServers(2, new int[][]{{1, 3}, {2, 9}, {1, 8}}, 2, new int[]{4, 6, 10}));
    }
}
''',
trace=r'''
function run(n, L, x, Q) {
  L = L.slice().sort((a, b) => a[1] - b[1]); const O = Q.map((_, i) => i).sort((a, b) => Q[a] - Q[b]), C = new Array(n).fill(0), R = Q.map(() => ''), T = L.map(l => `${l[1]}: s${l[0]}`); let f = 0, t = 0; A.step('Sort the logs (time: server) and answer the queries in order of time.', A.arr('logs', T, { noIdx: true }), A.arr('queries', Q)); for (const i of O) { const a = t, b = f; while (t < L.length && L[t][1] <= Q[i]) C[L[t++][0] - 1]++; while (f < t && L[f][1] < Q[i] - x) C[L[f++][0] - 1]--; R[i] = C.filter(c => !c).length; A.step(`Query ${Q[i]}: window ${Q[i] - x} to ${Q[i]}, ${t - a} log${t - a === 1 ? '' : 's'} added, ${f - b} removed.`, A.arr('logs', T, { noIdx: true, range: [f, t - 1] }), A.arr('requests of servers 1 to n', C, { noIdx: true, hl: Object.fromEntries(C.map((c, k) => [k, c ? 'ok' : 'bad'])) })); A.step(`${R[i]} server${R[i] === 1 ? '' : 's'} without a request.`, A.arr('queries', Q, { hl: { [i]: 'cur' } }), A.arr('answers', R, { hl: { [i]: 'ok' } })); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Queries out of order', '4 servers', () => run(4, [[1, 3], [2, 6], [1, 5], [4, 9]], 3, [10, 5, 8]));
A.scenario('Two queries', '3 servers', () => run(3, [[1, 3], [2, 6], [1, 5]], 5, [10, 11]));
'''),

P(num=2493, slug="divide-nodes-into-the-maximum-number-of-groups", title="Divide Nodes Into the Maximum Number of Groups", diff="Hard", topic="Graph BFS", cls="MaximumGroups",
idea="The BFS levels from a start node are valid groups; the best start gives the longest chain.",
vname="BFS from every node",
variants=[dict(
name="All distances with Floyd-Warshall",
idea="The number of groups of a component is its largest distance plus 1.",
approach=r'''
**Distance matrix.** Compute the shortest distances between all pairs. If for some node both ends of an edge have the same distance from it, there is an odd cycle. The longest distance within a component plus 1 is its number of levels from the best start.

* Time: **O(n³)** — three loops, plus all edges for every node.
* Space: **O(n²)** — the matrix.
''',
tc="n3", sc="n2",
java=r'''
public class MaximumGroups {

    public int magnificentSets(int n, int[][] edges) {
        int far = 1_000_000, total = 0;
        int[][] d = new int[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(d[i], far);
            d[i][i] = 0;
        }
        for (int[] e : edges) d[e[0] - 1][e[1] - 1] = d[e[1] - 1][e[0] - 1] = 1;
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++) d[i][j] = Math.min(d[i][j], d[i][k] + d[k][j]);
        boolean[] done = new boolean[n];
        for (int i = 0; i < n; i++) {
            for (int[] e : edges) if (d[i][e[0] - 1] < far && d[i][e[0] - 1] == d[i][e[1] - 1]) return -1;
            if (done[i]) continue;
            int longest = 0;
            for (int a = 0; a < n; a++) {
                if (d[i][a] == far) continue;
                done[a] = true;
                for (int x : d[a]) if (x < far) longest = Math.max(longest, x);
            }
            total += longest + 1;
        }
        return total;
    }
}
''',
trace=r'''
function run(P, E) {
  const n = P.length, D = P.map((_, i) => P.map((_, j) => (i === j ? 0 : Infinity))), S = () => D.map(r => r.map(x => (x === Infinity ? '' : x))); E.forEach(([a, b]) => (D[a - 1][b - 1] = D[b - 1][a - 1] = 1)); const G = A.graph('graph', P.map(([x, y], i) => ({ id: i + 1, label: i + 1, x, y })), E); A.step('Distances of the direct edges. Row and column i stand for node i + 1.', G, A.grid('distance', S())); for (let k = 0; k < n; k++) { const h = {}; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (D[i][k] + D[k][j] < D[i][j]) { D[i][j] = D[i][k] + D[k][j]; h[`${i},${j}`] = 'ok'; } A.step(`Allow ways through node ${k + 1}: ${Object.keys(h).length} distances improve.`, A.grid('distance', S(), { hl: h })); } const bad = E.some(([a, b]) => D.some(r => r[a - 1] < Infinity && r[a - 1] === r[b - 1])); if (bad) { A.step('Both ends of some edge are equally far from a node: odd cycle.', A.text('Result', -1, 'bad')); return; } const X = new Set(); let t = 0; for (let i = 0; i < n; i++) { if (X.has(i)) continue; const C = D[i].flatMap((x, j) => (x < Infinity ? [j] : [])); C.forEach(j => X.add(j)); const m = Math.max(...C.flatMap(a => C.map(b => D[a][b]))); t += m + 1; A.step(`Component ${C.map(j => j + 1).join(', ')}: longest distance ${m}, so ${m + 1} groups.`, A.grid('distance', S(), { hl: Object.fromEntries(C.flatMap(a => C.filter(b => D[a][b] === m).map(b => [`${a},${b}`, 'ok']))) }), A.vars({ total: t })); } A.step(`${t} groups.`, A.text('Result', t, 'ok'));
}
A.scenario('One component', '6 nodes', () => run([[190, 40], [90, 110], [30, 205], [270, 110], [340, 60], [180, 205]], [[1, 2], [1, 4], [1, 5], [2, 6], [2, 3], [4, 6]]));
''',
)],
spec=r'''
Divide the nodes `1 … n` into groups numbered from 1 so that every edge connects two groups with neighbouring numbers. Return the largest possible number of groups, or -1.

**Example**
```
n = 6, edges = [[1,2],[1,4],[1,5],[2,6],[2,3],[4,6]] → 4
n = 3, edges = [[1,2],[2,3],[3,1]]                   → -1
```

**Constraints**
* `1 <= n <= 500`, up to `10^4` edges; the graph need not be connected
''',
approach=r'''
**Levels.** In a BFS, an edge connects either neighbouring levels or two nodes of the same level. The second case means a cycle of odd length, so no division exists. Otherwise each start gives as many groups as levels, and more are impossible for that first node. Take the best start for every component and add the components. A component is identified by the smallest node reached.

* Time: **O(n · (n + e))** — one search per node.
* Space: **O(n + e)** — adjacency lists.
''',
tc="n3", sc="n",
java=r'''
public class MaximumGroups {

    public int magnificentSets(int n, int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i <= n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] best = new int[n + 1]; // by smallest node of the component
        for (int start = 1; start <= n; start++) {
            int[] level = new int[n + 1];
            level[start] = 1;
            int smallest = start, last = 1;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            while (!queue.isEmpty()) {
                int node = queue.poll();
                smallest = Math.min(smallest, node);
                last = level[node];
                for (int to : next.get(node)) {
                    if (level[to] == level[node]) return -1;
                    if (level[to] > 0) continue;
                    level[to] = level[node] + 1;
                    queue.add(to);
                }
            }
            best[smallest] = Math.max(best[smallest], last);
        }
        return Arrays.stream(best).sum();
    }
}
''',
test=r'''
class MaximumGroupsTest {

    private final MaximumGroups solution = new MaximumGroups();

    @Test
    void examples() {
        assertEquals(4, solution.magnificentSets(6, new int[][]{{1, 2}, {1, 4}, {1, 5}, {2, 6}, {2, 3}, {4, 6}}));
        assertEquals(-1, solution.magnificentSets(3, new int[][]{{1, 2}, {2, 3}, {3, 1}}));
        assertEquals(5, solution.magnificentSets(5, new int[][]{{1, 2}, {3, 4}}));
        assertEquals(3, solution.magnificentSets(4, new int[][]{{1, 2}, {2, 3}, {3, 4}, {4, 1}}));
    }
}
''',
trace=r'''
function run(P, E) {
  const n = P.length, B = {}; const N = L => P.map(([x, y], i) => ({ id: i + 1, label: L && L[i + 1] ? `${i + 1}: ${L[i + 1]}` : i + 1, x, y })), K = ['', 'cur', 'ok', 'alt', 'sel']; A.step('Every node is the first group once.', A.graph('graph', N(), E)); for (let s = 1; s <= n; s++) { const L = { [s]: 1 }, q = [s]; for (const u of q) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : 0; if (!v) continue; if (L[v] === L[u]) { A.step(`Start ${s}: ${u} and ${v} are both in group ${L[u]} but connected.`, A.graph('groups', N(L), E, { hl: { [u]: 'bad', [v]: 'bad' } })); A.step('There is an odd cycle, so no division exists.', A.graph('graph', N(), E)); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } if (!L[v]) { L[v] = L[u] + 1; q.push(v); } } const m = Math.min(...q), l = L[q.at(-1)]; B[m] = Math.max(B[m] || 0, l); A.step(`Start ${s}: ${l} group${l > 1 ? 's' : ''}.`, A.graph('node: group', N(L), E, { hl: Object.fromEntries(q.map(v => [v, K[(L[v] - 1) % 4 + 1]])) }), A.map('best by smallest node of the component', B, { hl: m })); } const t = Object.values(B).reduce((a, b) => a + b); A.step(`Add the components: ${Object.values(B).join(' + ')} = ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One component', '6 nodes', () => run([[190, 40], [90, 110], [30, 205], [270, 110], [340, 60], [180, 205]], [[1, 2], [1, 4], [1, 5], [2, 6], [2, 3], [4, 6]]));
A.scenario('Two components', '5 nodes', () => run([[40, 60], [130, 60], [130, 170], [260, 60], [260, 170]], [[1, 2], [2, 3], [4, 5]]));
A.scenario('Odd cycle', '4 nodes', () => run([[60, 110], [160, 40], [160, 180], [290, 110]], [[4, 2], [1, 2], [2, 3], [3, 1]]));
'''),

P(num=2380, slug="time-needed-to-rearrange-a-binary-string", title="Time Needed to Rearrange a Binary String", diff="Medium", topic="Dynamic Programming", cls="RearrangeBinaryString",
idea="Each 1 must pass all zeros before it, and it may be held up by the 1 in front.",
vname="Arrival time of each one",
variants=[dict(
name="Replace second by second",
idea="Let replace do the simultaneous step until nothing changes.",
approach=r'''
**Simulation.** `replace` goes from left to right and never uses a replaced character again, which is exactly the simultaneous step.

* Time: **O(n²)** — up to `n` seconds with one pass each.
* Space: **O(n)** — the current string.
''',
tc="n2", sc="n",
java=r'''
public class RearrangeBinaryString {

    public int secondsToRemoveOccurrences(String s) {
        int time = 0;
        for (; s.contains("01"); time++) s = s.replace("01", "10");
        return time;
    }
}
''',
trace=r'''
function run(s) {
  let t = 0; A.step('Replace every 01 at the same time.', A.chars('s', s)); const H = (u, c) => { const h = {}; for (let i = 0; i + 1 < u.length; i++) if (u[i] === '0' && u[i + 1] === '1') h[i] = h[i + 1] = c; return h; }; while (s.includes('01')) { const h = H(s, 'cur'); A.step(`${Object.keys(h).length / 2} place${Object.keys(h).length > 2 ? 's' : ''} with 01.`, A.chars('s', s, { hl: h }), A.vars({ time: t })); s = s.replaceAll('01', '10'); t++; A.step(`After second ${t}.`, A.chars('s', s, { hl: Object.fromEntries(Object.keys(h).map(k => [k, 'ok'])) }), A.vars({ time: t })); } A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Ones hold each other up', '"0110101"', () => run('0110101'));
''',
)],
spec=r'''
In one second, every occurrence of `"01"` is replaced by `"10"` at the same time. Return after how many seconds no `"01"` is left.

**Example**
```
"0110101" → 4
"11100"   → 0
```

**Constraints**
* `1 <= s.length <= 1000`
''',
approach=r'''
**The last 1 decides.** A 1 with `z` zeros before it needs at least `z` steps. It must also arrive at least one second after the 1 before it, since they cannot move through each other. So `time = max(time + 1, z)` for each 1 that has zeros before it.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RearrangeBinaryString {

    public int secondsToRemoveOccurrences(String s) {
        int zeros = 0, time = 0;
        for (char c : s.toCharArray()) {
            if (c == '0') zeros++;
            else if (zeros > 0) time = Math.max(time + 1, zeros);
        }
        return time;
    }
}
''',
test=r'''
class RearrangeBinaryStringTest {

    private final RearrangeBinaryString solution = new RearrangeBinaryString();

    @Test
    void examples() {
        assertEquals(4, solution.secondsToRemoveOccurrences("0110101"));
        assertEquals(0, solution.secondsToRemoveOccurrences("11100"));
        assertEquals(3, solution.secondsToRemoveOccurrences("0001"));
        assertEquals(3, solution.secondsToRemoveOccurrences("0111"));
    }
}
''',
trace=r'''
function run(s) {
  let z = 0, t = 0; A.step('Follow the ones from left to right.', A.chars('s', s)); [...s].forEach((c, i) => { let m; if (c === '0') m = `One more zero: ${++z}.`; else if (!z) m = 'This 1 is in its place already.'; else { const w = t + 1 > z; m = w ? `This 1 passes ${z} zero${z > 1 ? 's' : ''}, but waits behind the 1 before it: ${t + 1} seconds.` : `This 1 passes ${z} zero${z > 1 ? 's' : ''}: ${z} second${z > 1 ? 's' : ''}.`; t = Math.max(t + 1, z); } A.step(m, A.chars('s', s, { hl: { [i]: c === '1' ? 'ok' : 'cur' } }), A.vars({ zeros: z, time: t })); }); A.step(`${t} second${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Ones hold each other up', '"0110101"', () => run('0110101'));
A.scenario('Many zeros first', '"100010"', () => run('100010'));
'''),

P(num=532, slug="k-diff-pairs-in-an-array", title="K-diff Pairs in an Array", diff="Medium", topic="Hash Map", cls="KDiffPairs",
idea="Go through the different values once and look for value + k.",
vname="Look up the partner",
variants=[dict(
name="Sort and two pointers",
idea="In the sorted array, move whichever pointer brings the difference closer to k.",
approach=r'''
**Two pointers in the same direction.** If the difference is too small, move the right pointer; if it is too large, the left one. After a hit, skip all copies of the left value so that the pair is not counted again.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class KDiffPairs {

    public int findPairs(int[] nums, int k) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int pairs = 0;
        for (int l = 0, r = 1; r < a.length; ) {
            if (l == r || a[r] - a[l] < k) r++;
            else if (a[r] - a[l] > k) l++;
            else {
                pairs++;
                do l++; while (l < a.length && a[l] == a[l - 1]);
                r = Math.max(r, l);
            }
        }
        return pairs;
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let p = 0, l = 0, r = 1; A.step('Sort the numbers.', A.arr('sorted', a)); const V = c => [A.arr('sorted', a, { hl: { [l]: c, [r]: c } }), A.vars({ pairs: p })]; while (r < a.length) { if (l === r) { r++; continue; } const d = a[r] - a[l]; if (d < k) { A.step(`${a[r]} − ${a[l]} = ${d}: too small, move the right pointer.`, V('cur')); r++; } else if (d > k) { A.step(`${a[r]} − ${a[l]} = ${d}: too large, move the left pointer.`, V('alt')); l++; } else { p++; A.step(`${a[r]} − ${a[l]} = ${d}: a pair.`, V('ok')); do l++; while (l < a.length && a[l] === a[l - 1]); r = Math.max(r, l); } } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Difference two', 'k = 2', () => run([3, 1, 4, 1, 5], 2));
A.scenario('Equal values', 'k = 0', () => run([1, 3, 1, 5, 4], 0));
''',
)],
spec=r'''
Return how many different pairs of values `(a, b)` with `|a - b| = k` can be formed from two different positions.

**Example**
```
[3,1,4,1,5], k = 2 → 2   ((1,3), (3,5))
[1,2,3,4,5], k = 1 → 4
[1,3,1,5,4], k = 0 → 1   ((1,1))
```

**Constraints**
* `1 <= nums.length <= 10^4`, `0 <= k <= 10^7`
''',
approach=r'''
**Count, then ask.** The map holds each value once, so every pair is found once, from its smaller value. For `k = 0`, a value needs to occur at least twice.

* Time: **O(n)** — one pass for counting, one over the values.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class KDiffPairs {

    public int findPairs(int[] nums, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : nums) count.merge(x, 1, Integer::sum);
        int pairs = 0;
        for (int x : count.keys()) if (k == 0 ? count.get(x) > 1 : count.containsKey(x + k)) pairs++;
        return pairs;
    }
}
''',
test=r'''
class KDiffPairsTest {

    private final KDiffPairs solution = new KDiffPairs();

    @Test
    void examples() {
        assertEquals(2, solution.findPairs(new int[]{3, 1, 4, 1, 5}, 2));
        assertEquals(4, solution.findPairs(new int[]{1, 2, 3, 4, 5}, 1));
        assertEquals(1, solution.findPairs(new int[]{1, 3, 1, 5, 4}, 0));
        assertEquals(2, solution.findPairs(new int[]{-1, -3, 1, 1}, 2));
    }
}
''',
trace=r'''
function run(a, k) {
  const C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); let p = 0; A.step('Count the values.', A.arr('nums', a), A.map('count', C)); for (const x of Object.keys(C).map(Number)) { const o = k ? x + k in C : C[x] > 1; if (o) p++; A.step(k ? `${x}: ${x + k} ${o ? 'exists' : 'does not exist'}.` : `${x} occurs ${C[x]} time${C[x] > 1 ? 's' : ''}.`, A.map('count', C, { hl: x }), A.arr('nums', a, { hl: Object.fromEntries(a.map((y, i) => [i, y === x ? 'cur' : k && y === x + k ? 'ok' : ''])) }), A.vars({ pairs: p })); } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Difference two', 'k = 2', () => run([3, 1, 4, 1, 5], 2));
A.scenario('Equal values', 'k = 0', () => run([1, 3, 1, 5, 4], 0));
'''),

P(num=690, slug="employee-importance", title="Employee Importance", diff="Medium", topic="Graph BFS", cls="EmployeeImportance",
idea="Find employees by id in constant time and visit everybody below the given one.",
vname="Map and queue",
variants=[dict(
name="Search the list every time",
idea="Look for each employee in the list and recurse.",
approach=r'''
**Without a map.** Short, but each lookup may read the whole list.

* Time: **O(n²)** — a search per employee.
* Space: **O(n)** — recursion depth, if everybody leads one other.
''',
tc="n2", sc="n",
java=r'''
public class EmployeeImportance {

    static class Employee {
        public int id, importance;
        public List<Integer> subordinates;

        Employee(int id, int importance, List<Integer> subordinates) {
            this.id = id;
            this.importance = importance;
            this.subordinates = subordinates;
        }
    }

    public int getImportance(List<Employee> employees, int id) {
        int total = 0;
        for (Employee e : employees) {
            if (e.id != id) continue;
            total = e.importance;
            for (int below : e.subordinates) total += getImportance(employees, below);
        }
        return total;
    }
}
''',
trace=r'''
function run(E, id) {
  let c = 0; const L = E.map(e => `${e[0]}: ${e[1]}${e[2].length ? ` → ${e[2].join(', ')}` : ''}`), K = []; A.step('The list in the given order (id: importance → subordinates).', A.arr('employees', L)); const f = i => { const k = E.findIndex(e => e[0] === i); c += E.length; K.push(i); A.step(`Search ${i}: found at index ${k}.`, A.arr('employees', L, { hl: { [k]: 'cur' } }), A.stack('open calls', K), A.vars({ 'entries read': c })); const t = E[k][1] + E[k][2].reduce((s, b) => s + f(b), 0); A.step(`Employee ${i} with everybody below: ${t}.`, A.arr('employees', L, { hl: { [k]: 'ok' } }), A.stack('open calls', K), A.vars({ 'entries read': c })); K.pop(); return t; }; const r = f(id); A.step(`Total importance ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('A chain', 'id = 1', () => run([[4, 4, []], [1, 1, [2]], [3, 3, [4]], [2, 2, [3]]], 1));
''',
)],
spec=r'''
Every employee has an `id`, an `importance` and the ids of the direct subordinates. Return the total importance of the employee `id` and all direct and indirect subordinates.

**Example**
```
[[1,5,[2,3]],[2,3,[]],[3,3,[]]], id = 1 → 11
[[1,2,[5]],[5,-3,[]]], id = 5           → -3
```

**Constraints**
* up to `2000` employees; the ids are unique
''',
approach=r'''
**Breadth-first search in a tree.** The list gives no direct access by id, so build a map first. Nobody has two leaders, therefore no marks for visited employees are needed.

* Time: **O(n)** — building the map and visiting each employee at most once.
* Space: **O(n)** — map and queue.
''',
tc="n", sc="n",
java=r'''
public class EmployeeImportance {

    static class Employee {
        public int id, importance;
        public List<Integer> subordinates;

        Employee(int id, int importance, List<Integer> subordinates) {
            this.id = id;
            this.importance = importance;
            this.subordinates = subordinates;
        }
    }

    public int getImportance(List<Employee> employees, int id) {
        MyHashMap<Integer, Employee> byId = new MyHashMap<>();
        for (Employee e : employees) byId.put(e.id, e);
        Deque<Integer> queue = new ArrayDeque<>(List.of(id));
        int total = 0;
        while (!queue.isEmpty()) {
            Employee e = byId.get(queue.poll());
            total += e.importance;
            queue.addAll(e.subordinates);
        }
        return total;
    }
}
''',
test=r'''
class EmployeeImportanceTest {

    private final EmployeeImportance solution = new EmployeeImportance();

    private EmployeeImportance.Employee employee(int id, int importance, Integer... below) {
        return new EmployeeImportance.Employee(id, importance, List.of(below));
    }

    @Test
    void examples() {
        assertEquals(11, solution.getImportance(List.of(employee(1, 5, 2, 3), employee(2, 3), employee(3, 3)), 1));
        assertEquals(-3, solution.getImportance(List.of(employee(1, 2, 5), employee(5, -3)), 5));
        assertEquals(10, solution.getImportance(List.of(employee(4, 4), employee(1, 1, 2), employee(3, 3, 4), employee(2, 2, 3)), 1));
    }
}
''',
trace=r'''
function run(E, id) {
  const M = Object.fromEntries(E.map(e => [e[0], e])), N = E.map(([i, v, , x, y]) => ({ id: i, label: `${i}: ${v}`, x, y })), G = E.flatMap(e => e[2].map(b => [e[0], b])), q = [id], H = {}; let t = 0; A.step('Every node shows id and importance. The map finds employees by id.', A.graph('employees', N, G, { directed: true })); while (q.length) { const i = q.shift(); t += M[i][1]; q.push(...M[i][2]); A.step(`Employee ${i}: add ${M[i][1]}${M[i][2].length ? ` and queue ${M[i][2].join(', ')}` : ''}.`, A.graph('employees', N, G, { directed: true, hl: { ...H, [i]: 'cur' } }), A.arr('queue', q, { noIdx: true }), A.vars({ total: t })); H[i] = 'ok'; } A.step(`Total importance ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('From the top', 'id = 1', () => run([[1, 5, [2, 3], 170, 30], [2, 3, [4], 90, 110], [3, 3, [], 250, 110], [4, 7, [], 90, 195]], 1));
A.scenario('Part of the tree', 'id = 2', () => run([[1, 5, [2, 3], 170, 30], [2, 3, [4, 6], 90, 110], [3, 3, [], 250, 110], [4, 7, [], 40, 195], [6, -2, [], 140, 195]], 2));
'''),

P(num=2016, slug="maximum-difference-between-increasing-elements", title="Maximum Difference Between Increasing Elements", diff="Easy", topic="Array", cls="MaximumIncrease",
idea="The best partner for each number is the smallest one before it.",
vname="Remember the smallest so far",
variants=[dict(
name="Compare all pairs",
idea="Test each number with all later ones.",
approach=r'''
**Brute force.** Sufficient for 1000 numbers.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumIncrease {

    public int maximumDifference(int[] nums) {
        int best = -1;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (nums[j] > nums[i]) best = Math.max(best, nums[j] - nums[i]);
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = -1; A.step('Compare each number with the later ones.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const d = a[j] - a[i]; if (d > 0) b = Math.max(b, d); A.step(d > 0 ? `${a[j]} − ${a[i]} = ${d}.` : `${a[j]} is not larger than ${a[i]}.`, A.arr('nums', a, { hl: { [i]: 'alt', [j]: d > 0 ? 'ok' : 'bad' } }), A.vars({ best: b })); } A.step(b < 0 ? 'The numbers never rise.' : `Largest difference: ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Minimum in the middle', '[7,1,5,4]', () => run([7, 1, 5, 4]));
''',
)],
spec=r'''
Return the largest `nums[j] - nums[i]` with `i < j` and `nums[i] < nums[j]`, or -1.

**Example**
```
[7,1,5,4]  → 4
[9,4,3,2]  → -1
[1,5,2,10] → 9
```

**Constraints**
* `2 <= nums.length <= 1000`
''',
approach=r'''
**Running minimum.** If the current number is larger than the minimum, the difference is a candidate; otherwise the number becomes the new minimum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumIncrease {

    public int maximumDifference(int[] nums) {
        int min = nums[0], best = -1;
        for (int x : nums) {
            if (x > min) best = Math.max(best, x - min);
            else min = x;
        }
        return best;
    }
}
''',
test=r'''
class MaximumIncreaseTest {

    private final MaximumIncrease solution = new MaximumIncrease();

    @Test
    void examples() {
        assertEquals(4, solution.maximumDifference(new int[]{7, 1, 5, 4}));
        assertEquals(-1, solution.maximumDifference(new int[]{9, 4, 3, 2}));
        assertEquals(9, solution.maximumDifference(new int[]{1, 5, 2, 10}));
        assertEquals(-1, solution.maximumDifference(new int[]{3, 3}));
    }
}
''',
trace=r'''
function run(a) {
  let m = 0, b = -1; A.step('Remember the smallest number so far.', A.arr('nums', a, { hl: { 0: 'alt' } })); a.forEach((x, i) => { if (!i) return; const u = x > a[m]; if (u) b = Math.max(b, x - a[m]); else m = i; A.step(u ? `${x} − ${a[m]} = ${x - a[m]}.` : `${x} is the new minimum.`, A.arr('nums', a, { hl: { [m]: 'alt', ...(u ? { [i]: 'ok' } : {}) } }), A.vars({ minimum: a[m], best: b })); }); A.step(b < 0 ? 'The numbers never rise.' : `Largest difference: ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Minimum in the middle', '[7,1,5,4]', () => run([7, 1, 5, 4]));
A.scenario('Always falling', '[9,4,3,2]', () => run([9, 4, 3, 2]));
A.scenario('Rise at the end', '[3,8,2,5,11]', () => run([3, 8, 2, 5, 11]));
'''),

P(num=1882, slug="process-tasks-using-servers", title="Process Tasks Using Servers", diff="Medium", topic="Heap", cls="ProcessTasks",
idea="One heap holds the free servers by weight, the other the busy ones by their finishing time.",
vname="Two heaps",
variants=[dict(
name="Look at all servers",
idea="Store when each server becomes free and scan them for every task.",
approach=r'''
**One array.** Among the servers that are free at the current time, take the lightest. If there is none, move the time to the earliest finish and scan again.

* Time: **O(n · m)** — all servers for each task.
* Space: **O(n)** — one time per server.
''',
tc="n2", sc="n",
java=r'''
public class ProcessTasks {

    public int[] assignTasks(int[] servers, int[] tasks) {
        int n = servers.length;
        long[] freeAt = new long[n];
        int[] answer = new int[tasks.length];
        long time = 0;
        for (int j = 0; j < tasks.length; j++) {
            long earliest = Long.MAX_VALUE;
            for (long f : freeAt) earliest = Math.min(earliest, f);
            time = Math.max(Math.max(time, j), earliest);
            int best = -1;
            for (int i = 0; i < n; i++)
                if (freeAt[i] <= time && (best < 0 || servers[i] < servers[best])) best = i;
            answer[j] = best;
            freeAt[best] = time + tasks[j];
        }
        return answer;
    }
}
''',
trace=r'''
function run(S, T) {
  const F = S.map(() => 0), R = T.map(() => ''); let t = 0; A.step('Every server is free from time 0.', A.arr('weight', S), A.arr('free at', F), A.arr('tasks', T)); T.forEach((d, j) => { const e = Math.min(...F), w = e > Math.max(t, j); t = Math.max(t, j, e); const o = F.map(f => f <= t); let b = -1; S.forEach((x, i) => { if (o[i] && (b < 0 || x < S[b])) b = i; }); R[j] = b; const P = F.slice(); F[b] = t + d; A.step(`Task ${j} at time ${t}${w ? ' after waiting' : ''}: ${o.filter(Boolean).length} free, server ${b} is the lightest.`, A.arr('weight', S, { hl: Object.fromEntries(o.map((x, i) => [i, i === b ? 'ok' : x ? 'sel' : 'bad'])) }), A.arr('free at (before)', P), A.arr('answer', R, { hl: { [j]: 'ok' } })); }); A.step('All tasks are assigned.', A.arr('Result', R));
}
A.scenario('Three servers', '6 tasks', () => run([3, 3, 2], [1, 2, 3, 2, 1, 2]));
''',
)],
spec=r'''
Task `j` arrives at second `j` and takes `tasks[j]` seconds. The first waiting task goes to the free server with the smallest weight (then the smallest index); if none is free, it waits. Return the server for each task.

**Example**
```
servers = [3,3,2], tasks = [1,2,3,2,1,2]       → [2,2,0,2,1,2]
servers = [5,1,4,3,2], tasks = [2,1,2,4,5,2,1] → [1,4,1,4,1,3,2]
```

**Constraints**
* up to `2 * 10^5` servers and tasks
''',
approach=r'''
**Move the clock.** For task `j`, the time is at least `j`. If no server is free, jump to the moment when the first busy one finishes. Then all servers that are done by now go back to the free heap, and the best free one takes the task.

* Time: **O((n + m) log n)** — each task moves one server between the heaps.
* Space: **O(n)** — both heaps together.
''',
tc="nlogn", sc="n",
java=r'''
public class ProcessTasks {

    public int[] assignTasks(int[] servers, int[] tasks) {
        PriorityQueue<int[]> free = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1])); // weight, index
        PriorityQueue<long[]> busy = new PriorityQueue<>(Comparator.comparingLong(a -> a[0])); // finish, index
        for (int i = 0; i < servers.length; i++) free.add(new int[]{servers[i], i});
        int[] answer = new int[tasks.length];
        long time = 0;
        for (int j = 0; j < tasks.length; j++) {
            time = Math.max(time, j);
            if (free.isEmpty()) time = Math.max(time, busy.peek()[0]);
            while (!busy.isEmpty() && busy.peek()[0] <= time) {
                int i = (int) busy.poll()[1];
                free.add(new int[]{servers[i], i});
            }
            answer[j] = free.poll()[1];
            busy.add(new long[]{time + tasks[j], answer[j]});
        }
        return answer;
    }
}
''',
test=r'''
class ProcessTasksTest {

    private final ProcessTasks solution = new ProcessTasks();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 2, 0, 2, 1, 2}, solution.assignTasks(new int[]{3, 3, 2}, new int[]{1, 2, 3, 2, 1, 2}));
        assertArrayEquals(new int[]{1, 4, 1, 4, 1, 3, 2}, solution.assignTasks(new int[]{5, 1, 4, 3, 2}, new int[]{2, 1, 2, 4, 5, 2, 1}));
        assertArrayEquals(new int[]{0, 0, 0}, solution.assignTasks(new int[]{7}, new int[]{5, 5, 5}));
    }
}
''',
trace=r'''
function run(S, T) {
  let F = S.map((_, i) => i), B = [], t = 0; const R = T.map(() => ''), W = () => { F.sort((a, b) => S[a] - S[b] || a - b); B.sort((a, b) => a[0] - b[0]); }, V = h => [A.arr('free (server: weight)', F.map(i => `${i}: ${S[i]}`), { noIdx: true, hl: h }), A.arr('busy (server until)', B.map(b => `${b[1]} until ${b[0]}`), { noIdx: true })]; W(); A.step('All servers are free, the lightest first.', A.arr('tasks', T), V()); T.forEach((d, j) => { t = Math.max(t, j); const w = !F.length; if (w) t = Math.max(t, B[0][0]); const b = B.filter(x => x[0] <= t); B = B.filter(x => x[0] > t); F.push(...b.map(x => x[1])); W(); const m = `Time ${t}${w ? ' (after waiting)' : ''}: ${b.length ? `server${b.length > 1 ? 's' : ''} ${b.map(x => x[1]).join(', ')} finished; ` : ''}`; const i = F.shift(); B.push([t + d, i]); W(); R[j] = i; A.step(`${m}task ${j} goes to server ${i} until ${t + d}.`, A.arr('tasks', T, { hl: { [j]: 'cur' } }), V(), A.arr('answer', R, { hl: { [j]: 'ok' } })); }); A.step('All tasks are assigned.', A.arr('Result', R));
}
A.scenario('Three servers', '6 tasks', () => run([3, 3, 2], [1, 2, 3, 2, 1, 2]));
A.scenario('Tasks have to wait', '2 servers', () => run([4, 1], [5, 3, 2, 4]));
'''),

P(num=2265, slug="count-nodes-equal-to-average-of-subtree", title="Count Nodes Equal to Average of Subtree", diff="Medium", topic="Binary Tree DFS", cls="AverageOfSubtree",
idea="Each call returns the sum and the number of nodes of its subtree.",
vname="Sum and size from below", helpers=["TreeNode"],
variants=[dict(
name="Compute each subtree anew",
idea="For every node, add up its whole subtree separately.",
approach=r'''
**Two recursions.** Simple, but the lower nodes are added again for each node above them.

* Time: **O(n · h)** — each node is added once per ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth.
''',
tc="n2", sc="n",
java=r'''
public class AverageOfSubtree {

    public int averageOfSubtree(TreeNode root) {
        if (root == null) return 0;
        int own = root.val == sum(root) / size(root) ? 1 : 0;
        return own + averageOfSubtree(root.left) + averageOfSubtree(root.right);
    }

    private int sum(TreeNode node) {
        return node == null ? 0 : node.val + sum(node.left) + sum(node.right);
    }

    private int size(TreeNode node) {
        return node == null ? 0 : 1 + size(node.left) + size(node.right);
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a); let c = 0, w = 0; A.step('Add up the subtree of each node.', A.tree('tree', R)); const L = n => (n ? [n, ...L(n.left), ...L(n.right)] : []); for (const n of L(R)) { const S = L(n), s = S.reduce((t, x) => t + x.val, 0), m = Math.floor(s / S.length), o = m === n.val; w += S.length; if (o) c++; A.step(`Node ${n.val}: ⌊${s} / ${S.length}⌋ = ${m}${o ? ', equal' : ', different'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(S.map(x => [x.id, 'sel'])), [n.id]: o ? 'ok' : 'bad' } }), A.vars({ count: c, 'nodes added': w })); } A.step(`${c} node${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Six nodes', '[4,8,5,0,1,null,6]', () => run([4, 8, 5, 0, 1, null, 6]));
''',
)],
spec=r'''
Return how many nodes have a value equal to the average of all values in their subtree (rounded down, the node included).

**Example**
```
[4,8,5,0,1,null,6] → 5
[1]                → 1
```

**Constraints**
* `1 <= number of nodes <= 1000`
''',
approach=r'''
**Post-order.** Both children first; then sum and size of the subtree follow by adding. Integer division rounds down.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
''',
tc="n", sc="n",
java=r'''
public class AverageOfSubtree {

    private int count;

    public int averageOfSubtree(TreeNode root) {
        count = 0;
        sumAndSize(root);
        return count;
    }

    private int[] sumAndSize(TreeNode node) {
        if (node == null) return new int[]{0, 0};
        int[] l = sumAndSize(node.left), r = sumAndSize(node.right);
        int sum = l[0] + r[0] + node.val, size = l[1] + r[1] + 1;
        if (node.val == sum / size) count++;
        return new int[]{sum, size};
    }
}
''',
test=r'''
class AverageOfSubtreeTest {

    private final AverageOfSubtree solution = new AverageOfSubtree();

    @Test
    void examples() {
        assertEquals(5, solution.averageOfSubtree(TreeNode.of(4, 8, 5, 0, 1, null, 6)));
        assertEquals(1, solution.averageOfSubtree(TreeNode.of(1)));
        assertEquals(1, solution.averageOfSubtree(TreeNode.of(1, null, 3, null, 9)));
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), H = {}; let c = 0; A.step('Begin with the leaves.', A.tree('tree', R)); const f = n => { if (!n) return [0, 0]; const l = f(n.left), r = f(n.right), s = l[0] + r[0] + n.val, k = l[1] + r[1] + 1, m = Math.floor(s / k), o = m === n.val; if (o) c++; A.step(`Node ${n.val}: ⌊${s} / ${k}⌋ = ${m}${o ? ', equal' : ', different'}.`, A.tree('tree', R, { hl: { ...H, [n.id]: 'cur' } }), A.vars({ sum: s, size: k, count: c })); H[n.id] = o ? 'ok' : 'bad'; return [s, k]; }; f(R); A.step(`${c} node${c === 1 ? '' : 's'}.`, A.tree('tree', R, { hl: H }), A.text('Result', c, 'ok'));
}
A.scenario('Six nodes', '[4,8,5,0,1,null,6]', () => run([4, 8, 5, 0, 1, null, 6]));
A.scenario('Chain', '[1,null,3,null,9]', () => run([1, null, 3, null, 9]));
'''),

P(num=2467, slug="most-profitable-path-in-a-tree", title="Most Profitable Path in a Tree", diff="Medium", topic="Tree", cls="MostProfitablePath",
idea="Bob's way is fixed; after adjusting the amounts on it, Alice looks for the best leaf.",
vname="Change Bob's nodes first",
variants=[dict(
name="Follow each leaf upwards",
idea="Compute Bob's arrival times and add up the way of every leaf separately.",
approach=r'''
**One path per leaf.** With the parents, the way from a leaf to the root is easy to follow. Common parts near the root are added again for every leaf.

* Time: **O(n · h)** — up to `n` leaves with ways of length `h`.
* Space: **O(n)** — parents, depths and Bob's times.
''',
tc="n2", sc="n",
java=r'''
public class MostProfitablePath {

    private int[] parent, depth;

    public int mostProfitablePath(int[][] edges, int bob, int[] amount) {
        int n = amount.length, best = Integer.MIN_VALUE;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        parent = new int[n];
        depth = new int[n];
        explore(next, 0, -1);
        int[] bobTime = new int[n];
        Arrays.fill(bobTime, n);
        for (int node = bob, t = 0; node >= 0; node = parent[node]) bobTime[node] = t++;
        for (int leaf = 1; leaf < n; leaf++) {
            if (next.get(leaf).size() > 1) continue;
            int income = 0;
            for (int node = leaf; node >= 0; node = parent[node]) {
                if (depth[node] < bobTime[node]) income += amount[node];
                else if (depth[node] == bobTime[node]) income += amount[node] / 2;
            }
            best = Math.max(best, income);
        }
        return best;
    }

    private void explore(List<List<Integer>> next, int node, int from) {
        parent[node] = from;
        if (from >= 0) depth[node] = depth[from] + 1;
        for (int to : next.get(node)) if (to != from) explore(next, to, node);
    }
}
''',
trace=r'''
function run(P, E, bob, M) {
  const n = P.length, p = [-1], d = [0], o = [0]; for (const u of o) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && v !== p[u]) { p[v] = u; d[v] = d[u] + 1; o.push(v); } } const B = P.map(() => '–'); for (let u = bob, t = 0; u >= 0; u = p[u]) B[u] = t++; const N = P.map(([x, y], i) => ({ id: i, label: `${i}: ${M[i]}`, x, y })); A.step('The tree with the amounts.', A.graph('tree', N, E, { hl: { 0: 'ok', [bob]: 'alt' } })); A.step("Alice's and Bob's arrival times.", A.graph('tree', N, E), A.arr('Alice', d), A.arr('Bob', B)); let b = -Infinity; for (let l = 1; l < n; l++) { if (E.filter(e => e.includes(l)).length > 1) continue; let s = 0; const h = {}, t = []; for (let u = l; u >= 0; u = p[u]) { const v = B[u] === '–' || d[u] < B[u] ? M[u] : d[u] === B[u] ? M[u] / 2 : 0; s += v; t.unshift(v); h[u] = 'cur'; } b = Math.max(b, s); A.step(`Leaf ${l}: ${t.map(x => (x < 0 ? `(${x})` : x)).join(' + ')} = ${s}.`, A.graph('tree', N, E, { hl: h }), A.vars({ best: b })); } A.step(`Highest income: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Meeting on the way', 'bob = 3', () => run([[60, 40], [160, 90], [80, 180], [260, 140], [340, 210]], [[0, 1], [1, 2], [1, 3], [3, 4]], 3, [-2, 4, 2, -4, 6]));
''',
)],
spec=r'''
Alice starts at node 0 and goes to some leaf, Bob starts at `bob` and goes to node 0, one edge per second each. Whoever opens the gate of a node first gets `amount` (or pays it, if negative); if both arrive together, they share it. Return Alice's highest possible income.

**Example**
```
edges = [[0,1],[1,2],[1,3],[3,4]], bob = 3, amount = [-2,4,2,-4,6] → 6
edges = [[0,1]], bob = 1, amount = [-7280,2350]                    → -7280
```

**Constraints**
* `2 <= n <= 10^5`, all amounts are even
''',
approach=r'''
**Compare times.** Alice reaches a node after `depth` seconds. On Bob's way up, a node he reaches earlier is worth 0 for her, at the same time half, and later nothing changes. After that, go through the nodes from the root down, add the income of the parent, and take the best leaf.

* Time: **O(n)** — one search, Bob's way and one pass.
* Space: **O(n)** — adjacency lists and arrays.
''',
tc="n", sc="n",
java=r'''
public class MostProfitablePath {

    public int mostProfitablePath(int[][] edges, int bob, int[] amount) {
        int n = amount.length;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] parent = new int[n], depth = new int[n], order = new int[n], income = amount.clone();
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; i++) {
            for (int to : next.get(order[i])) {
                if (to == parent[order[i]]) continue;
                parent[to] = order[i];
                depth[to] = depth[order[i]] + 1;
                order[found++] = to;
            }
        }
        for (int node = bob, time = 0; time <= depth[node]; node = parent[node], time++) {
            income[node] = time < depth[node] ? 0 : income[node] / 2;
            if (node == 0) break;
        }
        int best = Integer.MIN_VALUE;
        for (int node : order) {
            if (node == 0) continue;
            income[node] += income[parent[node]];
            if (next.get(node).size() == 1) best = Math.max(best, income[node]);
        }
        return best;
    }
}
''',
test=r'''
class MostProfitablePathTest {

    private final MostProfitablePath solution = new MostProfitablePath();

    @Test
    void examples() {
        assertEquals(6, solution.mostProfitablePath(new int[][]{{0, 1}, {1, 2}, {1, 3}, {3, 4}}, 3, new int[]{-2, 4, 2, -4, 6}));
        assertEquals(-7280, solution.mostProfitablePath(new int[][]{{0, 1}}, 1, new int[]{-7280, 2350}));
        assertEquals(14, solution.mostProfitablePath(new int[][]{{0, 1}, {1, 2}, {0, 3}}, 2, new int[]{4, 20, 6, 2}));
    }
}
''',
trace=r'''
function run(P, E, bob, M) {
  const n = P.length, p = [-1], d = [0], o = [0]; for (const u of o) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && v !== p[u]) { p[v] = u; d[v] = d[u] + 1; o.push(v); } } const I = M.slice(), N = () => P.map(([x, y], i) => ({ id: i, label: `${i}: ${I[i]}`, x, y })), V = h => A.graph('node: value for Alice', N(), E, { hl: h }); A.step(`Alice starts at 0, Bob at ${bob}.`, V({ 0: 'ok', [bob]: 'alt' })); for (let u = bob, t = 0; ; u = p[u], t++) { if (t > d[u]) { A.step(`Bob reaches ${u} after ${t} second${t === 1 ? '' : 's'}, later than Alice. From here on, nothing changes.`, V({ [u]: 'alt' })); break; } if (t < d[u]) { I[u] = 0; A.step(`Bob is at ${u} after ${t} second${t === 1 ? '' : 's'}, Alice would need ${d[u]}: nothing left for her.`, V({ [u]: 'alt' })); } else { I[u] /= 2; A.step(`Both reach ${u} after ${t} second${t === 1 ? '' : 's'}: half for each.`, V({ [u]: 'cur' })); } if (!u) break; } let b = -Infinity, w = -1; for (const u of o) { if (!u) continue; I[u] += I[p[u]]; const l = E.filter(e => e.includes(u)).length === 1; if (l && I[u] > b) { b = I[u]; w = u; } A.step(`Income up to ${u}: ${I[u]}${l ? ' at a leaf' : ''}.`, V({ [u]: l ? 'ok' : 'cur', [p[u]]: 'sel' }), A.vars({ best: b === -Infinity ? '–' : b })); } A.step(`Alice goes to leaf ${w}: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Meeting on the way', 'bob = 3', () => run([[60, 40], [160, 90], [80, 180], [260, 140], [340, 210]], [[0, 1], [1, 2], [1, 3], [3, 4]], 3, [-2, 4, 2, -4, 6]));
A.scenario('Longer way for Bob', 'bob = 4', () => run([[190, 30], [100, 90], [280, 90], [60, 170], [140, 170], [280, 170]], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]], 4, [2, 10, -6, 4, 8, 12]));
'''),

P(num=1611, slug="minimum-one-bit-operations-to-make-integers-zero", title="Minimum One Bit Operations to Make Integers Zero", diff="Hard", topic="Bit Manipulation", cls="OneBitOperations",
idea="The allowed operations are exactly the steps of the Gray code, so the answer is the index of n in it.",
vname="Position in the Gray code",
variants=[dict(
name="Recursion over the highest bit",
idea="A lone bit k needs 2^(k+1) - 1 steps; the other bits save theirs.",
approach=r'''
**Going the same way.** From `2^k` to 0 it takes `2^(k+1) - 1` operations: first produce a 1 at `k - 1`, flip bit `k`, then remove the lower one. On the way, the lower part passes through all its states, including the lower part of `n`. The steps to that point are already done: `f(n) = 2^(k+1) - 1 - f(n without bit k)`.

* Time: **O(log n)** — one call per 1 bit.
* Space: **O(log n)** — recursion depth.
''',
tc="logn", sc="logn",
java=r'''
public class OneBitOperations {

    public int minimumOneBitOperations(int n) {
        if (n == 0) return 0;
        int high = Integer.highestOneBit(n);
        return 2 * high - 1 - minimumOneBitOperations(n ^ high);
    }
}
''',
trace=r'''
function run(n) {
  const w = n.toString(2).length, B = x => x.toString(2).padStart(w, '0'), K = []; A.step(`${n} is ${B(n)}.`, A.chars('n', B(n))); const f = x => { if (!x) { A.step('0 needs no operation.', A.chars('number', B(0)), A.stack('open calls', K.map(B))); return 0; } const h = 2 ** (x.toString(2).length - 1); K.push(x); A.step(`${B(x)}: the highest bit alone would need ${2 * h - 1}.`, A.chars('number', B(x), { hl: { [w - x.toString(2).length]: 'cur' } }), A.stack('open calls', K.map(B))); const r = f(x ^ h); A.step(`f(${B(x)}) = ${2 * h - 1} − ${r} = ${2 * h - 1 - r}.`, A.chars('number', B(x), { hl: Object.fromEntries([...B(x)].map((c, i) => [i, c === '1' ? 'ok' : ''])) }), A.stack('open calls', K.map(B))); K.pop(); return 2 * h - 1 - r; }; const r = f(n); A.step(`${r} operations.`, A.text('Result', r, 'ok'));
}
A.scenario('Three ones', 'n = 13', () => run(13));
''',
)],
spec=r'''
Two operations are allowed on the binary form of `n`: flip bit 0; or flip bit `i` if bit `i - 1` is 1 and all bits below it are 0. Return the fewest operations to reach 0.

**Example**
```
3 → 2   (11 → 01 → 00)
6 → 4   (110 → 010 → 011 → 001 → 000)
```

**Constraints**
* `0 <= n <= 10^9`
''',
approach=r'''
**Gray code.** In every state, at most two operations are possible: one goes forward in the Gray code sequence `0, 1, 3, 2, 6, 7, 5, 4, …`, one goes back. So the fewest steps from `n` to 0 are its index. The `i`-th Gray number is `i ^ (i >> 1)`; the inverse is the XOR of all right shifts of `n`.

* Time: **O(log n)** — one step per bit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class OneBitOperations {

    public int minimumOneBitOperations(int n) {
        int index = 0;
        for (; n > 0; n >>= 1) index ^= n;
        return index;
    }
}
''',
test=r'''
class OneBitOperationsTest {

    private final OneBitOperations solution = new OneBitOperations();

    @Test
    void examples() {
        assertEquals(2, solution.minimumOneBitOperations(3));
        assertEquals(4, solution.minimumOneBitOperations(6));
        assertEquals(0, solution.minimumOneBitOperations(0));
        assertEquals(14, solution.minimumOneBitOperations(9));
        assertEquals(1023, solution.minimumOneBitOperations(512));
    }
}
''',
trace=r'''
function run(n) {
  const w = n.toString(2).length, B = x => x.toString(2).padStart(w, '0'); A.step(`${n} is ${B(n)}. XOR all its right shifts.`, A.chars('n', B(n))); let r = 0; const o = n; for (let x = n; x; x >>= 1) { const q = r; r ^= x; A.step(`${B(q)} XOR ${B(x)} = ${B(r)}.`, A.chars('shifted', B(x)), A.chars('index', B(r), { hl: Object.fromEntries([...B(r)].map((c, i) => [i, c !== B(q)[i] ? 'ok' : ''])) })); } const S = []; for (let i = r; i >= 0; i--) S.push(B(i ^ (i >> 1))); A.step(`${B(r)} is ${r}: ${o} stands at index ${r} of the Gray code.`, A.vars({ index: r })); A.step(`The way back to 0 changes one bit at a time.`, A.arr('states', S.length > 16 ? [...S.slice(0, 8), '…', ...S.slice(-7)] : S, { noIdx: true })); A.step(`${r} operations.`, A.text('Result', r, 'ok'));
}
A.scenario('Three bits', 'n = 6', () => run(6));
A.scenario('Four bits', 'n = 9', () => run(9));
'''),

P(num=3069, slug="distribute-elements-into-two-arrays-i", title="Distribute Elements Into Two Arrays I", diff="Easy", topic="Simulation", cls="DistributeElements",
idea="Append each number to the list with the larger last element.",
vname="Two lists",
variants=[dict(
name="One array from both ends",
idea="Write arr1 from the left and arr2 from the right, then turn the right part around.",
approach=r'''
**Only the result array.** The last elements are next to the free gap in the middle. In the end, the second part is in reverse order.

* Time: **O(n)** — one pass and one reversal.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class DistributeElements {

    public int[] resultArray(int[] nums) {
        int n = nums.length, left = 0, right = n - 1;
        int[] out = new int[n];
        out[left] = nums[0];
        out[right] = nums[1];
        for (int i = 2; i < n; i++) {
            if (out[left] > out[right]) out[++left] = nums[i];
            else out[--right] = nums[i];
        }
        for (int i = right, j = n - 1; i < j; i++, j--) {
            int t = out[i];
            out[i] = out[j];
            out[j] = t;
        }
        return out;
    }
}
''',
trace=r'''
function run(n) {
  const m = n.length, o = new Array(m).fill(''); let l = 0, r = m - 1; o[l] = n[0]; o[r] = n[1]; const V = h => A.arr('out', o, { hl: { ...Object.fromEntries(o.map((_, i) => [i, i <= l ? 'ok' : i >= r ? 'alt' : ''])), ...h } }); A.step('arr1 grows from the left, arr2 from the right.', A.arr('nums', n), V()); for (let i = 2; i < m; i++) { const w = o[l] > o[r], x = o[l], y = o[r]; if (w) o[++l] = n[i]; else o[--r] = n[i]; A.step(`${x} ${w ? '>' : '<'} ${y}: ${n[i]} goes to the ${w ? 'left' : 'right'}.`, A.arr('nums', n, { hl: { [i]: 'cur' } }), V({ [w ? l : r]: 'cur' })); } const t = o.splice(r).reverse(); o.push(...t); A.step('Reverse the right part.', V()); A.step('Done.', A.arr('Result', o));
}
A.scenario('Five numbers', '[5,4,3,8,1]', () => run([5, 4, 3, 8, 1]));
''',
)],
spec=r'''
The first number goes to `arr1`, the second to `arr2`. Every further number goes to `arr1` if the last element of `arr1` is larger than that of `arr2`, otherwise to `arr2`. Return `arr1` followed by `arr2`.

**Example**
```
[2,1,3]   → [2,3,1]
[5,4,3,8] → [5,3,4,8]
```

**Constraints**
* `3 <= nums.length <= 50`, all numbers differ
''',
approach=r'''
**Follow the rules.** Two lists and one comparison per number.

* Time: **O(n)** — one pass and joining the lists.
* Space: **O(n)** — the lists.
''',
tc="n", sc="n",
java=r'''
public class DistributeElements {

    public int[] resultArray(int[] nums) {
        List<Integer> a = new ArrayList<>(List.of(nums[0])), b = new ArrayList<>(List.of(nums[1]));
        for (int i = 2; i < nums.length; i++) (a.getLast() > b.getLast() ? a : b).add(nums[i]);
        a.addAll(b);
        return a.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
test=r'''
class DistributeElementsTest {

    private final DistributeElements solution = new DistributeElements();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 3, 1}, solution.resultArray(new int[]{2, 1, 3}));
        assertArrayEquals(new int[]{5, 3, 4, 8}, solution.resultArray(new int[]{5, 4, 3, 8}));
        assertArrayEquals(new int[]{1, 2, 3, 4}, solution.resultArray(new int[]{1, 2, 3, 4}));
    }
}
''',
trace=r'''
function run(n) {
  const a = [n[0]], b = [n[1]]; A.step('The first two numbers are given.', A.arr('nums', n, { hl: { 0: 'ok', 1: 'alt' } }), A.arr('arr1', a), A.arr('arr2', b)); for (let i = 2; i < n.length; i++) { const x = a.at(-1), y = b.at(-1), o = x > y; A.step(`Last elements: ${x} ${o ? '>' : '<'} ${y}.`, A.arr('nums', n, { hl: { [i]: 'cur' } }), A.arr('arr1', a, { hl: { [a.length - 1]: o ? 'ok' : '' } }), A.arr('arr2', b, { hl: { [b.length - 1]: o ? '' : 'alt' } })); (o ? a : b).push(n[i]); A.step(`${n[i]} goes to ${o ? 'arr1' : 'arr2'}.`, A.arr('arr1', a, { hl: o ? { [a.length - 1]: 'ok' } : {} }), A.arr('arr2', b, { hl: o ? {} : { [b.length - 1]: 'alt' } })); } A.step('Join both.', A.arr('Result', [...a, ...b]));
}
A.scenario('Five numbers', '[5,4,3,8,1]', () => run([5, 4, 3, 8, 1]));
A.scenario('Rising numbers', '[1,2,3,4]', () => run([1, 2, 3, 4]));
'''),

P(num=3459, slug="length-of-longest-v-shaped-diagonal-segment", title="Length of Longest V-Shaped Diagonal Segment", diff="Hard", topic="Multidimensional DP", cls="VShapedDiagonal",
idea="The rest of a segment depends only on the cell, the direction and whether the turn was used.",
vname="Memoize position, direction and turn",
variants=[dict(
name="Try every turning point",
idea="For each start and direction, turn after every possible number of steps and measure.",
approach=r'''
**Two arms.** Walk along the first arm. At each of its cells, measure the second arm clockwise from there. The same arms are measured again for other starts.

* Time: **O(n · m · L²)** — `L` is the length of a diagonal: up to `L` turning points with arms up to `L`.
* Space: **O(1)**
''',
tc="exp", sc="1",
java=r'''
public class VShapedDiagonal {

    private static final int[] DR = {1, 1, -1, -1}, DC = {1, -1, -1, 1}; // clockwise

    public int lenOfVDiagonal(int[][] grid) {
        int best = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] != 1) continue;
                best = Math.max(best, 1);
                for (int d = 0; d < 4; d++) {
                    int first = arm(grid, r, c, d, 2);
                    for (int k = 1; k <= first; k++) {
                        int second = arm(grid, r + k * DR[d], c + k * DC[d], (d + 1) % 4, k % 2 == 1 ? 0 : 2);
                        best = Math.max(best, 1 + Math.max(first, k + second));
                    }
                }
            }
        }
        return best;
    }

    private int arm(int[][] grid, int r, int c, int d, int expected) {
        for (int length = 0; ; length++, expected = 2 - expected) {
            r += DR[d];
            c += DC[d];
            if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] != expected) return length;
        }
    }
}
''',
trace=r'''
function run(G) {
  const R = [1, 1, -1, -1], C = [1, -1, -1, 1], W = ['down right', 'down left', 'up left', 'up right']; const arm = (r, c, d, x) => { const p = []; for (;;) { r += R[d]; c += C[d]; if (G[r]?.[c] !== x) return p; p.push([r, c]); x = 2 - x; } }; let b = 0; A.step('Measure both arms for every start.', A.grid('grid', G)); G.forEach((q, r) => q.forEach((v, c) => { if (v !== 1) return; b = Math.max(b, 1); for (let d = 0; d < 4; d++) { const f = arm(r, c, d, 2); if (!f.length) continue; for (let k = 1; k <= f.length; k++) { const s = arm(...f[k - 1], (d + 1) % 4, k % 2 ? 0 : 2), l = 1 + Math.max(f.length, k + s.length); b = Math.max(b, l); A.step(`From (${r}, ${c}) ${W[d]}, turn after ${k} step${k > 1 ? 's' : ''}: ${s.length} more cell${s.length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(f.map((x, i) => [x.join(), i < k ? 'ok' : 'sel'])), ...Object.fromEntries(s.map(x => [x.join(), 'alt'])), [`${r},${c}`]: 'cur' } }), A.vars({ best: b })); } } })); A.step(`Longest segment: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('With a turn', '5 × 5', () => run([[2, 2, 1, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]));
''',
)],
spec=r'''
A segment starts at a cell with 1 and continues diagonally with `2, 0, 2, 0, …`. It may turn once by 90 degrees clockwise to another diagonal direction. Return the length of the longest one, or 0.

**Example**
```
[[2,2,1,2,2],[2,0,2,2,0],[2,0,1,1,0],[1,0,2,2,2],[2,0,0,2,2]] → 5
[[1,2,2,2,2],[2,2,2,2,0],[2,0,0,0,0],[0,0,2,2,2],[2,0,0,2,0]] → 5
[[1]]                                                         → 1
```

**Constraints**
* `1 <= n, m <= 500`, values 0, 1 and 2
''',
approach=r'''
**Eight states per cell.** Directions are numbered clockwise, so a turn is `d + 1`. From a cell, the next value is known: after 1 and 0 comes 2, after 2 comes 0. Go straight on, or turn once; store the best length for each state.

* Time: **O(n · m)** — eight states per cell, constant work each.
* Space: **O(n · m)** — the stored lengths.
''',
tc="n2", sc="n2",
java=r'''
public class VShapedDiagonal {

    private static final int[] DR = {1, 1, -1, -1}, DC = {1, -1, -1, 1}; // clockwise
    private int[][] grid;
    private int[][][] memo;

    public int lenOfVDiagonal(int[][] grid) {
        this.grid = grid;
        memo = new int[grid.length][grid[0].length][8];
        int best = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++)
                for (int d = 0; d < 4 && grid[r][c] == 1; d++) best = Math.max(best, 1 + go(r + DR[d], c + DC[d], 2, d, false));
        return best;
    }

    private int go(int r, int c, int expected, int d, boolean turned) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] != expected) return 0;
        int state = turned ? d + 4 : d;
        if (memo[r][c][state] > 0) return memo[r][c][state];
        int length = go(r + DR[d], c + DC[d], 2 - expected, d, turned);
        if (!turned) {
            int e = (d + 1) % 4;
            length = Math.max(length, go(r + DR[e], c + DC[e], 2 - expected, e, true));
        }
        return memo[r][c][state] = 1 + length;
    }
}
''',
test=r'''
class VShapedDiagonalTest {

    private final VShapedDiagonal solution = new VShapedDiagonal();

    @Test
    void examples() {
        assertEquals(5, solution.lenOfVDiagonal(new int[][]{{2, 2, 1, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
        assertEquals(4, solution.lenOfVDiagonal(new int[][]{{2, 2, 2, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
        assertEquals(5, solution.lenOfVDiagonal(new int[][]{{1, 2, 2, 2, 2}, {2, 2, 2, 2, 0}, {2, 0, 0, 0, 0}, {0, 0, 2, 2, 2}, {2, 0, 0, 2, 0}}));
        assertEquals(1, solution.lenOfVDiagonal(new int[][]{{1}}));
        assertEquals(0, solution.lenOfVDiagonal(new int[][]{{2, 0}}));
    }
}
''',
trace=r'''
function run(G) {
  const R = [1, 1, -1, -1], C = [1, -1, -1, 1], W = ['down right', 'down left', 'up left', 'up right'], M = new Map(); const f = (r, c, x, d, t) => { if (G[r]?.[c] !== x) return []; const k = [r, c, d, t].join(); if (M.has(k)) return M.get(k); let b = f(r + R[d], c + C[d], 2 - x, d, t); if (!t) { const e = (d + 1) % 4, q = f(r + R[e], c + C[e], 2 - x, e, true); if (q.length > b.length) b = q; } const p = [[r, c], ...b]; M.set(k, p); return p; }; let B = []; A.step('Segments start at a 1.', A.grid('grid', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x === 1 ? [[`${i},${j}`, 'cur']] : [])))) })); G.forEach((q, r) => q.forEach((v, c) => { if (v !== 1) return; for (let d = 0; d < 4; d++) { const p = [[r, c], ...f(r + R[d], c + C[d], 2, d, false)]; const w = p.length > B.length; if (w) B = p; A.step(`From (${r}, ${c}) ${W[d]}: length ${p.length}${w ? ', the longest so far' : ''}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(p.map(x => [x.join(), w ? 'ok' : 'alt'])), [`${r},${c}`]: 'cur' } }), A.vars({ best: B.length, 'stored states': M.size })); } })); A.step(`Longest segment: ${B.length}.`, A.grid('grid', G, { hl: Object.fromEntries(B.map(x => [x.join(), 'ok'])) }), A.text('Result', B.length, B.length ? 'ok' : 'bad'));
}
A.scenario('With a turn', '5 × 5', () => run([[2, 2, 1, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]));
A.scenario('Straight line', '5 × 5', () => run([[1, 2, 2, 2, 2], [2, 2, 2, 2, 0], [2, 0, 0, 0, 0], [0, 0, 2, 2, 2], [2, 0, 0, 2, 0]]));
'''),

P(num=1186, slug="maximum-subarray-sum-with-one-deletion", title="Maximum Subarray Sum with One Deletion", diff="Medium", topic="Kadane's Algorithm", cls="MaximumSumOneDeletion",
idea="Follow the best sum that ends here, once without and once with a deletion.",
vname="Two running sums",
variants=[dict(
name="Best sums on both sides",
idea="Compute the best sum ending before and starting after each element, and join them without it.",
approach=r'''
**Kadane twice.** `end[i]` is the best sum that ends at `i`, `start[i]` the best that begins at `i`. Deleting `i` gives `end[i - 1] + start[i + 1]`. Without a deletion, the answer is the largest `end[i]`.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
''',
tc="n", sc="n",
java=r'''
public class MaximumSumOneDeletion {

    public int maximumSum(int[] arr) {
        int n = arr.length, best = arr[0];
        int[] end = arr.clone(), start = arr.clone();
        for (int i = 1; i < n; i++) {
            end[i] += Math.max(0, end[i - 1]);
            best = Math.max(best, end[i]);
        }
        for (int i = n - 2; i >= 0; i--) start[i] += Math.max(0, start[i + 1]);
        for (int i = 1; i < n - 1; i++) best = Math.max(best, end[i - 1] + start[i + 1]);
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, E = a.slice(), S = a.slice(); for (let i = 1; i < n; i++) E[i] += Math.max(0, E[i - 1]); for (let i = n - 2; i >= 0; i--) S[i] += Math.max(0, S[i + 1]); let b = Math.max(...E); A.step('The numbers.', A.arr('arr', a)); A.step(`Best sums that end here. Without a deletion: ${b}.`, A.arr('arr', a), A.arr('end', E, { hl: { [E.indexOf(b)]: 'ok' } })); A.step('Best sums that start here.', A.arr('arr', a), A.arr('start', S)); for (let i = 1; i < n - 1; i++) { const s = E[i - 1] + S[i + 1]; b = Math.max(b, s); A.step(`Delete ${a[i]}: ${E[i - 1]} + ${S[i + 1] < 0 ? `(${S[i + 1]})` : S[i + 1]} = ${s}.`, A.arr('arr', a, { hl: { [i]: 'bad' } }), A.arr('end', E, { hl: { [i - 1]: 'ok' } }), A.arr('start', S, { hl: { [i + 1]: 'ok' } }), A.vars({ best: b })); } A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Longer example', '[4,-9,8,-1,3,-2]', () => run([4, -9, 8, -1, 3, -2]));
''',
)],
spec=r'''
Return the largest sum of a non-empty subarray from which at most one element may be deleted; at least one element must remain.

**Example**
```
[1,-2,0,3]    → 4   (delete -2)
[1,-2,-2,3]   → 3
[-1,-1,-1,-1] → -1
```

**Constraints**
* `1 <= arr.length <= 10^5`
''',
approach=r'''
**Two states.** `full` is the best sum that ends at the current element without a deletion. `cut` is the best with one deletion: either the current element is deleted (the old `full` remains), or an earlier one was (`cut + x`).

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumSumOneDeletion {

    public int maximumSum(int[] arr) {
        int full = arr[0], cut = arr[0], best = arr[0];
        for (int i = 1; i < arr.length; i++) {
            cut = Math.max(full, cut + arr[i]);
            full = Math.max(full, 0) + arr[i];
            best = Math.max(best, Math.max(full, cut));
        }
        return best;
    }
}
''',
test=r'''
class MaximumSumOneDeletionTest {

    private final MaximumSumOneDeletion solution = new MaximumSumOneDeletion();

    @Test
    void examples() {
        assertEquals(4, solution.maximumSum(new int[]{1, -2, 0, 3}));
        assertEquals(3, solution.maximumSum(new int[]{1, -2, -2, 3}));
        assertEquals(-1, solution.maximumSum(new int[]{-1, -1, -1, -1}));
        assertEquals(-5, solution.maximumSum(new int[]{-5}));
        assertEquals(12, solution.maximumSum(new int[]{4, -9, 8, -1}));
    }
}
''',
trace=r'''
function run(a) {
  let f = a[0], c = a[0], b = a[0]; const V = i => [A.arr('arr', a, { hl: { [i]: 'cur' } }), A.vars({ full: f, cut: c, best: b })]; A.step('Begin with the first element.', V(0)); for (let i = 1; i < a.length; i++) { const x = a[i], p = f, q = c + x; c = Math.max(p, q); f = Math.max(f, 0) + x; b = Math.max(b, f, c); A.step(`${x}: without a deletion ${f}. With one: ${p >= q ? `delete ${x} and keep ${p}` : `an earlier one was deleted, ${q}`}.`, V(i)); } A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Delete in the middle', '[1,-2,0,3]', () => run([1, -2, 0, 3]));
A.scenario('Longer example', '[4,-9,8,-1,3,-2]', () => run([4, -9, 8, -1, 3, -2]));
'''),
]
