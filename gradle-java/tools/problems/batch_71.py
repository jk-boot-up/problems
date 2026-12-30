PROBLEMS = [
P(num=2193, slug="minimum-number-of-moves-to-make-palindrome", title="Minimum Number of Moves to Make Palindrome", diff="Hard", topic="Fenwick Tree", cls="PalindromeMoves",
idea="Decide where each character has to go; the number of swaps is the number of inversions.",
vname="Target positions and inversions",
variants=[dict(
name="Really swap",
idea="Bring the partner of the first character to the end, then shrink the text.",
approach=r'''
**Greedy with two pointers.** Search from the right for the partner of the left character and move it outwards step by step. If there is none, the character belongs in the middle: add its distance to the middle, but leave it where it is and continue with the next one.

* Time: **O(n²)** — a search and shifts for every pair.
* Space: **O(n)** — the characters.
''',
tc="n2", sc="n",
java=r'''
public class PalindromeMoves {

    public int minMovesToMakePalindrome(String s) {
        StringBuilder t = new StringBuilder(s);
        int moves = 0;
        while (t.length() > 1) {
            int last = t.length() - 1, partner = t.lastIndexOf(t.substring(0, 1));
            if (partner == 0) moves += last / 2;
            else {
                moves += last - partner;
                t.deleteCharAt(partner);
            }
            t.deleteCharAt(0);
        }
        return moves;
    }
}
''',
trace=r'''
function run(s) {
  let t = [...s], m = 0; A.step('Look at the first character.', A.chars('text', t)); while (t.length > 1) { const e = t.length - 1, p = t.lastIndexOf(t[0]); if (!p) { m += e / 2; A.step(`${t[0]} has no partner: ${e / 2} moves to the middle later.`, A.chars('text', t, { hl: { 0: 'alt' } }), A.vars({ moves: m })); } else { m += e - p; A.step(`The last ${t[0]} is at ${p}: ${e - p} move${e - p === 1 ? '' : 's'} to the end.`, A.chars('text', t, { hl: { 0: 'ok', [p]: 'ok' } }), A.vars({ moves: m })); t.splice(p, 1); } t.shift(); A.step('Continue with the rest.', A.chars('text', t)); } A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('Even length', '"letelt"', () => run('letelt'));
A.scenario('Character in the middle', '"caabb"', () => run('caabb'));
''',
)],
spec=r'''
In one move, two neighbouring characters are swapped. Return the fewest moves that turn `s` into a palindrome (always possible).

**Example**
```
"aabb"   → 2
"letelt" → 2
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters
''',
approach=r'''
**Pairs from outside to inside.** The first character without a partner is matched with its last remaining copy; they get the next outer places on both sides. A character without a partner goes to the middle. This yields a target for each position. Sorting by neighbouring swaps takes as many swaps as there are pairs in the wrong order; a Fenwick tree counts them.

* Time: **O(n log n)** — one update and one query per character.
* Space: **O(n)** — targets, position lists and tree.
''',
tc="nlogn", sc="n",
java=r'''
public class PalindromeMoves {

    public int minMovesToMakePalindrome(String s) {
        int n = s.length(), place = 0;
        List<Deque<Integer>> at = new ArrayList<>();
        for (int c = 0; c < 26; c++) at.add(new ArrayDeque<>());
        for (int i = 0; i < n; i++) at.get(s.charAt(i) - 'a').add(i);
        int[] target = new int[n];
        Arrays.fill(target, -1);
        for (int i = 0; i < n; i++) {
            if (target[i] >= 0) continue;
            Deque<Integer> same = at.get(s.charAt(i) - 'a');
            same.pollFirst();
            if (same.isEmpty()) target[i] = n / 2;
            else {
                target[i] = place;
                target[same.pollLast()] = n - 1 - place++;
            }
        }
        int[] tree = new int[n + 1];
        int moves = 0;
        for (int i = 0; i < n; i++) {
            moves += i; // all earlier ones, minus those with a smaller target
            for (int k = target[i] + 1; k > 0; k &= k - 1) moves -= tree[k];
            for (int k = target[i] + 1; k <= n; k += k & -k) tree[k]++;
        }
        return moves;
    }
}
''',
test=r'''
class PalindromeMovesTest {

    private final PalindromeMoves solution = new PalindromeMoves();

    @Test
    void examples() {
        assertEquals(2, solution.minMovesToMakePalindrome("aabb"));
        assertEquals(2, solution.minMovesToMakePalindrome("letelt"));
        assertEquals(0, solution.minMovesToMakePalindrome("a"));
        assertEquals(4, solution.minMovesToMakePalindrome("caabb"));
        assertEquals(1, solution.minMovesToMakePalindrome("aab"));
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, T = new Array(n).fill(''); let p = 0; A.step('Match characters from outside to inside.', A.chars('s', s), A.arr('target', T)); for (let i = 0; i < n; i++) { if (T[i] !== '') continue; let j = n - 1; while (s[j] !== s[i] || T[j] !== '') j--; if (j === i) { T[i] = Math.floor(n / 2); A.step(`${s[i]} at ${i} has no partner: it goes to the middle, ${T[i]}.`, A.chars('s', s, { hl: { [i]: 'alt' } }), A.arr('target', T, { hl: { [i]: 'alt' } })); } else { T[i] = p; T[j] = n - 1 - p++; A.step(`${s[i]} at ${i} and its last copy at ${j}: targets ${T[i]} and ${T[j]}.`, A.chars('s', s, { hl: { [i]: 'ok', [j]: 'ok' } }), A.arr('target', T, { hl: { [i]: 'ok', [j]: 'ok' } })); } } let m = 0; for (let i = 1; i < n; i++) { const L = T.slice(0, i).flatMap((x, k) => (x > T[i] ? [k] : [])); m += L.length; A.step(`Target ${T[i]}: ${L.length} earlier target${L.length === 1 ? ' is' : 's are'} larger.`, A.arr('target', T, { range: [0, i], hl: { [i]: 'cur', ...Object.fromEntries(L.map(k => [k, 'bad'])) } }), A.vars({ moves: m })); } A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('Even length', '"letelt"', () => run('letelt'));
A.scenario('Character in the middle', '"caabb"', () => run('caabb'));
'''),

P(num=2327, slug="number-of-people-aware-of-a-secret", title="Number of People Aware of a Secret", diff="Medium", topic="Dynamic Programming", cls="PeopleAwareOfSecret",
idea="Count who learns the secret each day; the number of sharers changes by two values per day.",
vname="Running number of sharers",
variants=[dict(
name="Distribute into the future",
idea="Each group adds itself to all days on which it shares.",
approach=r'''
**Forward DP.** The group of day `d` brings `fresh[d]` new people on each of the days `d + delay` to `d + forget - 1`.

* Time: **O(n · (forget - delay))** — a loop over the sharing days of each group.
* Space: **O(n)** — one number per day.
''',
tc="n2", sc="n",
java=r'''
public class PeopleAwareOfSecret {

    public int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1_000_000_007;
        long[] fresh = new long[n + 1];
        fresh[1] = 1;
        long know = 0;
        for (int day = 1; day <= n; day++) {
            for (int later = day + delay; later < day + forget && later <= n; later++)
                fresh[later] = (fresh[later] + fresh[day]) % mod;
            if (day + forget > n) know += fresh[day];
        }
        return (int) (know % mod);
    }
}
''',
trace=r'''
function run(n, d, f) {
  const F = new Array(n + 1).fill(0); F[0] = ''; F[1] = 1; let k = 0; A.step('Every group looks ahead.', A.arr('learned on day', F)); for (let t = 1; t <= n; t++) { const h = { [t]: 'cur' }; for (let l = t + d; l < t + f && l <= n; l++) { F[l] += F[t]; h[l] = 'ok'; } const o = t + f > n; if (o) k += F[t]; A.step(`Group of day ${t} (${F[t]}): ${Object.keys(h).length > 1 ? `add it to the days ${t + d} to ${Math.min(n, t + f - 1)}` : 'does not share before the end'}${o ? '; it still knows the secret in the end' : ''}.`, A.arr('learned on day', F, { hl: h }), A.vars({ know: k })); } A.step(`${k} people know it.`, A.text('Result', k, 'ok'));
}
A.scenario('Six days', 'delay = 2, forget = 4', () => run(6, 2, 4));
''',
)],
spec=r'''
One person learns a secret on day 1. Everybody who learned it shares it with one new person per day, starting `delay` days later, and forgets it after `forget` days (no sharing on that day). Return how many know it at the end of day `n`, modulo `10^9 + 7`.

**Example**
```
n = 6, delay = 2, forget = 4 → 5
n = 4, delay = 1, forget = 3 → 6
```

**Constraints**
* `2 <= n <= 1000`, `1 <= delay < forget <= n`
''',
approach=r'''
**Group by day.** `fresh[d]` is the number of people who learn it on day `d`; it equals the number of sharers on that day. From one day to the next, the group from `delay` days ago begins to share and the group from `forget` days ago stops. In the end, the last `forget` groups still know it.

* Time: **O(n)** — constant work per day.
* Space: **O(n)** — one number per day.
''',
tc="n", sc="n",
java=r'''
public class PeopleAwareOfSecret {

    public int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1_000_000_007;
        long[] fresh = new long[n + 1];
        fresh[1] = 1;
        long sharing = 0, know = 0;
        for (int day = 2; day <= n; day++) {
            if (day > delay) sharing += fresh[day - delay];
            if (day > forget) sharing += mod - fresh[day - forget];
            fresh[day] = sharing %= mod;
        }
        for (int day = n - forget + 1; day <= n; day++) know += fresh[day];
        return (int) (know % mod);
    }
}
''',
test=r'''
class PeopleAwareOfSecretTest {

    private final PeopleAwareOfSecret solution = new PeopleAwareOfSecret();

    @Test
    void examples() {
        assertEquals(5, solution.peopleAwareOfSecret(6, 2, 4));
        assertEquals(6, solution.peopleAwareOfSecret(4, 1, 3));
        assertEquals(653668527, solution.peopleAwareOfSecret(684, 18, 496));
    }
}
''',
trace=r'''
function run(n, d, f) {
  const F = new Array(n + 1).fill(''); F[1] = 1; let s = 0; A.step('On day 1, one person learns the secret.', A.arr('learned on day', F), A.vars({ delay: d, forget: f })); for (let t = 2; t <= n; t++) { const a = t > d ? F[t - d] : 0, b = t > f ? F[t - f] : 0; s += a - b; F[t] = s; A.step(`Day ${t}: ${a} begin to share, ${b} forget it. ${s} share it with a new person.`, A.arr('learned on day', F, { hl: { ...(t > d ? { [t - d]: 'ok' } : {}), ...(t > f ? { [t - f]: 'bad' } : {}), [t]: 'cur' } }), A.vars({ sharing: s })); } const L = F.slice(n - f + 1), r = L.reduce((x, y) => x + y); A.step(`The last ${f} groups still know it: ${L.join(' + ')} = ${r}.`, A.arr('learned on day', F, { range: [n - f + 1, n] }), A.text('Result', r, 'ok'));
}
A.scenario('Six days', 'delay = 2, forget = 4', () => run(6, 2, 4));
A.scenario('Eight days', 'delay = 1, forget = 3', () => run(8, 1, 3));
'''),

P(num=2187, slug="minimum-time-to-complete-trips", title="Minimum Time to Complete Trips", diff="Medium", topic="Binary Search", cls="MinimumTripTime",
idea="In a given time, the number of trips is easy to count, and it never falls with more time.",
vname="Search the time",
variants=[dict(
name="Next finished trip from a heap",
idea="Take the trip that ends first, again and again.",
approach=r'''
**Simulation.** The heap holds the end of the current trip of each bus. The end of trip number `totalTrips` is the answer.

* Time: **O(k log n)** — one heap operation for each of the `k` trips.
* Space: **O(n)** — one entry per bus.
''',
tc="nlogn", sc="n",
java=r'''
public class MinimumTripTime {

    public long minimumTime(int[] time, int totalTrips) {
        PriorityQueue<long[]> ends = new PriorityQueue<>(Comparator.comparingLong(b -> b[0])); // end, duration
        for (int t : time) ends.add(new long[]{t, t});
        long now = 0;
        for (int trip = 0; trip < totalTrips; trip++) {
            long[] bus = ends.poll();
            now = bus[0];
            bus[0] += bus[1];
            ends.add(bus);
        }
        return now;
    }
}
''',
trace=r'''
function run(T, k) {
  const E = T.slice(); let n = 0; A.step('End of the current trip of each bus.', A.arr('time', T), A.arr('trip ends at', E)); for (let j = 1; j <= k; j++) { const i = E.indexOf(Math.min(...E)); n = E[i]; E[i] += T[i]; A.step(`Trip ${j}: bus ${i} finishes at ${n}; its next trip ends at ${E[i]}.`, A.arr('time', T, { hl: { [i]: 'cur' } }), A.arr('trip ends at', E, { hl: { [i]: 'ok' } }), A.vars({ time: n })); } A.step(`Shortest time: ${n}.`, A.text('Result', n, 'ok'));
}
A.scenario('Seven trips', '4 buses', () => run([3, 4, 7, 9], 7));
''',
)],
spec=r'''
Bus `i` needs `time[i]` per trip and drives without pause; all buses drive independently. Return the shortest time in which they complete at least `totalTrips` trips together.

**Example**
```
time = [1,2,3], totalTrips = 5 → 3
time = [2], totalTrips = 1     → 2
```

**Constraints**
* `1 <= time.length <= 10^5`, `1 <= time[i], totalTrips <= 10^7`
''',
approach=r'''
**Binary search on the answer.** In time `t`, bus `i` makes `⌊t / time[i]⌋` trips. The fastest bus alone needs `min · totalTrips`, which is the upper bound; it also keeps the sum of trips small enough for a `long`.

* Time: **O(n log(min · total))** — up to 47 rounds over all buses.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MinimumTripTime {

    public long minimumTime(int[] time, int totalTrips) {
        int fastest = Integer.MAX_VALUE;
        for (int t : time) fastest = Math.min(fastest, t);
        long lo = fastest, hi = (long) fastest * totalTrips;
        while (lo < hi) {
            long mid = (lo + hi) >>> 1, trips = 0;
            for (int t : time) trips += mid / t;
            if (trips >= totalTrips) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
test=r'''
class MinimumTripTimeTest {

    private final MinimumTripTime solution = new MinimumTripTime();

    @Test
    void examples() {
        assertEquals(3L, solution.minimumTime(new int[]{1, 2, 3}, 5));
        assertEquals(2L, solution.minimumTime(new int[]{2}, 1));
        assertEquals(1000000L, solution.minimumTime(new int[]{10000000, 1000}, 1000));
        assertEquals(25L, solution.minimumTime(new int[]{5, 10, 10}, 9));
    }
}
''',
trace=r'''
function run(T, k) {
  const f = Math.min(...T); let l = f, h = f * k; A.step(`The fastest bus alone needs ${f} × ${k} = ${h}.`, A.arr('time', T), A.vars({ low: l, high: h })); while (l < h) { const m = Math.floor((l + h) / 2), c = T.map(t => Math.floor(m / t)), s = c.reduce((a, b) => a + b), o = s >= k; A.step(`Time ${m}: ${s} trips. ${o ? 'Enough, try less.' : 'Too few.'}`, A.arr('time', T), A.arr('trips', c, { hl: Object.fromEntries(c.map((x, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ low: l, high: h })); if (o) h = m; else l = m + 1; } A.step(`Shortest time: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Three buses', '9 trips', () => run([5, 10, 10], 9));
A.scenario('Seven trips', '4 buses', () => run([3, 4, 7, 9], 7));
'''),

P(num=2429, slug="minimize-xor", title="Minimize XOR", diff="Medium", topic="Bit Manipulation", cls="MinimizeXor",
idea="Start with num1 and add or remove ones at the lowest places.",
vname="Correct the number of ones",
variants=[dict(
name="Build from the top",
idea="Copy the ones of num1 from the highest bit down, then fill the lowest zeros.",
approach=r'''
**Two passes over the bits.** Ones of `num1` are matched from the most valuable place on while ones are left to give. If some remain afterwards, they go to the lowest free places.

* Time: **O(log n)** — 30 bits, twice.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class MinimizeXor {

    public int minimizeXor(int num1, int num2) {
        int left = Integer.bitCount(num2), x = 0;
        for (int bit = 1 << 30; bit > 0 && left > 0; bit >>= 1) {
            if ((num1 & bit) == 0) continue;
            x |= bit;
            left--;
        }
        for (int bit = 1; left > 0; bit <<= 1) {
            if ((x & bit) != 0) continue;
            x |= bit;
            left--;
        }
        return x;
    }
}
''',
trace=r'''
function run(a, b) {
  const w = Math.max(a, b).toString(2).length, B = x => x.toString(2).padStart(w, '0'); let l = [...B(b)].filter(c => c === '1').length; const x = new Array(w).fill('0'), n = B(a); A.step(`${l} one${l > 1 ? 's' : ''} to place.`, A.chars('num1', n), A.chars('num2', B(b)), A.chars('x', x)); for (let i = 0; i < w && l; i++) { const o = n[i] === '1'; if (o) { x[i] = '1'; l--; } A.step(`Bit ${w - 1 - i} of num1 is ${n[i]}${o ? ': copy it' : ''}.`, A.chars('num1', n, { hl: { [i]: o ? 'ok' : 'cur' } }), A.chars('x', x, { hl: { [i]: o ? 'ok' : '' } }), A.vars({ 'ones left': l })); } for (let i = w - 1; l; i--) { const o = x[i] === '0'; if (o) { x[i] = '1'; l--; } A.step(`From below, bit ${w - 1 - i}: ${o ? 'free, set it' : 'used already'}.`, A.chars('x', x, { hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ 'ones left': l })); } A.step(`x = ${parseInt(x.join(''), 2)}.`, A.text('Result', parseInt(x.join(''), 2), 'ok'));
}
A.scenario('More ones needed', 'num1 = 1, num2 = 12', () => run(1, 12));
A.scenario('Fewer ones needed', 'num1 = 25, num2 = 72', () => run(25, 72));
''',
)],
spec=r'''
Find the number `x` that has as many 1 bits as `num2` and for which `x XOR num1` is smallest.

**Example**
```
num1 = 3, num2 = 5  → 3
num1 = 1, num2 = 12 → 3
```

**Constraints**
* `1 <= num1, num2 <= 10^9`
''',
approach=r'''
**Cheap places first.** `x = num1` would give 0. If it has too many ones, some must be removed: the lowest ones cost least. If it has too few, set the lowest zeros. `x & (x - 1)` removes the lowest one, `x | (x + 1)` sets the lowest zero.

* Time: **O(log n)** — one step per changed bit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class MinimizeXor {

    public int minimizeXor(int num1, int num2) {
        int x = num1, missing = Integer.bitCount(num2) - Integer.bitCount(num1);
        for (; missing > 0; missing--) x |= x + 1;
        for (; missing < 0; missing++) x &= x - 1;
        return x;
    }
}
''',
test=r'''
class MinimizeXorTest {

    private final MinimizeXor solution = new MinimizeXor();

    @Test
    void examples() {
        assertEquals(3, solution.minimizeXor(3, 5));
        assertEquals(3, solution.minimizeXor(1, 12));
        assertEquals(24, solution.minimizeXor(25, 72));
        assertEquals(1000000000, solution.minimizeXor(1000000000, 1000000000));
        assertEquals(8, solution.minimizeXor(13, 1));
    }
}
''',
trace=r'''
function run(a, b) {
  const w = Math.max(a, b).toString(2).length + 1, B = x => x.toString(2).padStart(w, '0'), C = x => [...B(x)].filter(c => c === '1').length; let x = a, m = C(b) - C(a); A.step(`num1 has ${C(a)} one${C(a) === 1 ? '' : 's'}, num2 has ${C(b)}.`, A.chars('num1', B(a)), A.chars('num2', B(b))); A.step(m > 0 ? `Set ${m} more.` : m < 0 ? `Remove ${-m}.` : 'The number is right.', A.chars('x', B(x))); while (m) { const y = m > 0 ? x | (x + 1) : x & (x - 1), i = [...B(y)].findIndex((c, k) => c !== B(x)[k]); A.step(`${m > 0 ? 'Set the lowest zero' : 'Remove the lowest one'}: ${B(x)} becomes ${B(y)}.`, A.chars('x', B(y), { hl: { [i]: m > 0 ? 'ok' : 'bad' } })); x = y; m -= Math.sign(m); } A.step(`x XOR num1 = ${x ^ a}.`, A.chars('x', B(x)), A.chars('num1', B(a)), A.chars('XOR', B(x ^ a))); A.step(`x = ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('More ones needed', 'num1 = 1, num2 = 12', () => run(1, 12));
A.scenario('Fewer ones needed', 'num1 = 25, num2 = 72', () => run(25, 72));
'''),

P(num=885, slug="spiral-matrix-iii", title="Spiral Matrix III", diff="Medium", topic="Simulation", cls="SpiralWalk",
idea="Sides of the lengths 1, 1, 2, 2, 3, 3, …; cells outside the grid are walked but not recorded.",
vname="Walk the full spiral",
variants=[dict(
name="Number the cells by a formula",
idea="Compute the place of each cell in the endless spiral and sort by it.",
approach=r'''
**Rings around the start.** A cell with the offset `(dr, dc)` lies in ring `k = max(|dr|, |dc|)`. The inner rings hold `(2k - 1)²` cells. Within ring `k`, the way goes down the right side, along the bottom, up the left side and along the top; each side has `2k` cells. This gives a unique number for each cell. Sorting the cells of the grid by this number gives the order, without walking outside.

* Time: **O(rows · cols · log(rows · cols))** — sorting all cells.
* Space: **O(rows · cols)** — the sorted list of cells.
''',
tc="n2", sc="n2",
java=r'''
public class SpiralWalk {

    public int[][] spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        int[][] cells = new int[rows * cols][];
        for (int i = 0; i < cells.length; i++) cells[i] = new int[]{i / cols, i % cols};
        Arrays.sort(cells, Comparator.comparingInt(p -> number(p[0] - rStart, p[1] - cStart)));
        return cells;
    }

    private int number(int dr, int dc) {
        int k = Math.max(Math.abs(dr), Math.abs(dc));
        if (k == 0) return 0;
        int inner = (2 * k - 1) * (2 * k - 1);
        if (dc == k && dr > -k) return inner + dr + k - 1;
        if (dr == k) return inner + 2 * k - 1 + k - dc;
        if (dc == -k) return inner + 4 * k - 1 + k - dr;
        return inner + 6 * k - 1 + dc + k;
    }
}
''',
trace=r'''
function run(R, C, r, c) {
  const num = (y, x) => { const k = Math.max(Math.abs(y), Math.abs(x)); if (!k) return 0; const s = (2 * k - 1) ** 2; return x === k && y > -k ? s + y + k - 1 : y === k ? s + 3 * k - 1 - x : x === -k ? s + 5 * k - 1 - y : s + 7 * k - 1 + x; }; const K = [...Array(R)].map((_, i) => [...Array(C)].map((_, j) => Math.max(Math.abs(i - r), Math.abs(j - c)))), G = K.map(q => q.map(() => '')); A.step('Each cell belongs to a ring around the start.', A.grid('ring', K, { hl: { [`${r},${c}`]: 'cur' } })); for (let k = 0; k <= Math.max(...K.flat()); k++) { const h = {}; K.forEach((q, i) => q.forEach((x, j) => { if (x === k) { G[i][j] = num(i - r, j - c); h[`${i},${j}`] = 'ok'; } })); A.step(k ? `Ring ${k} begins with the number ${(2 * k - 1) ** 2}.` : 'The start has the number 0.', A.grid('number in the endless spiral', G, { hl: h })); } const L = G.flatMap((q, i) => q.map((x, j) => [x, i, j])).sort((a, b) => a[0] - b[0]); A.step('Missing numbers belong to cells outside the grid. Sort the rest.', A.arr('sorted numbers', L.map(x => x[0]))); const O = G.map(q => q.slice()); L.forEach(([, i, j], n) => (O[i][j] = n + 1)); A.step(`All ${L.length} cells in their order.`, A.grid('Result', O));
}
A.scenario('Start in the middle', '3 × 3', () => run(3, 3, 1, 1));
A.scenario('Start near the border', '3 × 4', () => run(3, 4, 0, 3));
''',
)],
spec=r'''
Start at `(rStart, cStart)` in a grid, facing east, and walk in a clockwise spiral, also outside the grid. Return all cells of the grid in the order in which they are visited.

**Example**
```
rows = 1, cols = 4, start (0,0) → [[0,0],[0,1],[0,2],[0,3]]
```

**Constraints**
* `1 <= rows, cols <= 100`
''',
approach=r'''
**Turn after each side.** After every second side, the length grows by 1. Clockwise, the direction `(dr, dc)` becomes `(dc, -dr)`. Stop when all cells are recorded; at that time the spiral is at most about twice as wide as the longer side of the grid.

* Time: **O(max(rows, cols)²)** — cells of the spiral.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class SpiralWalk {

    public int[][] spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        int[][] out = new int[rows * cols][];
        int r = rStart, c = cStart, dr = 0, dc = 1, found = 0;
        out[found++] = new int[]{r, c};
        for (int side = 0; found < out.length; side++) {
            for (int step = 0; step < side / 2 + 1; step++) {
                r += dr;
                c += dc;
                if (r >= 0 && r < rows && c >= 0 && c < cols) out[found++] = new int[]{r, c};
            }
            int t = dr;
            dr = dc;
            dc = -t;
        }
        return out;
    }
}
''',
test=r'''
class SpiralWalkTest {

    private final SpiralWalk solution = new SpiralWalk();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{0, 0}, {0, 1}, {0, 2}, {0, 3}}, solution.spiralMatrixIII(1, 4, 0, 0));
        assertArrayEquals(new int[][]{{0, 0}}, solution.spiralMatrixIII(1, 1, 0, 0));
        assertArrayEquals(new int[][]{{1, 1}, {1, 2}, {2, 2}, {2, 1}, {2, 0}, {1, 0}, {0, 0}, {0, 1}, {0, 2}}, solution.spiralMatrixIII(3, 3, 1, 1));
        assertEquals(30, solution.spiralMatrixIII(5, 6, 1, 4).length);
        assertArrayEquals(new int[]{0, 0}, solution.spiralMatrixIII(5, 6, 1, 4)[29]);
    }
}
''',
trace=r'''
function run(R, C, r, c) {
  const G = [...Array(R)].map(() => new Array(C).fill('')); let n = 1, d = [0, 1]; const W = { '0,1': 'east', '1,0': 'south', '0,-1': 'west', '-1,0': 'north' }; G[r][c] = 1; A.step('Record the start as cell 1.', A.grid('order', G, { hl: { [`${r},${c}`]: 'cur' } })); for (let s = 0; n < R * C; s++) { const h = {}, l = (s >> 1) + 1; let k = 0; for (let i = 0; i < l; i++) { r += d[0]; c += d[1]; if (G[r]?.[c] !== undefined) { G[r][c] = ++n; k++; h[`${r},${c}`] = 'ok'; } } A.step(`${l} step${l > 1 ? 's' : ''} ${W[d.join()]}: ${k === l ? (k > 1 ? 'all in the grid' : 'in the grid') : `${k} in the grid, ${l - k} outside`}.`, A.grid('order', G, { hl: h }), A.vars({ row: r, column: c, recorded: n })); d = [d[1], -d[0] + 0]; } A.step(`All ${n} cells are recorded.`, A.grid('Result', G));
}
A.scenario('Start in the middle', '3 × 3', () => run(3, 3, 1, 1));
A.scenario('Start near the border', '3 × 4', () => run(3, 4, 0, 3));
'''),

P(num=958, slug="check-completeness-of-a-binary-tree", title="Check Completeness of a Binary Tree", diff="Medium", topic="Binary Tree BFS", cls="CompleteTree",
idea="Read the tree level by level, including empty places; after the first gap, nothing may follow.",
vname="No node after a gap", helpers=["TreeNode"],
variants=[dict(
name="Number the places",
idea="Give each node its place number; in a complete tree, the largest equals the number of nodes.",
approach=r'''
**Numbers as in a heap.** The root is 1, the children of `i` are `2i` and `2i + 1`. A number above the node count shows that a place before it is empty. Stopping there also keeps the numbers small.

* Time: **O(n)** — each node at most once.
* Space: **O(h)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class CompleteTree {

    public boolean isCompleteTree(TreeNode root) {
        return fits(root, 1, size(root));
    }

    private boolean fits(TreeNode node, int place, int size) {
        if (node == null) return true;
        return place <= size && fits(node.left, 2 * place, size) && fits(node.right, 2 * place + 1, size);
    }

    private int size(TreeNode node) {
        return node == null ? 0 : 1 + size(node.left) + size(node.right);
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), n = a.filter(x => x !== null).length, H = {}, P = []; A.step(`${n} nodes: the places 1 to ${n} must be used.`, A.tree('tree', R)); const f = (t, p) => { if (!t) return true; const o = p <= n; H[t.id] = o ? 'ok' : 'bad'; P.push(`${t.val}: ${p}`); A.step(`Node ${t.val} has place ${p}${o ? '' : `, above ${n}`}.`, A.tree('tree', R, { hl: H }), A.arr('node: place', P, { noIdx: true })); return o && f(t.left, 2 * p) && f(t.right, 2 * p + 1); }; const r = f(R, 1); A.step(r ? 'Complete.' : 'Some place before it is empty.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Complete', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Gap before a node', '[1,2,3,4,5,null,7]', () => run([1, 2, 3, 4, 5, null, 7]));
''',
)],
spec=r'''
In a complete binary tree, every level except possibly the last is full, and the last one is filled from the left. Return whether the tree is complete.

**Example**
```
[1,2,3,4,5,6]      → true
[1,2,3,4,5,null,7] → false
```

**Constraints**
* `1 <= number of nodes <= 100`
''',
approach=r'''
**Breadth-first with nulls.** Put missing children into the queue as well. When the first `null` comes out, all remaining entries must be `null` too.

* Time: **O(n)** — each node and each gap once.
* Space: **O(n)** — the queue.
''',
tc="n", sc="n",
java=r'''
public class CompleteTree {

    public boolean isCompleteTree(TreeNode root) {
        Queue<TreeNode> queue = new LinkedList<>(); // allows null
        queue.add(root);
        while (queue.peek() != null) {
            TreeNode node = queue.poll();
            queue.add(node.left);
            queue.add(node.right);
        }
        for (TreeNode node : queue) if (node != null) return false;
        return true;
    }
}
''',
test=r'''
class CompleteTreeTest {

    private final CompleteTree solution = new CompleteTree();

    @Test
    void examples() {
        assertTrue(solution.isCompleteTree(TreeNode.of(1, 2, 3, 4, 5, 6)));
        assertFalse(solution.isCompleteTree(TreeNode.of(1, 2, 3, 4, 5, null, 7)));
        assertTrue(solution.isCompleteTree(TreeNode.of(1)));
        assertFalse(solution.isCompleteTree(TreeNode.of(1, null, 2)));
        assertFalse(solution.isCompleteTree(TreeNode.of(1, 2, 3, null, null, 4, 5)));
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), q = [R], H = {}; const V = h => [A.tree('tree', R, { hl: { ...H, ...h } }), A.arr('queue', q.map(n => (n ? n.val : '∅')), { noIdx: true, hl: { 0: 'cur' } })]; A.step('Read the tree level by level.', V({})); while (q[0]) { const n = q.shift(); q.push(n.left, n.right); H[n.id] = 'sel'; A.step(`Take ${n.val}, add its ${n.left && n.right ? 'children' : 'children or gaps'}.`, V({ [n.id]: 'cur' })); } const x = q.filter(Boolean); A.step(`The first gap: ${x.length ? `${x.map(n => n.val).join(', ')} still follow${x.length === 1 ? 's' : ''}` : 'only gaps follow'}.`, V(Object.fromEntries(x.map(n => [n.id, 'bad'])))); A.step(x.length ? 'Not complete.' : 'Complete.', A.text('Result', !x.length, x.length ? 'bad' : 'ok'));
}
A.scenario('Complete', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Gap before a node', '[1,2,3,4,5,null,7]', () => run([1, 2, 3, 4, 5, null, 7]));
'''),

P(num=805, slug="split-array-with-same-average", title="Split Array With Same Average", diff="Hard", topic="Dynamic Programming", cls="SplitSameAverage",
idea="For each sum, one bit mask tells with how many elements it can be reached.",
vname="Subset sums with their sizes",
variants=[dict(
name="Meet in the middle",
idea="Shift the numbers so that the average is 0, and combine the subset sums of both halves.",
approach=r'''
**Independent of the size of the numbers.** Replace `x` by `n · x - total`; now a part with sum 0 is wanted that is neither empty nor everything. List the sums of all subsets of the left half and look for the opposite of each sum of the right half. Taking all elements on both sides is excluded.

* Time: **O(2^(n/2))** — about 2 · 32768 subsets for 30 numbers.
* Space: **O(2^(n/2))** — the sums of the left half.
''',
tc="exp", sc="exp",
java=r'''
public class SplitSameAverage {

    public boolean splitArraySameAverage(int[] nums) {
        int n = nums.length, total = 0, half = n / 2;
        if (n == 1) return false;
        for (int x : nums) total += x;
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = n * nums[i] - total;
        int[] left = sums(Arrays.copyOf(a, half)), right = sums(Arrays.copyOfRange(a, half, n));
        MyHashSet<Integer> some = new MyHashSet<>(); // sums of the left half without the full one
        for (int m = 1; m < left.length - 1; m++) some.add(left[m]);
        int all = left[left.length - 1];
        if (some.contains(0) || all == 0) return true;
        for (int m = 1; m < right.length; m++)
            if (right[m] == 0 || some.contains(-right[m]) || right[m] == -all && m < right.length - 1) return true;
        return false;
    }

    private int[] sums(int[] a) {
        int[] sum = new int[1 << a.length];
        for (int m = 1; m < sum.length; m++) sum[m] = sum[m & m - 1] + a[Integer.numberOfTrailingZeros(m)];
        return sum;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, t = a.reduce((x, y) => x + y), b = a.map(x => n * x - t), h = n >> 1; A.step(`Replace each x by ${n} · x − ${t}. A part with the sum 0 is wanted.`, A.arr('nums', a), A.arr('shifted', b)); const S = v => [...Array(2 ** v.length).keys()].map(m => v.filter((_, i) => m >> i & 1)), sm = v => v.reduce((x, y) => x + y, 0); const L = S(b.slice(0, h)), R = S(b.slice(h)); A.step('Sums of all subsets of the left half.', A.arr('left half', b.slice(0, h)), A.arr('sums', L.map(sm))); A.step('Now take each subset of the right half.', A.arr('right half', b.slice(h))); for (const r of R) { const k = L.findIndex(l => sm(l) === -sm(r) && l.length + r.length > 0 && l.length + r.length < n); A.step(`Right sum ${sm(r)}: ${k < 0 ? 'nothing fits on the left' : `take ${L[k].length ? L[k].join(', ') : 'nothing'} on the left`}.`, A.arr('right part', r, { noIdx: true }), A.arr('left sums', L.map(sm), { hl: { [k]: 'ok' } })); if (k >= 0) { A.step('A part with the average of the whole array.', A.text('Result', true, 'ok')); return; } } A.step('No combination works.', A.text('Result', false, 'bad'));
}
A.scenario('Not possible', '[6,1,2,4]', () => run([6, 1, 2, 4]));
A.scenario('Possible', '[7,1,2,9,6]', () => run([7, 1, 2, 9, 6]));
''',
)],
spec=r'''
Split `nums` into two non-empty arrays with the same average. Return whether this is possible.

**Example**
```
[1,2,3,4,5,6,7,8] → true   ([1,4,5,8] and [2,3,6,7])
[3,1]             → false
```

**Constraints**
* `1 <= nums.length <= 30`, `0 <= nums[i] <= 10^4`
''',
approach=r'''
**Same average as the whole.** Then `k` chosen elements must have the sum `total · k / n`. So it is a knapsack problem with sum and size. `sizes[s]` has bit `k` set if some `k` elements have the sum `s`. A new element `x` turns `sizes[s]` into `sizes[s + x]`, shifted by one place. In the end, check all sizes `k < n` for which the needed sum is a whole number.

* Time: **O(n · total)** — all sums for each element.
* Space: **O(total)** — one mask per sum.
''',
tc="n2", sc="n",
java=r'''
public class SplitSameAverage {

    public boolean splitArraySameAverage(int[] nums) {
        int n = nums.length, total = 0;
        for (int x : nums) total += x;
        int[] sizes = new int[total + 1];
        sizes[0] = 1;
        for (int x : nums)
            for (int s = total; s >= x; s--) sizes[s] |= sizes[s - x] << 1;
        for (int k = 1; k < n; k++)
            if (total * k % n == 0 && (sizes[total * k / n] >> k & 1) == 1) return true;
        return false;
    }
}
''',
test=r'''
class SplitSameAverageTest {

    private final SplitSameAverage solution = new SplitSameAverage();

    @Test
    void examples() {
        assertTrue(solution.splitArraySameAverage(new int[]{1, 2, 3, 4, 5, 6, 7, 8}));
        assertFalse(solution.splitArraySameAverage(new int[]{3, 1}));
        assertFalse(solution.splitArraySameAverage(new int[]{5}));
        assertTrue(solution.splitArraySameAverage(new int[]{5, 3, 11, 19, 2}));
        assertFalse(solution.splitArraySameAverage(new int[]{0, 0, 1}));
        assertTrue(solution.splitArraySameAverage(new int[]{0, 0}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, t = a.reduce((x, y) => x + y), M = [...Array(t + 1)].map(() => new Set()); M[0].add(0); const V = h => A.arr('possible sizes by sum', M.map(s => [...s].sort().join(' ')), { hl: h }); A.step(`Total ${t}, ${n} elements.`, A.arr('nums', a), V({ 0: 'cur' })); a.forEach((x, i) => { const h = {}; for (let s = t; s >= x; s--) for (const k of [...M[s - x]]) if (!M[s].has(k + 1)) { M[s].add(k + 1); h[s] = 'ok'; } A.step(`Element ${x}: from each reachable sum to one that is ${x} higher, one element more.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), V(h)); }); for (let k = 1; k < n; k++) { const q = t * k / n, w = Number.isInteger(q), o = w && M[q].has(k); A.step(w ? `${k} element${k > 1 ? 's need' : ' needs'} the sum ${q}: ${o ? 'possible' : 'not possible'}.` : `${k} element${k > 1 ? 's' : ''}: ${t} · ${k} / ${n} is not a whole number.`, V(w ? { [q]: o ? 'ok' : 'bad' } : {})); if (o) { A.step('Both parts have the same average.', A.text('Result', true, 'ok')); return; } } A.step('No size works.', A.text('Result', false, 'bad'));
}
A.scenario('Possible', '[5,3,1,2,4]', () => run([5, 3, 1, 2, 4]));
A.scenario('Not possible', '[6,1,2,4]', () => run([6, 1, 2, 4]));
'''),

P(num=717, slug="1-bit-and-2-bit-characters", title="1-bit and 2-bit Characters", diff="Easy", topic="Array", cls="OneBitCharacter",
idea="A 1 starts a character of two bits, a 0 stands alone.",
vname="Jump over the characters",
variants=[dict(
name="Count the ones at the end",
idea="Only the ones directly before the last 0 matter.",
approach=r'''
**Parity.** Every 0 ends a character. After the last 0 before them, the ones pair up as `11`. If their number is even, the final 0 stands alone; if it is odd, the last 1 takes it.

* Time: **O(n)** — in the worst case; often much shorter.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class OneBitCharacter {

    public boolean isOneBitCharacter(int[] bits) {
        int i = bits.length - 2;
        while (i >= 0 && bits[i] == 1) i--;
        return (bits.length - i) % 2 == 0;
    }
}
''',
trace=r'''
function run(b) {
  let i = b.length - 2, n = 0; const h = { [b.length - 1]: 'cur' }; A.step('Go left from the last 0.', A.arr('bits', b, { hl: h })); while (i >= 0 && b[i] === 1) { h[i] = 'ok'; n++; A.step(`${n} one${n > 1 ? 's' : ''}.`, A.arr('bits', b, { hl: h })); i--; } A.step(i < 0 ? 'The start is reached.' : 'A 0 ends an earlier character: stop.', A.arr('bits', b, { hl: { ...h, [i]: 'bad' } })); const o = n % 2 === 0; A.step(o ? 'Even: all ones form pairs.' : 'Odd: one of them needs the last 0.', A.vars({ ones: n })); A.step(o ? 'One bit.' : 'Two bits.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Even number', '[1,0,1,1,0]', () => run([1, 0, 1, 1, 0]));
A.scenario('Two bits at the end', '[0,1,1,1,0]', () => run([0, 1, 1, 1, 0]));
''',
)],
spec=r'''
Characters are encoded as `0`, `10` or `11`. `bits` ends with 0. Return whether the last character must be the single `0`.

**Example**
```
[1,0,0]   → true
[1,1,1,0] → false
```

**Constraints**
* `1 <= bits.length <= 1000`
''',
approach=r'''
**Unique decoding.** From the left, each bit tells how long the character is: move by 2 after a 1, by 1 after a 0. The question is whether the pointer lands on the last index or jumps over it.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class OneBitCharacter {

    public boolean isOneBitCharacter(int[] bits) {
        int i = 0;
        while (i < bits.length - 1) i += bits[i] + 1;
        return i == bits.length - 1;
    }
}
''',
test=r'''
class OneBitCharacterTest {

    private final OneBitCharacter solution = new OneBitCharacter();

    @Test
    void examples() {
        assertTrue(solution.isOneBitCharacter(new int[]{1, 0, 0}));
        assertFalse(solution.isOneBitCharacter(new int[]{1, 1, 1, 0}));
        assertTrue(solution.isOneBitCharacter(new int[]{0}));
        assertFalse(solution.isOneBitCharacter(new int[]{0, 1, 0}));
    }
}
''',
trace=r'''
function run(b) {
  let i = 0; const e = b.length - 1, C = []; A.step('Decode from the left.', A.arr('bits', b)); while (i < e) { const t = b[i] === 1; C.push(b.slice(i, i + b[i] + 1).join('')); A.step(t ? 'A 1: this character has two bits.' : 'A 0: a character on its own.', A.arr('bits', b, { hl: t ? { [i]: 'cur', [i + 1]: 'cur' } : { [i]: 'ok' } }), A.arr('characters', C, { noIdx: true })); i += b[i] + 1; } const o = i === e; A.step(o ? 'The last 0 is left over.' : 'The last 0 belongs to a character of two bits.', A.arr('bits', b, { hl: { [e]: o ? 'ok' : 'bad' } })); A.step(o ? 'One bit.' : 'Two bits.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('One bit at the end', '[1,1,0,1,0,0]', () => run([1, 1, 0, 1, 0, 0]));
A.scenario('Two bits at the end', '[0,1,1,1,0]', () => run([0, 1, 1, 1, 0]));
'''),

P(num=768, slug="max-chunks-to-make-sorted-ii", title="Max Chunks To Make Sorted II", diff="Hard", topic="Monotonic Stack", cls="MaxChunksSorted",
idea="A smaller number merges all chunks whose maximum is larger.",
vname="Stack of chunk maxima",
variants=[dict(
name="Compare with the sorted array",
idea="A chunk can end where the prefix has the same sum as the sorted prefix.",
approach=r'''
**Prefix sums.** The sorted prefix has the smallest possible sum for its length. Equal sums therefore mean equal numbers in both prefixes.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class MaxChunksSorted {

    public int maxChunksToSorted(int[] arr) {
        int[] sorted = arr.clone();
        Arrays.sort(sorted);
        int chunks = 0;
        long difference = 0;
        for (int i = 0; i < arr.length; i++) {
            difference += arr[i] - sorted[i];
            if (difference == 0) chunks++;
        }
        return chunks;
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y); let p = 0, q = 0, c = 0, f = 0; A.step('Compare the prefix sums with those of the sorted array.', A.arr('arr', a), A.arr('sorted', s)); a.forEach((x, i) => { p += x; q += s[i]; const o = p === q; if (o) c++; A.step(`Sums ${p} and ${q}${o ? ': a chunk ends here' : ''}.`, A.arr('arr', a, { range: [f, i], hl: { [i]: o ? 'ok' : 'cur' } }), A.arr('sorted', s, { range: [f, i], hl: { [i]: o ? 'ok' : 'cur' } }), A.vars({ chunks: c })); if (o) f = i + 1; }); A.step(`${c} chunk${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Chunks are joined', '[1,4,2,3,6,5]', () => run([1, 4, 2, 3, 6, 5]));
''',
), dict(
name="Maximum on the left, minimum on the right",
idea="A cut is possible where nothing on the left is larger than anything on the right.",
approach=r'''
**Two directions.** Compute the smallest number from each index to the end. While reading from the left, keep the maximum; if it is at most the minimum of the rest, cut here.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the minima.
''',
tc="n", sc="n",
java=r'''
public class MaxChunksSorted {

    public int maxChunksToSorted(int[] arr) {
        int n = arr.length, chunks = 1;
        int[] min = arr.clone();
        for (int i = n - 2; i >= 0; i--) min[i] = Math.min(min[i], min[i + 1]);
        for (int i = 0, max = 0; i < n - 1; i++) {
            max = Math.max(max, arr[i]);
            if (max <= min[i + 1]) chunks++;
        }
        return chunks;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, m = a.slice(); for (let i = n - 2; i >= 0; i--) m[i] = Math.min(m[i], m[i + 1]); let M = 0, c = 1; A.step('Smallest number from each index to the end.', A.arr('arr', a), A.arr('minimum from here', m)); for (let i = 0; i < n - 1; i++) { M = Math.max(M, a[i]); const o = M <= m[i + 1]; if (o) c++; A.step(`Up to ${i}: maximum ${M}. The rest begins with minimum ${m[i + 1]}: ${o ? 'cut' : 'no cut'}.`, A.arr('arr', a, { range: [0, i] }), A.arr('minimum from here', m, { hl: { [i + 1]: o ? 'ok' : 'bad' } }), A.vars({ chunks: c })); } A.step(`${c} chunk${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Chunks are joined', '[1,4,2,3,6,5]', () => run([1, 4, 2, 3, 6, 5]));
''',
)],
spec=r'''
Split `arr` into as many chunks as possible so that sorting each chunk separately gives the sorted array. Return the number of chunks.

**Example**
```
[5,4,3,2,1] → 1
[2,1,3,4,4] → 4
```

**Constraints**
* `1 <= arr.length <= 2000`
''',
approach=r'''
**Maximum per chunk.** The stack holds the maxima of the chunks so far, in rising order. A number that is at least as large as the top starts its own chunk. A smaller one must come before all larger numbers, so every chunk with a larger maximum is joined; the joined chunk keeps the largest maximum.

* Time: **O(n)** — each element is pushed and popped at most once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class MaxChunksSorted {

    public int maxChunksToSorted(int[] arr) {
        Deque<Integer> maxima = new ArrayDeque<>();
        for (int x : arr) {
            int max = maxima.isEmpty() ? x : Math.max(x, maxima.peek());
            while (!maxima.isEmpty() && maxima.peek() > x) maxima.pop();
            maxima.push(max);
        }
        return maxima.size();
    }
}
''',
test=r'''
class MaxChunksSortedTest {

    private final MaxChunksSorted solution = new MaxChunksSorted();

    @Test
    void examples() {
        assertEquals(1, solution.maxChunksToSorted(new int[]{5, 4, 3, 2, 1}));
        assertEquals(4, solution.maxChunksToSorted(new int[]{2, 1, 3, 4, 4}));
        assertEquals(1, solution.maxChunksToSorted(new int[]{7}));
        assertEquals(3, solution.maxChunksToSorted(new int[]{1, 4, 2, 3, 6, 5}));
    }
}
''',
trace=r'''
function run(a) {
  const S = []; A.step('Each stack entry is the maximum of a chunk.', A.arr('arr', a), A.stack('maxima', S)); a.forEach((x, i) => { const t = S.at(-1), m = S.length ? Math.max(x, t) : x; let k = 0; while (S.length && S.at(-1) > x) { S.pop(); k++; } S.push(m); A.step(k ? `${x} is smaller than ${k} maxim${k > 1 ? 'a: join these chunks' : 'um: it joins that chunk'}, the maximum is ${m}.` : `${x} starts its own chunk.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.stack('maxima', S)); }); A.step(`${S.length} chunk${S.length === 1 ? '' : 's'}.`, A.text('Result', S.length, 'ok'));
}
A.scenario('Chunks are joined', '[1,4,2,3,6,5]', () => run([1, 4, 2, 3, 6, 5]));
A.scenario('Equal numbers', '[2,1,3,4,4]', () => run([2, 1, 3, 4, 4]));
'''),

P(num=2145, slug="count-the-hidden-sequences", title="Count the Hidden Sequences", diff="Medium", topic="Prefix Sum", cls="HiddenSequences",
idea="All sequences have the same shape; only its height range matters.",
vname="Width of the sequence",
variants=[dict(
name="Try every first value",
idea="Build the sequence for each start and check the borders.",
approach=r'''
**Brute force.** The start determines everything. Stop as soon as a value leaves the range.

* Time: **O(n · (upper - lower))** — a pass for every start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class HiddenSequences {

    public int numberOfArrays(int[] differences, int lower, int upper) {
        int count = 0;
        for (int start = lower; start <= upper; start++) {
            long value = start;
            boolean inside = true;
            for (int i = 0; i < differences.length && inside; i++) {
                value += differences[i];
                inside = value >= lower && value <= upper;
            }
            if (inside) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(D, l, u) {
  let c = 0; A.step(`Try each start from ${l} to ${u}.`, A.arr('differences', D)); for (let s = l; s <= u; s++) { const P = [s]; let o = true; for (const d of D) { P.push(P.at(-1) + d); if (P.at(-1) < l || P.at(-1) > u) { o = false; break; } } if (o) c++; A.step(`Start ${s}: ${o ? 'everything is inside' : `${P.at(-1)} is outside`}.`, A.arr('sequence', P, { hl: { [P.length - 1]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} sequence${c === 1 ? '' : 's'}.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Two sequences', 'from 1 to 6', () => run([1, -3, 4], 1, 6));
''',
)],
spec=r'''
`differences[i]` is the difference between neighbouring elements `i + 1` and `i` of a hidden sequence. All its elements lie in `[lower, upper]`. Return how many sequences are possible.

**Example**
```
[1,-3,4], lower = 1, upper = 6       → 2
[3,-4,5,1,-2], lower = -4, upper = 5 → 4
[4,-7,2], lower = 3, upper = 6       → 0
```

**Constraints**
* `1 <= differences.length <= 10^5`, values up to `10^5` in absolute value
''',
approach=r'''
**Shift the shape.** Start with 0 and compute the lowest and highest point. The shape needs `highest - lowest`; in the allowed range of width `upper - lower`, it can be shifted to `(upper - lower) - (highest - lowest) + 1` places. The sums may exceed an `int`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class HiddenSequences {

    public int numberOfArrays(int[] differences, int lower, int upper) {
        long value = 0, min = 0, max = 0;
        for (int d : differences) {
            value += d;
            min = Math.min(min, value);
            max = Math.max(max, value);
        }
        return (int) Math.max(0, (upper - lower) - (max - min) + 1);
    }
}
''',
test=r'''
class HiddenSequencesTest {

    private final HiddenSequences solution = new HiddenSequences();

    @Test
    void examples() {
        assertEquals(2, solution.numberOfArrays(new int[]{1, -3, 4}, 1, 6));
        assertEquals(4, solution.numberOfArrays(new int[]{3, -4, 5, 1, -2}, -4, 5));
        assertEquals(0, solution.numberOfArrays(new int[]{4, -7, 2}, 3, 6));
    }
}
''',
trace=r'''
function run(D, l, u) {
  const P = [0]; A.step('Start the shape at 0.', A.arr('differences', D), A.arr('shape', P)); D.forEach((d, i) => { P.push(P.at(-1) + d); const m = Math.min(...P), M = Math.max(...P); A.step(`${d < 0 ? '−' : '+'} ${Math.abs(d)}: ${P.at(-1)}.`, A.arr('differences', D, { hl: { [i]: 'cur' } }), A.arr('shape', P, { hl: { [P.indexOf(m)]: 'alt', [P.indexOf(M)]: 'ok' } }), A.vars({ lowest: m, highest: M })); }); const w = Math.max(...P) - Math.min(...P), r = Math.max(0, u - l - w + 1); A.step(`The shape is ${w} high, the range ${u - l}: ${r ? `${u - l} − ${w} + 1 = ${r} places` : 'it does not fit'}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Four places', 'from −4 to 5', () => run([3, -4, 5, 1, -2], -4, 5));
A.scenario('Does not fit', 'from 3 to 6', () => run([4, -7, 2], 3, 6));
'''),

P(num=749, slug="contain-virus", title="Contain Virus", diff="Hard", topic="Matrix", cls="ContainVirus",
idea="Find all regions, isolate the one that threatens most cells, and let the others grow.",
vname="Simulate day by day",
variants=[dict(
name="Regions as sets of a union-find",
idea="Join infected neighbours, then let every healthy cell look at the regions around it.",
approach=r'''
**Look from the healthy side.** Each day, a union-find joins neighbouring infected cells. Every healthy cell then looks at its four neighbours: each infected one needs a wall, and each different region counts the cell as threatened once. After choosing the worst region, a healthy cell becomes infected if any other region touches it. No lists of cells and no recursion over the grid are needed.

* Time: **O(d · m · n)** — `d` days, at most about `m + n`; the union-find steps are practically constant.
* Space: **O(m · n)** — parents, counters and the next state.
''',
tc="n3", sc="n2",
java=r'''
public class ContainVirus {

    private static final int[][] DIRS = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
    private int[] parent;

    public int containVirus(int[][] isInfected) {
        int m = isInfected.length, n = isInfected[0].length, total = 0;
        int[][] g = new int[m][];
        for (int r = 0; r < m; r++) g[r] = isInfected[r].clone();
        while (true) {
            joinRegions(g);
            int[] threatened = new int[m * n], walls = new int[m * n];
            int worst = 0;
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    if (g[r][c] != 0) continue;
                    int[] around = regionsAround(g, r, c);
                    for (int i = 0; i < 4; i++) {
                        if (around[i] < 0) continue;
                        walls[around[i]]++;
                        boolean known = false;
                        for (int j = 0; j < i; j++) known |= around[j] == around[i];
                        if (!known) threatened[around[i]]++;
                    }
                }
            }
            for (int i = 0; i < m * n; i++) if (threatened[i] > threatened[worst]) worst = i;
            if (threatened[worst] == 0) return total;
            total += walls[worst];
            g = nextDay(g, worst);
        }
    }

    private void joinRegions(int[][] g) {
        int m = g.length, n = g[0].length;
        parent = new int[m * n];
        for (int i = 0; i < m * n; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] != 1) continue;
                if (r > 0 && g[r - 1][c] == 1) parent[find(r * n + c)] = find((r - 1) * n + c);
                if (c > 0 && g[r][c - 1] == 1) parent[find(r * n + c)] = find(r * n + c - 1);
            }
        }
    }

    private int[] regionsAround(int[][] g, int r, int c) {
        int[] around = new int[4];
        for (int i = 0; i < 4; i++) {
            int a = r + DIRS[i][0], b = c + DIRS[i][1];
            boolean infected = a >= 0 && b >= 0 && a < g.length && b < g[0].length && g[a][b] == 1;
            around[i] = infected ? find(a * g[0].length + b) : -1;
        }
        return around;
    }

    private int[][] nextDay(int[][] g, int isolated) {
        int m = g.length, n = g[0].length;
        int[][] next = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                next[r][c] = g[r][c] == 1 && find(r * n + c) == isolated ? -1 : g[r][c];
                if (g[r][c] != 0) continue;
                for (int region : regionsAround(g, r, c)) if (region >= 0 && region != isolated) next[r][c] = 1;
            }
        }
        return next;
    }

    private int find(int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
trace=r'''
function run(G) {
  G = G.map(r => r.slice()); const m = G.length, n = G[0].length, D = [[0, 1], [1, 0], [0, -1], [-1, 0]], N = 'ABCDEFGH'; let t = 0; A.step('Infected cells are 1.', A.grid('world', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, 'bad']] : [])))) })); for (let day = 1; ; day++) { const P = {}, find = k => (P[k] === k ? k : find(P[k])); G.forEach((r, i) => r.forEach((x, j) => { if (x !== 1) return; const k = `${i},${j}`; P[k] = k; for (const q of [`${i - 1},${j}`, `${i},${j - 1}`]) if (q in P) P[find(k)] = find(q); })); const R = [...new Set(Object.keys(P).map(find))]; if (!R.length) break; const T = R.map(() => 0), W = R.map(() => 0), H = {}, id = k => R.indexOf(find(k)); G.forEach((r, i) => r.forEach((x, j) => { if (x) return; const S = D.map(([a, b]) => `${i + a},${j + b}`).filter(k => k in P).map(id); S.forEach(q => W[q]++); new Set(S).forEach(q => T[q]++); if (S.length) H[`${i},${j}`] = S; })); const V = () => A.grid('regions', G.map((r, i) => r.map((x, j) => (x === 1 ? N[id(`${i},${j}`)] : x < 0 ? '■' : ''))), { hl: Object.fromEntries([...Object.keys(P).map(k => [k, 'bad']), ...Object.keys(H).map(k => [k, 'alt'])]) }); if (T.every(x => !x)) break; A.step(`Day ${day}: joining neighbours gives ${R.length} region${R.length > 1 ? 's' : ''}.`, V(), A.map('threatened cells', Object.fromEntries(R.map((_, i) => [N[i], T[i]]))), A.map('walls needed', Object.fromEntries(R.map((_, i) => [N[i], W[i]])))); const w = T.indexOf(Math.max(...T)); t += W[w]; A.step(`Isolate region ${N[w]} with ${W[w]} walls.`, V(), A.vars({ walls: t })); const X = G.map(r => r.slice()); Object.keys(P).forEach(k => { const [r, c] = k.split(','); if (id(k) === w) X[r][c] = -1; }); Object.entries(H).forEach(([k, S]) => { const [r, c] = k.split(','); if (S.some(q => q !== w)) X[r][c] = 1; }); G = X; } A.step('No healthy cell is in danger. ■ is isolated.', A.grid('world', G.map(r => r.map(x => (x < 0 ? '■' : x))))); A.step(`${t} walls.`, A.text('Result', t, 'ok'));
}
A.scenario('Two regions', '4 × 8', () => run([[0, 1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Healthy cell inside', '3 × 3', () => run([[1, 1, 1], [1, 0, 1], [1, 1, 1]]));
''',
)],
spec=r'''
Infected cells (1) spread every night to all neighbouring healthy cells (0) unless a wall is in between. Each day, one region can be surrounded completely with walls: the one that would infect the most healthy cells next. Return the number of walls used until the virus is contained or everything is infected.

**Example**
```
[[0,1,0,0,0,0,0,1],[0,1,0,0,0,0,0,1],[0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0]] → 10
[[1,1,1],[1,0,1],[1,1,1]]                                                 → 4
```

**Constraints**
* up to `50 × 50` cells; the region to choose is always unique
''',
approach=r'''
**Three steps per day.** (1) Flood fill finds each region, the different healthy cells it threatens, and the number of walls: one per border between an infected and a healthy cell, so one healthy cell can need several. (2) Mark the most dangerous region as isolated (-1) and count its walls. (3) All other regions infect their threatened cells.

* Time: **O(d · m · n)** — `d` days, at most about `m + n`.
* Space: **O(m · n)** — marks and lists of cells.
''',
tc="n3", sc="n2",
java=r'''
public class ContainVirus {

    public int containVirus(int[][] isInfected) {
        int[][] g = new int[isInfected.length][];
        for (int r = 0; r < g.length; r++) g[r] = isInfected[r].clone();
        for (int total = 0; ; ) {
            List<Region> regions = new ArrayList<>();
            boolean[][] seen = new boolean[g.length][g[0].length];
            int[][] stamp = new int[g.length][g[0].length];
            for (int r = 0; r < g.length; r++) {
                for (int c = 0; c < g[0].length; c++) {
                    if (g[r][c] != 1 || seen[r][c]) continue;
                    Region region = new Region();
                    regions.add(region);
                    explore(g, r, c, seen, stamp, regions.size(), region);
                }
            }
            Region worst = null;
            for (Region x : regions) if (worst == null || x.threatened.size() > worst.threatened.size()) worst = x;
            if (worst == null || worst.threatened.isEmpty()) return total;
            total += worst.walls;
            for (int[] p : worst.cells) g[p[0]][p[1]] = -1;
            for (Region x : regions) if (x != worst) for (int[] p : x.threatened) g[p[0]][p[1]] = 1;
        }
    }

    private static class Region {
        final List<int[]> cells = new ArrayList<>(), threatened = new ArrayList<>();
        int walls;
    }

    private void explore(int[][] g, int r, int c, boolean[][] seen, int[][] stamp, int id, Region region) {
        if (r < 0 || c < 0 || r == g.length || c == g[0].length || g[r][c] == -1) return;
        if (g[r][c] == 0) {
            region.walls++;
            if (stamp[r][c] != id) region.threatened.add(new int[]{r, c});
            stamp[r][c] = id;
            return;
        }
        if (seen[r][c]) return;
        seen[r][c] = true;
        region.cells.add(new int[]{r, c});
        explore(g, r + 1, c, seen, stamp, id, region);
        explore(g, r - 1, c, seen, stamp, id, region);
        explore(g, r, c + 1, seen, stamp, id, region);
        explore(g, r, c - 1, seen, stamp, id, region);
    }
}
''',
test=r'''
class ContainVirusTest {

    private final ContainVirus solution = new ContainVirus();

    @Test
    void examples() {
        assertEquals(10, solution.containVirus(new int[][]{{0, 1, 0, 0, 0, 0, 0, 1}, {0, 1, 0, 0, 0, 0, 0, 1}, {0, 0, 0, 0, 0, 0, 0, 1}, {0, 0, 0, 0, 0, 0, 0, 0}}));
        assertEquals(4, solution.containVirus(new int[][]{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}));
        assertEquals(13, solution.containVirus(new int[][]{{1, 1, 1, 0, 0, 0, 0, 0, 0}, {1, 0, 1, 0, 1, 1, 1, 1, 1}, {1, 1, 1, 0, 0, 0, 0, 0, 0}}));
        assertEquals(0, solution.containVirus(new int[][]{{1}}));
    }
}
''',
trace=r'''
function run(G) {
  G = G.map(r => r.slice()); const S = () => G.map(r => r.map(x => (x < 0 ? '■' : x))); let t = 0; A.step('Infected cells are 1.', A.grid('world', S(), { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, 'bad']] : [])))) })); for (let day = 1; ; day++) { const X = new Set(), Q = []; G.forEach((q, i) => q.forEach((v, j) => { if (v !== 1 || X.has(`${i},${j}`)) return; const R = { c: [], t: new Set(), w: 0 }, st = [[i, j]]; X.add(`${i},${j}`); while (st.length) { const [r, c] = st.pop(); R.c.push(`${r},${c}`); for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { const y = G[a]?.[b], k = `${a},${b}`; if (y === 0) { R.w++; R.t.add(k); } if (y === 1 && !X.has(k)) { X.add(k); st.push([a, b]); } } } Q.push(R); })); if (!Q.length || Q.every(R => !R.t.size)) break; const W = Q.reduce((a, b) => (b.t.size > a.t.size ? b : a)), h = {}; Q.forEach(R => { R.c.forEach(k => (h[k] = R === W ? 'cur' : 'bad')); R.t.forEach(k => (h[k] = 'alt')); }); A.step(`Day ${day}: ${Q.length > 1 ? `the regions threaten ${Q.map(R => R.t.size).join(' and ')} cells` : `the only region threatens ${W.t.size} cell${W.t.size > 1 ? 's' : ''}`}. Isolate the ${Q.length > 1 ? 'worst' : 'region'} with ${W.w} walls.`, A.grid('world', S(), { hl: h }), A.vars({ walls: t += W.w })); W.c.forEach(k => { const [r, c] = k.split(','); G[r][c] = -1; }); Q.forEach(R => R !== W && R.t.forEach(k => { const [r, c] = k.split(','); G[r][c] = 1; })); A.step(Q.length > 1 ? 'The others spread at night. ■ is isolated.' : 'Nothing spreads any more. ■ is isolated.', A.grid('world', S(), { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, x < 0 ? 'ok' : 'bad']] : [])))) })); } A.step('No healthy cell is in danger.', A.grid('world', S())); A.step(`${t} walls.`, A.text('Result', t, 'ok'));
}
A.scenario('Two regions', '4 × 8', () => run([[0, 1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Healthy cell inside', '3 × 3', () => run([[1, 1, 1], [1, 0, 1], [1, 1, 1]]));
'''),

P(num=630, slug="course-schedule-iii", title="Course Schedule III", diff="Hard", topic="Heap", cls="CourseSchedule",
idea="Take courses by deadline; if the time does not suffice, drop the longest one taken.",
vname="Replace the longest course",
variants=[dict(
name="Shortest time per number of courses",
idea="Store how early `k` courses can be finished.",
approach=r'''
**Knapsack by count.** Go through the courses by deadline. `finish[k]` is the shortest total time for `k` of them. A course can extend `k` courses if it still ends by its deadline.

* Time: **O(n²)** — all counts for every course.
* Space: **O(n)** — one time per count.
''',
tc="n2", sc="n",
java=r'''
public class CourseSchedule {

    public int scheduleCourse(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, Comparator.comparingInt(c -> c[1]));
        int[] finish = new int[courses.length + 1];
        int most = 0;
        for (int[] c : byDeadline) {
            for (int k = most; k >= 0; k--) {
                int end = finish[k] + c[0];
                if (end > c[1]) continue;
                if (k == most) finish[++most] = end;
                else finish[k + 1] = Math.min(finish[k + 1], end);
            }
        }
        return most;
    }
}
''',
trace=r'''
function run(C) {
  C = C.slice().sort((a, b) => a[1] - b[1]); const L = C.map(c => `${c[0]} by ${c[1]}`), F = [0]; A.step('Shortest time for each number of courses.', A.arr('courses (days by deadline)', L, { noIdx: true }), A.arr('finish by count', F)); C.forEach(([d, e], i) => { const h = {}; for (let k = F.length - 1; k >= 0; k--) { const x = F[k] + d; if (x <= e && (F[k + 1] === undefined || x < F[k + 1])) { F[k + 1] = x; h[k + 1] = 'ok'; } } A.step(`Course of ${d} days by day ${e}: ${Object.keys(h).length ? `better times for ${Object.keys(h).join(', ')}` : 'no improvement'}.`, A.arr('courses (days by deadline)', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('finish by count', F, { hl: h })); }); A.step(`${F.length - 1} courses.`, A.text('Result', F.length - 1, 'ok'));
}
A.scenario('Longer course is replaced', '5 courses', () => run([[5, 5], [4, 6], [2, 6], [1, 8], [3, 10]]));
''',
)],
spec=r'''
`courses[i] = [duration, lastDay]`: a course takes `duration` days without interruption and must be finished by `lastDay`. Only one at a time is possible, starting on day 1. Return the largest number of courses.

**Example**
```
[[100,200],[200,1300],[1000,1250],[2000,3200]] → 3
[[3,2],[4,3]]                                  → 0
```

**Constraints**
* `1 <= courses.length <= 10^4`
''',
approach=r'''
**Earliest deadline first.** Any set of courses that can be taken can also be taken in the order of the deadlines. Take each course; if the total time then exceeds its deadline, remove the longest one so far. The number stays the same, and the time gets as short as possible for the future.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class CourseSchedule {

    public int scheduleCourse(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, Comparator.comparingInt(c -> c[1]));
        PriorityQueue<Integer> taken = new PriorityQueue<>(Comparator.reverseOrder());
        int time = 0;
        for (int[] c : byDeadline) {
            taken.add(c[0]);
            time += c[0];
            if (time > c[1]) time -= taken.poll();
        }
        return taken.size();
    }
}
''',
test=r'''
class CourseScheduleTest {

    private final CourseSchedule solution = new CourseSchedule();

    @Test
    void examples() {
        assertEquals(3, solution.scheduleCourse(new int[][]{{100, 200}, {200, 1300}, {1000, 1250}, {2000, 3200}}));
        assertEquals(1, solution.scheduleCourse(new int[][]{{1, 2}}));
        assertEquals(0, solution.scheduleCourse(new int[][]{{3, 2}, {4, 3}}));
        assertEquals(4, solution.scheduleCourse(new int[][]{{5, 5}, {4, 6}, {2, 6}, {1, 8}, {3, 10}}));
    }
}
''',
trace=r'''
function run(C) {
  C = C.slice().sort((a, b) => a[1] - b[1]); const L = C.map(c => `${c[0]} by ${c[1]}`), K = []; let t = 0; A.step('Sort by deadline.', A.arr('courses (days by deadline)', L, { noIdx: true })); C.forEach(([d, e], i) => { K.push(d); K.sort((a, b) => b - a); t += d; const o = t <= e; A.step(`Take the course of ${d} days: finished on day ${t}${o ? '' : `, too late for ${e}`}.`, A.arr('courses (days by deadline)', L, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('taken (longest first)', K, { noIdx: true }), A.vars({ time: t })); if (!o) { const x = K.shift(); t -= x; A.step(`Drop the longest one, ${x} days.`, A.arr('taken (longest first)', K, { noIdx: true }), A.vars({ time: t })); } }); A.step(`${K.length} course${K.length === 1 ? '' : 's'}.`, A.text('Result', K.length, K.length ? 'ok' : 'bad'));
}
A.scenario('Longer course is replaced', '5 courses', () => run([[5, 5], [4, 6], [2, 6], [1, 8], [3, 10]]));
A.scenario('One does not fit', '4 courses', () => run([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]));
'''),

P(num=1250, slug="check-if-it-is-a-good-array", title="Check If It Is a Good Array", diff="Hard", topic="Number Theory", cls="GoodArray",
idea="The sums that can be formed are exactly the multiples of the greatest common divisor.",
vname="Greatest common divisor",
variants=[dict(
name="Search a common divisor",
idea="If some number above 1 divides everything, the sum 1 is impossible.",
approach=r'''
**Divisors of one number.** A common divisor must also divide the first number. Go through all its divisors `d > 1` in pairs `d` and `nums[0] / d` and test each one on the whole array. If one divides all numbers, every sum is a multiple of it. If none does, the greatest common divisor is 1.

* Time: **O(√V + n · D)** — `V` is the first number and `D` the number of its divisors.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class GoodArray {

    public boolean isGoodArray(int[] nums) {
        int first = nums[0];
        if (first == 1) return true;
        if (dividesAll(nums, first)) return false;
        for (int d = 2; (long) d * d <= first; d++)
            if (first % d == 0 && (dividesAll(nums, d) || dividesAll(nums, first / d))) return false;
        return true;
    }

    private boolean dividesAll(int[] nums, int d) {
        for (int x : nums) if (x % d != 0) return false;
        return true;
    }
}
''',
trace=r'''
function run(a) {
  const f = a[0]; A.step(`A common divisor must divide ${f}.`, A.arr('nums', a, { hl: { 0: 'cur' } })); const D = [f]; for (let d = 2; d * d <= f; d++) if (f % d === 0) D.push(d, ...(d * d === f ? [] : [f / d])); A.step(`Divisors of ${f} above 1.`, A.arr('divisors', D, { noIdx: true })); for (let i = 0; i < D.length; i++) { const d = D[i], k = a.findIndex(x => x % d); A.step(k < 0 ? `${d} divides all numbers.` : `${d} does not divide ${a[k]}.`, A.arr('nums', a, { hl: k < 0 ? Object.fromEntries(a.map((_, j) => [j, 'bad'])) : { [k]: 'ok' } }), A.arr('divisors', D, { noIdx: true, hl: { [i]: 'cur' } })); if (k < 0) { A.step(`All sums are multiples of ${d}.`, A.vars({ divisor: d })); A.step('Not good.', A.text('Result', false, 'bad')); return; } } A.step('There is no common divisor above 1.', A.text('Result', true, 'ok'));
}
A.scenario('Only together coprime', '[6,10,15]', () => run([6, 10, 15]));
A.scenario('Common divisor', '[12,18,30]', () => run([12, 18, 30]));
''',
)],
spec=r'''
Multiply some of the numbers by any integers (also negative ones) and add them. Return whether the sum 1 is possible.

**Example**
```
[12,5,7,23] → true   (5 · 3 + 7 · (−2))
[29,6,10]   → true
[3,6]       → false
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`
''',
approach=r'''
**Bézout's identity.** With factors `x, y`, the sums `a·x + b·y` are exactly the multiples of `gcd(a, b)`; the same holds for more numbers. So 1 is possible if and only if the greatest common divisor of all numbers is 1. Stop as soon as it becomes 1.

* Time: **O(n + log V)** — the divisor only gets smaller, so all steps of the Euclidean algorithm together are few.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class GoodArray {

    public boolean isGoodArray(int[] nums) {
        int gcd = 0;
        for (int x : nums) {
            while (x > 0) {
                int rest = gcd % x;
                gcd = x;
                x = rest;
            }
            if (gcd == 1) return true;
        }
        return false;
    }
}
''',
test=r'''
class GoodArrayTest {

    private final GoodArray solution = new GoodArray();

    @Test
    void examples() {
        assertTrue(solution.isGoodArray(new int[]{12, 5, 7, 23}));
        assertTrue(solution.isGoodArray(new int[]{29, 6, 10}));
        assertFalse(solution.isGoodArray(new int[]{3, 6}));
        assertTrue(solution.isGoodArray(new int[]{1}));
        assertTrue(solution.isGoodArray(new int[]{6, 10, 15}));
    }
}
''',
trace=r'''
function run(a) {
  let g = 0; A.step('Compute the greatest common divisor of all numbers.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let x = a[i]; const o = g, S = []; while (x) { S.push(`${g} mod ${x} = ${g % x}`); [g, x] = [x, g % x]; } A.step(i ? `gcd(${o}, ${a[i]}) = ${g}.` : `Begin with ${g}.`, A.arr('nums', a, { hl: { [i]: g === 1 ? 'ok' : 'cur' } }), A.arr('steps', i ? S : [], { noIdx: true }), A.vars({ gcd: g })); if (g === 1) { A.step('Every whole number is a multiple of 1, also 1 itself.', A.vars({ gcd: 1 })); A.step('Good.', A.text('Result', true, 'ok')); return; } } A.step(`All sums are multiples of ${g}.`, A.vars({ gcd: g })); A.step('Not good.', A.text('Result', false, 'bad'));
}
A.scenario('Only together coprime', '[6,10,15]', () => run([6, 10, 15]));
A.scenario('Common divisor', '[12,18,30]', () => run([12, 18, 30]));
'''),

P(num=3330, slug="find-the-original-typed-string-i", title="Find the Original Typed String I", diff="Easy", topic="Strings", cls="PossibleOriginals",
idea="Each character that repeats the one before it could be one too many.",
vname="Count equal neighbours",
variants=[dict(
name="Generate all texts",
idea="Shorten each group in all ways and collect the results in a set.",
approach=r'''
**Explicit list.** Deleting the first 1, 2, … characters of a group produces all candidates. The set shows that they are all different.

* Time: **O(n²)** — up to `n` texts of length `n`.
* Space: **O(n²)** — the texts.
''',
tc="n2", sc="n2",
java=r'''
public class PossibleOriginals {

    public int possibleStringCount(String word) {
        MyHashSet<String> texts = new MyHashSet<>();
        texts.add(word);
        for (int from = 0; from < word.length(); from++) {
            if (from > 0 && word.charAt(from) == word.charAt(from - 1)) continue; // not the start of a group
            for (int to = from + 1; to < word.length() && word.charAt(to) == word.charAt(from); to++)
                texts.add(word.substring(0, from) + word.substring(to));
        }
        return texts.size();
    }
}
''',
trace=r'''
function run(w) {
  const S = new Set([w]); A.step('The word itself.', A.chars('word', w), A.hashTable('texts', S)); for (let f = 0; f < w.length; f++) { if (f && w[f] === w[f - 1]) continue; let t = f + 1; if (w[t] !== w[f]) { A.step(`${w[f]} stands alone.`, A.chars('word', w, { hl: { [f]: 'cur' } })); continue; } for (; w[t] === w[f]; t++) { const x = w.slice(0, f) + w.slice(t); S.add(x); A.step(`Delete ${t - f} of the group ${w[f]}: ${x}.`, A.chars('word', w, { hl: Object.fromEntries([...Array(t - f).keys()].map(k => [f + k, 'bad'])) }), A.hashTable('texts', S, { hl: x })); } } A.step(`${S.size} possible texts.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Two groups', '"abbcccc"', () => run('abbcccc'));
''',
)],
spec=r'''
While typing, at most one key was pressed too long, so that its character appears more often than intended. Return how many different texts may have been intended when `word` appeared.

**Example**
```
"abbcccc" → 5
"abcd"    → 1
"aaaa"    → 4
```

**Constraints**
* `1 <= word.length <= 100`
''',
approach=r'''
**One group at a time.** Either everything is as intended: 1 text. Or one group of `L` equal characters was meant to be shorter: `L - 1` possibilities. The sum of all `L - 1` is the number of equal neighbours.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PossibleOriginals {

    public int possibleStringCount(String word) {
        int count = 1;
        for (int i = 1; i < word.length(); i++) if (word.charAt(i) == word.charAt(i - 1)) count++;
        return count;
    }
}
''',
test=r'''
class PossibleOriginalsTest {

    private final PossibleOriginals solution = new PossibleOriginals();

    @Test
    void examples() {
        assertEquals(5, solution.possibleStringCount("abbcccc"));
        assertEquals(1, solution.possibleStringCount("abcd"));
        assertEquals(4, solution.possibleStringCount("aaaa"));
    }
}
''',
trace=r'''
function run(w) {
  let c = 1; A.step('The word itself is one possibility.', A.chars('word', w), A.vars({ count: c })); for (let i = 1; i < w.length; i++) { const e = w[i] === w[i - 1]; if (e) c++; A.step(e ? `${w[i]} repeats its neighbour: one more possibility.` : `${w[i]} differs from ${w[i - 1]}.`, A.chars('word', w, { hl: { [i - 1]: e ? 'ok' : '', [i]: e ? 'ok' : 'cur' } }), A.vars({ count: c })); } A.step(`${c} possible text${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two groups', '"abbcccc"', () => run('abbcccc'));
A.scenario('No repetition', '"abcd"', () => run('abcd'));
'''),

P(num=736, slug="parse-lisp-expression", title="Parse Lisp Expression", diff="Hard", topic="Recursion", cls="LispExpression",
idea="Read the text once; a let pushes new values and removes them at its end.",
vname="One stack of values per variable",
variants=[dict(
name="Cut into parts with a chain of scopes",
idea="Split each expression into its parts and evaluate them with a scope that knows its parent.",
approach=r'''
**Closer to the definition.** A scope is a map with a pointer to the outer scope; a lookup goes outwards until the name is found. Nothing has to be removed. But each nested expression is copied and split again on every level.

* Time: **O(n · d)** — `d` is the nesting depth; O(n²) at worst.
* Space: **O(n · d)** — the copied parts on the recursion stack.
''',
tc="n2", sc="n",
java=r'''
public class LispExpression {

    private record Scope(MyHashMap<String, Integer> values, Scope outer) {
        int get(String name) {
            return values.containsKey(name) ? values.get(name) : outer.get(name);
        }
    }

    public int evaluate(String expression) {
        return evaluate(expression, null);
    }

    private int evaluate(String e, Scope scope) {
        if (e.charAt(0) != '(') return Character.isLetter(e.charAt(0)) ? scope.get(e) : Integer.parseInt(e);
        List<String> parts = split(e.substring(1, e.length() - 1));
        if (!parts.get(0).equals("let")) {
            int a = evaluate(parts.get(1), scope), b = evaluate(parts.get(2), scope);
            return parts.get(0).equals("add") ? a + b : a * b;
        }
        Scope inner = new Scope(new MyHashMap<>(), scope);
        for (int i = 1; i + 1 < parts.size(); i += 2) inner.values().put(parts.get(i), evaluate(parts.get(i + 1), inner));
        return evaluate(parts.getLast(), inner);
    }

    private List<String> split(String s) {
        List<String> parts = new ArrayList<>();
        int depth = 0, from = 0;
        for (int i = 0; i <= s.length(); i++) {
            if (i == s.length() || s.charAt(i) == ' ' && depth == 0) {
                parts.add(s.substring(from, i));
                from = i + 1;
            } else if (s.charAt(i) == '(') depth++;
            else if (s.charAt(i) == ')') depth--;
        }
        return parts;
    }
}
''',
trace=r'''
function run(s) {
  const sp = t => { const o = []; let d = 0, c = ''; for (const x of t) { if (x === ' ' && !d) { o.push(c); c = ''; continue; } if (x === '(') d++; if (x === ')') d--; c += x; } o.push(c); return o; }; const C = []; const V = (P, h) => [A.arr('parts', P, { noIdx: true, hl: h }), A.stack('scopes', C.map(m => Object.entries(m).map(([k, v]) => `${k} = ${v}`).join(', ') || 'empty'))]; A.step('Split the expression into its parts.', A.text('expression', s)); const f = e => { if (e[0] !== '(') { if (!/[a-z]/.test(e[0])) return +e; for (let i = C.length - 1; ; i--) if (e in C[i]) return C[i][e]; } const P = sp(e.slice(1, -1)); if (P[0] !== 'let') { const a = f(P[1]), b = f(P[2]), r = P[0] === 'add' ? a + b : a * b; A.step(`${P[0]}: ${a} and ${b} give ${r}.`, V(P, { 0: 'ok' })); return r; } C.push({}); A.step('A new scope for this let.', V(P, { 0: 'cur' })); for (let i = 1; i + 1 < P.length; i += 2) { const v = f(P[i + 1]); C.at(-1)[P[i]] = v; A.step(`${P[i]} = ${v} in this scope.`, V(P, { [i]: 'cur', [i + 1]: 'cur' })); } const r = f(P.at(-1)); A.step(`The last part gives ${r}.`, V(P, { [P.length - 1]: 'ok' })); C.pop(); return r; }; const r = f(s); A.step(`Value: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Inner scope hides x', 'nested let', () => run('(let x 2 (mult x (let x 3 y 4 (add x y))))'));
''',
)],
spec=r'''
Evaluate an expression: an integer; a variable (starts with a lowercase letter); `(add e1 e2)`; `(mult e1 e2)`; or `(let v1 e1 v2 e2 … e)`, which assigns the variables one after another and returns `e`. A variable has the value from the innermost scope.

**Example**
```
"(let x 2 (mult x (let x 3 y 4 (add x y))))" → 14
"(let x 3 x 2 x)"                            → 2
"(let x 1 y 2 x (add x y) (add x y))"        → 5
```

**Constraints**
* `1 <= expression.length <= 2000`; all results fit into an `int`
''',
approach=r'''
**Recursive descent.** A cursor moves through the text; each kind of expression has its own rule. Every variable has a stack of values, the top is the current one. When a `let` ends, the values it pushed are popped, so the outer values are visible again. In a `let`, a name directly before `)` is the final expression, otherwise it is assigned.

* Time: **O(n)** — each character is read a constant number of times.
* Space: **O(n)** — recursion and value stacks.
''',
tc="n", sc="n",
java=r'''
public class LispExpression {

    private String s;
    private int at;
    private MyHashMap<String, Deque<Integer>> values;

    public int evaluate(String expression) {
        s = expression;
        at = 0;
        values = new MyHashMap<>();
        return read();
    }

    private int read() {
        if (s.charAt(at) != '(') {
            String t = token();
            return Character.isLetter(t.charAt(0)) ? values.get(t).peek() : Integer.parseInt(t);
        }
        at++;
        String operation = token();
        int result;
        if (operation.equals("let")) result = let();
        else {
            at++;
            int a = read();
            at++;
            int b = read();
            result = operation.equals("add") ? a + b : a * b;
        }
        at++; // closing parenthesis
        return result;
    }

    private int let() {
        List<String> assigned = new ArrayList<>();
        int result;
        while (true) {
            at++;
            if (!Character.isLetter(s.charAt(at))) {
                result = read();
                break;
            }
            String name = token();
            if (s.charAt(at) == ')') {
                result = values.get(name).peek();
                break;
            }
            at++;
            int value = read();
            values.computeIfAbsent(name, k -> new ArrayDeque<>()).push(value);
            assigned.add(name);
        }
        for (String name : assigned) values.get(name).pop();
        return result;
    }

    private String token() {
        int from = at;
        while (at < s.length() && s.charAt(at) != ' ' && s.charAt(at) != ')') at++;
        return s.substring(from, at);
    }
}
''',
test=r'''
class LispExpressionTest {

    private final LispExpression solution = new LispExpression();

    @Test
    void examples() {
        assertEquals(14, solution.evaluate("(let x 2 (mult x (let x 3 y 4 (add x y))))"));
        assertEquals(2, solution.evaluate("(let x 3 x 2 x)"));
        assertEquals(5, solution.evaluate("(let x 1 y 2 x (add x y) (add x y))"));
        assertEquals(6, solution.evaluate("(let x 2 (add (let x 3 (let x 4 x)) x))"));
        assertEquals(4, solution.evaluate("(let a1 3 b2 (add a1 1) b2)"));
        assertEquals(-12, solution.evaluate("(mult 3 -4)"));
    }
}
''',
trace=r'''
function run(s) {
  const T = s.match(/[()]|[^\s()]+/g), M = {}; let p = 0; const V = (i, j) => [A.arr('expression', T, { noIdx: true, range: [i, j], hl: { [p]: 'cur' } }), A.map('values (last one counts)', Object.fromEntries(Object.entries(M).filter(e => e[1].length).map(([k, v]) => [k, v.join(' ')])))]; A.step('Read the expression from left to right.', V(0, T.length - 1)); const L = t => /^[a-z]/.test(t); const f = () => { const b = p; if (T[p] !== '(') { const t = T[p++]; return L(t) ? M[t].at(-1) : +t; } p++; const o = T[p++]; let r; if (o === 'let') { A.step('A let opens a new scope.', V(b, p - 1)); const N = []; for (;;) { if (!L(T[p]) || T[p + 1] === ')') { r = f(); break; } const n = T[p++], v = f(); (M[n] ??= []).push(v); N.push(n); A.step(`Assign ${n} = ${v}.`, V(b, p - 1)); } N.forEach(n => M[n].pop()); A.step(`The let returns ${r} and removes ${[...new Set(N)].join(', ') || 'nothing'}.`, V(b, p)); } else { const x = f(), y = f(); r = o === 'add' ? x + y : x * y; A.step(`${x} ${o === 'add' ? '+' : '·'} ${y} = ${r}.`, V(b, p)); } p++; return r; }; const r = f(); A.step(`Value: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Inner scope hides x', 'nested let', () => run('(let x 2 (mult x (let x 3 y 4 (add x y))))'));
A.scenario('Assignment uses earlier values', 'single let', () => run('(let x 1 y 2 x (add x y) (add x y))'));
'''),

P(num=1492, slug="the-kth-factor-of-n", title="The kth Factor of n", diff="Medium", topic="Number Theory", cls="KthFactor",
idea="Below the square root, count the small factors; then go back and count their partners.",
vname="Factors in pairs up to the root",
variants=[dict(
name="Test all numbers",
idea="Count the factors from 1 to n.",
approach=r'''
**Direct.** Between `n / 2` and `n` there is no factor, so half of the numbers and `n` itself would do as well.

* Time: **O(n)** — one division per number.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class KthFactor {

    public int kthFactor(int n, int k) {
        for (int d = 1; d <= n; d++) if (n % d == 0 && --k == 0) return d;
        return -1;
    }
}
''',
trace=r'''
function run(n, k) {
  const F = []; A.step(`Test the numbers from 1 to ${n}.`, A.arr('factors', F, { noIdx: true })); for (let d = 1; d <= n; d++) { const o = n % d === 0; if (o) F.push(d); A.step(`${n} mod ${d} = ${n % d}${o ? ': factor' : ''}.`, A.arr('factors', F, { noIdx: true, hl: o ? { [F.length - 1]: 'ok' } : {} })); if (o && F.length === k) { A.step(`Factor number ${k}: ${d}.`, A.text('Result', d, 'ok')); return; } } A.step(`${n} has only ${F.length} factors.`, A.text('Result', -1, 'bad'));
}
A.scenario('Large factor', 'n = 12, k = 5', () => run(12, 5));
''',
)],
spec=r'''
Return the `k`-th smallest factor of `n`, or -1 if there are fewer than `k`.

**Example**
```
n = 12, k = 3 → 3
n = 7, k = 2  → 7
n = 4, k = 4  → -1
```

**Constraints**
* `1 <= k <= n <= 1000`
''',
approach=r'''
**Pairs `d · (n / d)`.** The small factors come in rising order while `d` grows to `√n`. The large ones are their partners; for these to rise, `d` must fall again. A square root is its own partner and counts only once.

* Time: **O(√n)** — up and down once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class KthFactor {

    public int kthFactor(int n, int k) {
        int d = 1;
        for (; d * d < n; d++) if (n % d == 0 && --k == 0) return d;
        if (d * d > n) d--; // only an exact root is its own partner
        for (; d > 0; d--) if (n % d == 0 && --k == 0) return n / d;
        return -1;
    }
}
''',
test=r'''
class KthFactorTest {

    private final KthFactor solution = new KthFactor();

    @Test
    void examples() {
        assertEquals(3, solution.kthFactor(12, 3));
        assertEquals(7, solution.kthFactor(7, 2));
        assertEquals(-1, solution.kthFactor(4, 4));
        assertEquals(1, solution.kthFactor(1, 1));
        assertEquals(4, solution.kthFactor(16, 3));
        assertEquals(1000, solution.kthFactor(1000, 16));
        assertEquals(12, solution.kthFactor(12, 6));
    }
}
''',
trace=r'''
function run(n, k) {
  const F = []; let d = 1; A.step(`Search factor number ${k} of ${n}.`, A.arr('factors', F, { noIdx: true })); const E = x => { A.step(`Factor number ${k}: ${x}.`, A.text('Result', x, 'ok')); }; for (; d * d < n; d++) { const o = n % d === 0; if (o) F.push(d); A.step(`Up, ${d}: ${o ? 'a factor' : 'no factor'}.`, A.arr('factors', F, { noIdx: true, hl: o ? { [F.length - 1]: 'ok' } : {} })); if (o && F.length === k) return E(d); } if (d * d > n) d--; for (; d > 0; d--) { const o = n % d === 0; if (o) F.push(n / d); A.step(`Down, ${d}: ${o ? `partner ${n / d}` : 'no factor'}.`, A.arr('factors', F, { noIdx: true, hl: o ? { [F.length - 1]: 'ok' } : {} })); if (o && F.length === k) return E(n / d); } A.step(`${n} has only ${F.length} factors.`, A.text('Result', -1, 'bad'));
}
A.scenario('Large factor', 'n = 12, k = 5', () => run(12, 5));
A.scenario('Square number', 'n = 16, k = 4', () => run(16, 4));
A.scenario('Too few factors', 'n = 4, k = 4', () => run(4, 4));
'''),

P(num=593, slug="valid-square", title="Valid Square", diff="Medium", topic="Math", cls="ValidSquare",
idea="A square has four equal sides and two diagonals whose square is twice as large.",
vname="Six squared distances",
variants=[dict(
name="Sort the points",
idea="After sorting, it is known which points are neighbours.",
approach=r'''
**Fixed roles.** Sort by `x`, then by `y`. In a square, the first and the last point are opposite each other, and so are the two in the middle. All four sides must be equal and both diagonals too: a rhombus with equal diagonals is a square.

* Time: **O(1)** — sorting four points and six distances.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ValidSquare {

    public boolean validSquare(int[] p1, int[] p2, int[] p3, int[] p4) {
        int[][] p = {p1, p2, p3, p4};
        Arrays.sort(p, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        int side = square(p[0], p[1]);
        return side > 0 && side == square(p[1], p[3]) && side == square(p[3], p[2]) && side == square(p[2], p[0])
                && square(p[0], p[3]) == square(p[1], p[2]);
    }

    private int square(int[] a, int[] b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
}
''',
trace=r'''
function run(P) {
  P = P.slice(); A.step('Points in any order.', A.arr('points', P.map(p => `(${p})`), { noIdx: true })); P.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const X = P.map(p => p[0]), Y = P.map(p => p[1]), m = Math.max(Math.max(...X) - Math.min(...X), Math.max(...Y) - Math.min(...Y)) || 1, N = P.map(([x, y], i) => ({ id: i, label: i, x: 70 + 160 * (x - Math.min(...X)) / m, y: 200 - 160 * (y - Math.min(...Y)) / m })), E = [], d = (i, j) => (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2; A.step('Sorted by x, then by y.', A.arr('points', P.map(p => `(${p})`)), A.graph('points', N, E)); const S = [[0, 1], [1, 3], [3, 2], [2, 0]]; for (const [i, j] of S) { E.push([i, j, d(i, j)]); A.step(`Side ${i}–${j}: ${d(i, j)}.`, A.graph('points', N, E, { hl: { [i]: 'cur', [j]: 'cur' } })); if (d(i, j) !== d(0, 1)) { A.step('The sides differ.', A.text('Result', false, 'bad')); return; } } const o = d(0, 3) === d(1, 2); A.step(`Diagonals: ${d(0, 3)} and ${d(1, 2)}.`, A.graph('points', N, [...E, [0, 3, d(0, 3)], [1, 2, d(1, 2)]])); A.step(o ? 'A square.' : 'Only a rhombus.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Turned square', '4 points', () => run([[1, 0], [-1, 0], [0, 1], [0, -1]]));
A.scenario('Rhombus', '4 points', () => run([[0, 0], [2, 1], [4, 0], [2, -1]]));
''',
)],
spec=r'''
Four points are given in any order. Return whether they form a square with sides of positive length.

**Example**
```
[0,0], [1,1], [1,0], [0,1]   → true
[0,0], [1,1], [1,0], [0,12]  → false
[1,0], [-1,0], [0,1], [0,-1] → true
```

**Constraints**
* coordinates from `-10^4` to `10^4`
''',
approach=r'''
**Without order and roots.** Compute the squares of all six distances. Four points form a square exactly if four of them equal the smallest one, `s > 0`, and the other two equal `2s`.

* Time: **O(1)** — six distances.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ValidSquare {

    public boolean validSquare(int[] p1, int[] p2, int[] p3, int[] p4) {
        int[] d = {square(p1, p2), square(p1, p3), square(p1, p4), square(p2, p3), square(p2, p4), square(p3, p4)};
        Arrays.sort(d);
        return d[0] > 0 && d[0] == d[3] && d[4] == 2 * d[0] && d[5] == 2 * d[0];
    }

    private int square(int[] a, int[] b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
}
''',
test=r'''
class ValidSquareTest {

    private final ValidSquare solution = new ValidSquare();

    @Test
    void examples() {
        assertTrue(solution.validSquare(new int[]{0, 0}, new int[]{1, 1}, new int[]{1, 0}, new int[]{0, 1}));
        assertFalse(solution.validSquare(new int[]{0, 0}, new int[]{1, 1}, new int[]{1, 0}, new int[]{0, 12}));
        assertTrue(solution.validSquare(new int[]{1, 0}, new int[]{-1, 0}, new int[]{0, 1}, new int[]{0, -1}));
        assertFalse(solution.validSquare(new int[]{0, 0}, new int[]{0, 0}, new int[]{0, 0}, new int[]{0, 0}));
        assertFalse(solution.validSquare(new int[]{0, 0}, new int[]{2, 1}, new int[]{4, 0}, new int[]{2, -1}));
    }
}
''',
trace=r'''
function run(P) {
  const X = P.map(p => p[0]), Y = P.map(p => p[1]), m = Math.max(Math.max(...X) - Math.min(...X), Math.max(...Y) - Math.min(...Y)) || 1, N = P.map(([x, y], i) => ({ id: i, label: `${x},${y}`, x: 70 + 160 * (x - Math.min(...X)) / m, y: 200 - 160 * (y - Math.min(...Y)) / m })), E = [], D = []; A.step('Four points.', A.graph('points', N, [])); for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) { const d = (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2; E.push([i, j, d]); D.push(d); A.step(`Squared distance between (${P[i]}) and (${P[j]}): ${d}.`, A.graph('points', N, E, { hl: { [i]: 'cur', [j]: 'cur' } }), A.arr('squared distances', D, { noIdx: true })); } D.sort((a, b) => a - b); const o = D[0] > 0 && D[3] === D[0] && D[4] === 2 * D[0] && D[5] === 2 * D[0]; A.step(o ? `Four times ${D[0]}, twice ${2 * D[0]}.` : `Needed: four times ${D[0]} and twice ${2 * D[0]}.`, A.arr('sorted', D, { noIdx: true, hl: Object.fromEntries(D.map((d, i) => [i, d === (i < 4 ? D[0] : 2 * D[0]) ? 'ok' : 'bad'])) }), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Turned square', '4 points', () => run([[1, 0], [-1, 0], [0, 1], [0, -1]]));
A.scenario('Rhombus', '4 points', () => run([[0, 0], [1, 2], [2, 0], [1, -2]]));
'''),

P(num=327, slug="count-of-range-sum", title="Count of Range Sum", diff="Hard", topic="Divide & Conquer", cls="CountRangeSums",
idea="While merging, count the pairs of prefix sums whose difference lies in the range.",
vname="Merge sort on prefix sums",
variants=[dict(
name="All subarrays",
idea="Extend from each start and test every sum.",
approach=r'''
**Brute force.** Use a `long` for the sum. For 100 000 numbers, five billion sums are too many.

* Time: **O(n²)** — all pairs of borders.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CountRangeSums {

    public int countRangeSum(int[] nums, int lower, int upper) {
        int count = 0;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum >= lower && sum <= upper) count++;
            }
        }
        return count;
    }
}
''',
trace=r'''
function run(a, L, U) {
  let c = 0; A.step(`Sums from ${L} to ${U} are wanted.`, A.arr('nums', a)); a.forEach((_, i) => { let s = 0; const S = a.map((x, j) => (j < i ? '' : (s += x))), h = {}; S.forEach((x, j) => { if (x !== '') { const o = x >= L && x <= U; if (o) c++; h[j] = o ? 'ok' : 'bad'; } }); A.step(`From index ${i}: ${Object.values(h).filter(x => x === 'ok').length} in the range.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('sum up to here', S, { hl: h }), A.vars({ count: c })); }); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Three numbers', 'from −2 to 2', () => run([-2, 5, -1], -2, 2));
A.scenario('Five numbers', 'from 1 to 4', () => run([3, -1, 2, -4, 5], 1, 4));
''',
)],
spec=r'''
Return how many subarrays have a sum in `[lower, upper]`.

**Example**
```
[-2,5,-1], lower = -2, upper = 2 → 3   (-2, -1, and all three together)
[0], lower = 0, upper = 0        → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`, values in the `int` range
''',
approach=r'''
**Pairs of prefix sums.** A subarray sum is `P[j] - P[i]` with `i < j`. Sort the prefix sums by merging. When both halves are sorted, all left ones still come from smaller indices. For the left ones in rising order, the right ones with a difference in the range form a window that only moves forward.

* Time: **O(n log n)** — linear counting and merging on each level.
* Space: **O(n)** — prefix sums and merge buffer.
''',
tc="nlogn", sc="n",
java=r'''
public class CountRangeSums {

    public int countRangeSum(int[] nums, int lower, int upper) {
        long[] prefix = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
        return sort(prefix, new long[prefix.length], 0, prefix.length, lower, upper);
    }

    private int sort(long[] p, long[] buffer, int from, int to, int lower, int upper) {
        if (to - from < 2) return 0;
        int mid = (from + to) >>> 1;
        int count = sort(p, buffer, from, mid, lower, upper) + sort(p, buffer, mid, to, lower, upper);
        for (int i = from, lo = mid, hi = mid; i < mid; i++) {
            while (lo < to && p[lo] - p[i] < lower) lo++;
            while (hi < to && p[hi] - p[i] <= upper) hi++;
            count += hi - lo;
        }
        for (int i = from, l = from, r = mid; i < to; i++) buffer[i] = r == to || l < mid && p[l] <= p[r] ? p[l++] : p[r++];
        System.arraycopy(buffer, from, p, from, to - from);
        return count;
    }
}
''',
test=r'''
class CountRangeSumsTest {

    private final CountRangeSums solution = new CountRangeSums();

    @Test
    void examples() {
        assertEquals(3, solution.countRangeSum(new int[]{-2, 5, -1}, -2, 2));
        assertEquals(1, solution.countRangeSum(new int[]{0}, 0, 0));
        assertEquals(0, solution.countRangeSum(new int[]{2147483647, 2147483647}, -5, 5));
        assertEquals(6, solution.countRangeSum(new int[]{0, 0, 0}, 0, 0));
    }
}
''',
trace=r'''
function run(a, L, U) {
  const P = [0]; a.forEach(x => P.push(P.at(-1) + x)); let c = 0; A.step(`Sums from ${L} to ${U} are wanted.`, A.arr('nums', a)); A.step('Each subarray sum is the difference of two prefix sums.', A.arr('prefix', P)); const f = (l, r) => { if (r - l < 2) return; const m = (l + r) >> 1; f(l, m); f(m, r); let n = 0; for (let i = l; i < m; i++) { const K = []; for (let j = m; j < r; j++) if (P[j] - P[i] >= L && P[j] - P[i] <= U) K.push(j); n += K.length; c += K.length; A.step(`Left ${P[i]}: right values from ${P[i] + L} to ${P[i] + U}: ${K.length}.`, A.arr('prefix', P, { range: [l, r - 1], hl: { [i]: 'cur', ...Object.fromEntries(K.map(j => [j, 'ok'])) } }), A.vars({ count: c })); } const s = P.slice(l, r).sort((x, y) => x - y); s.forEach((x, i) => (P[l + i] = x)); A.step(`Merge the places ${l} to ${r - 1}.`, A.arr('prefix', P, { range: [l, r - 1] }), A.vars({ count: c })); }; f(0, P.length); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Three numbers', 'from −2 to 2', () => run([-2, 5, -1], -2, 2));
A.scenario('Five numbers', 'from 1 to 4', () => run([3, -1, 2, -4, 5], 1, 4));
'''),

P(num=440, slug="k-th-smallest-in-lexicographical-order", title="K-th Smallest in Lexicographical Order", diff="Hard", topic="Trie", cls="KthLexicographical",
idea="Count how many numbers share a prefix; either skip all of them or go one digit deeper.",
vname="Skip whole subtrees",
variants=[dict(
name="One number after another",
idea="Compute the next number in dictionary order k - 1 times.",
approach=r'''
**Successor.** The next number is `10x` if it exists. Otherwise go to `x + 1`; if `x` ends with 9 or equals `n`, first go up to the shorter prefix.

* Time: **O(k)** — amortized constant work per step.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class KthLexicographical {

    public int findKthNumber(int n, int k) {
        long x = 1;
        for (int i = 1; i < k; i++) {
            if (10 * x <= n) x *= 10;
            else {
                while (x % 10 == 9 || x == n) x /= 10;
                x++;
            }
        }
        return (int) x;
    }
}
''',
trace=r'''
function run(n, k) {
  let x = 1; const S = [1]; A.step('Begin at 1.', A.arr('order', S, { noIdx: true })); for (let i = 1; i < k; i++) { const o = x; let m; if (10 * x <= n) { x *= 10; m = `One digit deeper: ${x}`; } else { let u = false; while (x % 10 === 9 || x === n) { x = Math.floor(x / 10); u = true; } x++; m = u ? `${o} is the last one with its prefix: go up, then ${x}` : `Next sibling: ${x}`; } S.push(x); A.step(`${m}.`, A.arr('order', S, { noIdx: true, hl: { [S.length - 1]: 'cur' } })); } A.step(`Number ${k} is ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up to 13', 'n = 13, k = 8', () => run(13, 8));
''',
)],
spec=r'''
Return the `k`-th smallest number from 1 to `n` when the numbers are ordered like words in a dictionary.

**Example**
```
n = 13, k = 2 → 10   (1, 10, 11, 12, 13, 2, 3, …)
n = 1, k = 1  → 1
```

**Constraints**
* `1 <= k <= n <= 10^9`
''',
approach=r'''
**A tree of digits.** The children of `x` are `10x … 10x + 9`; the dictionary order visits the tree in pre-order. The numbers with prefix `x` are `x`, then `10x … 10x + 9`, then `100x …`, each cut off at `n`. If this count is at most the remaining steps, go to the sibling `x + 1`; otherwise go down to `10x`, which is one step.

* Time: **O(log² n)** — at most 9 siblings on each of the 10 levels, with a count over the levels below.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class KthLexicographical {

    public int findKthNumber(int n, int k) {
        long x = 1;
        int steps = k - 1;
        while (steps > 0) {
            long count = 0;
            for (long from = x, to = x + 1; from <= n; from *= 10, to *= 10) count += Math.min(n + 1L, to) - from;
            if (count <= steps) {
                steps -= (int) count;
                x++;
            } else {
                steps--;
                x *= 10;
            }
        }
        return (int) x;
    }
}
''',
test=r'''
class KthLexicographicalTest {

    private final KthLexicographical solution = new KthLexicographical();

    @Test
    void examples() {
        assertEquals(10, solution.findKthNumber(13, 2));
        assertEquals(1, solution.findKthNumber(1, 1));
        assertEquals(9, solution.findKthNumber(13, 13));
        assertEquals(999999999, solution.findKthNumber(1000000000, 1000000000));
        assertEquals(17, solution.findKthNumber(100, 10));
    }
}
''',
trace=r'''
function run(n, k) {
  let x = 1, s = k - 1; A.step(`Begin at 1. ${s} step${s === 1 ? '' : 's'} to go.`, A.vars({ number: 1, steps: s })); while (s) { let c = 0; const R = []; for (let a = x, b = x + 1; a <= n; a *= 10, b *= 10) { const e = Math.min(n + 1, b); c += e - a; R.push(e - 1 === a ? `${a}` : `${a}–${e - 1}`); } const o = c <= s; A.step(`Prefix ${x}: ${c} number${c === 1 ? '' : 's'}. ${o ? `Skip them all and go to ${x + 1}.` : `The target is among them: go to ${10 * x}.`}`, A.arr('numbers with this prefix', R, { noIdx: true, hl: Object.fromEntries(R.map((_, i) => [i, o ? 'bad' : 'ok'])) }), A.vars({ number: x, steps: s })); if (o) { s -= c; x++; } else { s--; x *= 10; } } A.step(`No steps left: ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up to 100', 'n = 100, k = 30', () => run(100, 30));
A.scenario('Up to 13', 'n = 13, k = 8', () => run(13, 8));
'''),

P(num=2598, slug="smallest-missing-non-negative-integer-after-operations", title="Smallest Missing Non-negative Integer After Operations", diff="Medium", topic="Math", cls="MaximumMex",
idea="Adding or subtracting value keeps the remainder, so each number can become any number with its remainder.",
vname="Count the remainders",
variants=[dict(
name="Search an element for each number",
idea="For 0, 1, 2, …, look for an unused element that can become this number.",
approach=r'''
**Greedy without counting.** It does not matter which element of the same remainder is used.

* Time: **O(n²)** — a search per produced number.
* Space: **O(n)** — the marks.
''',
tc="n2", sc="n",
java=r'''
public class MaximumMex {

    public int findSmallestInteger(int[] nums, int value) {
        boolean[] used = new boolean[nums.length];
        for (int mex = 0; ; mex++) {
            int i = 0;
            while (i < nums.length && (used[i] || Math.floorMod(nums[i] - mex, value) != 0)) i++;
            if (i == nums.length) return mex;
            used[i] = true;
        }
    }
}
''',
trace=r'''
function run(a, v) {
  const U = {}; A.step(`Steps of ${v} are allowed.`, A.arr('nums', a)); for (let m = 0; ; m++) { const i = a.findIndex((x, k) => !U[k] && (x - m) % v === 0); if (i < 0) { A.step(`No free element can become ${m}.`, A.arr('nums', a, { hl: U })); A.step(`Largest possible missing number: ${m}.`, A.text('Result', m, 'ok')); return; } A.step(`${a[i]} becomes ${m}${a[i] === m ? ' without a change' : ''}.`, A.arr('nums', a, { hl: { ...U, [i]: 'ok' } }), A.vars({ mex: m + 1 })); U[i] = 'sel'; } }
A.scenario('Each remainder used once', 'value = 5', () => run([1, -10, 7, 13, 6, 8], 5));
''',
)],
spec=r'''
In one operation, add `value` to an element or subtract it. Any number of operations is allowed. Return the largest possible smallest missing non-negative integer.

**Example**
```
[1,-10,7,13,6,8], value = 5 → 4
[1,-10,7,13,6,8], value = 7 → 2
```

**Constraints**
* `1 <= nums.length, value <= 10^5`
''',
approach=r'''
**Supply per remainder.** Produce 0, 1, 2, … in this order; the number `m` uses one element with remainder `m mod value`. The first number without a supply is the answer. For negative numbers, `Math.floorMod` gives the right remainder.

* Time: **O(n + value)** — counting, then at most `n + 1` numbers.
* Space: **O(value)** — one counter per remainder.
''',
tc="n", sc="n",
java=r'''
public class MaximumMex {

    public int findSmallestInteger(int[] nums, int value) {
        int[] supply = new int[value];
        for (int x : nums) supply[Math.floorMod(x, value)]++;
        int mex = 0;
        while (supply[mex % value]-- > 0) mex++;
        return mex;
    }
}
''',
test=r'''
class MaximumMexTest {

    private final MaximumMex solution = new MaximumMex();

    @Test
    void examples() {
        assertEquals(4, solution.findSmallestInteger(new int[]{1, -10, 7, 13, 6, 8}, 5));
        assertEquals(2, solution.findSmallestInteger(new int[]{1, -10, 7, 13, 6, 8}, 7));
        assertEquals(3, solution.findSmallestInteger(new int[]{5, 5, 5}, 1));
        assertEquals(0, solution.findSmallestInteger(new int[]{1}, 2));
    }
}
''',
trace=r'''
function run(a, v) {
  const R = a.map(x => ((x % v) + v) % v), C = new Array(v).fill(0); A.step(`Remainders modulo ${v}.`, A.arr('nums', a), A.arr('remainder', R)); R.forEach(r => C[r]++); A.step('Count them.', A.arr('supply', C)); let m = 0; while (C[m % v]) { C[m % v]--; A.step(`${m} uses an element with remainder ${m % v}.`, A.arr('supply', C, { hl: { [m % v]: 'ok' } }), A.vars({ mex: m + 1 })); m++; } A.step(`Nothing is left for ${m} (remainder ${m % v}).`, A.arr('supply', C, { hl: { [m % v]: 'bad' } })); A.step(`Largest possible missing number: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Each remainder used once', 'value = 5', () => run([1, -10, 7, 13, 6, 8], 5));
A.scenario('Remainders used repeatedly', 'value = 2', () => run([4, 7, 2, 9, 5, 0], 2));
'''),
]
