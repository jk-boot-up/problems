PROBLEMS = [
P(num=2483, slug="minimum-penalty-for-a-shop", title="Minimum Penalty for a Shop", diff="Medium", topic="Prefix Sum", cls="BestClosingTime",
idea="Moving the closing time past an hour with customers lowers the penalty by 1, past an empty one raises it.",
vname="Running score",
variants=[dict(
name="Penalty for every hour",
idea="Count the wrong hours for each closing time.",
approach=r'''
**Definition.** For closing hour `j`, count the `N` before `j` and the `Y` from `j` on.

* Time: **O(n²)** — a pass for each of the `n + 1` hours.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BestClosingTime {

    public int bestClosingTime(String customers) {
        int n = customers.length(), best = n + 1, hour = 0;
        for (int j = 0; j <= n; j++) {
            int penalty = 0;
            for (int i = 0; i < n; i++) if (customers.charAt(i) == (i < j ? 'N' : 'Y')) penalty++;
            if (penalty < best) {
                best = penalty;
                hour = j;
            }
        }
        return hour;
    }
}
''',
trace=r'''
function run(s) {
  let b = Infinity, h = 0; A.step('Try every closing hour.', A.chars('customers', s)); for (let j = 0; j <= s.length; j++) { const H = {}; let p = 0; [...s].forEach((c, i) => { const w = c === (i < j ? 'N' : 'Y'); if (w) p++; H[i] = w ? 'bad' : 'ok'; }); if (p < b) { b = p; h = j; } A.step(`Close at ${j}: ${p} wrong hour${p === 1 ? '' : 's'}.`, A.chars('customers', s, { hl: H }), A.chars('open or closed', [...s].map((_, i) => (i < j ? 'o' : 'c'))), A.vars({ best: b, hour: h })); } A.step(`Close at hour ${h}.`, A.text('Result', h, 'ok'));
}
A.scenario('A tie', '"YYNY"', () => run('YYNY'));
''',
)],
spec=r'''
`customers[i]` is `Y` if customers come in hour `i`, otherwise `N`. If the shop closes at hour `j`, each open hour without customers and each closed hour with customers costs 1. Return the earliest hour with the lowest penalty.

**Example**
```
"YYNY"  → 2
"NNNNN" → 0
"YYYY"  → 4
```

**Constraints**
* `1 <= customers.length <= 10^5`
''',
approach=r'''
**Only differences matter.** The penalty for closing at hour 0 is unknown but not needed. Staying open for one more `Y` improves it by 1, one more `N` worsens it by 1. So look for the first prefix with the largest score `#Y - #N`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BestClosingTime {

    public int bestClosingTime(String customers) {
        int score = 0, best = 0, hour = 0;
        for (int i = 0; i < customers.length(); i++) {
            score += customers.charAt(i) == 'Y' ? 1 : -1;
            if (score > best) {
                best = score;
                hour = i + 1;
            }
        }
        return hour;
    }
}
''',
test=r'''
class BestClosingTimeTest {

    private final BestClosingTime solution = new BestClosingTime();

    @Test
    void examples() {
        assertEquals(2, solution.bestClosingTime("YYNY"));
        assertEquals(0, solution.bestClosingTime("NNNNN"));
        assertEquals(4, solution.bestClosingTime("YYYY"));
        assertEquals(5, solution.bestClosingTime("NYNYYN"));
    }
}
''',
trace=r'''
function run(s) {
  let c = 0, b = 0, h = 0; const S = [0]; A.step('Closing at hour 0 has the score 0.', A.chars('customers', s), A.arr('score by closing hour', S)); [...s].forEach((x, i) => { c += x === 'Y' ? 1 : -1; S.push(c); const w = c > b; if (w) { b = c; h = i + 1; } A.step(`Hour ${i} is ${x}: score ${c}${w ? `, close at ${h}` : ''}.`, A.chars('customers', s, { hl: { [i]: x === 'Y' ? 'ok' : 'bad' } }), A.arr('score by closing hour', S, { hl: { [h]: 'ok' } }), A.vars({ best: b, hour: h })); }); A.step(`Close at hour ${h}.`, A.text('Result', h, 'ok'));
}
A.scenario('A tie', '"YYNY"', () => run('YYNY'));
A.scenario('Empty hours first', '"NYNYYN"', () => run('NYNYYN'));
'''),

P(num=2401, slug="longest-nice-subarray", title="Longest Nice Subarray", diff="Medium", topic="Sliding Window", cls="LongestNiceSubarray",
idea="In a nice subarray no bit occurs twice, so one number holds all used bits.",
vname="Window with its used bits",
variants=[dict(
name="Extend from each start",
idea="A nice subarray has at most 30 elements, so extending from every start is cheap.",
approach=r'''
**Short by nature.** Every element needs a bit of its own and numbers up to `10^9` have 30 bits. So each extension stops after at most 30 steps.

* Time: **O(30 · n)** — up to 30 steps per start.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongestNiceSubarray {

    public int longestNiceSubarray(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int used = 0, j = i;
            while (j < nums.length && (used & nums[j]) == 0) used |= nums[j++];
            best = Math.max(best, j - i);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Extend from each start until a bit repeats.', A.arr('nums', a), A.arr('binary', a.map(x => x.toString(2)))); a.forEach((_, i) => { let u = 0, j = i; while (j < a.length && !(u & a[j])) u |= a[j++]; b = Math.max(b, j - i); A.step(`From index ${i}: length ${j - i}${j < a.length ? `, then ${a[j]} conflicts` : ', up to the end'}.`, A.arr('nums', a, { range: [i, j - 1], hl: j < a.length ? { [j]: 'bad' } : {} }), A.vars({ 'used bits': u.toString(2), best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Conflict in the middle', '[1,3,8,48,10]', () => run([1, 3, 8, 48, 10]));
''',
)],
spec=r'''
A subarray is nice if the AND of any two of its elements is 0. Return the length of the longest one.

**Example**
```
[1,3,8,48,10]  → 3   ([3,8,48])
[3,1,5,11,13]  → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`
''',
approach=r'''
**OR as a set of bits.** `used` holds all bits of the window. If the next element shares a bit with it, remove elements from the left by XOR until there is no conflict. Then add the element by OR.

* Time: **O(n)** — each element enters and leaves once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongestNiceSubarray {

    public int longestNiceSubarray(int[] nums) {
        int used = 0, from = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            while ((used & nums[i]) != 0) used ^= nums[from++];
            used |= nums[i];
            best = Math.max(best, i - from + 1);
        }
        return best;
    }
}
''',
test=r'''
class LongestNiceSubarrayTest {

    private final LongestNiceSubarray solution = new LongestNiceSubarray();

    @Test
    void examples() {
        assertEquals(3, solution.longestNiceSubarray(new int[]{1, 3, 8, 48, 10}));
        assertEquals(1, solution.longestNiceSubarray(new int[]{3, 1, 5, 11, 13}));
        assertEquals(4, solution.longestNiceSubarray(new int[]{8, 1, 2, 4, 7}));
    }
}
''',
trace=r'''
function run(a) {
  const W = Math.max(...a).toString(2).length, B = x => x.toString(2).padStart(W, '0'); let u = 0, f = 0, b = 0; A.step('Every bit may occur only once in the window.', A.arr('nums', a), A.arr('binary', a.map(B))); a.forEach((x, i) => { const c = u & x, d = []; while (u & x) { d.push(a[f]); u ^= a[f++]; } u |= x; b = Math.max(b, i - f + 1); A.step(`${x} is ${B(x)}: ${c ? `conflict, remove ${d.join(', ')}` : 'no common bit'}.`, A.arr('nums', a, { range: [f, i], hl: { [i]: 'cur' } }), A.arr('binary', a.map(B), { range: [f, i], hl: { [i]: 'cur' } }), A.vars({ 'used bits': B(u), length: i - f + 1, best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Conflict in the middle', '[1,3,8,48,10]', () => run([1, 3, 8, 48, 10]));
A.scenario('Last element conflicts with several', '[8,1,2,4,7]', () => run([8, 1, 2, 4, 7]));
'''),

P(num=1547, slug="minimum-cost-to-cut-a-stick", title="Minimum Cost to Cut a Stick", diff="Hard", topic="Multidimensional DP", cls="MinCostToCutStick",
idea="Choose the first cut of each piece; it costs the length of the piece and leaves two independent ones.",
vname="DP over pieces between cuts",
variants=[dict(
name="Try every order",
idea="Make each cut first and solve both pieces recursively.",
approach=r'''
**Plain recursion.** The same pieces occur in many orders. Storing their results leads to the interval DP.

* Time: **O(3^c)** — `c` cuts; the number of calls triples with each additional cut.
* Space: **O(c)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MinCostToCutStick {

    public int minCost(int n, int[] cuts) {
        return cut(0, n, cuts);
    }

    private int cut(int from, int to, int[] cuts) {
        int best = Integer.MAX_VALUE;
        for (int c : cuts)
            if (from < c && c < to) best = Math.min(best, cut(from, c, cuts) + cut(c, to, cuts));
        return best == Integer.MAX_VALUE ? 0 : best + to - from;
    }
}
''',
trace=r'''
function run(n, c) {
  let k = 0; const p = [0, ...c.slice().sort((a, b) => a - b), n]; A.step('Try each cut as the first one.', A.arr('position', p)); const f = (a, b) => { const x = c.filter(y => y > a && y < b); if (!x.length) return 0; let m = Infinity, q; for (const y of x) { const v = f(a, y) + f(y, b); if (v < m) { m = v; q = y; } } k++; A.step(`Piece ${a} to ${b}: the best first cut is ${q}, cost ${m + b - a}.`, A.arr('position', p, { range: [p.indexOf(a), p.indexOf(b)], hl: { [p.indexOf(q)]: 'ok' } }), A.vars({ 'solved pieces': k })); return m + b - a; }; const r = f(0, n); A.step(`Lowest cost: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Three cuts', 'n = 10', () => run(10, [8, 2, 3]));
''',
)],
spec=r'''
A stick of length `n` must be cut at all positions in `cuts`, in any order. A cut costs the current length of the piece. Return the lowest total cost.

**Example**
```
n = 7, cuts = [1,3,4,5]   → 16
n = 9, cuts = [5,6,1,4,2] → 22
```

**Constraints**
* `1 <= cuts.length <= 100`
''',
approach=r'''
**Interval DP.** Sort the cuts and add the ends 0 and `n`. `cost[i][j]` is the cost to make all cuts strictly between the borders `i` and `j`: the length plus the minimum over the first cut `k` of `cost[i][k] + cost[k][j]`. Compute short intervals first.

* Time: **O(c³)** — `c` cuts: all intervals with all first cuts.
* Space: **O(c²)** — the table.
''',
tc="n3", sc="n2",
java=r'''
public class MinCostToCutStick {

    public int minCost(int n, int[] cuts) {
        int m = cuts.length + 2;
        int[] at = Arrays.copyOf(cuts, m);
        at[m - 1] = n;
        Arrays.sort(at);
        int[][] cost = new int[m][m];
        for (int width = 2; width < m; width++) {
            for (int i = 0; i + width < m; i++) {
                int j = i + width;
                cost[i][j] = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++)
                    cost[i][j] = Math.min(cost[i][j], cost[i][k] + cost[k][j] + at[j] - at[i]);
            }
        }
        return cost[0][m - 1];
    }
}
''',
test=r'''
class MinCostToCutStickTest {

    private final MinCostToCutStick solution = new MinCostToCutStick();

    @Test
    void examples() {
        assertEquals(16, solution.minCost(7, new int[]{1, 3, 4, 5}));
        assertEquals(22, solution.minCost(9, new int[]{5, 6, 1, 4, 2}));
        assertEquals(2, solution.minCost(2, new int[]{1}));
    }
}
''',
trace=r'''
function run(n, c) {
  const p = [0, ...c.slice().sort((a, b) => a - b), n], m = p.length, C = p.map(() => p.map(() => '')); for (let i = 0; i + 1 < m; i++) C[i][i + 1] = 0; A.step('Sorted cuts with both ends. A piece without cuts costs 0.', A.arr('position', p), A.grid('cost from border i to j', C)); for (let w = 2; w < m; w++) for (let i = 0; i + w < m; i++) { const j = i + w; let b = Infinity, q = 0; for (let k = i + 1; k < j; k++) if (C[i][k] + C[k][j] < b) { b = C[i][k] + C[k][j]; q = k; } C[i][j] = b + p[j] - p[i]; A.step(`Piece ${p[i]} to ${p[j]}: length ${p[j] - p[i]}, best first cut at ${p[q]}: ${p[j] - p[i]} + ${C[i][q]} + ${C[q][j]} = ${C[i][j]}.`, A.arr('position', p, { range: [i, j], hl: { [q]: 'ok' } }), A.grid('cost from border i to j', C, { hl: { [`${i},${j}`]: 'ok', [`${i},${q}`]: 'alt', [`${q},${j}`]: 'alt' } })); } A.step(`Lowest cost: ${C[0][m - 1]}.`, A.text('Result', C[0][m - 1], 'ok'));
}
A.scenario('Four cuts', 'n = 7', () => run(7, [1, 3, 4, 5]));
A.scenario('Three cuts', 'n = 10', () => run(10, [8, 2, 3]));
'''),

P(num=1390, slug="four-divisors", title="Four Divisors", diff="Medium", topic="Number Theory", cls="FourDivisors",
idea="Add every d to the count and sum of all its multiples; then look up each number.",
vname="Sieve of divisor sums",
variants=[dict(
name="Trial division",
idea="Find the divisor pairs of each number up to its square root.",
approach=r'''
**Pairs of divisors.** Besides 1 and the number itself, there must be exactly one more pair `d · e` with `d ≠ e`. Stop when a second one appears.

* Time: **O(n · √V)** — up to 316 divisions per number.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FourDivisors {

    public int sumFourDivisors(int[] nums) {
        int total = 0;
        for (int x : nums) {
            int pairs = 0, sum = 1 + x;
            for (int d = 2; d * d <= x && pairs < 2; d++) {
                if (x % d != 0) continue;
                pairs += d * d == x ? 2 : 1; // a square root would give an odd number of divisors
                sum += d + x / d;
            }
            if (pairs == 1) total += sum;
        }
        return total;
    }
}
''',
trace=r'''
function run(a) {
  let t = 0; A.step('Look for divisor pairs of each number.', A.arr('nums', a)); a.forEach((x, i) => { const P = []; for (let d = 1; d * d <= x; d++) if (x % d === 0) P.push(d * d === x ? `${d} × ${d}` : `${d} × ${x / d}`); const n = P.length * 2 - (Number.isInteger(Math.sqrt(x)) ? 1 : 0), D = [...Array(x).keys()].map(k => k + 1).filter(k => x % k === 0), o = n === 4; if (o) t += D.reduce((p, q) => p + q); A.step(`${x} has ${n} divisor${n === 1 ? '' : 's'}${o ? `: ${D.join(' + ')} = ${D.reduce((p, q) => p + q)}` : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('pairs', P, { noIdx: true }), A.vars({ total: t })); }); A.step(`Total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Different numbers', '[21,4,7,8,12]', () => run([21, 4, 7, 8, 12]));
''',
)],
spec=r'''
Return the sum of all divisors of those numbers in `nums` that have exactly four divisors.

**Example**
```
[21,4,7]    → 32   (1 + 3 + 7 + 21)
[21,21]     → 64
[1,2,3,4,5] → 0
```

**Constraints**
* `1 <= nums.length <= 10^4`, `1 <= nums[i] <= 10^5`
''',
approach=r'''
**Harmonic sum.** For `d = 1 … V`, visit `d, 2d, 3d, …`. This takes `V/1 + V/2 + … ≈ V ln V` steps. Afterwards, the number of divisors and their sum are known for every number.

* Time: **O(V log V + n)** — `V` is the largest number.
* Space: **O(V)** — two arrays.
''',
tc="nlogn", sc="n",
java=r'''
public class FourDivisors {

    public int sumFourDivisors(int[] nums) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1], sum = new int[max + 1];
        for (int d = 1; d <= max; d++) {
            for (int m = d; m <= max; m += d) {
                count[m]++;
                sum[m] += d;
            }
        }
        int total = 0;
        for (int x : nums) if (count[x] == 4) total += sum[x];
        return total;
    }
}
''',
test=r'''
class FourDivisorsTest {

    private final FourDivisors solution = new FourDivisors();

    @Test
    void examples() {
        assertEquals(32, solution.sumFourDivisors(new int[]{21, 4, 7}));
        assertEquals(64, solution.sumFourDivisors(new int[]{21, 21}));
        assertEquals(0, solution.sumFourDivisors(new int[]{1, 2, 3, 4, 5}));
        assertEquals(33, solution.sumFourDivisors(new int[]{8, 10, 16}));
    }
}
''',
trace=r'''
function run(a) {
  const V = Math.max(...a), c = new Array(V + 1).fill(0), s = c.slice(); c[0] = s[0] = ''; A.step(`Count divisors for all numbers up to ${V}.`, A.arr('nums', a), A.arr('divisor count', c)); for (let d = 1; d <= V; d++) { const h = {}; for (let m = d; m <= V; m += d) { c[m]++; s[m] += d; h[m] = 'ok'; } if (d <= V / 2 || d === V) A.step(d > V / 2 ? `The remaining divisors only reach themselves.` : `Divisor ${d}: visit its ${Object.keys(h).length} multiples.`, A.arr('divisor count', c, { hl: h }), A.arr('divisor sum', s, { hl: h })); } let t = 0; a.forEach((x, i) => { const o = c[x] === 4; if (o) t += s[x]; A.step(`${x} has ${c[x]} divisor${c[x] === 1 ? '' : 's'}${o ? `: add ${s[x]}` : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('divisor count', c, { hl: { [x]: 'cur' } }), A.vars({ total: t })); }); A.step(`Total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two hits', '[8,10,9,7]', () => run([8, 10, 9, 7]));
A.scenario('One hit', '[15,12,4]', () => run([15, 12, 4]));
'''),

P(num=2073, slug="time-needed-to-buy-tickets", title="Time Needed to Buy Tickets", diff="Easy", topic="Queue", cls="TicketQueue",
idea="Until person k is finished, everybody buys as many tickets as k, at most what they want.",
vname="Count what each person buys",
variants=[dict(
name="Simulate the queue",
idea="Play every second with a real queue.",
approach=r'''
**Queue of indices.** Take the front person, count one second, and put them back if they need more tickets.

* Time: **O(n · t)** — `t` is the largest number of tickets.
* Space: **O(n)** — queue and remaining tickets.
''',
tc="n2", sc="n",
java=r'''
public class TicketQueue {

    public int timeRequiredToBuy(int[] tickets, int k) {
        int[] left = tickets.clone();
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < left.length; i++) queue.add(i);
        for (int time = 1; ; time++) {
            int i = queue.poll();
            if (--left[i] > 0) queue.add(i);
            else if (i == k) return time;
        }
    }
}
''',
trace=r'''
function run(t, k) {
  const l = t.slice(), q = t.map((_, i) => i), V = h => [A.arr('tickets left', l, { hl: h }), A.arr('queue (person)', q, { noIdx: true, hl: { [q.indexOf(k)]: 'ok' } })]; A.step(`When is person ${k} finished?`, V({ [k]: 'ok' })); for (let s = 1; ; s++) { const i = q.shift(); l[i]--; if (l[i]) q.push(i); A.step(`Second ${s}: person ${i} buys a ticket and ${l[i] ? 'goes to the end' : 'leaves'}.`, V({ [i]: 'cur' })); if (i === k && !l[i]) { A.step(`${s} seconds.`, A.text('Result', s, 'ok')); return; } }
}
A.scenario('Last person', 'k = 2', () => run([2, 3, 2], 2));
''',
)],
spec=r'''
In each second, the person at the front buys one ticket and goes to the end of the line, or leaves if no more are needed. Return the time until person `k` has bought all tickets.

**Example**
```
tickets = [2,3,2], k = 2   → 6
tickets = [5,1,1,1], k = 0 → 8
```

**Constraints**
* `1 <= n, tickets[i] <= 100`
''',
approach=r'''
**Direct formula.** People up to `k` have `tickets[k]` turns before `k` is finished, those behind only `tickets[k] - 1`. Each uses at most as many turns as tickets wanted: add `min(tickets[i], turns)`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class TicketQueue {

    public int timeRequiredToBuy(int[] tickets, int k) {
        int time = 0;
        for (int i = 0; i < tickets.length; i++) time += Math.min(tickets[i], i <= k ? tickets[k] : tickets[k] - 1);
        return time;
    }
}
''',
test=r'''
class TicketQueueTest {

    private final TicketQueue solution = new TicketQueue();

    @Test
    void examples() {
        assertEquals(6, solution.timeRequiredToBuy(new int[]{2, 3, 2}, 2));
        assertEquals(8, solution.timeRequiredToBuy(new int[]{5, 1, 1, 1}, 0));
        assertEquals(1, solution.timeRequiredToBuy(new int[]{1, 9}, 0));
    }
}
''',
trace=r'''
function run(t, k) {
  let s = 0; const B = t.map(() => ''); A.step(`Person ${k} needs ${t[k]} turns.`, A.arr('tickets', t, { hl: { [k]: 'ok' } })); t.forEach((x, i) => { const r = i <= k ? t[k] : t[k] - 1; B[i] = Math.min(x, r); s += B[i]; A.step(`Person ${i} has ${r} turn${r === 1 ? '' : 's'} and wants ${x}: buys ${B[i]}.`, A.arr('tickets', t, { hl: { [k]: 'ok', [i]: 'cur' } }), A.arr('bought until then', B, { hl: { [i]: 'cur' } }), A.vars({ time: s })); }); A.step(`${s} seconds.`, A.text('Result', s, 'ok'));
}
A.scenario('Last person', 'k = 2', () => run([2, 3, 2], 2));
A.scenario('Person in the middle', 'k = 1', () => run([4, 3, 5, 1, 2], 1));
'''),

P(num=1865, slug="finding-pairs-with-a-certain-sum", title="Finding Pairs With a Certain Sum", diff="Medium", topic="Design", cls="FindSumPairs",
idea="Only nums2 changes, so keep its value counts and go through the short nums1.",
vname="Count the values of the larger array",
variants=[dict(
name="Compare all pairs",
idea="Store only the arrays and count pairs directly.",
approach=r'''
**Brute force.** `add` changes one element; `count` tests every pair.

* Time: **O(m · n)** — per `count`; `add` takes O(1).
* Space: **O(1)** — besides the given arrays.
''',
tc="n2", sc="1",
java=r'''
public class FindSumPairs {

    private final int[] nums1, nums2;

    public FindSumPairs(int[] nums1, int[] nums2) {
        this.nums1 = nums1;
        this.nums2 = nums2;
    }

    public void add(int index, int val) {
        nums2[index] += val;
    }

    public int count(int tot) {
        int pairs = 0;
        for (int x : nums1) for (int y : nums2) if (x + y == tot) pairs++;
        return pairs;
    }
}
''',
trace=r'''
function run(a, b, O) {
  b = b.slice(); A.step('Keep both arrays as they are.', A.arr('nums1', a), A.arr('nums2', b)); for (const [o, x, y] of O) { if (o === 'add') { b[x] += y; A.step(`add(${x}, ${y}).`, A.arr('nums1', a), A.arr('nums2', b, { hl: { [x]: 'cur' } })); } else { let s = 0; const h = {}; const G = a.map((p, i) => b.map((q, j) => { if (p + q === x) { s++; h[`${i},${j}`] = 'ok'; } return p + q; })); A.step(`count(${x}): compute all sums, ${s} fit.`, A.arr('nums1', a), A.arr('nums2', b), A.grid('sums', G, { hl: h }), A.text('Result', s, 'ok')); } }
}
A.scenario('Small arrays', '4 calls', () => run([5, 8], [2, 2, 1], [['count', 10], ['add', 2, 1], ['count', 10], ['count', 7]]));
''',
)],
spec=r'''
`add(index, val)` increases `nums2[index]` by `val`. `count(tot)` returns the number of pairs `(i, j)` with `nums1[i] + nums2[j] == tot`.

**Example**
```
nums1 = [1,1,2,2,2,3], nums2 = [1,4,5,2,5,4]
count(7) → 8, add(3,2), count(8) → 2, count(4) → 1
```

**Constraints**
* `nums1` up to `1000`, `nums2` up to `10^5` elements; up to `1000` calls of each method
''',
approach=r'''
**Use the different sizes.** A hash map counts the values of `nums2`. `add` lowers the count of the old value and raises that of the new one. `count` looks up `tot - x` for each `x` of the short array.

* Time: **O(m)** — per `count`, with `m` elements in `nums1`; `add` takes O(1).
* Space: **O(n)** — the counts of `nums2`.
''',
tc="n", sc="n",
java=r'''
public class FindSumPairs {

    private final int[] nums1, nums2;
    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();

    public FindSumPairs(int[] nums1, int[] nums2) {
        this.nums1 = nums1;
        this.nums2 = nums2;
        for (int x : nums2) count.merge(x, 1, Integer::sum);
    }

    public void add(int index, int val) {
        count.merge(nums2[index], -1, Integer::sum);
        nums2[index] += val;
        count.merge(nums2[index], 1, Integer::sum);
    }

    public int count(int tot) {
        int pairs = 0;
        for (int x : nums1) pairs += count.getOrDefault(tot - x, 0);
        return pairs;
    }
}
''',
test=r'''
class FindSumPairsTest {

    @Test
    void examples() {
        FindSumPairs p = new FindSumPairs(new int[]{1, 1, 2, 2, 2, 3}, new int[]{1, 4, 5, 2, 5, 4});
        assertEquals(8, p.count(7));
        p.add(3, 2);
        assertEquals(2, p.count(8));
        assertEquals(1, p.count(4));
        p.add(0, 1);
        p.add(1, 1);
        assertEquals(11, p.count(7));
    }
}
''',
trace=r'''
function run(a, b, O) {
  b = b.slice(); const C = () => { const c = {}; b.forEach(x => (c[x] = (c[x] || 0) + 1)); return c; }; A.step('Count the values of nums2.', A.arr('nums1', a), A.arr('nums2', b), A.map('count', C())); for (const [o, x, y] of O) { if (o === 'add') { const z = b[x]; b[x] += y; A.step(`add(${x}, ${y}): ${z} becomes ${b[x]}, change two counts.`, A.arr('nums2', b, { hl: { [x]: 'cur' } }), A.map('count', C(), { hl: b[x] })); } else { const c = C(), v = a.map(q => c[x - q] || 0), s = v.reduce((p, q) => p + q); A.step(`count(${x}): look up ${x} minus each element.`, A.arr('nums1', a), A.arr('partner', a.map(q => x - q)), A.arr('found', v, { hl: Object.fromEntries(v.map((q, i) => [i, q ? 'ok' : ''])) }), A.map('count', c)); A.step(`${s} pair${s === 1 ? '' : 's'} with the sum ${x}.`, A.arr('found', v), A.text('Result', s, 'ok')); } }
}
A.scenario('Count and change', '4 calls', () => run([1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4], [['count', 7], ['add', 3, 2], ['count', 8], ['count', 4]]));
A.scenario('Small arrays', '4 calls', () => run([5, 8], [2, 2, 1], [['count', 10], ['add', 2, 1], ['count', 10], ['count', 7]]));
'''),

P(num=1312, slug="minimum-insertion-steps-to-make-a-string-palindrome", title="Minimum Insertion Steps to Make a String Palindrome", diff="Hard", topic="Multidimensional DP", cls="PalindromeInsertions",
idea="Equal ends need nothing; otherwise insert a partner for one of the two ends.",
vname="Interval DP in one row",
variants=[dict(
name="Longest common subsequence with the reverse",
idea="What is common to s and its reverse is the longest palindrome inside; all other characters need a partner.",
approach=r'''
**Known problem.** The longest palindromic subsequence of `s` is the longest common subsequence of `s` and its reverse. Each of the other `n - length` characters needs one insertion.

* Time: **O(n²)** — the table.
* Space: **O(n²)** — the full table.
''',
tc="n2", sc="n2",
java=r'''
public class PalindromeInsertions {

    public int minInsertions(String s) {
        int n = s.length();
        int[][] common = new int[n + 1][n + 1];
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                if (s.charAt(i - 1) == s.charAt(n - j)) common[i][j] = common[i - 1][j - 1] + 1;
                else common[i][j] = Math.max(common[i - 1][j], common[i][j - 1]);
            }
        }
        return n - common[n][n];
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, t = [...s].reverse().join(''), C = [...Array(n + 1)].map(() => new Array(n + 1).fill(0)); A.step('Compare s with its reverse.', A.chars('s', s), A.chars('reverse', t)); for (let i = 1; i <= n; i++) { const h = {}; for (let j = 1; j <= n; j++) { if (s[i - 1] === t[j - 1]) { C[i][j] = C[i - 1][j - 1] + 1; h[`${i},${j}`] = 'ok'; } else C[i][j] = Math.max(C[i - 1][j], C[i][j - 1]); } A.step(`Row for ${s[i - 1]}: ${Object.keys(h).length} equal character${Object.keys(h).length === 1 ? '' : 's'} in the reverse.`, A.chars('s', s, { hl: { [i - 1]: 'cur' } }), A.grid('common length', C, { hl: h })); } A.step(`Longest palindrome inside: ${C[n][n]}. ${n} − ${C[n][n]} = ${n - C[n][n]} insertions.`, A.text('Result', n - C[n][n], 'ok'));
}
A.scenario('Two insertions', '"mbadm"', () => run('mbadm'));
''',
)],
spec=r'''
In one step, insert any character at any position. Return the fewest steps to make `s` a palindrome.

**Example**
```
"zzazz"    → 0
"mbadm"    → 2
"leetcode" → 5
```

**Constraints**
* `1 <= s.length <= 500`
''',
approach=r'''
**Substrings.** `steps(i, j)` is the result for `s[i..j]`. If both ends are equal, it is `steps(i + 1, j - 1)`; otherwise `1 + min(steps(i + 1, j), steps(i, j - 1))`. Going through `i` from the end, one row and the old diagonal value are enough.

* Time: **O(n²)** — all substrings.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class PalindromeInsertions {

    public int minInsertions(String s) {
        int n = s.length();
        int[] steps = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int diagonal = 0; // steps(i + 1, j - 1)
            for (int j = i + 1; j < n; j++) {
                int old = steps[j];
                steps[j] = s.charAt(i) == s.charAt(j) ? diagonal : 1 + Math.min(old, steps[j - 1]);
                diagonal = old;
            }
        }
        return steps[n - 1];
    }
}
''',
test=r'''
class PalindromeInsertionsTest {

    private final PalindromeInsertions solution = new PalindromeInsertions();

    @Test
    void examples() {
        assertEquals(0, solution.minInsertions("zzazz"));
        assertEquals(2, solution.minInsertions("mbadm"));
        assertEquals(5, solution.minInsertions("leetcode"));
        assertEquals(0, solution.minInsertions("a"));
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, r = new Array(n).fill(0); A.step('Start with the last character. Entry j is the result for the substring from i to j.', A.chars('s', s), A.arr('steps', r)); for (let i = n - 1; i >= 0; i--) { let d = 0; const h = {}, q = []; for (let j = i + 1; j < n; j++) { const o = r[j], e = s[i] === s[j]; if (e) q.push(s.slice(i, j + 1)); r[j] = e ? d : 1 + Math.min(o, r[j - 1]); h[j] = e ? 'ok' : 'cur'; d = o; } if (i < n - 1) A.step(`Start ${i} (${s[i]}): ${q.length ? `equal ends in ${q.join(', ')}` : 'no equal end'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('steps', r, { hl: h, range: [i, n - 1] })); } A.step(`${r[n - 1]} step${r[n - 1] === 1 ? '' : 's'} for the whole string.`, A.arr('steps', r, { hl: { [n - 1]: 'ok' } }), A.text('Result', r[n - 1], 'ok'));
}
A.scenario('Two insertions', '"mbadm"', () => run('mbadm'));
A.scenario('A longer word', '"leetcode"', () => run('leetcode'));
'''),

P(num=1647, slug="minimum-deletions-to-make-character-frequencies-unique", title="Minimum Deletions to Make Character Frequencies Unique", diff="Medium", topic="Greedy", cls="UniqueFrequencies",
idea="In falling order, each frequency must be smaller than the one before it.",
vname="Sorted frequencies with a limit",
variants=[dict(
name="Set of used frequencies",
idea="Lower each frequency until it is unused.",
approach=r'''
**No sorting.** Take the letters in any order. While the frequency is already taken, delete one more character. The order does not change the total number of deletions.

* Time: **O(n)** — at most `n` deletions in total.
* Space: **O(1)** — at most 26 values in the set.
''',
tc="n", sc="1",
java=r'''
public class UniqueFrequencies {

    public int minDeletions(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        MyHashSet<Integer> used = new MyHashSet<>();
        int deletions = 0;
        for (int f : count) {
            for (; f > 0 && used.contains(f); f--) deletions++;
            if (f > 0) used.add(f);
        }
        return deletions;
    }
}
''',
trace=r'''
function run(s) {
  const c = {}; [...s].sort().forEach(x => (c[x] = (c[x] || 0) + 1)); const U = new Set(); let d = 0; A.step('Count the letters.', A.chars('s', s), A.map('frequency', c)); for (const k of Object.keys(c)) { const o = c[k]; while (c[k] && U.has(c[k])) { c[k]--; d++; } if (c[k]) U.add(c[k]); A.step(o === c[k] ? `${k}: frequency ${o} is free.` : `${k}: ${o} is taken, delete ${o - c[k]} to get ${c[k]}.`, A.map('frequency', c, { hl: k }), A.hashTable('used', U, { hl: c[k] }), A.vars({ deletions: d })); } A.step(`${d} deletions.`, A.text('Result', d, 'ok'));
}
A.scenario('Two equal frequencies', '"aaabbbcc"', () => run('aaabbbcc'));
''',
)],
spec=r'''
Delete as few characters as possible so that no two different letters have the same frequency. Return the number of deletions.

**Example**
```
"aab"      → 0
"aaabbbcc" → 2
"ceabaacb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, lowercase letters
''',
approach=r'''
**Falling limits.** Sort the 26 frequencies. From the largest on, a letter may keep at most one less than the previous letter kept, but never less than 0. Everything above is deleted.

* Time: **O(n)** — counting; sorting 26 numbers is constant.
* Space: **O(1)** — 26 counters.
''',
tc="n", sc="1",
java=r'''
public class UniqueFrequencies {

    public int minDeletions(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        Arrays.sort(count);
        int deletions = 0, limit = Integer.MAX_VALUE;
        for (int i = 25; i >= 0; i--) {
            int keep = Math.min(count[i], limit);
            deletions += count[i] - keep;
            limit = Math.max(0, keep - 1);
        }
        return deletions;
    }
}
''',
test=r'''
class UniqueFrequenciesTest {

    private final UniqueFrequencies solution = new UniqueFrequencies();

    @Test
    void examples() {
        assertEquals(0, solution.minDeletions("aab"));
        assertEquals(2, solution.minDeletions("aaabbbcc"));
        assertEquals(2, solution.minDeletions("ceabaacb"));
        assertEquals(3, solution.minDeletions("abcd"));
    }
}
''',
trace=r'''
function run(s) {
  const c = {}; [...s].forEach(x => (c[x] = (c[x] || 0) + 1)); const E = Object.entries(c).sort((a, b) => b[1] - a[1]), F = E.map(e => e[1]); let l = Infinity, d = 0; A.step('Count the letters and sort by frequency.', A.chars('s', s), A.arr('letter', E.map(e => e[0]), { noIdx: true }), A.arr('frequency', F, { noIdx: true })); F.forEach((f, i) => { const k = Math.min(f, l); d += f - k; F[i] = k; A.step(`${E[i][0]}: ${l === Infinity ? 'no limit' : `at most ${l}`}, ${f === k ? `keep all ${f}` : `delete ${f - k}, keep ${k}`}.`, A.arr('letter', E.map(e => e[0]), { noIdx: true, hl: { [i]: 'cur' } }), A.arr('frequency', F, { noIdx: true, hl: { [i]: f === k ? 'ok' : 'bad' } }), A.vars({ deletions: d })); l = Math.max(0, k - 1); }); A.step(`${d} deletions.`, A.text('Result', d, 'ok'));
}
A.scenario('Two equal frequencies', '"aaabbbcc"', () => run('aaabbbcc'));
A.scenario('Frequencies down to zero', '"abcdd"', () => run('abcdd'));
'''),

P(num=3034, slug="number-of-subarrays-that-match-a-pattern-i", title="Number of Subarrays That Match a Pattern I", diff="Medium", topic="String Matching", cls="MatchPattern",
idea="Compare neighbours to get a sequence of -1, 0 and 1 and search the pattern in it.",
vname="Search with the KMP algorithm",
variants=[dict(
name="Compare at every start",
idea="Check the whole pattern for each start.",
approach=r'''
**Brute force.** Stop at the first difference.

* Time: **O(n · m)** — up to `m` comparisons per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MatchPattern {

    public int countMatchingSubarrays(int[] nums, int[] pattern) {
        int count = 0;
        for (int i = 0; i + pattern.length < nums.length; i++) {
            int k = 0;
            while (k < pattern.length && Integer.compare(nums[i + k + 1], nums[i + k]) == pattern[k]) k++;
            if (k == pattern.length) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(a, p) {
  let c = 0; const C = { 1: '↑', 0: '=', '-1': '↓' }; A.step('Test the pattern at each start.', A.arr('nums', a), A.chars('pattern', p.map(x => C[x]))); for (let i = 0; i + p.length < a.length; i++) { let k = 0; while (k < p.length && Math.sign(a[i + k + 1] - a[i + k]) === p[k]) k++; const o = k === p.length; if (o) c++; A.step(o ? `Start ${i}: everything matches.` : `Start ${i}: ${a[i + k]} to ${a[i + k + 1]} is not ${C[p[k]]}.`, A.arr('nums', a, { range: [i, i + p.length], hl: o ? Object.fromEntries([...Array(p.length + 1).keys()].map(j => [i + j, 'ok'])) : { [i + k]: 'bad', [i + k + 1]: 'bad' } }), A.vars({ count: c })); } A.step(`${c} matching subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Up, equal, down', '8 numbers', () => run([1, 4, 4, 1, 3, 5, 5, 3], [1, 0, -1]));
''',
)],
spec=r'''
`pattern[k]` is 1, 0 or -1 for "next element is larger, equal, smaller". Return how many subarrays of `nums` of length `m + 1` match the pattern of length `m`.

**Example**
```
[1,2,3,4,5,6], pattern = [1,1]       → 4
[1,4,4,1,3,5,5,3], pattern = [1,0,-1] → 2
```

**Constraints**
* `2 <= n <= 100`, `1 <= m < n`
''',
approach=r'''
**String matching.** The signs of the differences form a "text" in which the pattern is searched. KMP precomputes for every pattern prefix the longest proper prefix that is also its suffix; after a mismatch or a hit, the search goes on from there without moving back in the text.

* Time: **O(n + m)** — the text pointer never goes back.
* Space: **O(m)** — the border table.
''',
tc="n", sc="n",
java=r'''
public class MatchPattern {

    public int countMatchingSubarrays(int[] nums, int[] pattern) {
        int m = pattern.length, count = 0;
        int[] border = new int[m];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && pattern[i] != pattern[k]) k = border[k - 1];
            if (pattern[i] == pattern[k]) k++;
            border[i] = k;
        }
        for (int i = 1, k = 0; i < nums.length; i++) {
            int sign = Integer.compare(nums[i], nums[i - 1]);
            while (k > 0 && (k == m || sign != pattern[k])) k = border[k - 1];
            if (sign == pattern[k]) k++;
            if (k == m) count++;
        }
        return count;
    }
}
''',
test=r'''
class MatchPatternTest {

    private final MatchPattern solution = new MatchPattern();

    @Test
    void examples() {
        assertEquals(4, solution.countMatchingSubarrays(new int[]{1, 2, 3, 4, 5, 6}, new int[]{1, 1}));
        assertEquals(2, solution.countMatchingSubarrays(new int[]{1, 4, 4, 1, 3, 5, 5, 3}, new int[]{1, 0, -1}));
        assertEquals(2, solution.countMatchingSubarrays(new int[]{3, 3, 2, 2}, new int[]{0}));
    }
}
''',
trace=r'''
function run(a, p) {
  const m = p.length, B = [0], S = a.slice(1).map((x, i) => Math.sign(x - a[i])), C = { 1: '↑', 0: '=', '-1': '↓' }, T = S.map(x => C[x]), P = p.map(x => C[x]); for (let i = 1, k = 0; i < m; i++) { while (k && p[i] !== p[k]) k = B[k - 1]; if (p[i] === p[k]) k++; B[i] = k; } A.step('Translate the numbers into signs between neighbours.', A.arr('nums', a), A.chars('signs', T), A.chars('pattern', P)); A.step('Border table: how much of the pattern can be kept after a mismatch.', A.chars('pattern', P), A.arr('border', B)); let k = 0, c = 0; S.forEach((s, i) => { const o = k; while (k && (k === m || s !== p[k])) k = B[k - 1]; const f = o !== k; if (s === p[k]) k++; if (k === m) c++; A.step(`Sign ${T[i]}: ${f ? `fall back from ${o} matched signs, ` : ''}${k === m ? 'the whole pattern matches' : `${k} sign${k === 1 ? '' : 's'} matched`}.`, A.chars('signs', T, { range: [i - k + 1, i], hl: { [i]: k === m ? 'ok' : k ? 'cur' : 'bad' } }), A.chars('pattern', P, { hl: Object.fromEntries([...Array(k).keys()].map(j => [j, 'ok'])) }), A.vars({ count: c })); }); A.step(`${c} matching subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Overlapping matches', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6], [1, 1]));
A.scenario('Up, equal, down', '8 numbers', () => run([1, 4, 4, 1, 3, 5, 5, 3], [1, 0, -1]));
'''),

P(num=2529, slug="maximum-count-of-positive-integer-and-negative-integer", title="Maximum Count of Positive Integer and Negative Integer", diff="Easy", topic="Binary Search", cls="PositiveNegativeCount",
idea="The first number that is not negative and the first positive one give both counts.",
vname="Two borders by binary search",
variants=[dict(
name="Count in one pass",
idea="Look at the sign of each number.",
approach=r'''
**Simple loop.** Works for unsorted arrays as well.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PositiveNegativeCount {

    public int maximumCount(int[] nums) {
        int positive = 0, negative = 0;
        for (int x : nums) {
            if (x > 0) positive++;
            if (x < 0) negative++;
        }
        return Math.max(positive, negative);
    }
}
''',
trace=r'''
function run(a) {
  let p = 0, n = 0; A.step('Count both signs.', A.arr('nums', a)); a.forEach((x, i) => { if (x > 0) p++; if (x < 0) n++; A.step(`${x} is ${x > 0 ? 'positive' : x < 0 ? 'negative' : 'neither'}.`, A.arr('nums', a, { hl: { [i]: x > 0 ? 'ok' : x < 0 ? 'alt' : 'bad' } }), A.vars({ positive: p, negative: n })); }); A.step(`Larger count: ${Math.max(p, n)}.`, A.text('Result', Math.max(p, n), 'ok'));
}
A.scenario('Zeros in the middle', '7 numbers', () => run([-3, -2, -1, 0, 0, 1, 2]));
''',
)],
spec=r'''
`nums` is sorted in ascending order. Return the larger of the number of positive and the number of negative integers (0 is neither).

**Example**
```
[-2,-1,-1,1,2,3]   → 3
[-3,-2,-1,0,0,1,2] → 3
[5,20,66,1314]     → 4
```

**Constraints**
* `1 <= nums.length <= 2000`
''',
approach=r'''
**Lower bound.** The index of the first element `>= 0` is the number of negative ones. The number of positive ones is `n` minus the index of the first element `>= 1`.

* Time: **O(log n)** — two binary searches.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class PositiveNegativeCount {

    public int maximumCount(int[] nums) {
        return Math.max(firstAtLeast(nums, 0), nums.length - firstAtLeast(nums, 1));
    }

    private int firstAtLeast(int[] nums, int target) {
        int lo = 0, hi = nums.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] >= target) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
test=r'''
class PositiveNegativeCountTest {

    private final PositiveNegativeCount solution = new PositiveNegativeCount();

    @Test
    void examples() {
        assertEquals(3, solution.maximumCount(new int[]{-2, -1, -1, 1, 2, 3}));
        assertEquals(3, solution.maximumCount(new int[]{-3, -2, -1, 0, 0, 1, 2}));
        assertEquals(4, solution.maximumCount(new int[]{5, 20, 66, 1314}));
        assertEquals(0, solution.maximumCount(new int[]{0, 0}));
    }
}
''',
trace=r'''
function run(a) {
  A.step('The array is sorted: find two borders.', A.arr('nums', a)); const f = t => { let l = 0, h = a.length; while (l < h) { const m = (l + h) >> 1, o = a[m] >= t; A.step(`First element ≥ ${t}: ${a[m]} is ${o ? 'large enough, go left' : 'too small, go right'}.`, A.arr('nums', a, { range: [l, h - 1], hl: { [m]: o ? 'ok' : 'bad' } })); if (o) h = m; else l = m + 1; } return l; }; const p = f(0), q = f(1); A.step(`${p} negative, ${a.length} − ${q} = ${a.length - q} positive.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, i < p ? 'alt' : i >= q ? 'ok' : ''])) })); A.step(`Larger count: ${Math.max(p, a.length - q)}.`, A.text('Result', Math.max(p, a.length - q), 'ok'));
}
A.scenario('Zeros in the middle', '7 numbers', () => run([-3, -2, -1, 0, 0, 1, 2]));
A.scenario('Only positive numbers', '4 numbers', () => run([5, 20, 66, 1314]));
'''),

P(num=539, slug="minimum-time-difference", title="Minimum Time Difference", diff="Medium", topic="Sorting", cls="MinimumTimeDifference",
idea="A day has only 1440 minutes, so marks replace sorting.",
vname="Mark the minutes of the day",
variants=[dict(
name="Sort the times",
idea="After sorting, only neighbours can be closest.",
approach=r'''
**Independent of the range.** Convert to minutes, sort, compare neighbours, and finally the last with the first plus one day.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the minutes.
''',
tc="nlogn", sc="n",
java=r'''
public class MinimumTimeDifference {

    public int findMinDifference(List<String> timePoints) {
        int n = timePoints.size();
        int[] minutes = new int[n];
        for (int i = 0; i < n; i++) {
            String[] t = timePoints.get(i).split(":");
            minutes[i] = 60 * Integer.parseInt(t[0]) + Integer.parseInt(t[1]);
        }
        Arrays.sort(minutes);
        int best = minutes[0] + 1440 - minutes[n - 1];
        for (int i = 1; i < n; i++) best = Math.min(best, minutes[i] - minutes[i - 1]);
        return best;
    }
}
''',
trace=r'''
function run(T) {
  const M = T.map(t => +t.slice(0, 2) * 60 + +t.slice(3)); A.step('Convert the times into minutes.', A.arr('times', T, { noIdx: true }), A.arr('minutes', M, { noIdx: true })); M.sort((a, b) => a - b); let b = M[0] + 1440 - M.at(-1); A.step(`Sort. Across midnight, the difference is ${b}.`, A.arr('minutes', M, { noIdx: true, hl: { 0: 'alt', [M.length - 1]: 'alt' } }), A.vars({ best: b })); for (let i = 1; i < M.length; i++) { b = Math.min(b, M[i] - M[i - 1]); A.step(`${M[i]} − ${M[i - 1]} = ${M[i] - M[i - 1]}.`, A.arr('minutes', M, { noIdx: true, hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Across midnight', '4 times', () => run(['23:50', '08:15', '00:05', '13:40']));
''',
)],
spec=r'''
Return the smallest difference in minutes between any two of the times `"HH:MM"`. The clock wraps around at midnight.

**Example**
```
["23:59","00:00"]         → 1
["00:00","23:59","00:00"] → 0
```

**Constraints**
* `2 <= timePoints.length <= 2 * 10^4`
''',
approach=r'''
**Buckets.** Mark every minute that occurs; a minute that is marked twice gives 0. Then walk through the day and compare neighbouring marks. The last and the first mark are neighbours across midnight.

* Time: **O(n)** — plus a walk over 1440 minutes.
* Space: **O(1)** — 1440 marks.
''',
tc="n", sc="1",
java=r'''
public class MinimumTimeDifference {

    public int findMinDifference(List<String> timePoints) {
        boolean[] marked = new boolean[1440];
        for (String t : timePoints) {
            int minute = 60 * Integer.parseInt(t.substring(0, 2)) + Integer.parseInt(t.substring(3));
            if (marked[minute]) return 0;
            marked[minute] = true;
        }
        int first = -1, last = -1, best = 1440;
        for (int minute = 0; minute < 1440; minute++) {
            if (!marked[minute]) continue;
            if (first < 0) first = minute;
            else best = Math.min(best, minute - last);
            last = minute;
        }
        return Math.min(best, first + 1440 - last);
    }
}
''',
test=r'''
class MinimumTimeDifferenceTest {

    private final MinimumTimeDifference solution = new MinimumTimeDifference();

    @Test
    void examples() {
        assertEquals(1, solution.findMinDifference(List.of("23:59","00:00")));
        assertEquals(0, solution.findMinDifference(List.of("00:00","23:59","00:00")));
        assertEquals(147, solution.findMinDifference(List.of("05:31","22:08","00:35")));
        assertEquals(720, solution.findMinDifference(List.of("12:00","00:00")));
    }
}
''',
trace=r'''
function run(T) {
  const M = T.map(t => +t.slice(0, 2) * 60 + +t.slice(3)), S = []; const F = m => `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`; A.step('Translate each time into minutes since midnight.', A.arr('times', T, { noIdx: true })); for (let i = 0; i < T.length; i++) { if (S.includes(M[i])) { A.step(`Minute ${M[i]} is marked already.`, A.arr('times', T, { noIdx: true, hl: { [i]: 'ok' } })); A.step('Two equal times.', A.text('Result', 0, 'ok')); return; } S.push(M[i]); A.step(`Mark minute ${M[i]}.`, A.arr('times', T, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('marked minutes', S.slice().sort((a, b) => a - b), { noIdx: true })); } S.sort((a, b) => a - b); let b = 1440; for (let i = 1; i < S.length; i++) { b = Math.min(b, S[i] - S[i - 1]); A.step(`${F(S[i - 1])} to ${F(S[i])}: ${S[i] - S[i - 1]} minutes.`, A.arr('marked minutes', S, { noIdx: true, hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ best: b })); } const w = S[0] + 1440 - S.at(-1); b = Math.min(b, w); A.step(`Across midnight, ${F(S.at(-1))} to ${F(S[0])}: ${w} minutes.`, A.arr('marked minutes', S, { noIdx: true, hl: { 0: 'alt', [S.length - 1]: 'alt' } }), A.vars({ best: b })); A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Across midnight', '4 times', () => run(['23:50', '08:15', '00:05', '13:40']));
A.scenario('Equal times', '3 times', () => run(['07:30', '23:59', '07:30']));
'''),

P(num=3186, slug="maximum-total-damage-with-spell-casting", title="Maximum Total Damage With Spell Casting", diff="Medium", topic="1D DP", cls="MaximumSpellDamage",
idea="Like House Robber over the different damage values, with a gap of more than 2.",
vname="Sorted values with a second pointer",
variants=[dict(
name="Sorted map with a search",
idea="Keep the best result for each value in a TreeMap and search the last allowed one.",
approach=r'''
**floorEntry.** A `TreeMap` counts the copies. A second one stores the best total up to each value; `floorEntry(d - 3)` finds the last value that does not conflict.

* Time: **O(n log n)** — tree operations.
* Space: **O(n)** — two maps.
''',
tc="nlogn", sc="n",
java=r'''
public class MaximumSpellDamage {

    public long maximumTotalDamage(int[] power) {
        TreeMap<Integer, Long> sum = new TreeMap<>(), best = new TreeMap<>();
        for (int p : power) sum.merge(p, (long) p, Long::sum);
        long result = 0;
        for (int d : sum.keySet()) {
            Map.Entry<Integer, Long> before = best.floorEntry(d - 3);
            result = Math.max(result, sum.get(d) + (before == null ? 0 : before.getValue()));
            best.put(d, result);
        }
        return result;
    }
}
''',
trace=r'''
function run(p) {
  const S = {}; p.slice().sort((x, y) => x - y).forEach(x => (S[x] = (S[x] || 0) + x)); const B = {}; let r = 0; A.step('Sum of all copies by damage, sorted.', A.arr('power', p), A.map('sum', S)); for (const d of Object.keys(S).map(Number)) { const f = Object.keys(B).map(Number).filter(x => x <= d - 3).at(-1), t = S[d] + (f === undefined ? 0 : B[f]); r = Math.max(r, t); B[d] = r; A.step(`Damage ${d}: ${f === undefined ? `nothing up to ${d - 3}` : `the last entry up to ${d - 3} is ${f} with ${B[f]}`}; total ${t}, best ${r}.`, A.map('sum', S, { hl: d }), A.map('best up to here', B, { hl: d })); } A.step(`Largest total damage: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two groups of copies', '[7,1,6,6]', () => run([7, 1, 6, 6]));
''',
)],
spec=r'''
If a spell with damage `d` is cast, no spell with damage `d - 2`, `d - 1`, `d + 1` or `d + 2` may be cast; equal ones are allowed. Return the largest total damage.

**Example**
```
[1,1,3,4] → 6   (1 + 1 + 4)
[7,1,6,6] → 13  (1 + 6 + 6)
```

**Constraints**
* `1 <= power.length <= 10^5`, `1 <= power[i] <= 10^9`
''',
approach=r'''
**Take or skip a value.** Sort and group equal values. `best[i]` uses the first `i` spells. For a group that ends at `i`, either skip it or take all its copies and add the best result from values smaller than `d - 2`. The pointer to these values only moves forward.

* Time: **O(n log n)** — sorting; the DP is linear.
* Space: **O(n)** — sorted copy and table.
''',
tc="nlogn", sc="n",
java=r'''
public class MaximumSpellDamage {

    public long maximumTotalDamage(int[] power) {
        int[] a = power.clone();
        Arrays.sort(a);
        int n = a.length;
        long[] best = new long[n + 1];
        for (int i = 0, allowed = 0; i < n; ) {
            int j = i;
            while (j < n && a[j] == a[i]) j++;
            while (a[allowed] < a[i] - 2) allowed++;
            long total = Math.max(best[i], best[allowed] + (long) (j - i) * a[i]);
            while (i < j) best[++i] = i == j ? total : best[i - 1];
        }
        return best[n];
    }
}
''',
test=r'''
class MaximumSpellDamageTest {

    private final MaximumSpellDamage solution = new MaximumSpellDamage();

    @Test
    void examples() {
        assertEquals(6L, solution.maximumTotalDamage(new int[]{1, 1, 3, 4}));
        assertEquals(13L, solution.maximumTotalDamage(new int[]{7, 1, 6, 6}));
        assertEquals(3000000000L, solution.maximumTotalDamage(new int[]{1000000000, 1000000000, 1000000000}));
        assertEquals(26L, solution.maximumTotalDamage(new int[]{5, 9, 2, 10, 2, 1, 6, 6, 3}));
    }
}
''',
trace=r'''
function run(p) {
  const a = p.slice().sort((x, y) => x - y), K = [...new Set(a)], S = K.map(k => k * a.filter(x => x === k).length), B = []; A.step('Sort and group equal damages.', A.arr('power', a), A.arr('damage', K, { noIdx: true }), A.arr('group sum', S, { noIdx: true })); let q = 0; K.forEach((k, i) => { while (K[q] < k - 2) q++; const t = (q ? B[q - 1] : 0) + S[i], s = i ? B[i - 1] : 0; B[i] = Math.max(t, s); A.step(`Damage ${k}: take ${S[i]} + ${q ? B[q - 1] : 0} = ${t}, or skip with ${s}.`, A.arr('damage', K, { noIdx: true, hl: { ...(q ? { [q - 1]: 'alt' } : {}), [i]: t > s ? 'ok' : 'bad' } }), A.arr('group sum', S, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('best so far', B, { noIdx: true, hl: { [i]: 'ok' } })); }); A.step(`Largest total damage: ${B.at(-1)}.`, A.text('Result', B.at(-1), 'ok'));
}
A.scenario('Two groups of copies', '[7,1,6,6]', () => run([7, 1, 6, 6]));
A.scenario('Many values', '9 spells', () => run([5, 9, 2, 10, 2, 1, 6, 6, 3]));
'''),

P(num=2594, slug="minimum-time-to-repair-cars", title="Minimum Time to Repair Cars", diff="Medium", topic="Binary Search", cls="RepairCars",
idea="In a given time, a mechanic of rank r repairs the square root of time / r cars.",
vname="Search the time",
variants=[dict(
name="Assign one car after another",
idea="Give each car to the mechanic who would finish it first.",
approach=r'''
**Heap.** The heap is ordered by the time at which a mechanic would be finished with one more car. Take the top, give the car, and insert the next time `r · (n + 1)²`. The time of the last car is the answer.

* Time: **O(c log m)** — one heap operation per car.
* Space: **O(m)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class RepairCars {

    public long repairCars(int[] ranks, int cars) {
        PriorityQueue<long[]> next = new PriorityQueue<>(Comparator.comparingLong(a -> a[0])); // time, rank, cars
        for (int r : ranks) next.add(new long[]{r, r, 1});
        long time = 0;
        for (int i = 0; i < cars; i++) {
            long[] m = next.poll();
            time = m[0];
            m[2]++;
            m[0] = m[1] * m[2] * m[2];
            next.add(m);
        }
        return time;
    }
}
''',
trace=r'''
function run(R, c) {
  const n = R.map(() => 0), T = () => R.map((r, i) => r * (n[i] + 1) ** 2); let t = 0; A.step('When would each mechanic finish one more car?', A.arr('ranks', R), A.arr('time with one more car', T())); for (let k = 1; k <= c; k++) { const x = T(), i = x.indexOf(Math.min(...x)); t = x[i]; n[i]++; A.step(`Car ${k}: the mechanic of rank ${R[i]} finishes it at ${t}.`, A.arr('cars', n, { hl: { [i]: 'ok' } }), A.arr('time with one more car', T(), { hl: { [i]: 'cur' } })); } A.step(`${t} minutes.`, A.text('Result', t, 'ok'));
}
A.scenario('Four mechanics', '10 cars', () => run([4, 2, 3, 1], 10));
''',
)],
spec=r'''
A mechanic of rank `r` repairs `n` cars in `r · n²` minutes. All work at the same time. Return the shortest time to repair `cars` cars.

**Example**
```
ranks = [4,2,3,1], cars = 10 → 16
ranks = [5,1,8], cars = 6    → 16
```

**Constraints**
* `1 <= ranks.length <= 10^5`, `1 <= ranks[i] <= 100`, `1 <= cars <= 10^6`
''',
approach=r'''
**Binary search on the answer.** For a time `t`, add `⌊√(t / r)⌋` over all mechanics. More time never means fewer cars. The first mechanic alone needs `r · cars²` minutes, which is an upper bound.

* Time: **O(m log(r · c²))** — `m` mechanics, `c` cars; at most 47 rounds.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class RepairCars {

    public long repairCars(int[] ranks, int cars) {
        long lo = 1, hi = (long) ranks[0] * cars * cars;
        while (lo < hi) {
            long time = (lo + hi) >>> 1, repaired = 0;
            for (int r : ranks) repaired += (long) Math.sqrt((double) (time / r));
            if (repaired >= cars) hi = time;
            else lo = time + 1;
        }
        return lo;
    }
}
''',
test=r'''
class RepairCarsTest {

    private final RepairCars solution = new RepairCars();

    @Test
    void examples() {
        assertEquals(16L, solution.repairCars(new int[]{4, 2, 3, 1}, 10));
        assertEquals(16L, solution.repairCars(new int[]{5, 1, 8}, 6));
        assertEquals(100000000000000L, solution.repairCars(new int[]{100}, 1000000));
    }
}
''',
trace=r'''
function run(R, c) {
  let l = 1, h = R[0] * c * c; A.step(`The first mechanic alone needs ${h} minutes.`, A.arr('ranks', R), A.vars({ low: l, high: h })); while (l < h) { const t = Math.floor((l + h) / 2), n = R.map(r => Math.floor(Math.sqrt(t / r))), s = n.reduce((x, y) => x + y), o = s >= c; A.step(`${t} minutes: ${s} cars. ${o ? 'Enough, try less time.' : 'Not enough.'}`, A.arr('ranks', R), A.arr('cars repaired', n, { hl: Object.fromEntries(n.map((x, i) => [i, x ? 'ok' : ''])) }), A.vars({ low: l, high: h })); if (o) h = t; else l = t + 1; } A.step(`${l} minutes.`, A.text('Result', l, 'ok'));
}
A.scenario('Four mechanics', '10 cars', () => run([4, 2, 3, 1], 10));
A.scenario('Three mechanics', '6 cars', () => run([5, 1, 8], 6));
'''),

P(num=2520, slug="count-the-digits-that-divide-a-number", title="Count the Digits That Divide a Number", diff="Easy", topic="Math", cls="DigitsThatDivide",
idea="Take the last digit with modulo 10 until nothing is left.",
vname="Split off the digits",
variants=[dict(
name="Count each digit once",
idea="Test the digits 1 to 9 once and add how often each occurs.",
approach=r'''
**Ten counters.** Count the digits first. At most nine divisions are needed, however long the number is.

* Time: **O(log num)** — one step per digit, plus nine tests.
* Space: **O(1)** — ten counters.
''',
tc="logn", sc="1",
java=r'''
public class DigitsThatDivide {

    public int countDigits(int num) {
        int[] times = new int[10];
        for (char c : String.valueOf(num).toCharArray()) times[c - '0']++;
        int count = 0;
        for (int d = 1; d < 10; d++) if (times[d] > 0 && num % d == 0) count += times[d];
        return count;
    }
}
''',
trace=r'''
function run(n) {
  const t = new Array(10).fill(0); [...String(n)].forEach(c => t[+c]++); let c = 0; A.step('Count how often each digit occurs.', A.chars('num', String(n)), A.arr('times', t)); for (let d = 1; d < 10; d++) { if (!t[d]) continue; const o = n % d === 0; if (o) c += t[d]; A.step(`${d} occurs ${t[d]} time${t[d] > 1 ? 's' : ''} and ${o ? 'divides' : 'does not divide'} ${n}.`, A.arr('times', t, { hl: { [d]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} digit${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Repeated digits', '1121224', () => run(1121224));
''',
)],
spec=r'''
Return how many digits of `num` divide `num`; repeated digits count each time. `num` contains no 0.

**Example**
```
7    → 1
121  → 2
1248 → 4
```

**Constraints**
* `1 <= num <= 10^9`
''',
approach=r'''
**Modulo and division.** `rest % 10` is the last digit, `rest / 10` removes it. Test each digit against the original number.

* Time: **O(log num)** — one step per digit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class DigitsThatDivide {

    public int countDigits(int num) {
        int count = 0;
        for (int rest = num; rest > 0; rest /= 10) if (num % (rest % 10) == 0) count++;
        return count;
    }
}
''',
test=r'''
class DigitsThatDivideTest {

    private final DigitsThatDivide solution = new DigitsThatDivide();

    @Test
    void examples() {
        assertEquals(1, solution.countDigits(7));
        assertEquals(2, solution.countDigits(121));
        assertEquals(4, solution.countDigits(1248));
        assertEquals(0, solution.countDigits(757));
    }
}
''',
trace=r'''
function run(n) {
  let c = 0, r = n; const s = String(n); let i = s.length - 1; A.step(`Test each digit of ${n}.`, A.chars('num', s), A.vars({ rest: r })); while (r) { const d = r % 10, o = n % d === 0; if (o) c++; r = Math.floor(r / 10); A.step(`${n} mod ${d} = ${n % d}: ${d} ${o ? 'divides it' : 'does not divide it'}.`, A.chars('num', s, { hl: { [i--]: o ? 'ok' : 'bad' } }), A.vars({ rest: r, count: c })); } A.step(`${c} digit${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('All digits divide', '1248', () => run(1248));
A.scenario('Some digits divide', '3672', () => run(3672));
'''),

P(num=966, slug="vowel-spellchecker", title="Vowel Spellchecker", diff="Medium", topic="Hash Map", cls="VowelSpellchecker",
idea="Exact words, words in lower case, and words with masked vowels each get their own table.",
vname="Three lookups",
variants=[dict(
name="Compare with every word",
idea="Go through the word list for each query and rule.",
approach=r'''
**Without tables.** Keep the first match under each rule while scanning; an exact match ends the search.

* Time: **O(w · q)** — every query with every word.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class VowelSpellchecker {

    public String[] spellchecker(String[] wordlist, String[] queries) {
        String[] out = new String[queries.length];
        for (int i = 0; i < out.length; i++) {
            String q = queries[i], lower = null, masked = null, exact = null;
            for (String w : wordlist) {
                if (w.equals(q)) exact = w;
                if (lower == null && w.equalsIgnoreCase(q)) lower = w;
                if (masked == null && similar(w, q)) masked = w;
            }
            out[i] = exact != null ? exact : lower != null ? lower : masked != null ? masked : "";
        }
        return out;
    }

    private boolean similar(String a, String b) {
        if (a.length() != b.length()) return false;
        for (int i = 0; i < a.length(); i++) {
            char x = Character.toLowerCase(a.charAt(i)), y = Character.toLowerCase(b.charAt(i));
            if (x != y && ("aeiou".indexOf(x) < 0 || "aeiou".indexOf(y) < 0)) return false;
        }
        return true;
    }
}
''',
trace=r'''
function run(W, Q) {
  const m = w => w.toLowerCase().replace(/[aeiou]/g, '*'), o = []; A.step('Compare each query with the whole list.', A.arr('wordlist', W), A.arr('queries', Q)); Q.forEach((q, i) => { const a = W.indexOf(q), b = W.findIndex(w => w.toLowerCase() === q.toLowerCase()), c = W.findIndex(w => m(w) === m(q)), k = a >= 0 ? a : b >= 0 ? b : c; o.push(k < 0 ? '""' : W[k]); A.step(k < 0 ? `"${q}": no word is similar.` : `"${q}": "${W[k]}" is ${a >= 0 ? 'equal' : b >= 0 ? 'equal apart from the case' : 'equal apart from vowels'}.`, A.arr('wordlist', W, { hl: k < 0 ? Object.fromEntries(W.map((_, j) => [j, 'bad'])) : { [k]: 'ok' } }), A.arr('queries', Q, { hl: { [i]: 'cur' } }), A.arr('answers', o, { noIdx: true })); }); A.step('All queries are answered.', A.arr('Result', o, { noIdx: true }));
}
A.scenario('All three rules', '6 queries', () => run(['KiTe', 'kite', 'hare', 'Hare'], ['kite', 'Kite', 'HARE', 'Hear', 'keti', 'keet']));
''',
)],
spec=r'''
For each query, return the first rule that applies: the exact word; the first word in the list that is equal apart from upper and lower case; the first word that is equal if, in addition, any vowel may be replaced by any other vowel; otherwise `""`.

**Example**
```
wordlist = ["KiTe","kite","hare","Hare"]
queries: "kite" → "kite", "Kite" → "KiTe", "HARE" → "hare", "Hear" → "", "keti" → "KiTe", "keet" → ""
```

**Constraints**
* up to `5000` words and queries of up to `7` letters
''',
approach=r'''
**Normal forms.** Two words match under a rule if their normal forms are equal: lower case for the second rule, and lower case with every vowel replaced by `*` for the third. Store the first word for each normal form with `putIfAbsent`.

* Time: **O(w + q)** — `w` words and `q` queries of constant length.
* Space: **O(w)** — one set and two maps.
''',
tc="n", sc="n",
java=r'''
public class VowelSpellchecker {

    public String[] spellchecker(String[] wordlist, String[] queries) {
        MyHashSet<String> exact = new MyHashSet<>();
        MyHashMap<String, String> lower = new MyHashMap<>(), masked = new MyHashMap<>();
        for (String w : wordlist) {
            exact.add(w);
            lower.putIfAbsent(w.toLowerCase(), w);
            masked.putIfAbsent(mask(w), w);
        }
        String[] out = new String[queries.length];
        for (int i = 0; i < out.length; i++) {
            String q = queries[i];
            out[i] = exact.contains(q) ? q : lower.getOrDefault(q.toLowerCase(), masked.getOrDefault(mask(q), ""));
        }
        return out;
    }

    private String mask(String w) {
        return w.toLowerCase().replaceAll("[aeiou]", "*");
    }
}
''',
test=r'''
class VowelSpellcheckerTest {

    private final VowelSpellchecker solution = new VowelSpellchecker();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"kite","KiTe","KiTe","Hare","hare","","","KiTe","","KiTe"}, solution.spellchecker(new String[]{"KiTe","kite","hare","Hare"}, new String[]{"kite","Kite","KiTe","Hare","HARE","Hear","hear","keti","keet","keto"}));
        assertArrayEquals(new String[]{"yellow"}, solution.spellchecker(new String[]{"yellow"}, new String[]{"YellOw"}));
    }
}
''',
trace=r'''
function run(W, Q) {
  const L = {}, M = {}, m = w => w.toLowerCase().replace(/[aeiou]/g, '*'); W.forEach(w => { L[w.toLowerCase()] ??= w; M[m(w)] ??= w; }); A.step('Exact words.', A.hashTable('exact', new Set(W))); A.step('First word for each lower-case form.', A.map('lower case', L)); A.step('First word for each form with masked vowels.', A.map('masked vowels', M)); const o = []; for (const q of Q) { const a = W.includes(q), b = L[q.toLowerCase()], c = M[m(q)], r = a ? q : b ?? c ?? ''; o.push(r || '""'); A.step(a ? `"${q}" is an exact word.` : b ? `"${q}": lower case "${q.toLowerCase()}" gives "${b}".` : c ? `"${q}": masked "${m(q)}" gives "${c}".` : `"${q}": masked "${m(q)}" is unknown.`, a ? A.hashTable('exact', new Set(W), { hl: q }) : b ? A.map('lower case', L, { hl: q.toLowerCase() }) : A.map('masked vowels', M, { hl: m(q) }), A.arr('answers', o, { noIdx: true })); } A.step('All queries are answered.', A.arr('Result', o, { noIdx: true }));
}
A.scenario('All three rules', '6 queries', () => run(['KiTe', 'kite', 'hare', 'Hare'], ['kite', 'Kite', 'HARE', 'Hear', 'keti', 'keet']));
A.scenario('Several vowels', '3 queries', () => run(['Yellow', 'bark'], ['yolliw', 'BARK', 'burk']));
'''),

P(num=773, slug="sliding-puzzle", title="Sliding Puzzle", diff="Hard", topic="Graph BFS", cls="SlidingPuzzle",
idea="Every board is a node; a move of the empty square leads to a neighbour.",
vname="BFS over boards as text",
variants=[dict(
name="Iterative deepening with a lower bound",
idea="Search in depth with a growing limit and cut branches that cannot make it.",
approach=r'''
**IDA\*.** Every tile must travel at least its Manhattan distance. A depth-first search with a move limit gives up when the moves so far plus this bound exceed the limit. If it fails, raise the limit. The number of inversions tells in advance whether a board can be solved: for three columns it must be even.

* Time: **O(b^d)** — `d` moves with branching factor `b` below 2; the bound cuts most branches.
* Space: **O(d)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class SlidingPuzzle {

    private static final int[][] NEXT = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};

    public int slidingPuzzle(int[][] board) {
        int[] a = new int[6];
        for (int i = 0; i < 6; i++) a[i] = board[i / 3][i % 3];
        int inversions = 0, zero = 0;
        for (int i = 0; i < 6; i++) {
            if (a[i] == 0) zero = i;
            for (int j = 0; j < i; j++) if (a[i] > 0 && a[j] > a[i]) inversions++;
        }
        if (inversions % 2 == 1) return -1;
        for (int limit = 0; ; limit++) if (search(a, zero, -1, limit)) return limit;
    }

    private boolean search(int[] a, int zero, int from, int left) {
        int bound = 0;
        for (int i = 0; i < 6; i++)
            if (a[i] > 0) bound += Math.abs(i / 3 - (a[i] - 1) / 3) + Math.abs(i % 3 - (a[i] - 1) % 3);
        if (bound == 0) return true;
        if (bound > left) return false;
        for (int to : NEXT[zero]) {
            if (to == from) continue;
            a[zero] = a[to];
            a[to] = 0;
            boolean solved = search(a, to, zero, left - 1);
            a[to] = a[zero];
            a[zero] = 0;
            if (solved) return true;
        }
        return false;
    }
}
''',
trace=r'''
function run(s) {
  const X = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]], a = [...s].map(Number), G = () => A.grid('board', [a.slice(0, 3), a.slice(3)].map(r => r.map(x => x || ''))), B = () => a.reduce((t, x, i) => t + (x ? Math.abs(Math.floor(i / 3) - Math.floor((x - 1) / 3)) + Math.abs(i % 3 - (x - 1) % 3) : 0), 0); let v = 0; a.forEach((x, i) => a.slice(0, i).forEach(y => { if (x && y > x) v++; })); A.step(`${v} inversion${v === 1 ? '' : 's'}: ${v % 2 ? 'odd' : 'even'}.`, G()); A.step('Only boards with an even number of inversions can be solved.', G()); if (v % 2) { A.step('This one is odd, so no search is needed.', A.vars({ inversions: v })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } let n = 0; const W = []; const f = (z, p, l) => { n++; const b = B(); if (!b) return true; if (b > l) return false; for (const k of X[z]) { if (k === p) continue; const t = a[k]; a[z] = t; a[k] = 0; W.push(t); if (f(k, z, l - 1)) return true; W.pop(); a[k] = t; a[z] = 0; } return false; }; for (let l = 0; ; l++) { n = 0; const b = B(), S = a.slice(), o = f(a.indexOf(0), -1, l); if (l >= b || l === 0) A.step(`Limit ${l}: ${o ? 'solved' : 'not solved'} after looking at ${n} board${n > 1 ? 's' : ''}. The start needs at least ${b} moves.`, G(), A.vars({ limit: l, 'boards looked at': n })); if (o) { A.step(`Slide the tiles ${W.join(', ')}.`, A.arr('tiles', W, { noIdx: true })); A.step(`${l} moves.`, A.text('Result', l, 'ok')); return; } }
}
A.scenario('Five moves', '[[4,1,2],[5,0,3]]', () => run('412503'));
A.scenario('Limit raised several times', '[[3,2,4],[1,5,0]]', () => run('324150'));
A.scenario('Cannot be solved', '[[1,2,3],[5,4,0]]', () => run('123540'));
''',
)],
spec=r'''
On a 2 × 3 board with the tiles 1 to 5 and the empty square 0, one move swaps 0 with a neighbour. Return the fewest moves to reach `[[1,2,3],[4,5,0]]`, or -1.

**Example**
```
[[1,2,3],[4,0,5]] → 1
[[1,2,3],[5,4,0]] → -1
[[4,1,2],[5,0,3]] → 5
```

**Constraints**
* a permutation of `0 … 5`
''',
approach=r'''
**Shortest path.** Write the board as a string of six characters. The neighbours of each index are fixed. Breadth-first search visits the boards in the order of their distance. There are only `6! = 720` boards, and half of them can never be solved.

* Time: **O((m · n)!)** — all boards in the worst case; 720 here.
* Space: **O((m · n)!)** — the visited boards.
''',
tc="exp", sc="exp",
java=r'''
public class SlidingPuzzle {

    public int slidingPuzzle(int[][] board) {
        int[][] next = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};
        StringBuilder text = new StringBuilder();
        for (int[] row : board) for (int x : row) text.append(x);
        String start = text.toString();
        MyHashSet<String> seen = new MyHashSet<>();
        seen.add(start);
        Deque<String> queue = new ArrayDeque<>(List.of(start));
        for (int moves = 0; !queue.isEmpty(); moves++) {
            for (int left = queue.size(); left > 0; left--) {
                String s = queue.poll();
                if (s.equals("123450")) return moves;
                int zero = s.indexOf('0');
                for (int to : next[zero]) {
                    char[] a = s.toCharArray();
                    a[zero] = a[to];
                    a[to] = '0';
                    String t = new String(a);
                    if (seen.contains(t)) continue;
                    seen.add(t);
                    queue.add(t);
                }
            }
        }
        return -1;
    }
}
''',
test=r'''
class SlidingPuzzleTest {

    private final SlidingPuzzle solution = new SlidingPuzzle();

    @Test
    void examples() {
        assertEquals(1, solution.slidingPuzzle(new int[][]{{1, 2, 3}, {4, 0, 5}}));
        assertEquals(-1, solution.slidingPuzzle(new int[][]{{1, 2, 3}, {5, 4, 0}}));
        assertEquals(5, solution.slidingPuzzle(new int[][]{{4, 1, 2}, {5, 0, 3}}));
        assertEquals(0, solution.slidingPuzzle(new int[][]{{1, 2, 3}, {4, 5, 0}}));
        assertEquals(14, solution.slidingPuzzle(new int[][]{{3, 2, 4}, {1, 5, 0}}));
    }
}
''',
trace=r'''
function run(s) {
  const X = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]], P = { [s]: null }, G = (t, c = {}) => A.grid('board', [[...t.slice(0, 3)], [...t.slice(3)]].map(r => r.map(x => (x === '0' ? '' : x))), { hl: c }); let L = [s]; A.step('Start board.', G(s)); for (let d = 1; L.length; d++) { const N = []; for (const t of L) { const z = t.indexOf('0'); for (const k of X[z]) { const a = [...t]; a[z] = a[k]; a[k] = '0'; const u = a.join(''); if (!(u in P)) { P[u] = t; N.push(u); } } } L = N; if (!N.length) break; A.step(`${d} move${d > 1 ? 's' : ''}: ${N.length} new board${N.length > 1 ? 's' : ''}.`, A.arr('new boards', N.slice(0, 8), { noIdx: true, hl: { [N.indexOf('123450')]: 'ok' } }), A.vars({ 'boards seen': Object.keys(P).length })); if (N.includes('123450')) { const w = []; for (let t = '123450'; t; t = P[t]) w.unshift(t); w.slice(1).forEach((t, i) => A.step(`The way, move ${i + 1}: tile ${t[w[i].indexOf('0')]} slides.`, G(t, { [`${Math.floor(w[i].indexOf('0') / 3)},${w[i].indexOf('0') % 3}`]: 'ok' }))); A.step(`${d} moves.`, A.text('Result', d, 'ok')); return; } } A.step('All reachable boards were seen, the target is not among them.', A.text('Result', -1, 'bad'));
}
A.scenario('Five moves', '[[4,1,2],[5,0,3]]', () => run('412503'));
A.scenario('Cannot be solved', '[[1,2,3],[5,4,0]]', () => run('123540'));
'''),

P(num=2264, slug="largest-3-same-digit-number-in-string", title="Largest 3-Same-Digit Number in String", diff="Easy", topic="Strings", cls="LargestGoodInteger",
idea="Three equal neighbours are found with one comparison at each position.",
vname="Compare with the two before",
variants=[dict(
name="Try 999 down to 000",
idea="Search the ten possible answers in falling order.",
approach=r'''
**Few candidates.** Only ten strings are possible. The first one contained in `num` is the answer.

* Time: **O(n)** — at most ten searches.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LargestGoodInteger {

    public String largestGoodInteger(String num) {
        for (int d = 9; d >= 0; d--) {
            String good = String.valueOf(d).repeat(3);
            if (num.contains(good)) return good;
        }
        return "";
    }
}
''',
trace=r'''
function run(s) {
  A.step('Start with the largest possible answer.', A.chars('num', s)); for (let d = 9; d >= 0; d--) { const g = String(d).repeat(3), i = s.indexOf(g); A.step(`${g} ${i < 0 ? 'does not occur' : `occurs at index ${i}`}.`, A.chars('num', s, { hl: i < 0 ? {} : { [i]: 'ok', [i + 1]: 'ok', [i + 2]: 'ok' } })); if (i >= 0) { A.step(`Largest: ${g}.`, A.text('Result', g, 'ok')); return; } } A.step('There is no good integer.', A.text('Result', '""', 'bad'));
}
A.scenario('Two candidates', '"6777133339"', () => run('6777133339'));
''',
)],
spec=r'''
A good integer is a substring of three equal digits. Return the largest one as a string, or `""`.

**Example**
```
"6777133339" → "777"
"2300019"    → "000"
"42352338"   → ""
```

**Constraints**
* `3 <= num.length <= 1000`
''',
approach=r'''
**One pass.** At each position from 2 on, compare the digit with the two before it and remember the largest digit that occurs three times in a row.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LargestGoodInteger {

    public String largestGoodInteger(String num) {
        int best = -1;
        for (int i = 2; i < num.length(); i++) {
            char c = num.charAt(i);
            if (c == num.charAt(i - 1) && c == num.charAt(i - 2)) best = Math.max(best, c - '0');
        }
        return best < 0 ? "" : String.valueOf(best).repeat(3);
    }
}
''',
test=r'''
class LargestGoodIntegerTest {

    private final LargestGoodInteger solution = new LargestGoodInteger();

    @Test
    void examples() {
        assertEquals("777", solution.largestGoodInteger("6777133339"));
        assertEquals("000", solution.largestGoodInteger("2300019"));
        assertEquals("", solution.largestGoodInteger("42352338"));
    }
}
''',
trace=r'''
function run(s) {
  let b = -1; A.step('Look at three neighbours at a time.', A.chars('num', s)); for (let i = 2; i < s.length; i++) { const o = s[i] === s[i - 1] && s[i] === s[i - 2], c = o ? 'ok' : 'cur'; if (o) b = Math.max(b, +s[i]); A.step(`${s.slice(i - 2, i + 1)}: ${o ? 'three equal digits' : 'not all equal'}.`, A.chars('num', s, { hl: { [i - 2]: c, [i - 1]: c, [i]: c } }), A.vars({ best: b < 0 ? '–' : b })); } A.step(b < 0 ? 'There is no good integer.' : `Largest: ${String(b).repeat(3)}.`, A.text('Result', b < 0 ? '""' : String(b).repeat(3), b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two candidates', '"6777133339"', () => run('6777133339'));
A.scenario('No candidate', '"42352338"', () => run('42352338'));
'''),

P(num=2904, slug="shortest-and-lexicographically-smallest-beautiful-string", title="Shortest and Lexicographically Smallest Beautiful String", diff="Medium", topic="Sliding Window", cls="ShortestBeautifulSubstring",
idea="A shortest substring begins and ends with a 1, so for each end there is only one candidate.",
vname="Window from one to one",
variants=[dict(
name="All substrings by length",
idea="Test the lengths in rising order and stop at the first with a hit.",
approach=r'''
**Brute force.** For each length from `k` on, check all substrings, count their ones and keep the smallest one.

* Time: **O(n³)** — all substrings with a count each.
* Space: **O(n)** — the best substring.
''',
tc="n3", sc="n",
java=r'''
public class ShortestBeautifulSubstring {

    public String shortestBeautifulSubstring(String s, int k) {
        for (int length = k; length <= s.length(); length++) {
            String best = "";
            for (int i = 0; i + length <= s.length(); i++) {
                String t = s.substring(i, i + length);
                if (t.chars().filter(c -> c == '1').count() == k && (best.isEmpty() || t.compareTo(best) < 0)) best = t;
            }
            if (!best.isEmpty()) return best;
        }
        return "";
    }
}
''',
trace=r'''
function run(s, k) {
  A.step(`Test all substrings, starting with length ${k}.`, A.chars('s', s)); for (let n = k; n <= s.length; n++) { const T = [...Array(s.length - n + 1).keys()].map(i => s.slice(i, i + n)), g = T.filter(t => [...t].filter(c => c === '1').length === k), b = g.sort()[0]; A.step(`Length ${n}: ${b ? `${g.length} substring${g.length > 1 ? 's' : ''} with ${k} ones` : 'no hit'}.`, A.arr('substrings', T, { noIdx: true, hl: Object.fromEntries(T.map((t, i) => [i, t === b ? 'ok' : ''])) })); if (b) { A.step(`Shortest: "${b}".`, A.text('Result', b, 'ok')); return; } } A.step('There is none.', A.text('Result', '""', 'bad'));
}
A.scenario('Alphabetical order decides', '"100011001", k = 3', () => run('100011001', 3));
''',
)],
spec=r'''
A substring of the binary string `s` is beautiful if it contains exactly `k` ones. Return the shortest beautiful substring; among several, the lexicographically smallest one; `""` if there is none.

**Example**
```
"100011001", k = 3 → "11001"
"1011", k = 2      → "11"
"000", k = 1       → ""
```

**Constraints**
* `1 <= s.length <= 100`
''',
approach=r'''
**Shrink as far as possible.** Add a character on the right. While there are more than `k` ones or the window begins with 0, remove on the left. If it has exactly `k` ones, compare it with the best: first by length, then alphabetically.

* Time: **O(n²)** — `n` windows, each compared or copied in O(n).
* Space: **O(n)** — the best substring.
''',
tc="n2", sc="n",
java=r'''
public class ShortestBeautifulSubstring {

    public String shortestBeautifulSubstring(String s, int k) {
        String best = "";
        for (int l = 0, r = 0, ones = 0; r < s.length(); r++) {
            ones += s.charAt(r) - '0';
            while (ones > k || l < r && s.charAt(l) == '0') ones -= s.charAt(l++) - '0';
            if (ones < k) continue;
            String t = s.substring(l, r + 1);
            if (best.isEmpty() || t.length() < best.length() || t.length() == best.length() && t.compareTo(best) < 0) best = t;
        }
        return best;
    }
}
''',
test=r'''
class ShortestBeautifulSubstringTest {

    private final ShortestBeautifulSubstring solution = new ShortestBeautifulSubstring();

    @Test
    void examples() {
        assertEquals("11001", solution.shortestBeautifulSubstring("100011001", 3));
        assertEquals("11", solution.shortestBeautifulSubstring("1011", 2));
        assertEquals("", solution.shortestBeautifulSubstring("000", 1));
        assertEquals("1", solution.shortestBeautifulSubstring("0010", 1));
    }
}
''',
trace=r'''
function run(s, k) {
  let b = '', l = 0, o = 0; A.step(`Look for the shortest window with ${k} one${k > 1 ? 's' : ''}.`, A.chars('s', s)); for (let r = 0; r < s.length; r++) { o += +s[r]; while (o > k || (l < r && s[l] === '0')) o -= +s[l++]; const t = s.slice(l, r + 1); let m = `${o} one${o === 1 ? '' : 's'}`; if (o === k) { const w = !b || t.length < b.length || (t.length === b.length && t < b); m = `"${t}" ${w ? 'is the new best' : 'is not better'}`; if (w) b = t; } A.step(`Add ${s[r]}: ${m}.`, A.chars('s', s, { range: [l, r], hl: { [r]: o === k ? 'ok' : 'cur' } }), A.vars({ ones: o, best: b || '–' })); } A.step(b ? `Shortest: "${b}".` : 'There is none.', A.text('Result', b || '""', b ? 'ok' : 'bad'));
}
A.scenario('Alphabetical order decides', '"100011001", k = 3', () => run('100011001', 3));
A.scenario('Too few ones', '"0100", k = 2', () => run('0100', 2));
'''),

P(num=638, slug="shopping-offers", title="Shopping Offers", diff="Medium", topic="Dynamic Programming", cls="ShoppingOffers",
idea="The cheapest way to buy the rest depends only on what is still needed.",
vname="Memoize the remaining needs",
variants=[dict(
name="Offers one after another",
idea="Decide for each offer how often it is used.",
approach=r'''
**Backtracking without memory.** Go through the offers in a fixed order: use the current one again or go on to the next. Every combination is tried only once, but equal needs are still computed repeatedly.

* Time: **O(k)** — `k` is the number of possible combinations of offers, which can grow exponentially.
* Space: **O(n · d)** — recursion depth `d` with the needs of `n` items.
''',
tc="exp", sc="n",
java=r'''
public class ShoppingOffers {

    public int shoppingOffers(List<Integer> price, List<List<Integer>> special, List<Integer> needs) {
        return buy(price, special, new ArrayList<>(needs), 0);
    }

    private int buy(List<Integer> price, List<List<Integer>> special, List<Integer> needs, int from) {
        int best = 0, n = needs.size();
        for (int i = 0; i < n; i++) best += needs.get(i) * price.get(i);
        for (int k = from; k < special.size(); k++) {
            List<Integer> offer = special.get(k), rest = new ArrayList<>();
            for (int i = 0; i < n; i++) rest.add(needs.get(i) - offer.get(i));
            if (Collections.min(rest) >= 0) best = Math.min(best, offer.get(n) + buy(price, special, rest, k));
        }
        return best;
    }
}
''',
trace=r'''
function run(P, S, N) {
  let b = Infinity; const U = [], T = S.map(o => `(${o.slice(0, -1)}) for ${o.at(-1)}`); A.step('Try every combination of offers.', A.arr('price', P), A.arr('offers', T), A.arr('needs', N)); (function f(n, c, s) { const d = n.reduce((t, x, i) => t + x * P[i], 0), w = c + d < b; b = Math.min(b, c + d); A.step(`${U.length ? `Offers ${U.join(', ')} cost ${c}` : 'No offer'}, the rest (${n.join(', ')}) costs ${d}: ${c + d}${w ? ', best so far' : ''}.`, A.arr('offers', T, { hl: Object.fromEntries(U.map(u => [u, 'ok'])) }), A.vars({ best: b })); for (let k = s; k < S.length; k++) { const r = n.map((x, i) => x - S[k][i]); if (r.some(x => x < 0)) continue; U.push(k); f(r, c + S[k].at(-1), k); U.pop(); } })(N, 0, 0); A.step(`Lowest price: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Offers in any order', 'needs (4, 4)', () => run([4, 5], [[1, 2, 9], [2, 1, 8]], [4, 4]));
''',
)],
spec=r'''
`price[i]` is the price of one piece of item `i`. An offer contains numbers of pieces and, as its last entry, a price; it can be used any number of times. Buy exactly `needs` and return the lowest price.

**Example**
```
price = [2,5], special = [[3,0,5],[1,2,10]], needs = [3,2]               → 14
price = [2,3,4], special = [[1,1,0,4],[2,2,1,9]], needs = [1,2,1]        → 11
```

**Constraints**
* up to `6` items with needs up to `10`, up to `100` offers
''',
approach=r'''
**Top-down DP.** For given needs, the answer is the price without offers or, for each offer that fits, its price plus the answer for the remaining needs. Different orders of the same offers lead to the same needs, so store the results in a map with the list as key.

* Time: **O(11^n · s · n)** — `n` items, `s` offers: at most 11^n different needs.
* Space: **O(11^n)** — the stored results.
''',
tc="exp", sc="exp",
java=r'''
public class ShoppingOffers {

    private MyHashMap<List<Integer>, Integer> memo;

    public int shoppingOffers(List<Integer> price, List<List<Integer>> special, List<Integer> needs) {
        memo = new MyHashMap<>();
        return cheapest(price, special, needs);
    }

    private int cheapest(List<Integer> price, List<List<Integer>> special, List<Integer> needs) {
        Integer known = memo.get(needs);
        if (known != null) return known;
        int best = 0, n = needs.size();
        for (int i = 0; i < n; i++) best += needs.get(i) * price.get(i);
        for (List<Integer> offer : special) {
            List<Integer> rest = new ArrayList<>();
            for (int i = 0; i < n && needs.get(i) >= offer.get(i); i++) rest.add(needs.get(i) - offer.get(i));
            if (rest.size() == n) best = Math.min(best, offer.get(n) + cheapest(price, special, rest));
        }
        memo.put(needs, best);
        return best;
    }
}
''',
test=r'''
class ShoppingOffersTest {

    private final ShoppingOffers solution = new ShoppingOffers();

    @Test
    void examples() {
        assertEquals(14, solution.shoppingOffers(List.of(2, 5), List.of(List.of(3, 0, 5), List.of(1, 2, 10)), List.of(3, 2)));
        assertEquals(11, solution.shoppingOffers(List.of(2, 3, 4), List.of(List.of(1, 1, 0, 4), List.of(2, 2, 1, 9)), List.of(1, 2, 1)));
        assertEquals(6, solution.shoppingOffers(List.of(3), List.of(List.of(2, 9)), List.of(2)));
    }
}
''',
trace=r'''
function run(P, S, N) {
  const M = {}, T = S.map(o => `(${o.slice(0, -1)}) for ${o.at(-1)}`); A.step('Compare single prices with the offers.', A.arr('price', P), A.arr('offers', T), A.arr('needs', N)); const f = n => { const k = n.join(', '); if (M[k] !== undefined) return M[k]; const d = n.reduce((s, x, i) => s + x * P[i], 0); let b = d, u = -1; S.forEach((o, j) => { const r = n.map((x, i) => x - o[i]); if (r.every(x => x >= 0)) { const v = o.at(-1) + f(r); if (v < b) { b = v; u = j; } } }); M[k] = b; A.step(`Needs (${k}): ${d} with single prices, ${u < 0 ? 'no offer is cheaper' : `${b} with the offer ${T[u]}`}.`, A.arr('offers', T, { hl: u < 0 ? {} : { [u]: 'ok' } }), A.map('best price by needs', M, { hl: k })); return b; }; const r = f(N); A.step(`Lowest price: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two items', 'needs (3, 2)', () => run([2, 5], [[3, 0, 5], [1, 2, 10]], [3, 2]));
A.scenario('Offers in any order', 'needs (4, 4)', () => run([4, 5], [[1, 2, 9], [2, 1, 8]], [4, 4]));
'''),

P(num=1967, slug="number-of-strings-that-appear-as-substrings-in-word", title="Number of Strings That Appear as Substrings in Word", diff="Easy", topic="String Matching", cls="CountPatternsInWord",
idea="Put all patterns into a trie with failure links and read the word only once.",
vname="Aho-Corasick automaton",
variants=[dict(
name="Search each pattern",
idea="Call contains for every pattern.",
approach=r'''
**Library search.** For short strings, this is the best practical answer.

* Time: **O(p · |word| · m)** — `p` patterns of length up to `m`, in the worst case.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CountPatternsInWord {

    public int numOfStrings(String[] patterns, String word) {
        int count = 0;
        for (String p : patterns) if (word.contains(p)) count++;
        return count;
    }
}
''',
trace=r'''
function run(P, w) {
  let n = 0; A.step('Search each pattern in the word.', A.arr('patterns', P, { noIdx: true }), A.chars('word', w)); P.forEach((p, i) => { const k = w.indexOf(p); if (k >= 0) n++; A.step(k < 0 ? `"${p}" does not occur.` : `"${p}" is found at index ${k}.`, A.arr('patterns', P, { noIdx: true, hl: { [i]: k < 0 ? 'bad' : 'ok' } }), A.chars('word', w, { hl: k < 0 ? {} : Object.fromEntries([...p].map((_, j) => [k + j, 'ok'])) }), A.vars({ count: n })); }); A.step(`${n} patterns occur.`, A.text('Result', n, 'ok'));
}
A.scenario('Overlapping patterns', '"ushers"', () => run(['he', 'she', 'hers', 'his'], 'ushers'));
''',
)],
spec=r'''
Return how many of the strings in `patterns` occur as a substring of `word`; equal patterns count separately.

**Example**
```
["a","abc","bc","d"], "abc"   → 3
["a","b","c"], "aaaaabbbbb"   → 2
["a","a","a"], "ab"           → 3
```

**Constraints**
* up to `100` patterns, all strings up to `100` letters
''',
approach=r'''
**All patterns at once.** Each trie node stands for a prefix of some pattern. Its failure link leads to the longest proper suffix that is also in the trie; missing edges are replaced by the edge of the failure node. While reading the word, mark the reached nodes. A pattern occurs if its node or a node whose failure chain leads there was marked, so pass the marks along the links, deepest nodes first.

* Time: **O(L + |word|)** — `L` is the total length of the patterns, times 26 for the edges.
* Space: **O(L)** — the trie nodes.
''',
tc="n", sc="n",
java=r'''
public class CountPatternsInWord {

    public int numOfStrings(String[] patterns, String word) {
        List<int[]> next = new ArrayList<>(List.of(new int[26]));
        int[] end = new int[patterns.length];
        for (int p = 0; p < patterns.length; p++) {
            int node = 0;
            for (char c : patterns[p].toCharArray()) {
                if (next.get(node)[c - 'a'] == 0) {
                    next.get(node)[c - 'a'] = next.size();
                    next.add(new int[26]);
                }
                node = next.get(node)[c - 'a'];
            }
            end[p] = node;
        }
        int[] fail = new int[next.size()];
        List<Integer> order = new ArrayList<>(List.of(0));
        for (int i = 0; i < order.size(); i++) {
            int node = order.get(i);
            for (int c = 0; c < 26; c++) {
                int child = next.get(node)[c], shortcut = node == 0 ? 0 : next.get(fail[node])[c];
                if (child == 0) next.get(node)[c] = shortcut;
                else {
                    fail[child] = shortcut;
                    order.add(child);
                }
            }
        }
        boolean[] reached = new boolean[next.size()];
        int state = 0;
        for (char c : word.toCharArray()) {
            state = next.get(state)[c - 'a'];
            reached[state] = true;
        }
        for (int i = order.size() - 1; i > 0; i--) if (reached[order.get(i)]) reached[fail[order.get(i)]] = true;
        int count = 0;
        for (int e : end) if (reached[e]) count++;
        return count;
    }
}
''',
test=r'''
class CountPatternsInWordTest {

    private final CountPatternsInWord solution = new CountPatternsInWord();

    @Test
    void examples() {
        assertEquals(3, solution.numOfStrings(new String[]{"a","abc","bc","d"}, "abc"));
        assertEquals(2, solution.numOfStrings(new String[]{"a","b","c"}, "aaaaabbbbb"));
        assertEquals(3, solution.numOfStrings(new String[]{"a","a","a"}, "ab"));
        assertEquals(3, solution.numOfStrings(new String[]{"he","she","hers","his"}, "ushers"));
    }
}
''',
trace=r'''
function run(P, w) {
  const N = ['']; P.forEach(p => { for (let i = 1; i <= p.length; i++) if (!N.includes(p.slice(0, i))) N.push(p.slice(0, i)); }); N.sort((a, b) => a.length - b.length); const L = N.map(x => x || 'root'), F = N.map(x => { for (let i = 1; i <= x.length; i++) if (N.includes(x.slice(i))) return N.indexOf(x.slice(i)); return 0; }), K = N.map(x => F[N.indexOf(x)]); const V = h => [A.arr('trie nodes (prefixes)', L, { noIdx: true, hl: h }), A.arr('failure link to', N.map((x, i) => (i ? L[F[i]] : '–')), { noIdx: true })]; A.step('All prefixes of the patterns form the trie.', A.arr('patterns', P, { noIdx: true }), A.arr('trie nodes (prefixes)', L, { noIdx: true })); A.step('Failure link: the longest proper suffix that is a node as well.', V({})); let s = ''; const R = {}; [...w].forEach((c, i) => { let t = s + c; while (!N.includes(t)) t = t.slice(1); const f = t !== s + c; s = t; const k = N.indexOf(s); if (k) R[k] = 'sel'; A.step(`Read ${c}: ${f ? 'follow failure links to' : 'go to'} ${L[k]}.`, A.chars('word', w, { hl: { [i]: 'cur' } }), V({ ...R, [k]: 'cur' })); }); for (let i = N.length - 1; i > 0; i--) if (R[i] && F[i]) R[F[i]] = 'sel'; const o = P.map(p => !!R[N.indexOf(p)]); A.step('Pass the marks along the failure links.', V(R)); const n = o.filter(Boolean).length; A.step(`${n} patterns occur.`, A.arr('patterns', P, { noIdx: true, hl: Object.fromEntries(o.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.text('Result', n, 'ok'));
}
A.scenario('Overlapping patterns', '"ushers"', () => run(['he', 'she', 'hers', 'his'], 'ushers'));
A.scenario('Three of four', '"abc"', () => run(['a', 'abc', 'bc', 'd'], 'abc'));
'''),
]
