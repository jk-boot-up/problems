PROBLEMS = [
P(num=1025, slug="divisor-game", title="Divisor Game", diff="Easy", topic="Math", cls="DivisorGame",
idea="Whoever has an even number can always hand over an odd one.",
vname="Even numbers win",
variants=[dict(
name="Table of winning numbers",
idea="A number is won if some move leads to a lost one.",
approach=r'''
**Game DP.** Compute from small to large: `wins[m]` is true if a divisor `x` exists with `wins[m - x]` false. The table makes the pattern of even and odd visible.

* Time: **O(n²)** — all candidates `x` for every number.
* Space: **O(n)** — the table.
''',
tc="n2", sc="n",
java=r'''
public class DivisorGame {

    public boolean divisorGame(int n) {
        boolean[] wins = new boolean[n + 1];
        for (int m = 2; m <= n; m++)
            for (int x = 1; x < m && !wins[m]; x++) wins[m] = m % x == 0 && !wins[m - x];
        return wins[n];
    }
}
''',
trace=r'''
function run(n) {
  const W = new Array(n + 1).fill(''); W[1] = 'L'; A.step('With 1, no move is possible: lost (L).', A.arr('won or lost', W, { hl: { 1: 'bad' } })); for (let m = 2; m <= n; m++) { const D = [...Array(m - 1).keys()].map(i => i + 1).filter(x => m % x === 0), x = D.find(d => W[m - d] === 'L'); W[m] = x ? 'W' : 'L'; A.step(x ? `${m}: subtract ${x}, the opponent loses with ${m - x}.` : `${m}: the moves ${D.join(', ')} all lead to won numbers.`, A.arr('won or lost', W, { hl: { ...Object.fromEntries(D.map(d => [m - d, 'alt'])), [m]: x ? 'ok' : 'bad' } })); } const o = W[n] === 'W'; A.step(`${o ? 'Alice' : 'Bob'} wins.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Nine', 'n = 9', () => run(9));
''',
)],
spec=r'''
A number `n` is on the board. The player whose turn it is chooses `x` with `0 < x < n` that divides `n` and replaces `n` by `n - x`. Whoever cannot move loses. Alice begins; both play perfectly. Return whether she wins.

**Example**
```
2 → true
3 → false
```

**Constraints**
* `1 <= n <= 1000`
''',
approach=r'''
**Parity as an invariant.** An odd number has only odd divisors, so subtracting one always gives an even number. With an even number, choose `x = 1` and hand over an odd one. So the player with even numbers never gets an odd one, and the loser sits before the odd number 1.

* Time: **O(1)** — one test.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class DivisorGame {

    public boolean divisorGame(int n) {
        return n % 2 == 0;
    }
}
''',
test=r'''
class DivisorGameTest {

    private final DivisorGame solution = new DivisorGame();

    @Test
    void examples() {
        assertTrue(solution.divisorGame(2));
        assertFalse(solution.divisorGame(3));
        assertFalse(solution.divisorGame(1));
        assertTrue(solution.divisorGame(1000));
        assertFalse(solution.divisorGame(999));
    }
}
''',
trace=r'''
function run(n) {
  const o = n % 2 === 0; let m = n, a = true; const S = [n]; A.step(`Alice has ${n}, an ${o ? 'even' : 'odd'} number.`, A.arr('numbers', S, { noIdx: true })); while (m > 1) { let x = 1; if (m % 2) { x = 1; for (let d = m - 1; d > 1; d--) if (m % d === 0) { x = d; break; } } const p = m; m -= x; S.push(m); A.step(`${a ? 'Alice' : 'Bob'}: ${p} is ${p % 2 ? 'odd, all its divisors are odd' : 'even, subtract 1'}. ${p} − ${x} = ${m}.`, A.arr('numbers', S, { noIdx: true, hl: Object.fromEntries(S.map((y, i) => [i, y % 2 ? 'bad' : 'ok'])) })); a = !a; } A.step(`${a ? 'Alice' : 'Bob'} has 1 and cannot move.`, A.arr('numbers', S, { noIdx: true, hl: { [S.length - 1]: 'bad' } })); A.step(`${o ? 'Alice' : 'Bob'} wins.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Even number', 'n = 10', () => run(10));
A.scenario('Odd number', 'n = 9', () => run(9));
'''),

P(num=2956, slug="find-common-elements-between-two-arrays", title="Find Common Elements Between Two Arrays", diff="Easy", topic="Arrays & Hashing", cls="CommonElements",
idea="Two sets of marks answer \"does it occur in the other array\" in constant time.",
vname="Mark the values",
variants=[dict(
name="Search in the other array",
idea="For each element, look through the other array.",
approach=r'''
**Brute force.** One helper, called in both directions.

* Time: **O(n · m)** — a search per element.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CommonElements {

    public int[] findIntersectionValues(int[] nums1, int[] nums2) {
        return new int[]{found(nums1, nums2), found(nums2, nums1)};
    }

    private int found(int[] a, int[] b) {
        int count = 0;
        for (int x : a) {
            int i = 0;
            while (i < b.length && b[i] != x) i++;
            if (i < b.length) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(a, b) {
  const R = [0, 0]; A.step('Search in both directions.', A.arr('nums1', a), A.arr('nums2', b)); [[a, b], [b, a]].forEach(([p, q], k) => p.forEach((x, i) => { const j = q.indexOf(x); if (j >= 0) R[k]++; A.step(`Search ${x} in nums${2 - k}: ${j < 0 ? 'not found' : `found at index ${j}`}.`, A.arr(`nums${k + 1}`, p, { hl: { [i]: 'cur' } }), A.arr(`nums${2 - k}`, q, { hl: { [j]: 'ok' } }), A.vars({ a: R[0], b: R[1] })); })); A.step('Both counts are complete.', A.arr('Result', R));
}
A.scenario('Short arrays', '[2,3,2] and [1,2]', () => run([2, 3, 2], [1, 2]));
''',
)],
spec=r'''
Return `[a, b]`: `a` is the number of indices in `nums1` whose value occurs in `nums2`, `b` the number of indices in `nums2` whose value occurs in `nums1`.

**Example**
```
[2,3,2], [1,2]             → [2,1]
[4,3,2,3,1], [2,2,5,2,3,6] → [3,4]
[3,4,2,3], [1,5]           → [0,0]
```

**Constraints**
* lengths and values from 1 to 100
''',
approach=r'''
**Count indices, not values.** Mark all values of both arrays first, then go through each array and test the marks of the other. Repeated values count for each index.

* Time: **O(n + m)** — two passes per array.
* Space: **O(1)** — 101 marks per array.
''',
tc="n", sc="1",
java=r'''
public class CommonElements {

    public int[] findIntersectionValues(int[] nums1, int[] nums2) {
        boolean[] in1 = new boolean[101], in2 = new boolean[101];
        for (int x : nums1) in1[x] = true;
        for (int x : nums2) in2[x] = true;
        int a = 0, b = 0;
        for (int x : nums1) if (in2[x]) a++;
        for (int x : nums2) if (in1[x]) b++;
        return new int[]{a, b};
    }
}
''',
test=r'''
class CommonElementsTest {

    private final CommonElements solution = new CommonElements();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 1}, solution.findIntersectionValues(new int[]{2, 3, 2}, new int[]{1, 2}));
        assertArrayEquals(new int[]{3, 4}, solution.findIntersectionValues(new int[]{4, 3, 2, 3, 1}, new int[]{2, 2, 5, 2, 3, 6}));
        assertArrayEquals(new int[]{0, 0}, solution.findIntersectionValues(new int[]{3, 4, 2, 3}, new int[]{1, 5}));
    }
}
''',
trace=r'''
function run(a, b) {
  const P = new Set(a), Q = new Set(b); let x = 0, y = 0; A.step('Mark the values of both arrays.', A.hashTable('in nums1', P), A.hashTable('in nums2', Q)); a.forEach((v, i) => { const o = Q.has(v); if (o) x++; A.step(`nums1: ${v} ${o ? 'occurs' : 'does not occur'} in nums2.`, A.arr('nums1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable('in nums2', Q, { hl: v }), A.vars({ a: x, b: y })); }); b.forEach((v, i) => { const o = P.has(v); if (o) y++; A.step(`nums2: ${v} ${o ? 'occurs' : 'does not occur'} in nums1.`, A.arr('nums2', b, { hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable('in nums1', P, { hl: v }), A.vars({ a: x, b: y })); }); A.step('Both counts are complete.', A.arr('Result', [x, y]));
}
A.scenario('Repeated values', '[4,3,2,3,1] and [2,2,5,2,3,6]', () => run([4, 3, 2, 3, 1], [2, 2, 5, 2, 3, 6]));
A.scenario('Nothing in common', '[3,4,2,3] and [1,5]', () => run([3, 4, 2, 3], [1, 5]));
'''),

P(num=1109, slug="corporate-flight-bookings", title="Corporate Flight Bookings", diff="Medium", topic="Prefix Sum", cls="FlightBookings",
idea="A booking changes the number of seats at its first flight and after its last.",
vname="Record only the changes",
variants=[dict(
name="Add to every flight",
idea="Go through all flights of each booking.",
approach=r'''
**Brute force.** Long bookings touch many flights.

* Time: **O(n · b)** — up to `n` flights per booking.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class FlightBookings {

    public int[] corpFlightBookings(int[][] bookings, int n) {
        int[] seats = new int[n];
        for (int[] b : bookings)
            for (int f = b[0] - 1; f < b[1]; f++) seats[f] += b[2];
        return seats;
    }
}
''',
trace=r'''
function run(B, n) {
  const d = new Array(n).fill(0); let w = 0; A.step('No seats yet.', A.arr('seats', d)); for (const [f, l, s] of B) for (let i = f - 1; i < l; i++) { d[i] += s; w++; A.step(`Booking ${f} to ${l}: ${s} seats on flight ${i + 1}.`, A.arr('seats', d, { range: [f - 1, l - 1], hl: { [i]: 'cur' } }), A.vars({ additions: w })); } A.step('Totals for all flights.', A.arr('Result', d));
}
A.scenario('Overlapping bookings', '5 flights', () => run([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5));
''',
)],
spec=r'''
`bookings[i] = [first, last, seats]` reserves `seats` seats on each of the flights `first` to `last`. Return the total for each of the `n` flights.

**Example**
```
[[1,2,10],[2,3,20],[2,5,25]], n = 5 → [10,55,45,25,25]
[[1,2,10],[2,2,15]], n = 2          → [10,25]
```

**Constraints**
* up to `2 * 10^4` flights and bookings
''',
approach=r'''
**Difference array.** Add `seats` at `first` and subtract them at `last + 1`. The prefix sums then give the total of each flight.

* Time: **O(n + b)** — two entries per booking, one pass over the flights.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class FlightBookings {

    public int[] corpFlightBookings(int[][] bookings, int n) {
        int[] seats = new int[n];
        for (int[] b : bookings) {
            seats[b[0] - 1] += b[2];
            if (b[1] < n) seats[b[1]] -= b[2];
        }
        for (int i = 1; i < n; i++) seats[i] += seats[i - 1];
        return seats;
    }
}
''',
test=r'''
class FlightBookingsTest {

    private final FlightBookings solution = new FlightBookings();

    @Test
    void examples() {
        assertArrayEquals(new int[]{10, 55, 45, 25, 25}, solution.corpFlightBookings(new int[][]{{1, 2, 10}, {2, 3, 20}, {2, 5, 25}}, 5));
        assertArrayEquals(new int[]{10, 25}, solution.corpFlightBookings(new int[][]{{1, 2, 10}, {2, 2, 15}}, 2));
        assertArrayEquals(new int[]{0, 7, 0}, solution.corpFlightBookings(new int[][]{{2, 2, 7}}, 3));
    }
}
''',
trace=r'''
function run(B, n) {
  const d = new Array(n).fill(0); A.step('Record the changes from flight to flight.', A.arr('change', d)); for (const [f, l, s] of B) { d[f - 1] += s; const h = { [f - 1]: 'ok' }; if (l < n) { d[l] -= s; h[l] = 'bad'; } A.step(`Flights ${f} to ${l} with ${s} seats: +${s} at flight ${f}${l < n ? `, −${s} at flight ${l + 1}` : ''}.`, A.arr('change', d, { hl: h })); } for (let i = 1; i < n; i++) { d[i] += d[i - 1]; A.step(`Flight ${i + 1}: ${d[i]} seats.`, A.arr('running sum', d, { range: [0, i], hl: { [i]: 'cur' } })); } A.step('Totals for all flights.', A.arr('Result', d));
}
A.scenario('Overlapping bookings', '5 flights', () => run([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5));
A.scenario('Gap in between', '6 flights', () => run([[1, 2, 5], [5, 6, 8], [2, 2, 4]], 6));
'''),

P(num=2942, slug="find-words-containing-character", title="Find Words Containing Character", diff="Easy", topic="Strings", cls="WordsContaining",
idea="Collect the indices of the words in which the letter is found.",
vname="Search each word",
variants=[dict(
name="A set of letters per word",
idea="Turn each word into a number with one bit per letter, then test a single bit.",
approach=r'''
**Bitmask.** Bit 0 stands for `a`, bit 25 for `z`. Once the masks exist, each further question about another letter would take only one operation per word.

* Time: **O(L)** — every letter is read once.
* Space: **O(1)** — one number per word at a time.
''',
tc="n", sc="1",
java=r'''
public class WordsContaining {

    public List<Integer> findWordsContaining(String[] words, char x) {
        List<Integer> found = new ArrayList<>();
        for (int i = 0; i < words.length; i++) {
            int letters = 0;
            for (char c : words[i].toCharArray()) letters |= 1 << c - 'a';
            if ((letters >> x - 'a' & 1) == 1) found.add(i);
        }
        return found;
    }
}
''',
trace=r'''
function run(W, x) {
  const F = []; A.step(`Collect the letters of each word, then ask for ${x}.`, A.arr('words', W)); W.forEach((w, i) => { const S = [...new Set(w)].sort(), h = S.includes(x), m = S.reduce((t, c) => t | (1 << (c.charCodeAt(0) - 97)), 0); if (h) F.push(i); A.step(`"${w}" has the letters ${S.join(', ')}: ${h ? `the bit for ${x} is set` : `the bit for ${x} is not set`}.`, A.arr('words', W, { hl: { [i]: h ? 'ok' : 'bad' } }), A.arr('letters', S, { noIdx: true, hl: { [S.indexOf(x)]: 'ok' } }), A.vars({ mask: m.toString(2) }), A.arr('found', F, { noIdx: true })); }); A.step(`${F.length} word${F.length === 1 ? '' : 's'}.`, A.arr('Result', F, { noIdx: true }));
}
A.scenario('Two of four', 'x = "a"', () => run(['abc', 'bcd', 'aaaa', 'cbc'], 'a'));
A.scenario('No hit', 'x = "z"', () => run(['abc', 'bcd', 'xy'], 'z'));
''',
)],
spec=r'''
Return the indices of all words that contain the letter `x`, in any order.

**Example**
```
["leet","code"], "e"            → [0,1]
["abc","bcd","aaaa","cbc"], "a" → [0,2]
["abc","bcd","aaaa","cbc"], "z" → []
```

**Constraints**
* up to `50` words with up to `50` letters
''',
approach=r'''
**indexOf.** It returns the first position or -1, and stops at the first hit.

* Time: **O(L)** — `L` is the number of all letters.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class WordsContaining {

    public List<Integer> findWordsContaining(String[] words, char x) {
        List<Integer> found = new ArrayList<>();
        for (int i = 0; i < words.length; i++) if (words[i].indexOf(x) >= 0) found.add(i);
        return found;
    }
}
''',
test=r'''
class WordsContainingTest {

    private final WordsContaining solution = new WordsContaining();

    @Test
    void examples() {
        assertEquals(List.of(0, 1), solution.findWordsContaining(new String[]{"leet","code"}, 'e'));
        assertEquals(List.of(0, 2), solution.findWordsContaining(new String[]{"abc","bcd","aaaa","cbc"}, 'a'));
        assertEquals(List.of(), solution.findWordsContaining(new String[]{"abc","bcd","aaaa","cbc"}, 'z'));
    }
}
''',
trace=r'''
function run(W, x) {
  const F = []; A.step(`Search ${x} in each word.`, A.arr('words', W)); W.forEach((w, i) => { const k = w.indexOf(x); if (k >= 0) F.push(i); A.step(k < 0 ? `"${w}" does not contain ${x}.` : `"${w}" has ${x} at index ${k}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.chars('word', w, { hl: k < 0 ? {} : { [k]: 'ok' } }), A.arr('found', F, { noIdx: true })); }); A.step(`${F.length} word${F.length === 1 ? '' : 's'}.`, A.arr('Result', F, { noIdx: true }));
}
A.scenario('Two of four', 'x = "a"', () => run(['abc', 'bcd', 'aaaa', 'cbc'], 'a'));
A.scenario('No hit', 'x = "z"', () => run(['abc', 'bcd', 'xy'], 'z'));
'''),

P(num=2048, slug="next-greater-numerically-balanced-number", title="Next Greater Numerically Balanced Number", diff="Medium", topic="Backtracking", cls="BalancedNumber",
idea="Choose digits from left to right and give up when the missing copies do not fit any more.",
vname="Build only balanced numbers",
variants=[dict(
name="Test number after number",
idea="Go up from n + 1 and count the digits.",
approach=r'''
**Brute force.** The largest gap up to one million is about 560 000 numbers (after 666666), which is still fast.

* Time: **O(g · log n)** — `g` is the distance to the next balanced number.
* Space: **O(log n)** — the counters and the number as digits.
''',
tc="n", sc="logn",
java=r'''
public class BalancedNumber {

    public int nextBeautifulNumber(int n) {
        int x = n + 1;
        while (!isBalanced(x)) x++;
        return x;
    }

    private boolean isBalanced(int x) {
        int[] count = new int[10];
        for (int rest = x; rest > 0; rest /= 10) count[rest % 10]++;
        if (count[0] > 0) return false;
        for (int d = 1; d < 10; d++) if (count[d] > 0 && count[d] != d) return false;
        return true;
    }
}
''',
trace=r'''
function run(n) {
  A.step(`Go up from ${n + 1}.`, A.vars({ n })); for (let x = n + 1; ; x++) { const s = String(x), b = [...s].findIndex(c => [...s].filter(y => y === c).length !== +c); A.step(b < 0 ? `${x}: every digit occurs as often as its value.` : `${x}: the digit ${s[b]} occurs ${[...s].filter(y => y === s[b]).length} time${[...s].filter(y => y === s[b]).length === 1 ? '' : 's'}.`, A.chars('number', s, { hl: b < 0 ? Object.fromEntries([...s].map((_, i) => [i, 'ok'])) : { [b]: 'bad' } })); if (b < 0) { A.step(`Next balanced number: ${x}.`, A.text('Result', x, 'ok')); return; } } }
A.scenario('Few steps', 'n = 3125', () => run(3125));
A.scenario('Two digits', 'n = 10', () => run(10));
''',
)],
spec=r'''
A number is balanced if every digit `d` in it occurs exactly `d` times. Return the smallest balanced number greater than `n`.

**Example**
```
1    → 22
1000 → 1333
3000 → 3133
```

**Constraints**
* `0 <= n <= 10^6`
''',
approach=r'''
**Search with pruning.** For each length, beginning with that of `n`, try the digits in rising order. Every digit used needs a certain number of further copies; if they exceed the free places, stop. The numbers arise in rising order, so the first one above `n` is the answer.

* Time: **O(1)** — for up to 7 digits there are only a few hundred balanced numbers.
* Space: **O(1)** — ten counters and at most 7 levels.
''',
tc="1", sc="1",
java=r'''
public class BalancedNumber {

    private final int[] count = new int[10];
    private int limit;

    public int nextBeautifulNumber(int n) {
        limit = n;
        for (int length = String.valueOf(n).length(); ; length++) {
            int found = build(0, length);
            if (found > 0) return found;
        }
    }

    private int build(int number, int left) {
        int missing = 0;
        for (int d = 1; d < 10; d++) {
            if (count[d] > d) return 0;
            if (count[d] > 0) missing += d - count[d];
        }
        if (missing > left) return 0;
        if (left == 0) return number > limit ? number : 0;
        int found = 0;
        for (int d = 1; d < 10 && found == 0; d++) {
            count[d]++;
            found = build(10 * number + d, left - 1);
            count[d]--;
        }
        return found;
    }
}
''',
test=r'''
class BalancedNumberTest {

    private final BalancedNumber solution = new BalancedNumber();

    @Test
    void examples() {
        assertEquals(22, solution.nextBeautifulNumber(1));
        assertEquals(1333, solution.nextBeautifulNumber(1000));
        assertEquals(3133, solution.nextBeautifulNumber(3000));
        assertEquals(1, solution.nextBeautifulNumber(0));
        assertEquals(1224444, solution.nextBeautifulNumber(1000000));
        assertEquals(122, solution.nextBeautifulNumber(22));
    }
}
''',
trace=r'''
function run(n) {
  const C = new Array(10).fill(0); A.step(`Look for a balanced number above ${n}.`, A.vars({ n })); const f = (s, l) => { let m = 0; for (let d = 1; d < 10; d++) { if (C[d] > d) return 0; if (C[d]) m += d - C[d]; } if (m > l) return 0; if (!l) { const o = +s > n; A.step(`${s} is balanced${o ? ` and above ${n}` : `, but not above ${n}`}.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, o ? 'ok' : 'bad'])) })); return o ? +s : 0; } if (s) A.step(`Prefix ${s}: ${m} more cop${m === 1 ? 'y' : 'ies'} needed, ${l} place${l > 1 ? 's' : ''} free.`, A.chars('number', s + '_'.repeat(l), { hl: { [s.length - 1]: 'cur' } }), A.arr('count', C)); for (let d = 1; d < 10; d++) { C[d]++; const r = f(s + d, l - 1); C[d]--; if (r) return r; } return 0; }; for (let L = String(n).length; ; L++) { A.step(`Numbers with ${L} digit${L > 1 ? 's' : ''}.`, A.arr('count', C)); const r = f('', L); if (r) { A.step(`Next balanced number: ${r}.`, A.text('Result', r, 'ok')); return; } } }
A.scenario('Four digits', 'n = 3000', () => run(3000));
A.scenario('One digit more', 'n = 333', () => run(333));
'''),

P(num=668, slug="kth-smallest-number-in-multiplication-table", title="Kth Smallest Number in Multiplication Table", diff="Hard", topic="Binary Search", cls="MultiplicationTable",
idea="For a value, each row tells directly how many of its entries are not larger.",
vname="Search the value",
variants=[dict(
name="Merge the rows",
idea="Every row is sorted; a heap always gives the smallest next entry.",
approach=r'''
**k-way merge.** Start with the first entry of each row. After taking `i · j`, insert the next entry of the row, `i · (j + 1)`. With up to 900 million entries, this is too slow for the largest inputs.

* Time: **O(k log m)** — one heap operation per entry.
* Space: **O(m)** — one entry per row.
''',
tc="nlogn", sc="n",
java=r'''
public class MultiplicationTable {

    public int findKthNumber(int m, int n, int k) {
        PriorityQueue<int[]> next = new PriorityQueue<>(Comparator.comparingInt(e -> e[0])); // value, row
        for (int i = 1; i <= m; i++) next.add(new int[]{i, i});
        int value = 0;
        while (k-- > 0) {
            int[] e = next.poll();
            value = e[0];
            e[0] += e[1];
            if (e[0] <= e[1] * n) next.add(e);
        }
        return value;
    }
}
''',
trace=r'''
function run(m, n, k) {
  const T = [...Array(m)].map((_, i) => [...Array(n)].map((_, j) => (i + 1) * (j + 1))), P = new Array(m).fill(0), H = {}; let v; A.step('One candidate per row.', A.grid('table', T, { hl: Object.fromEntries(P.map((_, i) => [`${i},0`, 'alt'])) })); for (let q = 1; q <= k; q++) { let b = -1; P.forEach((p, i) => { if (p < n && (b < 0 || T[i][p] < T[b][P[b]])) b = i; }); v = T[b][P[b]]; H[`${b},${P[b]}`] = 'sel'; const h = { ...H, [`${b},${P[b]}`]: 'ok' }; P[b]++; P.forEach((p, i) => { if (p < n) h[`${i},${p}`] = 'alt'; }); A.step(`Entry ${q}: ${v} from row ${b + 1}.`, A.grid('table', T, { hl: h })); } A.step(`Entry number ${k} is ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Small table', 'm = 3, n = 3, k = 5', () => run(3, 3, 5));
''',
)],
spec=r'''
The table has `m` rows and `n` columns with `table[i][j] = i · j`, counted from 1. Return the `k`-th smallest entry.

**Example**
```
m = 3, n = 3, k = 5 → 3   (1, 2, 2, 3, 3, 4, 6, 6, 9)
m = 2, n = 3, k = 6 → 6
```

**Constraints**
* `1 <= m, n <= 3 * 10^4`, `1 <= k <= m · n`
''',
approach=r'''
**Binary search on the answer.** Row `i` contains `min(v / i, n)` entries up to `v`. Search the smallest `v` with at least `k` entries up to it. This `v` occurs in the table, because the count only jumps at existing entries.

* Time: **O(m log(m · n))** — one count over the rows per round.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MultiplicationTable {

    public int findKthNumber(int m, int n, int k) {
        int lo = 1, hi = m * n;
        while (lo < hi) {
            int v = (lo + hi) >>> 1, count = 0;
            for (int i = 1; i <= m; i++) count += Math.min(v / i, n);
            if (count >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }
}
''',
test=r'''
class MultiplicationTableTest {

    private final MultiplicationTable solution = new MultiplicationTable();

    @Test
    void examples() {
        assertEquals(3, solution.findKthNumber(3, 3, 5));
        assertEquals(6, solution.findKthNumber(2, 3, 6));
        assertEquals(1, solution.findKthNumber(1, 1, 1));
        assertEquals(126, solution.findKthNumber(42, 34, 401));
    }
}
''',
trace=r'''
function run(m, n, k) {
  const T = [...Array(m)].map((_, i) => [...Array(n)].map((_, j) => (i + 1) * (j + 1))); let l = 1, h = m * n; A.step(`Search entry number ${k}.`, A.grid('table', T)); while (l < h) { const v = (l + h) >> 1, H = {}; let c = 0; T.forEach((r, i) => r.forEach((x, j) => { if (x <= v) { c++; H[`${i},${j}`] = 'ok'; } })); A.step(`${c} entries are at most ${v}: ${c >= k ? 'enough, try less' : 'too few'}.`, A.grid('table', T, { hl: H }), A.vars({ low: l, high: h })); if (c >= k) h = v; else l = v + 1; } A.step(`Entry number ${k} is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Small table', 'm = 3, n = 3, k = 5', () => run(3, 3, 5));
A.scenario('Wider table', 'm = 4, n = 6, k = 17', () => run(4, 6, 17));
'''),

P(num=1019, slug="next-greater-node-in-linked-list", title="Next Greater Node In Linked List", diff="Medium", topic="Monotonic Stack", cls="NextLargerNodes",
idea="Nodes without an answer wait on the stack; a larger value answers all smaller ones on top.",
vname="Waiting nodes on a stack", helpers=["ListNode"],
variants=[dict(
name="Search ahead from each node",
idea="For every node, follow the list until a larger value appears.",
approach=r'''
**Two pointers.** Only the list itself is used. The first pass measures the length for the result.

* Time: **O(n²)** — a falling list is searched to the end each time.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class NextLargerNodes {

    public int[] nextLargerNodes(ListNode head) {
        int n = 0;
        for (ListNode a = head; a != null; a = a.next) n++;
        int[] answer = new int[n];
        int i = 0;
        for (ListNode a = head; a != null; a = a.next, i++) {
            ListNode b = a.next;
            while (b != null && b.val <= a.val) b = b.next;
            if (b != null) answer[i] = b.val;
        }
        return answer;
    }
}
''',
trace=r'''
function run(v) {
  const R = v.map(() => 0); A.step('Search from each node.', A.list('list', v)); v.forEach((x, i) => { let j = i + 1; while (j < v.length && v[j] <= x) j++; if (j < v.length) R[i] = v[j]; const h = { [i]: 'cur' }; for (let k = i + 1; k < j; k++) h[k] = 'bad'; if (j < v.length) h[j] = 'ok'; A.step(j < v.length ? `After ${x}, the first larger value is ${v[j]}.` : `After ${x}, nothing larger follows.`, A.list('list', v, { hl: h }), A.arr('answer', R, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Falling, then a peak', '[9,6,4,8,1]', () => run([9, 6, 4, 8, 1]));
''',
)],
spec=r'''
For each node of a linked list, find the value of the first later node with a strictly larger value, or 0.

**Example**
```
[2,1,5]     → [5,5,0]
[2,7,4,3,5] → [7,0,5,5,0]
```

**Constraints**
* up to `10^4` nodes
''',
approach=r'''
**Falling stack.** Copy the list into an array list for access by index. The waiting values on the stack fall from bottom to top. Each new value pops all smaller ones and becomes their answer, then it waits itself.

* Time: **O(n)** — each index is pushed and popped at most once.
* Space: **O(n)** — values and stack.
''',
tc="n", sc="n",
java=r'''
public class NextLargerNodes {

    public int[] nextLargerNodes(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode n = head; n != null; n = n.next) values.add(n.val);
        int[] answer = new int[values.size()];
        Deque<Integer> waiting = new ArrayDeque<>();
        for (int i = 0; i < answer.length; i++) {
            while (!waiting.isEmpty() && values.get(waiting.peek()) < values.get(i)) answer[waiting.pop()] = values.get(i);
            waiting.push(i);
        }
        return answer;
    }
}
''',
test=r'''
class NextLargerNodesTest {

    private final NextLargerNodes solution = new NextLargerNodes();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 5, 0}, solution.nextLargerNodes(ListNode.of(2, 1, 5)));
        assertArrayEquals(new int[]{7, 0, 5, 5, 0}, solution.nextLargerNodes(ListNode.of(2, 7, 4, 3, 5)));
        assertArrayEquals(new int[]{0, 0}, solution.nextLargerNodes(ListNode.of(3, 3)));
    }
}
''',
trace=r'''
function run(v) {
  const R = v.map(() => 0), S = []; A.step('Nobody waits yet.', A.list('list', v), A.arr('answer', R)); v.forEach((x, i) => { const P = []; while (S.length && v[S.at(-1)] < x) { const j = S.pop(); R[j] = x; P.push(j); } S.push(i); A.step(P.length ? `${x} is larger than ${P.map(j => v[j]).join(', ')}: answer them.` : `${x} answers nobody and waits.`, A.list('list', v, { hl: { ...Object.fromEntries(P.map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('answer', R, { hl: Object.fromEntries(P.map(j => [j, 'ok'])) }), A.stack('waiting', S.map(j => v[j]))); }); A.step('Whoever still waits gets 0.', A.arr('Result', R));
}
A.scenario('Several answers at once', '[2,7,4,3,5]', () => run([2, 7, 4, 3, 5]));
A.scenario('Falling, then a peak', '[9,6,4,8,1]', () => run([9, 6, 4, 8, 1]));
'''),

P(num=2024, slug="maximize-the-confusion-of-an-exam", title="Maximize the Confusion of an Exam", diff="Medium", topic="Sliding Window", cls="ExamConfusion",
idea="A window works if the rarer letter occurs at most k times.",
vname="A window with few changes",
variants=[dict(
name="Extend from each start",
idea="Go right from every start until both letters occur too often.",
approach=r'''
**Brute force.** The same test, but the counters start again for every start.

* Time: **O(n²)** — all windows.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ExamConfusion {

    public int maxConsecutiveAnswers(String answerKey, int k) {
        int best = 0;
        for (int from = 0; from < answerKey.length(); from++) {
            int trues = 0, falses = 0;
            for (int i = from; i < answerKey.length(); i++) {
                if (answerKey.charAt(i) == 'T') trues++;
                else falses++;
                if (Math.min(trues, falses) > k) break;
                best = Math.max(best, i - from + 1);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(s, k) {
  let b = 0; A.step('Extend from every start.', A.chars('answers', s)); for (let f = 0; f < s.length; f++) { const c = { T: 0, F: 0 }; let i = f; for (; i < s.length; i++) { c[s[i]]++; if (Math.min(c.T, c.F) > k) break; } b = Math.max(b, i - f); A.step(`From ${f}: length ${i - f}${i < s.length ? `, then ${s[i]} would be too much` : ', up to the end'}.`, A.chars('answers', s, { range: [f, i - 1], hl: i < s.length ? { [i]: 'bad' } : {} }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One change', 'k = 1', () => run('TTFTTFTT', 1));
''',
)],
spec=r'''
`answerKey` consists of `T` and `F`. Change at most `k` answers and return the greatest possible number of equal answers in a row.

**Example**
```
"TTFF", k = 2     → 4
"TFFT", k = 1     → 3
"TTFTTFTT", k = 1 → 5
```

**Constraints**
* `1 <= k <= n <= 5 * 10^4`
''',
approach=r'''
**Change the minority.** In a window, all answers become equal if the rarer letter is changed. While `min(#T, #F) > k`, move the left border. Checking both letters at once makes one pass sufficient.

* Time: **O(n)** — both borders only move to the right.
* Space: **O(1)** — two counters.
''',
tc="n", sc="1",
java=r'''
public class ExamConfusion {

    public int maxConsecutiveAnswers(String answerKey, int k) {
        int trues = 0, falses = 0, from = 0, best = 0;
        for (int i = 0; i < answerKey.length(); i++) {
            if (answerKey.charAt(i) == 'T') trues++;
            else falses++;
            while (Math.min(trues, falses) > k) {
                if (answerKey.charAt(from++) == 'T') trues--;
                else falses--;
            }
            best = Math.max(best, i - from + 1);
        }
        return best;
    }
}
''',
test=r'''
class ExamConfusionTest {

    private final ExamConfusion solution = new ExamConfusion();

    @Test
    void examples() {
        assertEquals(4, solution.maxConsecutiveAnswers("TTFF", 2));
        assertEquals(3, solution.maxConsecutiveAnswers("TFFT", 1));
        assertEquals(5, solution.maxConsecutiveAnswers("TTFTTFTT", 1));
        assertEquals(1, solution.maxConsecutiveAnswers("F", 1));
    }
}
''',
trace=r'''
function run(s, k) {
  const c = { T: 0, F: 0 }; let f = 0, b = 0; A.step(`At most ${k} change${k > 1 ? 's' : ''} in the window.`, A.chars('answers', s)); for (let i = 0; i < s.length; i++) { c[s[i]]++; const o = f; while (Math.min(c.T, c.F) > k) c[s[f++]]--; b = Math.max(b, i - f + 1); const m = c.T < c.F ? 'T' : 'F', h = {}; for (let j = f; j <= i; j++) h[j] = s[j] === m ? 'alt' : 'ok'; A.step(`Add ${s[i]}${f > o ? `, remove ${f - o} on the left` : ''}: ${c.T} T and ${c.F} F.`, A.chars('answers', s, { range: [f, i], hl: h }), A.vars({ length: i - f + 1, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One change', 'k = 1', () => run('TTFTTFTT', 1));
A.scenario('Everything can be equal', 'k = 2', () => run('TTFF', 2));
'''),

P(num=2176, slug="count-equal-and-divisible-pairs-in-an-array", title="Count Equal and Divisible Pairs in an Array", diff="Easy", topic="Number Theory", cls="EqualDivisiblePairs",
idea="Whether i · j is divisible by k depends only on gcd(i, k) and gcd(j, k).",
vname="Group by common divisor with k",
variants=[dict(
name="Test all pairs",
idea="Check both conditions for each pair.",
approach=r'''
**Brute force.** For 100 elements, fewer than 5000 pairs.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class EqualDivisiblePairs {

    public int countPairs(int[] nums, int k) {
        int pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) if (nums[i] == nums[j] && i * j % k == 0) pairs++;
        return pairs;
    }
}
''',
trace=r'''
function run(a, k) {
  let p = 0; A.step('Look at pairs of equal values.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { if (a[i] !== a[j]) continue; const o = i * j % k === 0; if (o) p++; A.step(`Indices ${i} and ${j}: ${i} · ${j} = ${i * j} is ${o ? '' : 'not '}divisible by ${k}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad' } }), A.vars({ pairs: p })); } A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Three values', 'k = 2', () => run([3, 1, 2, 2, 2, 1, 3], 2));
''',
)],
spec=r'''
Count the pairs `i < j` with `nums[i] == nums[j]` for which `i · j` is divisible by `k`.

**Example**
```
[3,1,2,2,2,1,3], k = 2 → 4
[1,2,3,4], k = 1       → 0
```

**Constraints**
* `1 <= nums.length <= 100`, values and `k` up to `100`
''',
approach=r'''
**Few classes.** For each value, count the earlier indices by `gcd(i, k)`. The index `j` fits every class `d` with `d · gcd(j, k)` divisible by `k`. The index 0 belongs to the class `k`, since `gcd(0, k) = k`.

* Time: **O(n · k)** — up to `k` classes per index; only divisors of `k` are non-empty.
* Space: **O(v · k)** — the counters for `v` different values.
''',
tc="n", sc="n",
java=r'''
public class EqualDivisiblePairs {

    public int countPairs(int[] nums, int k) {
        MyHashMap<Integer, int[]> byValue = new MyHashMap<>(); // value -> count by gcd(i, k)
        int pairs = 0;
        for (int j = 0; j < nums.length; j++) {
            int[] count = byValue.computeIfAbsent(nums[j], v -> new int[k + 1]);
            int g = gcd(j, k);
            for (int d = 1; d <= k; d++) if (d * g % k == 0) pairs += count[d];
            count[g]++;
        }
        return pairs;
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
''',
test=r'''
class EqualDivisiblePairsTest {

    private final EqualDivisiblePairs solution = new EqualDivisiblePairs();

    @Test
    void examples() {
        assertEquals(4, solution.countPairs(new int[]{3, 1, 2, 2, 2, 1, 3}, 2));
        assertEquals(0, solution.countPairs(new int[]{1, 2, 3, 4}, 1));
        assertEquals(6, solution.countPairs(new int[]{5, 5, 5, 5}, 1));
        assertEquals(15, solution.countPairs(new int[]{7, 7, 7, 7, 7, 7, 7, 7}, 6));
    }
}
''',
trace=r'''
function run(a, k) {
  const G = (x, y) => (y ? G(y, x % y) : x), C = {}; let p = 0; A.step(`Greatest common divisor of each index with ${k}.`, A.arr('nums', a), A.arr(`gcd(index, ${k})`, a.map((_, i) => G(i, k)))); a.forEach((x, j) => { const g = G(j, k), m = (C[x] ??= {}); let n = 0; for (const d in m) if (d * g % k === 0) n += m[d]; p += n; m[g] = (m[g] || 0) + 1; A.step(`Index ${j}, value ${x}, class ${g}: ${n} earlier partner${n === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { [j]: 'cur', ...Object.fromEntries(a.flatMap((y, i) => (i < j && y === x && i * j % k === 0 ? [[i, 'ok']] : []))) } }), A.map('classes by value', Object.fromEntries(Object.entries(C).map(([v, q]) => [v, Object.entries(q).map(([d, c]) => `${d}: ${c}`).join(', ')])), { hl: x }), A.vars({ pairs: p })); }); A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Three values', 'k = 2', () => run([3, 1, 2, 2, 2, 1, 3], 2));
A.scenario('Equal values only', 'k = 6', () => run([7, 7, 7, 7, 7, 7, 7], 6));
'''),

P(num=2078, slug="two-furthest-houses-with-different-colors", title="Two Furthest Houses With Different Colors", diff="Easy", topic="Greedy", cls="FurthestHouses",
idea="The widest pair always contains the first or the last house.",
vname="One of the ends takes part",
variants=[dict(
name="Compare all pairs",
idea="Test every pair of houses.",
approach=r'''
**Brute force.** At most 4950 pairs.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FurthestHouses {

    public int maxDistance(int[] colors) {
        int best = 0;
        for (int i = 0; i < colors.length; i++)
            for (int j = i + 1; j < colors.length; j++) if (colors[i] != colors[j]) best = Math.max(best, j - i);
        return best;
    }
}
''',
trace=r'''
function run(c) {
  let b = 0; A.step('For each house, find the farthest one of another color.', A.arr('colors', c)); c.forEach((x, i) => { let j = c.length - 1; while (j > i && c[j] === x) j--; if (j > i) b = Math.max(b, j - i); A.step(j > i ? `House ${i}: the farthest different one is ${j}, distance ${j - i}.` : `House ${i}: no different house on the right.`, A.arr('colors', c, { hl: { [i]: 'cur', ...(j > i ? { [j]: 'ok' } : {}) } }), A.vars({ best: b })); }); A.step(`Greatest distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ends', '[2,3,2,2,5,2]', () => run([2, 3, 2, 2, 5, 2]));
''',
)],
spec=r'''
`colors[i]` is the color of house `i`. Return the greatest distance between two houses with different colors.

**Example**
```
[1,1,1,6,1,1,1] → 3
[1,8,3,8,3]     → 4
[0,1]           → 1
```

**Constraints**
* `2 <= n <= 100`; at least two colors occur
''',
approach=r'''
**Why the ends suffice.** If both ends differ, they are the answer. If they have the same color, any house with another color differs from both, and the farther end gives a larger distance than any inner partner. So compare every house with the first and the last one.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FurthestHouses {

    public int maxDistance(int[] colors) {
        int last = colors.length - 1, best = 0;
        for (int i = 0; i <= last; i++) {
            if (colors[i] != colors[0]) best = Math.max(best, i);
            if (colors[i] != colors[last]) best = Math.max(best, last - i);
        }
        return best;
    }
}
''',
test=r'''
class FurthestHousesTest {

    private final FurthestHouses solution = new FurthestHouses();

    @Test
    void examples() {
        assertEquals(3, solution.maxDistance(new int[]{1, 1, 1, 6, 1, 1, 1}));
        assertEquals(4, solution.maxDistance(new int[]{1, 8, 3, 8, 3}));
        assertEquals(1, solution.maxDistance(new int[]{0, 1}));
        assertEquals(4, solution.maxDistance(new int[]{2, 3, 2, 2, 5, 2}));
    }
}
''',
trace=r'''
function run(c) {
  const e = c.length - 1; let b = 0; A.step('Compare each house with both ends.', A.arr('colors', c, { hl: { 0: 'alt', [e]: 'alt' } })); c.forEach((x, i) => { const p = x !== c[0], q = x !== c[e]; if (p) b = Math.max(b, i); if (q) b = Math.max(b, e - i); A.step(p || q ? `House ${i}: ${[p ? `distance ${i} to the first` : '', q ? `distance ${e - i} to the last` : ''].filter(Boolean).join(', ')}.` : `House ${i} has the color of both ends.`, A.arr('colors', c, { hl: { 0: p ? 'ok' : 'alt', [e]: q ? 'ok' : 'alt', [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Greatest distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ends', '[2,3,2,2,5,2]', () => run([2, 3, 2, 2, 5, 2]));
A.scenario('Different ends', '[1,8,3,8,3]', () => run([1, 8, 3, 8, 3]));
'''),

P(num=870, slug="advantage-shuffle", title="Advantage Shuffle", diff="Medium", topic="Greedy", cls="AdvantageShuffle",
idea="Serve the largest opponents first: beat them with the largest number, or sacrifice the smallest.",
vname="Strongest against strongest",
variants=[dict(
name="Smallest winner from a sorted map",
idea="For each opponent, take the smallest of our numbers that is larger.",
approach=r'''
**TreeMap as a multiset.** `higherKey` finds the cheapest winner; if there is none, use the smallest number, which is the least useful for others. The opponents can be handled in any order.

* Time: **O(n log n)** — tree operations per element.
* Space: **O(n)** — the map.
''',
tc="nlogn", sc="n",
java=r'''
public class AdvantageShuffle {

    public int[] advantageCount(int[] nums1, int[] nums2) {
        TreeMap<Integer, Integer> own = new TreeMap<>();
        for (int x : nums1) own.merge(x, 1, Integer::sum);
        int[] out = new int[nums2.length];
        for (int i = 0; i < out.length; i++) {
            Integer x = own.higherKey(nums2[i]);
            if (x == null) x = own.firstKey();
            own.merge(x, -1, (a, b) -> a + b == 0 ? null : a + b);
            out[i] = x;
        }
        return out;
    }
}
''',
trace=r'''
function run(a, b) {
  const s = a.slice().sort((x, y) => x - y), R = b.map(() => ''); let w = 0; A.step('Our numbers, sorted.', A.arr('own', s, { noIdx: true }), A.arr('nums2', b)); b.forEach((y, i) => { const k = s.findIndex(x => x > y), o = k >= 0, j = o ? k : 0, x = s[j]; if (o) w++; A.step(o ? `The smallest number above ${y} is ${x}.` : `Nothing beats ${y}: use the smallest number ${x}.`, A.arr('own', s, { noIdx: true, hl: { [j]: o ? 'ok' : 'bad' } }), A.arr('nums2', b, { hl: { [i]: 'cur' } }), A.vars({ wins: w })); s.splice(j, 1); R[i] = x; }); A.step(`${w} advantages.`, A.arr('Result', R));
}
A.scenario('One is sacrificed', '4 numbers', () => run([12, 24, 8, 32], [13, 25, 32, 11]));
''',
)],
spec=r'''
Rearrange `nums1` so that as many indices as possible have `nums1[i] > nums2[i]`. Return any best arrangement.

**Example**
```
[2,7,11,15], [1,10,4,11]   → [2,11,7,15]
[12,24,8,32], [13,25,32,11] → [24,32,8,12]
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Two pointers on the sorted numbers.** If our largest number beats the largest opponent, use it there. If it does not, nobody can beat this opponent, so give the smallest number away. Sort the indices of `nums2` to know where each number belongs.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — sorted copy and indices.
''',
tc="nlogn", sc="n",
java=r'''
public class AdvantageShuffle {

    public int[] advantageCount(int[] nums1, int[] nums2) {
        int n = nums1.length, small = 0, large = n - 1;
        int[] own = nums1.clone(), out = new int[n];
        Arrays.sort(own);
        Integer[] order = new Integer[n];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> nums2[i]));
        for (int k = n - 1; k >= 0; k--) {
            int i = order[k];
            out[i] = own[large] > nums2[i] ? own[large--] : own[small++];
        }
        return out;
    }
}
''',
test=r'''
class AdvantageShuffleTest {

    private final AdvantageShuffle solution = new AdvantageShuffle();

    private void check(int wins, int[] a, int[] b) {
        int[] r = solution.advantageCount(a.clone(), b.clone());
        int count = 0;
        for (int i = 0; i < b.length; i++) if (r[i] > b[i]) count++;
        assertEquals(wins, count);
        int[] x = a.clone(), y = r.clone();
        Arrays.sort(x);
        Arrays.sort(y);
        assertArrayEquals(x, y);
    }

    @Test
    void examples() {
        check(4, new int[]{2, 7, 11, 15}, new int[]{1, 10, 4, 11});
        check(3, new int[]{12, 24, 8, 32}, new int[]{13, 25, 32, 11});
        check(0, new int[]{1, 1}, new int[]{1, 1});
        check(2, new int[]{2, 0, 4, 1, 2}, new int[]{9, 3, 0, 9, 9});
    }
}
''',
trace=r'''
function run(a, b) {
  const s = a.slice().sort((x, y) => x - y), n = a.length, O = b.map((_, i) => i).sort((x, y) => b[y] - b[x]), R = b.map(() => ''); let l = 0, h = n - 1, w = 0; const V = (i, o) => [A.arr('own, sorted', s, { range: [l, h] }), A.arr('nums2', b, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('result', R, { hl: { [i]: o ? 'ok' : 'bad' } })]; A.step('Sort our own numbers.', A.arr('own, sorted', s), A.arr('nums2', b)); for (const i of O) { const o = s[h] > b[i], x = o ? s[h--] : s[l++]; if (o) w++; R[i] = x; A.step(o ? `${x} beats the largest remaining opponent ${b[i]}.` : `Nobody beats ${b[i]}: give away the smallest number ${x}.`, V(i, o), A.vars({ wins: w })); } A.step(`${w} advantages.`, A.arr('Result', R));
}
A.scenario('One is sacrificed', '4 numbers', () => run([12, 24, 8, 32], [13, 25, 32, 11]));
A.scenario('All win', '4 numbers', () => run([2, 7, 11, 15], [1, 10, 4, 11]));
'''),

P(num=1534, slug="count-good-triplets", title="Count Good Triplets", diff="Easy", topic="Enumeration", cls="GoodTriplets",
idea="For fixed j and k, the possible values of the first element form an interval.",
vname="Prefix counts for the first element",
variants=[dict(
name="Three loops",
idea="Test all triples and leave early when the first two do not fit.",
approach=r'''
**Brute force.** With 100 elements there are about 160 000 triples.

* Time: **O(n³)** — all triples.
* Space: **O(1)**
''',
tc="n3", sc="1",
java=r'''
public class GoodTriplets {

    public int countGoodTriplets(int[] arr, int a, int b, int c) {
        int total = 0;
        for (int i = 0; i < arr.length; i++) {
            for (int j = i + 1; j < arr.length; j++) {
                if (Math.abs(arr[i] - arr[j]) > a) continue;
                for (int k = j + 1; k < arr.length; k++)
                    if (Math.abs(arr[j] - arr[k]) <= b && Math.abs(arr[i] - arr[k]) <= c) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(r, a, b, c) {
  let t = 0; A.step('Test all triples.', A.arr('arr', r), A.vars({ a, b, c })); for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length - 1; j++) { const p = Math.abs(r[i] - r[j]) <= a, K = []; if (p) for (let k = j + 1; k < r.length; k++) if (Math.abs(r[j] - r[k]) <= b && Math.abs(r[i] - r[k]) <= c) K.push(k); t += K.length; A.step(p ? `${r[i]}, ${r[j]}: ${K.length ? `${K.map(k => r[k]).join(', ')} complete${K.length === 1 ? 's' : ''} a triplet` : 'no third element fits'}.` : `${r[i]} and ${r[j]} differ too much.`, A.arr('arr', r, { hl: { [i]: p ? 'cur' : 'bad', [j]: p ? 'cur' : 'bad', ...Object.fromEntries(K.map(k => [k, 'ok'])) } }), A.vars({ total: t })); } A.step(`${t} good triplets.`, A.text('Result', t, 'ok'));
}
A.scenario('Four triplets', 'a = 7, b = 2, c = 3', () => run([3, 0, 1, 1, 9, 7], 7, 2, 3));
''',
)],
spec=r'''
Count the triples `i < j < k` with `|arr[i] - arr[j]| <= a`, `|arr[j] - arr[k]| <= b` and `|arr[i] - arr[k]| <= c`.

**Example**
```
[3,0,1,1,9,7], a = 7, b = 2, c = 3 → 4
[1,1,2,2,3], a = 0, b = 0, c = 1   → 0
```

**Constraints**
* `3 <= arr.length <= 100`, values and limits up to `1000`
''',
approach=r'''
**Intersect two intervals.** `arr[i]` must lie in `[arr[j] - a, arr[j] + a]` and in `[arr[k] - c, arr[k] + c]`. `upTo[v]` tells how many earlier elements are at most `v`, so the number in the intersection is one subtraction. After each `j`, add `arr[j]` to the table.

* Time: **O(n² + n · V)** — all pairs, plus an update of the table with `V = 1000` values per element.
* Space: **O(V)** — the table.
''',
tc="n2", sc="n",
java=r'''
public class GoodTriplets {

    public int countGoodTriplets(int[] arr, int a, int b, int c) {
        int max = 1000, total = 0;
        int[] upTo = new int[max + 2]; // upTo[v + 1]: earlier elements with a value of at most v
        for (int j = 0; j < arr.length; j++) {
            for (int k = j + 1; k < arr.length; k++) {
                if (Math.abs(arr[j] - arr[k]) > b) continue;
                int low = Math.max(0, Math.max(arr[j] - a, arr[k] - c));
                int high = Math.min(max, Math.min(arr[j] + a, arr[k] + c));
                if (low <= high) total += upTo[high + 1] - upTo[low];
            }
            for (int v = arr[j]; v <= max; v++) upTo[v + 1]++;
        }
        return total;
    }
}
''',
test=r'''
class GoodTripletsTest {

    private final GoodTriplets solution = new GoodTriplets();

    @Test
    void examples() {
        assertEquals(4, solution.countGoodTriplets(new int[]{3, 0, 1, 1, 9, 7}, 7, 2, 3));
        assertEquals(0, solution.countGoodTriplets(new int[]{1, 1, 2, 2, 3}, 0, 0, 1));
        assertEquals(4, solution.countGoodTriplets(new int[]{5, 5, 5, 5}, 0, 0, 0));
    }
}
''',
trace=r'''
function run(r, a, b, c) {
  let t = 0; A.step('Fix the middle and the last element.', A.arr('arr', r), A.vars({ a, b, c })); for (let j = 1; j < r.length; j++) for (let k = j + 1; k < r.length; k++) { const o = Math.abs(r[j] - r[k]) <= b; if (!o) { A.step(`${r[j]} and ${r[k]} differ by more than ${b}.`, A.arr('arr', r, { hl: { [j]: 'bad', [k]: 'bad' } }), A.vars({ total: t })); continue; } const l = Math.max(0, r[j] - a, r[k] - c), h = Math.min(r[j] + a, r[k] + c), I = r.flatMap((x, i) => (i < j && x >= l && x <= h ? [i] : [])); t += I.length; A.step(`${r[j]} and ${r[k]}: the first must be from ${l} to ${h}, ${I.length} earlier element${I.length === 1 ? '' : 's'}.`, A.arr('arr', r, { hl: { [j]: 'cur', [k]: 'cur', ...Object.fromEntries(I.map(i => [i, 'ok'])) } }), A.vars({ total: t })); } A.step(`${t} good triplets.`, A.text('Result', t, 'ok'));
}
A.scenario('Four triplets', 'a = 7, b = 2, c = 3', () => run([3, 0, 1, 1, 9, 7], 7, 2, 3));
'''),

P(num=3399, slug="smallest-substring-with-identical-characters-ii", title="Smallest Substring With Identical Characters II", diff="Hard", topic="Binary Search", cls="ShortestIdenticalRun",
idea="For an allowed length, the number of necessary changes is easy to count.",
vname="Search the allowed length",
variants=[dict(
name="Split the longest group",
idea="Use each flip where the longest piece currently is.",
approach=r'''
**Heap.** With `f` flips, a group of `g` falls into `f + 1` pieces whose longest has `g / (f + 1)` characters. Always give the next flip to the group with the longest piece. If length 1 is impossible for the whole string, the result is at least 2.

* Time: **O(n + k log n)** — one heap operation for each of the `k` flips.
* Space: **O(n)** — the groups.
''',
tc="nlogn", sc="n",
java=r'''
public class ShortestIdenticalRun {

    public int minLength(String s, int numOps) {
        int n = s.length(), odd = 0;
        for (int i = 0; i < n; i++) if ((s.charAt(i) - '0') != i % 2) odd++;
        if (Math.min(odd, n - odd) <= numOps) return 1;
        PriorityQueue<int[]> groups = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0])); // longest piece, group length, pieces
        for (int i = 1, from = 0; i <= n; i++) {
            if (i < n && s.charAt(i) == s.charAt(from)) continue;
            groups.add(new int[]{i - from, i - from, 1});
            from = i;
        }
        while (numOps-- > 0) {
            int[] g = groups.poll();
            g[2]++;
            g[0] = g[1] / g[2];
            groups.add(g);
        }
        return Math.max(2, groups.peek()[0]);
    }
}
''',
trace=r'''
function run(s, k) {
  const n = s.length, G = [...s.matchAll(/(.)\1*/g)].map(m => m[0].length), P = G.map(() => 1), d = [...s].filter((c, i) => +c !== i % 2).length, m = Math.min(d, n - d), L = () => G.map((g, i) => Math.floor(g / P[i])); A.step('Groups of equal characters.', A.chars('s', s), A.arr('group lengths', G)); A.step(`An alternating string would need ${m} flips, more than ${k}.`, A.chars('s', s)); for (let q = 1; q <= k; q++) { const l = L(), i = l.indexOf(Math.max(...l)); P[i]++; A.step(`Flip ${q}: split group ${i} into ${P[i]} pieces of at most ${L()[i]}.`, A.arr('group lengths', G, { hl: { [i]: 'cur' } }), A.arr('pieces', P, { hl: { [i]: 'cur' } }), A.arr('longest piece', L(), { hl: { [i]: 'ok' } })); } const r = Math.max(2, ...L()); A.step(`Smallest length: ${r}.`, A.arr('longest piece', L()), A.text('Result', r, 'ok'));
}
A.scenario('Two long groups', 'numOps = 2', () => run('00000000011111', 2));
''',
)],
spec=r'''
Flip at most `numOps` characters of the binary string `s`. Return the smallest possible length of the longest group of equal characters.

**Example**
```
"000001", numOps = 1 → 2
"0000", numOps = 2   → 1
"0101", numOps = 0   → 1
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Two cases.** Length 1 means that the string alternates: compare it with `0101…`; the differences, or all others, must be flipped. For length `L >= 2`, a group of `g` characters needs `g / (L + 1)` flips: flip every `(L + 1)`-th one. If the group ends exactly there, flip the last but one, so that no neighbour group grows. More length never needs more flips, so search it by bisection.

* Time: **O(n log n)** — one pass per round.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class ShortestIdenticalRun {

    public int minLength(String s, int numOps) {
        int n = s.length(), odd = 0;
        for (int i = 0; i < n; i++) if ((s.charAt(i) - '0') != i % 2) odd++;
        if (Math.min(odd, n - odd) <= numOps) return 1;
        int lo = 2, hi = n;
        while (lo < hi) {
            int length = (lo + hi) >>> 1;
            if (flips(s, length) <= numOps) hi = length;
            else lo = length + 1;
        }
        return lo;
    }

    private int flips(String s, int length) {
        int flips = 0;
        for (int i = 0, from = 0; i <= s.length(); i++) {
            if (i < s.length() && s.charAt(i) == s.charAt(from)) continue;
            flips += (i - from) / (length + 1);
            from = i;
        }
        return flips;
    }
}
''',
test=r'''
class ShortestIdenticalRunTest {

    private final ShortestIdenticalRun solution = new ShortestIdenticalRun();

    @Test
    void examples() {
        assertEquals(2, solution.minLength("000001", 1));
        assertEquals(1, solution.minLength("0000", 2));
        assertEquals(1, solution.minLength("0101", 0));
        assertEquals(2, solution.minLength("0011", 1));
        assertEquals(3, solution.minLength("0000000111", 1));
        assertEquals(7, solution.minLength("0000000", 0));
    }
}
''',
trace=r'''
function run(s, k) {
  const n = s.length, G = [...s.matchAll(/(.)\1*/g)].map(m => m[0].length); A.step(`At most ${k} flip${k === 1 ? '' : 's'}.`, A.chars('s', s), A.arr('group lengths', G)); const d = [...s].filter((c, i) => +c !== i % 2).length, m = Math.min(d, n - d); A.step(`Length 1 needs an alternating string: ${m} flips${m <= k ? ', possible' : ', too many'}.`, A.chars('s', s), A.chars('alternating', [...s].map((_, i) => (i + (d <= n - d ? 0 : 1)) % 2))); if (m <= k) { A.step('No shorter groups are possible.', A.vars({ length: 1 })); A.step('Length 1.', A.text('Result', 1, 'ok')); return; } let l = 2, h = n; while (l < h) { const L = (l + h) >> 1, F = G.map(g => Math.floor(g / (L + 1))), t = F.reduce((a, b) => a + b); A.step(`Length ${L}: ${t} flip${t === 1 ? '' : 's'}. ${t <= k ? 'Possible, try less.' : 'Too many.'}`, A.arr('group lengths', G), A.arr('flips', F, { hl: Object.fromEntries(F.map((x, i) => [i, x ? (t <= k ? 'ok' : 'bad') : ''])) }), A.vars({ low: l, high: h })); if (t <= k) h = L; else l = L + 1; } A.step(`Smallest length: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Two long groups', 'numOps = 2', () => run('00000000011111', 2));
A.scenario('Alternating is possible', 'numOps = 2', () => run('0000', 2));
'''),

P(num=3174, slug="clear-digits", title="Clear Digits", diff="Easy", topic="Stack", cls="ClearDigits",
idea="The closest letter on the left is the last one that is still there.",
vname="Digits pop letters",
variants=[dict(
name="Delete step by step",
idea="Search the first digit again and again and delete it with the character before it.",
approach=r'''
**Literal simulation.** Before the first digit there are only letters, so its partner is directly on its left. Each deletion shifts the rest.

* Time: **O(n²)** — a search and a shift per digit.
* Space: **O(n)** — the changing text.
''',
tc="n2", sc="n",
java=r'''
public class ClearDigits {

    public String clearDigits(String s) {
        StringBuilder text = new StringBuilder(s);
        for (int i = 0; i < text.length(); ) {
            if (Character.isDigit(text.charAt(i))) {
                text.delete(i - 1, i + 1);
                i = 0;
            } else i++;
        }
        return text.toString();
    }
}
''',
trace=r'''
function run(s) {
  A.step('Search the first digit.', A.chars('text', s)); for (;;) { const i = [...s].findIndex(c => c >= '0' && c <= '9'); if (i < 0) break; A.step(`First digit ${s[i]} at ${i}, partner ${s[i - 1]}.`, A.chars('text', s, { hl: { [i]: 'bad', [i - 1]: 'bad' } })); s = s.slice(0, i - 1) + s.slice(i + 1); A.step('Delete both.', A.chars('text', s)); } A.step(`No digit left: "${s}".`, A.text('Result', s || '""', 'ok'));
}
A.scenario('Some letters remain', '"ab1cd23e"', () => run('ab1cd23e'));
A.scenario('Nothing remains', '"cb34"', () => run('cb34'));
''',
)],
spec=r'''
Repeatedly delete the first digit together with the closest non-digit on its left, until no digit is left. Return the result.

**Example**
```
"abc"  → "abc"
"cb34" → ""
```

**Constraints**
* `1 <= s.length <= 100`; every digit has a partner
''',
approach=r'''
**Stack of letters.** Push letters; a digit removes the top. A `StringBuilder` is the stack and the result at the same time.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the letters.
''',
tc="n", sc="n",
java=r'''
public class ClearDigits {

    public String clearDigits(String s) {
        StringBuilder letters = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) letters.setLength(letters.length() - 1);
            else letters.append(c);
        }
        return letters.toString();
    }
}
''',
test=r'''
class ClearDigitsTest {

    private final ClearDigits solution = new ClearDigits();

    @Test
    void examples() {
        assertEquals("abc", solution.clearDigits("abc"));
        assertEquals("", solution.clearDigits("cb34"));
        assertEquals("ae", solution.clearDigits("ab1cd23e"));
    }
}
''',
trace=r'''
function run(s) {
  const S = []; A.step('Letters go onto the stack.', A.chars('s', s), A.stack('letters', S)); [...s].forEach((c, i) => { const d = c >= '0' && c <= '9'; let t = `Push ${c}.`; if (d) t = `Digit ${c} removes ${S.pop()}.`; else S.push(c); A.step(t, A.chars('s', s, { hl: { [i]: d ? 'bad' : 'ok' } }), A.stack('letters', S)); }); A.step(`Result: "${S.join('')}".`, A.text('Result', S.join('') || '""', 'ok'));
}
A.scenario('Some letters remain', '"ab1cd23e"', () => run('ab1cd23e'));
A.scenario('Nothing remains', '"cb34"', () => run('cb34'));
'''),

P(num=814, slug="binary-tree-pruning", title="Binary Tree Pruning", diff="Medium", topic="Binary Tree DFS", cls="PruneTree",
idea="After both children are pruned, a node can go if it is a leaf with 0.",
vname="Prune from below", helpers=["TreeNode"],
variants=[dict(
name="Search for a 1 at each node",
idea="Ask for every node from the top whether its subtree contains a 1.",
approach=r'''
**Top down.** If the subtree has no 1, cut it off at once; otherwise go on with the children. The lower nodes are searched again for each node above.

* Time: **O(n · h)** — O(n²) for a chain.
* Space: **O(h)** — recursion depth.
''',
tc="n2", sc="n",
java=r'''
public class PruneTree {

    public TreeNode pruneTree(TreeNode root) {
        if (!containsOne(root)) return null;
        root.left = pruneTree(root.left);
        root.right = pruneTree(root.right);
        return root;
    }

    private boolean containsOne(TreeNode node) {
        return node != null && (node.val == 1 || containsOne(node.left) || containsOne(node.right));
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), L = n => (n ? [n, ...L(n.left), ...L(n.right)] : []); A.step('Ask from the top: is there a 1 below?', A.tree('tree', R)); const f = n => { if (!n) return null; const S = L(n), o = S.some(x => x.val); A.step(o ? 'This subtree contains a 1.' : 'No 1 here: cut the whole subtree off.', A.tree('tree', R, { hl: { ...Object.fromEntries(S.map(x => [x.id, o ? 'sel' : 'bad'])), ...(o ? { [n.id]: 'cur' } : {}) } })); if (!o) return null; n.left = f(n.left); n.right = f(n.right); return n; }; const r = f(R); A.step('Pruned.', r ? A.tree('Result', r) : A.text('Result', 'null', 'bad'));
}
A.scenario('Two subtrees vanish', '[1,0,1,0,0,0,1]', () => run([1, 0, 1, 0, 0, 0, 1]));
''',
)],
spec=r'''
Remove every subtree that contains no 1 and return the root (or `null`).

**Example**
```
[1,null,0,0,1]      → [1,null,0,null,1]
[1,0,1,0,0,0,1]     → [1,null,1,null,1]
[1,1,0,1,1,0,1,0]   → [1,1,0,1,1,null,1]
```

**Constraints**
* up to `200` nodes with values 0 and 1
''',
approach=r'''
**Post-order.** A pruned child is either `null` or contains a 1. So the subtree of a node contains a 1 exactly if the node has the value 1 or still has a child.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
''',
tc="n", sc="n",
java=r'''
public class PruneTree {

    public TreeNode pruneTree(TreeNode root) {
        if (root == null) return null;
        root.left = pruneTree(root.left);
        root.right = pruneTree(root.right);
        return root.val == 0 && root.left == null && root.right == null ? null : root;
    }
}
''',
test=r'''
class PruneTreeTest {

    private final PruneTree solution = new PruneTree();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(1, null, 0, null, 1)), TreeNode.toList(solution.pruneTree(TreeNode.of(1, null, 0, 0, 1))));
        assertEquals(TreeNode.toList(TreeNode.of(1, null, 1, null, 1)), TreeNode.toList(solution.pruneTree(TreeNode.of(1, 0, 1, 0, 0, 0, 1))));
        assertEquals(TreeNode.toList(TreeNode.of(1, 1, 0, 1, 1, null, 1)), TreeNode.toList(solution.pruneTree(TreeNode.of(1, 1, 0, 1, 1, 0, 1, 0))));
        assertNull(solution.pruneTree(TreeNode.of(0, 0, 0)));
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a); A.step('Begin with the leaves.', A.tree('tree', R)); let T = R; const f = n => { if (!n) return null; n.left = f(n.left); n.right = f(n.right); const x = !n.val && !n.left && !n.right; A.step(x ? 'This 0 has no children left: remove it.' : n.val ? 'A 1 stays.' : 'This 0 stays, because a 1 is below it.', A.tree('tree', T, { hl: { [n.id]: x ? 'bad' : 'ok' } })); return x ? null : n; }; T = R; const r = f(R); A.step(r ? 'Pruned.' : 'Nothing is left.', r ? A.tree('Result', r) : A.text('Result', 'null', 'bad'));
}
A.scenario('Two subtrees vanish', '[1,0,1,0,0,0,1]', () => run([1, 0, 1, 0, 0, 0, 1]));
A.scenario('A zero stays', '[1,null,0,0,1]', () => run([1, null, 0, 0, 1]));
'''),

P(num=3314, slug="construct-the-minimum-bitwise-array-i", title="Construct the Minimum Bitwise Array I", diff="Easy", topic="Bit Manipulation", cls="MinimumBitwiseArray",
idea="x OR (x + 1) sets the lowest zero of x, so take one bit away again, as high as possible.",
vname="Clear one bit",
variants=[dict(
name="Try all smaller numbers",
idea="Test x = 1, 2, 3, … until the OR fits.",
approach=r'''
**Brute force.** The first hit is the smallest one.

* Time: **O(n · V)** — up to `V = 1000` tests per number.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] out = new int[nums.size()];
        for (int i = 0; i < out.length; i++) {
            int x = 1;
            while (x < nums.get(i) && (x | x + 1) != nums.get(i)) x++;
            out[i] = x < nums.get(i) ? x : -1;
        }
        return out;
    }
}
''',
trace=r'''
function run(N) {
  const O = N.map(() => ''); A.step('Count up for each number.', A.arr('nums', N)); N.forEach((p, i) => { let x = 1; const R = []; while (x < p && (x | (x + 1)) !== p) { R.push(x | (x + 1)); x++; } O[i] = x < p ? x : -1; if (x < p) R.push(p); A.step(x < p ? `${p}: x = ${x} is the first hit.` : `${p}: no x fits.`, A.arr('nums', N, { hl: { [i]: 'cur' } }), A.arr('x OR (x + 1) for x = 1, 2, …', R, { noIdx: true, hl: x < p ? { [R.length - 1]: 'ok' } : {} }), A.arr('answer', O)); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
''',
)],
spec=r'''
For each prime `p` in `nums`, find the smallest `x` with `x OR (x + 1) == p`, or -1 if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `1000`
''',
approach=r'''
**Ones at the end.** `x + 1` turns the ones at the end of `x` into zeros and the lowest zero into a one; the OR just fills this zero. So `x` is `p` with one bit removed from its block of ones at the end. Removing the highest bit of this block gives the smallest `x`. With `low = ~p & (p + 1)`, the lowest zero of `p`, this bit is `low / 2`. Only 2 has no 1 at the end.

* Time: **O(n)** — constant work per number.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] out = new int[nums.size()];
        for (int i = 0; i < out.length; i++) {
            int p = nums.get(i), low = ~p & p + 1;
            out[i] = p == 2 ? -1 : p - low / 2;
        }
        return out;
    }
}
''',
test=r'''
class MinimumBitwiseArrayTest {

    private final MinimumBitwiseArray solution = new MinimumBitwiseArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{-1, 1, 4, 3}, solution.minBitwiseArray(List.of(2, 3, 5, 7)));
        assertArrayEquals(new int[]{9, 12, 15}, solution.minBitwiseArray(List.of(11, 13, 31)));
        assertArrayEquals(new int[]{975}, solution.minBitwiseArray(List.of(991)));
    }
}
''',
trace=r'''
function run(N) {
  const w = Math.max(...N).toString(2).length, B = x => x.toString(2).padStart(w, '0'), O = N.map(() => ''); A.step('Look at the ones at the end of each number.', A.arr('nums', N)); N.forEach((p, i) => { const b = B(p); if (p === 2) O[i] = -1; else { let k = w - 1; while (k > 0 && b[k - 1] === '1') k--; O[i] = p - 2 ** (w - 1 - k); A.step(`${p} is ${b}: remove the highest one of the block at the end.`, A.chars('p', b, { hl: { ...Object.fromEntries([...Array(w - k).keys()].map(j => [k + j, 'alt'])), [k]: 'bad' } })); } A.step(p === 2 ? '2 ends with 0: impossible.' : `x = ${O[i]}: ${B(O[i])} OR ${B(O[i] + 1)} = ${b}.`, A.arr('nums', N, { hl: { [i]: 'cur' } }), A.arr('answer', O, { hl: { [i]: p === 2 ? 'bad' : 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
A.scenario('Longer blocks', '[11,23,31]', () => run([11, 23, 31]));
'''),

P(num=1796, slug="second-largest-digit-in-a-string", title="Second Largest Digit in a String", diff="Easy", topic="Strings", cls="SecondLargestDigit",
idea="Update the largest and the second largest digit in one pass.",
vname="Keep the two largest",
variants=[dict(
name="Mark the digits",
idea="Mark which of the ten digits occur and read the marks from the top.",
approach=r'''
**Ten marks.** Independent of the order in the text. The second mark from the top is the answer.

* Time: **O(n)** — one pass, plus ten marks.
* Space: **O(1)** — ten marks.
''',
tc="n", sc="1",
java=r'''
public class SecondLargestDigit {

    public int secondHighest(String s) {
        boolean[] seen = new boolean[10];
        for (char c : s.toCharArray()) if (Character.isDigit(c)) seen[c - '0'] = true;
        int d = 9, found = 0;
        for (; d >= 0; d--) if (seen[d] && ++found == 2) break;
        return d;
    }
}
''',
trace=r'''
function run(s) {
  const M = new Array(10).fill(''); A.step('One mark per digit.', A.chars('s', s), A.arr('seen', M)); [...s].forEach((c, i) => { if (c < '0' || c > '9' || M[c]) return; M[c] = '✓'; A.step(`Mark ${c}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('seen', M, { hl: { [c]: 'cur' } })); }); let f = 0, r = -1; for (let d = 9; d >= 0 && f < 2; d--) if (M[d]) { f++; if (f === 2) r = d; A.step(f === 1 ? `Largest digit: ${d}.` : `Next one below: ${d}.`, A.arr('seen', M, { hl: { [d]: f === 1 ? 'alt' : 'ok' } })); } A.step(r < 0 ? 'There is no second digit.' : `Second largest: ${r}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Three different digits', '"dfa12321afd"', () => run('dfa12321afd'));
A.scenario('Only one digit', '"abc1111"', () => run('abc1111'));
''',
)],
spec=r'''
Return the second largest different digit that occurs in `s`, or -1.

**Example**
```
"dfa12321afd" → 2
"abc1111"     → -1
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters and digits
''',
approach=r'''
**Two variables.** A digit above `first` pushes it down to `second`. A digit between the two replaces `second`. A digit equal to `first` must be ignored.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SecondLargestDigit {

    public int secondHighest(String s) {
        int first = -1, second = -1;
        for (char c : s.toCharArray()) {
            if (!Character.isDigit(c)) continue;
            int d = c - '0';
            if (d > first) {
                second = first;
                first = d;
            } else if (d < first && d > second) second = d;
        }
        return second;
    }
}
''',
test=r'''
class SecondLargestDigitTest {

    private final SecondLargestDigit solution = new SecondLargestDigit();

    @Test
    void examples() {
        assertEquals(2, solution.secondHighest("dfa12321afd"));
        assertEquals(-1, solution.secondHighest("abc1111"));
        assertEquals(-1, solution.secondHighest("xyz"));
        assertEquals(8, solution.secondHighest("8a9"));
        assertEquals(0, solution.secondHighest("ck077"));
    }
}
''',
trace=r'''
function run(s) {
  let a = -1, b = -1; A.step('No digit yet.', A.chars('s', s), A.vars({ first: a, second: b })); [...s].forEach((c, i) => { if (c < '0' || c > '9') return; const d = +c; let t; if (d > a) { b = a; a = d; t = `${d} is the new largest digit.`; } else if (d < a && d > b) { b = d; t = `${d} is the new second largest.`; } else t = `${d} changes nothing.`; A.step(t, A.chars('s', s, { hl: { [i]: t.includes('new') ? 'ok' : 'cur' } }), A.vars({ first: a, second: b })); }); A.step(b < 0 ? 'There is no second digit.' : `Second largest: ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Three different digits', '"dfa12321afd"', () => run('dfa12321afd'));
A.scenario('Only one digit', '"abc1111"', () => run('abc1111'));
'''),

P(num=2419, slug="longest-subarray-with-maximum-bitwise-and", title="Longest Subarray With Maximum Bitwise AND", diff="Medium", topic="Bit Manipulation", cls="LongestMaximumAnd",
idea="An AND is never larger than its smallest operand, so only runs of the maximum reach it.",
vname="Longest run of the maximum",
variants=[dict(
name="AND of all subarrays",
idea="Compute the AND while extending from every start.",
approach=r'''
**Straight from the text.** Keep the largest AND and the length of its longest subarray.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LongestMaximumAnd {

    public int longestSubarray(int[] nums) {
        int max = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            int and = nums[i];
            for (int j = i; j < nums.length; j++) {
                and &= nums[j];
                if (and > max) {
                    max = and;
                    best = 0;
                }
                if (and == max) best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let m = 0, b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, i) => { let v = a[i]; const R = a.map((x, j) => (j < i ? '' : (v &= x))); R.forEach((x, j) => { if (x === '') return; if (x > m) { m = x; b = 0; } if (x === m) b = Math.max(b, j - i + 1); }); A.step(`From index ${i}: the AND falls from ${a[i]} to ${R.at(-1)}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('AND up to here', R, { hl: Object.fromEntries(R.map((x, j) => [j, x === m ? 'ok' : ''])) }), A.vars({ 'largest AND': m, length: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Run in the middle', '[1,2,3,3,2,2]', () => run([1, 2, 3, 3, 2, 2]));
''',
)],
spec=r'''
Look at the subarrays whose bitwise AND is as large as possible. Return the length of the longest one.

**Example**
```
[1,2,3,3,2,2] → 2
[1,2,3,4]     → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Hidden simple problem.** The largest possible AND is the maximum itself. It is reached exactly if all elements of the subarray are the maximum. Find the longest run; when a larger number appears, start again.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongestMaximumAnd {

    public int longestSubarray(int[] nums) {
        int max = 0, run = 0, best = 0;
        for (int x : nums) {
            if (x > max) {
                max = x;
                run = best = 0;
            }
            run = x == max ? run + 1 : 0;
            best = Math.max(best, run);
        }
        return best;
    }
}
''',
test=r'''
class LongestMaximumAndTest {

    private final LongestMaximumAnd solution = new LongestMaximumAnd();

    @Test
    void examples() {
        assertEquals(2, solution.longestSubarray(new int[]{1, 2, 3, 3, 2, 2}));
        assertEquals(1, solution.longestSubarray(new int[]{1, 2, 3, 4}));
        assertEquals(3, solution.longestSubarray(new int[]{5, 5, 1, 5, 5, 5}));
        assertEquals(1, solution.longestSubarray(new int[]{2, 2, 2, 3}));
    }
}
''',
trace=r'''
function run(a) {
  let m = 0, r = 0, b = 0; A.step('Look for the longest run of the maximum.', A.arr('nums', a)); a.forEach((x, i) => { const n = x > m; if (n) { m = x; r = b = 0; } r = x === m ? r + 1 : 0; b = Math.max(b, r); A.step(n ? `${x} is a new maximum: start again.` : x === m ? `${x} again: run of ${r}.` : `${x} is smaller: the run ends.`, A.arr('nums', a, { range: [i - r + 1, i], hl: { [i]: x === m ? 'ok' : 'bad' } }), A.vars({ maximum: m, run: r, best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Run in the middle', '[1,2,3,3,2,2]', () => run([1, 2, 3, 3, 2, 2]));
A.scenario('Two runs', '[2,2,2,5,1,5,5]', () => run([2, 2, 2, 5, 1, 5, 5]));
'''),

P(num=1399, slug="count-largest-group", title="Count Largest Group", diff="Easy", topic="Counting", cls="LargestDigitSumGroups",
idea="Compute how many numbers have each digit sum without visiting the numbers.",
vname="Count by digits",
variants=[dict(
name="Digit sum of every number",
idea="Compute each digit sum and count it.",
approach=r'''
**Direct counting.** Digit sums are small, so a short array of counters is enough.

* Time: **O(n log n)** — all digits of all numbers.
* Space: **O(log n)** — one counter per digit sum.
''',
tc="nlogn", sc="logn",
java=r'''
public class LargestDigitSumGroups {

    public int countLargestGroup(int n) {
        int[] size = new int[9 * String.valueOf(n).length() + 1];
        int max = 0, groups = 0;
        for (int i = 1; i <= n; i++) {
            int sum = 0;
            for (int x = i; x > 0; x /= 10) sum += x % 10;
            max = Math.max(max, ++size[sum]);
        }
        for (int s : size) if (s == max) groups++;
        return groups;
    }
}
''',
trace=r'''
function run(n) {
  const G = {}; A.step(`Group the numbers from 1 to ${n}.`, A.vars({ n })); for (let i = 1; i <= n; i++) { const s = [...String(i)].reduce((a, c) => a + +c, 0); (G[s] ??= []).push(i); A.step(`${i} has the digit sum ${s}.`, A.map('groups', Object.fromEntries(Object.entries(G).map(([k, v]) => [k, v.join(', ')])), { hl: s })); } const m = Math.max(...Object.values(G).map(v => v.length)), g = Object.values(G).filter(v => v.length === m).length; A.step(`${g} group${g === 1 ? '' : 's'} with ${m} number${m === 1 ? '' : 's'}.`, A.text('Result', g, 'ok'));
}
A.scenario('Up to 13', 'n = 13', () => run(13));
''',
)],
spec=r'''
The numbers from 1 to `n` are grouped by their digit sum. Return how many groups have the largest size.

**Example**
```
13 → 4   ([1,10], [2,11], [3,12], [4,13])
2  → 2
```

**Constraints**
* `1 <= n <= 10^4`
''',
approach=r'''
**Digit DP.** Read `n` from the left. `free[s]` counts the prefixes with digit sum `s` that are already smaller than the prefix of `n`; they may take any next digit. The prefix equal to `n` may take a smaller digit and become free, or the digit of `n`. In the end, add `n` itself and remove the number 0.

* Time: **O(log² n)** — up to `9 · digits` sums for each digit, times 10.
* Space: **O(log n)** — one counter per digit sum.
''',
tc="logn", sc="logn",
java=r'''
public class LargestDigitSumGroups {

    public int countLargestGroup(int n) {
        String digits = String.valueOf(n);
        int[] free = new int[9 * digits.length() + 1];
        int own = 0;
        for (char c : digits.toCharArray()) {
            int[] next = new int[free.length];
            for (int s = 0; s < free.length; s++)
                for (int d = 0; d < 10 && free[s] > 0; d++) next[s + d] += free[s];
            for (int d = 0; d < c - '0'; d++) next[own + d]++;
            own += c - '0';
            free = next;
        }
        free[own]++;
        free[0]--;
        int max = 0, groups = 0;
        for (int size : free) {
            if (size > max) {
                max = size;
                groups = 0;
            }
            if (size == max) groups++;
        }
        return groups;
    }
}
''',
test=r'''
class LargestDigitSumGroupsTest {

    private final LargestDigitSumGroups solution = new LargestDigitSumGroups();

    @Test
    void examples() {
        assertEquals(4, solution.countLargestGroup(13));
        assertEquals(2, solution.countLargestGroup(2));
        assertEquals(6, solution.countLargestGroup(15));
        assertEquals(5, solution.countLargestGroup(24));
        assertEquals(1, solution.countLargestGroup(10000));
    }
}
''',
trace=r'''
function run(n) {
  const D = String(n); let F = new Array(9 * D.length + 1).fill(0), o = 0; const V = h => A.arr('smaller prefixes by digit sum', F, { hl: h }); A.step(`Read ${n} digit by digit.`, A.chars('n', D), V({})); [...D].forEach((c, i) => { const N = F.map(() => 0); F.forEach((x, s) => { if (x) for (let d = 0; d < 10; d++) N[s + d] += x; }); const h = {}; for (let d = 0; d < +c; d++) { N[o + d]++; h[o + d] = 'cur'; } const was = F.some(Boolean); F = N; A.step(`Digit ${c}: ${was ? 'free prefixes take all digits; ' : ''}${+c ? `with ${+c === 1 ? '0' : `0 to ${c - 1}`}, the number becomes smaller than ${n}` : 'no smaller digit is possible here'}.`, A.chars('n', D, { hl: { [i]: 'cur' } }), V(h)); o += +c; }); F[o]++; F[0]--; A.step(`Add ${n} with digit sum ${o}, remove the number 0.`, A.arr('group sizes', F, { hl: { [o]: 'ok', 0: 'bad' } })); const m = Math.max(...F), g = F.filter(x => x === m).length; A.step(`Largest size: ${m}.`, A.arr('group sizes', F, { hl: Object.fromEntries(F.map((x, i) => [i, x === m ? 'ok' : ''])) })); A.step(`${g} group${g === 1 ? '' : 's'}.`, A.text('Result', g, 'ok'));
}
A.scenario('Two digits', 'n = 24', () => run(24));
A.scenario('Three digits', 'n = 120', () => run(120));
'''),

P(num=3151, slug="special-array-i", title="Special Array I", diff="Easy", topic="Array", cls="SpecialArray",
idea="Look at each pair of neighbours once.",
vname="Compare neighbouring parities",
variants=[dict(
name="Compare with the expected pattern",
idea="The first element fixes the parity of every other index.",
approach=r'''
**Index and value together.** In a special array, value and index change their parity in step. So `nums[i] + i` has the same parity everywhere, namely that of `nums[0]`. Each element is tested on its own, without its neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SpecialArray {

    public boolean isArraySpecial(int[] nums) {
        for (int i = 0; i < nums.length; i++) if ((nums[i] + i) % 2 != nums[0] % 2) return false;
        return true;
    }
}
''',
trace=r'''
function run(a) {
  const p = x => (x % 2 ? 'odd' : 'even'), E = a.map((_, i) => p(a[0] + i)); A.step(`${a[0]} is ${p(a[0])}, which fixes the whole pattern.`, A.arr('nums', a, { hl: { 0: 'cur' } }), A.arr('expected', E)); for (let i = 0; i < a.length; i++) { const o = p(a[i]) === E[i]; A.step(`${a[i]} should be ${E[i]}: ${o ? 'correct' : 'wrong'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('expected', E, { hl: { [i]: 'cur' } })); if (!o) { A.step('Not special.', A.text('Result', false, 'bad')); return; } } A.step('Special.', A.text('Result', true, 'ok'));
}
A.scenario('Alternating', '[2,1,4,7,6]', () => run([2, 1, 4, 7, 6]));
A.scenario('Two even neighbours', '[4,3,8,6,1]', () => run([4, 3, 8, 6, 1]));
''',
)],
spec=r'''
An array is special if, of any two neighbours, one is even and the other odd. Return whether `nums` is special.

**Example**
```
[1]       → true
[2,1,4]   → true
[4,3,1,6] → false
```

**Constraints**
* `1 <= nums.length <= 100`
''',
approach=r'''
**One pass.** The first pair with equal parity decides. A single element has no neighbours and is special.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SpecialArray {

    public boolean isArraySpecial(int[] nums) {
        for (int i = 1; i < nums.length; i++) if (nums[i] % 2 == nums[i - 1] % 2) return false;
        return true;
    }
}
''',
test=r'''
class SpecialArrayTest {

    private final SpecialArray solution = new SpecialArray();

    @Test
    void examples() {
        assertTrue(solution.isArraySpecial(new int[]{1}));
        assertTrue(solution.isArraySpecial(new int[]{2, 1, 4}));
        assertFalse(solution.isArraySpecial(new int[]{4, 3, 1, 6}));
    }
}
''',
trace=r'''
function run(a) {
  A.step('Compare each element with the one before it.', A.arr('nums', a), A.arr('parity', a.map(x => (x % 2 ? 'odd' : 'even')))); for (let i = 1; i < a.length; i++) { const o = a[i] % 2 !== a[i - 1] % 2; A.step(`${a[i - 1]} and ${a[i]}: ${o ? 'different parity' : `both ${a[i] % 2 ? 'odd' : 'even'}`}.`, A.arr('nums', a, { hl: { [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('Not special.', A.text('Result', false, 'bad')); return; } } A.step('Special.', A.text('Result', true, 'ok'));
}
A.scenario('Alternating', '[2,1,4,7,6]', () => run([2, 1, 4, 7, 6]));
A.scenario('Two even neighbours', '[4,3,8,6,1]', () => run([4, 3, 8, 6, 1]));
'''),
]
