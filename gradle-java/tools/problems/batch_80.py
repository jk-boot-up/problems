PROBLEMS = [
P(num=2974, slug="minimum-number-game", title="Minimum Number Game", diff="Easy", topic="Sorting", cls="NumberGame",
idea="Each round takes the two smallest numbers and writes them in reverse order.",
vname="Sort and swap pairs",
variants=[dict(
name="Search the smallest number each time",
idea="Play the game as described.",
approach=r'''
**Simulation.** Every move looks through all numbers that are still there. A used number is marked with the largest `int`.

* Time: **O(n²)** — one search per move.
* Space: **O(n)** — copy and result.
''',
tc="n2", sc="n",
java=r'''
public class NumberGame {

    public int[] numberGame(int[] nums) {
        int[] left = nums.clone(), arr = new int[nums.length];
        for (int i = 0; i < arr.length; i += 2) {
            int alice = removeSmallest(left), bob = removeSmallest(left);
            arr[i] = bob;
            arr[i + 1] = alice;
        }
        return arr;
    }

    private int removeSmallest(int[] left) {
        int best = 0;
        for (int i = 1; i < left.length; i++) if (left[i] < left[best]) best = i;
        int value = left[best];
        left[best] = Integer.MAX_VALUE;
        return value;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const R = []; A.step('Nobody has moved yet.', A.arr('nums', a), A.arr('arr', R)); const take = w => { const v = a.filter(x => x !== '–'), m = Math.min(...v), i = a.indexOf(m); A.step(`${w} finds the smallest number ${m}.`, A.arr('nums', a, { hl: { [i]: w === 'Alice' ? 'cur' : 'alt' } }), A.arr('arr', R)); a[i] = '–'; return m; }; while (a.some(x => x !== '–')) { const x = take('Alice'), y = take('Bob'); R.push(y, x); A.step(`Append ${y}, then ${x}.`, A.arr('nums', a), A.arr('arr', R, { hl: { [R.length - 1]: 'ok', [R.length - 2]: 'ok' } })); } A.step('All numbers are used.', A.arr('Result', R));
}
A.scenario('Two rounds', '[5,4,2,3]', () => run([5, 4, 2, 3]));
''',
)],
spec=r'''
In every round, Alice removes the smallest number, then Bob removes the next smallest one. After that, Bob appends his number to `arr` first, then Alice appends hers. This goes on until `nums` is empty. Return `arr`.

**Example**
```
[5,4,2,3] → [3,2,5,4]
[2,5]     → [5,2]
```

**Constraints**
* `2 <= n <= 100`, `n` even
''',
approach=r'''
**The rounds are neighbouring pairs.** After sorting, round `i` uses the numbers at `2i` and `2i + 1`. Swapping the two gives the order of the result.

* Time: **O(n log n)** — sorting, then one pass.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class NumberGame {

    public int[] numberGame(int[] nums) {
        int[] arr = nums.clone();
        Arrays.sort(arr);
        for (int i = 0; i < arr.length; i += 2) {
            int alice = arr[i];
            arr[i] = arr[i + 1];
            arr[i + 1] = alice;
        }
        return arr;
    }
}
''',
test=r'''
class NumberGameTest {

    private final NumberGame solution = new NumberGame();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 2, 5, 4}, solution.numberGame(new int[]{5, 4, 2, 3}));
        assertArrayEquals(new int[]{5, 2}, solution.numberGame(new int[]{2, 5}));
        assertArrayEquals(new int[]{1, 1, 2, 2}, solution.numberGame(new int[]{2, 1, 2, 1}));
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y), H = {}; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them. Each neighbouring pair is one round.', A.arr('arr', s)); for (let i = 0; i < s.length; i += 2) { const [x, y] = [s[i], s[i + 1]]; A.step(`Alice removes ${x}, Bob removes ${y}.`, A.arr('arr', s, { hl: { ...H, [i]: 'cur', [i + 1]: 'alt' } })); s[i] = y; s[i + 1] = x; H[i] = H[i + 1] = 'ok'; A.step(`Bob writes ${y} first, then Alice writes ${x}.`, A.arr('arr', s, { hl: H })); } A.step('All numbers are used.', A.arr('Result', s));
}
A.scenario('Two rounds', '[5,4,2,3]', () => run([5, 4, 2, 3]));
A.scenario('Three rounds', '[7,1,9,3,8,2]', () => run([7, 1, 9, 3, 8, 2]));
'''),

P(num=2029, slug="stone-game-ix", title="Stone Game IX", diff="Medium", topic="Math", cls="StoneGameNine",
idea="After the first stone, the safe moves are forced; count the stones by remainder and decide directly.",
vname="Only the remainders count",
variants=[dict(
name="Play all games",
idea="Try every kind of stone for each position and store the winner.",
approach=r'''
**Memoised game tree.** A position is described by the numbers of stones left for each remainder; the turn and the sum follow from them. A player wins if one safe move leads to a position that this player wins.

* Time: **O(n³)** — one position for each combination of the three counts, three moves each.
* Space: **O(n³)** — the stored winners.
''',
tc="n3", sc="n3",
java=r'''
public class StoneGameNine {

    private Boolean[][][] memo;

    public boolean stoneGameIX(int[] stones) {
        int[] left = new int[3];
        for (int s : stones) left[s % 3]++;
        memo = new Boolean[left[0] + 1][left[1] + 1][left[2] + 1];
        return aliceWins(left, 0, true);
    }

    private boolean aliceWins(int[] left, int sum, boolean aliceMoves) {
        if (left[0] + left[1] + left[2] == 0) return false;
        Boolean known = memo[left[0]][left[1]][left[2]];
        if (known != null) return known;
        boolean winner = !aliceMoves; // without a good move, the other player wins
        for (int kind = 0; kind < 3; kind++) {
            if (left[kind] == 0 || (sum + kind) % 3 == 0) continue;
            left[kind]--;
            if (aliceWins(left, (sum + kind) % 3, !aliceMoves) == aliceMoves) winner = aliceMoves;
            left[kind]++;
        }
        return memo[left[0]][left[1]][left[2]] = winner;
    }
}
''',
trace=r'''
function run(a) {
  const L = [0, 0, 0], M = {}; a.forEach(x => L[x % 3]++); const N = t => (t ? 'Alice' : 'Bob'); A.step('Count the stones by remainder.', A.arr('stones', a), A.arr('left', L)); const f = (s, t) => { const k = L.join(' '); if (L.every(x => !x)) { A.step('No stones are left: Bob wins.', A.arr('left', L), A.map('winner by stones left', M)); return false; } if (k in M) { A.step(`Position ${k} is known: ${M[k]} wins.`, A.arr('left', L), A.map('winner by stones left', M, { hl: k })); return M[k] === 'Alice'; } let w = !t, any = false; for (let c = 0; c < 3; c++) { if (!L[c] || (s + c) % 3 === 0) continue; any = true; A.step(`${N(t)} takes a stone with remainder ${c}: the sum has the remainder ${(s + c) % 3}.`, A.arr('left', L, { hl: { [c]: 'cur' } }), A.map('winner by stones left', M)); L[c]--; if (f((s + c) % 3, !t) === t) w = t; L[c]++; } M[k] = N(w); A.step(any ? `${N(t)} to move with ${k}: ${N(w)} wins.` : `${N(t)} has no safe move with ${k}: ${N(w)} wins.`, A.arr('left', L, { hl: { 0: w ? 'ok' : 'bad', 1: w ? 'ok' : 'bad', 2: w ? 'ok' : 'bad' } }), A.map('winner by stones left', M, { hl: k })); return w; }; const r = f(0, true); A.step(r ? 'Alice wins.' : 'Bob wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('One stone of each kind', '[3,1,2]', () => run([3, 1, 2]));
A.scenario('Both kinds exist', '[2,1,4]', () => run([2, 1, 4]));
''',
)],
spec=r'''
Alice and Bob remove one stone in turn; Alice begins. Whoever makes the sum of all removed stones divisible by 3 loses. If no stones are left, Bob wins. Both play perfectly. Return whether Alice wins.

**Example**
```
[2,1]       → true
[2]         → false
[5,1,2,4,3] → false
```

**Constraints**
* up to `10^5` stones
''',
approach=r'''
**Forced sequence.** Only the remainders by 3 matter. Without zeros, the game after a first 1 must go `1, 1, 2, 1, 2, …`, and after a first 2 `2, 2, 1, 2, 1, …`. A stone with remainder 0 only passes the turn to the other player.
**Even number of zeros.** They cancel out. Alice begins with the rarer kind and wins if both kinds exist.
**Odd number of zeros.** The roles are swapped once. Alice needs one kind to be more than 2 stones ahead.

* Time: **O(n)** — counting.
* Space: **O(1)** — three counters.
''',
tc="n", sc="1",
java=r'''
public class StoneGameNine {

    public boolean stoneGameIX(int[] stones) {
        int[] count = new int[3];
        for (int s : stones) count[s % 3]++;
        if (count[0] % 2 == 0) return count[1] > 0 && count[2] > 0;
        return Math.abs(count[1] - count[2]) > 2;
    }
}
''',
test=r'''
class StoneGameNineTest {

    private final StoneGameNine solution = new StoneGameNine();

    @Test
    void examples() {
        assertTrue(solution.stoneGameIX(new int[]{2, 1}));
        assertFalse(solution.stoneGameIX(new int[]{2}));
        assertFalse(solution.stoneGameIX(new int[]{5, 1, 2, 4, 3}));
        assertTrue(solution.stoneGameIX(new int[]{1, 1, 1, 3}));
        assertFalse(solution.stoneGameIX(new int[]{1, 1, 3}));
    }
}
''',
trace=r'''
function run(a) {
  const C = [0, 0, 0]; A.step('Only the remainder by 3 matters.', A.arr('stones', a), A.arr('remainder', a.map(x => x % 3))); a.forEach((x, i) => { C[x % 3]++; A.step(`${x} has the remainder ${x % 3}.`, A.arr('stones', a, { hl: { [i]: 'cur' } }), A.arr('count by remainder', C, { hl: { [x % 3]: 'ok' } })); }); const e = C[0] % 2 === 0, r = e ? C[1] > 0 && C[2] > 0 : Math.abs(C[1] - C[2]) > 2; A.step(`${C[0]} stone${C[0] === 1 ? '' : 's'} with remainder 0: ${e ? 'an even number, they cancel out' : 'an odd number, the roles are swapped'}.`, A.arr('count by remainder', C, { hl: { 0: 'cur' } })); A.step(e ? `Alice needs both other kinds: ${C[1]} and ${C[2]}.` : `Alice needs a difference above 2: |${C[1]} − ${C[2]}| = ${Math.abs(C[1] - C[2])}.`, A.arr('count by remainder', C, { hl: { 1: r ? 'ok' : 'bad', 2: r ? 'ok' : 'bad' } })); A.step(r ? 'Alice wins.' : 'Bob wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Odd number of zeros', '[5,1,2,4,3]', () => run([5, 1, 2, 4, 3]));
A.scenario('Both kinds exist', '[2,1,4]', () => run([2, 1, 4]));
'''),

P(num=2833, slug="furthest-point-from-origin", title="Furthest Point From Origin", diff="Easy", topic="Counting", cls="FurthestPoint",
idea="All blanks should go in the direction that is already ahead.",
vname="Blanks strengthen the larger side",
variants=[dict(
name="Walk twice",
idea="Try all blanks to the right, then all blanks to the left.",
approach=r'''
**Two candidates.** The furthest point is the furthest one on the right or on the left. Mixing directions never helps.

* Time: **O(n)** — two passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FurthestPoint {

    public int furthestDistanceFromOrigin(String moves) {
        return Math.max(walk(moves, 1), walk(moves, -1));
    }

    private int walk(String moves, int blank) {
        int position = 0;
        for (char c : moves.toCharArray()) position += c == 'R' ? 1 : c == 'L' ? -1 : blank;
        return Math.abs(position);
    }
}
''',
trace=r'''
function run(s) {
  A.step('Walk once with each direction for the blanks.', A.chars('moves', s)); const D = [1, -1].map(d => { let p = 0; [...s].forEach((c, i) => { p += c === 'R' ? 1 : c === 'L' ? -1 : d; A.step(`Blanks to the ${d > 0 ? 'right' : 'left'}, move ${i}: position ${p}.`, A.chars('moves', [...s].map(x => (x === '_' ? (d > 0 ? 'R' : 'L') : x)), { hl: { [i]: c === '_' ? 'alt' : 'cur' } }), A.vars({ position: p })); }); return Math.abs(p); }); A.step(`Larger distance of ${D[0]} and ${D[1]}.`, A.text('Result', Math.max(...D), 'ok'));
}
A.scenario('Left is ahead', '"_R__LL_"', () => run('_R__LL_'));
''',
)],
spec=r'''
Each move goes one step left (`L`) or right (`R`) on the number line, starting at 0. For a blank `_`, you choose the direction. Return the largest possible distance from 0 after all moves.

**Example**
```
"L_RL__R" → 3
"_R__LL_" → 5
"_______" → 7
```

**Constraints**
* up to `50` moves
''',
approach=r'''
**Count.** The fixed moves end at a distance of `|R - L|`. Each blank adds one more step in the same direction.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FurthestPoint {

    public int furthestDistanceFromOrigin(String moves) {
        int position = 0, blanks = 0;
        for (char c : moves.toCharArray()) {
            if (c == 'R') position++;
            else if (c == 'L') position--;
            else blanks++;
        }
        return Math.abs(position) + blanks;
    }
}
''',
test=r'''
class FurthestPointTest {

    private final FurthestPoint solution = new FurthestPoint();

    @Test
    void examples() {
        assertEquals(3, solution.furthestDistanceFromOrigin("L_RL__R"));
        assertEquals(5, solution.furthestDistanceFromOrigin("_R__LL_"));
        assertEquals(7, solution.furthestDistanceFromOrigin("_______"));
    }
}
''',
trace=r'''
function run(s) {
  let p = 0, b = 0; A.step('Count the fixed moves and the blanks.', A.chars('moves', s), A.vars({ position: 0, blanks: 0 })); [...s].forEach((c, i) => { if (c === 'R') p++; else if (c === 'L') p--; else b++; A.step(c === '_' ? 'A blank: decide later.' : `${c}: one step to the ${c === 'R' ? 'right' : 'left'}.`, A.chars('moves', s, { hl: { [i]: c === '_' ? 'alt' : 'cur' } }), A.vars({ position: p, blanks: b })); }); A.step(p ? `The fixed moves lead to the ${p > 0 ? 'right' : 'left'}: all blanks go there too.` : 'The fixed moves cancel out: any direction is fine for the blanks.', A.vars({ position: p, blanks: b })); A.step(`${Math.abs(p)} + ${b} = ${Math.abs(p) + b}.`, A.text('Result', Math.abs(p) + b, 'ok'));
}
A.scenario('Left is ahead', '"_R__LL_"', () => run('_R__LL_'));
A.scenario('Balanced', '"L_RR_L"', () => run('L_RR_L'));
'''),

P(num=2696, slug="minimum-string-length-after-removing-substrings", title="Minimum String Length After Removing Substrings", diff="Easy", topic="Stack", cls="MinimumLengthAfterRemoval",
idea="A closing letter removes the fitting letter on top of the stack.",
vname="Stack",
variants=[dict(
name="Replace again and again",
idea="Remove all visible pairs until the string does not change.",
approach=r'''
**Simulation.** Each round of `replace` can create new pairs, so repeat it.

* Time: **O(n²)** — up to `n / 2` rounds with one pass each.
* Space: **O(n)** — the new strings.
''',
tc="n2", sc="n",
java=r'''
public class MinimumLengthAfterRemoval {

    public int minLength(String s) {
        while (s.contains("AB") || s.contains("CD")) s = s.replace("AB", "").replace("CD", "");
        return s.length();
    }
}
''',
trace=r'''
function run(s) {
  const V = (w, p) => { const h = {}; for (let i = 0; i + 1 < w.length; i++) if (w.slice(i, i + 2) === p) h[i] = h[i + 1] = 'bad'; return A.chars('s', w || ' ', { hl: h }); }; A.step('Remove visible pairs.', V(s)); let r = 0; do { r++; for (const p of ['AB', 'CD']) { const n = s.split(p).length - 1; A.step(n ? `${p} occurs ${n} time${n > 1 ? 's' : ''}: remove ${n > 1 ? 'them' : 'it'}.` : `${p} does not occur.`, V(s, p), A.vars({ round: r, length: s.length })); s = s.replaceAll(p, ''); } } while (/AB|CD/.test(s)); A.step('No pair is left.', V(s), A.vars({ length: s.length })); A.step(`${s.length} letter${s.length === 1 ? '' : 's'} left.`, A.text('Result', s.length, 'ok'));
}
A.scenario('Pairs inside pairs', '"ABFCACDB"', () => run('ABFCACDB'));
''',
)],
spec=r'''
In one operation, remove any occurrence of `"AB"` or `"CD"` from the string; the rest is joined again. Return the smallest possible length.

**Example**
```
"ABFCACDB" → 2
"ACBBD"    → 5
```

**Constraints**
* up to `100` uppercase letters
''',
approach=r'''
**Like brackets.** `A` and `B` behave like an opening and a closing bracket, and so do `C` and `D`. Put each letter on the stack, except if it forms a pair with the top: then remove the top. New pairs after joining are found automatically.

* Time: **O(n)** — each letter is pushed and popped at most once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class MinimumLengthAfterRemoval {

    public int minLength(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            boolean pair = !stack.isEmpty() && (c == 'B' && stack.peek() == 'A' || c == 'D' && stack.peek() == 'C');
            if (pair) stack.pop();
            else stack.push(c);
        }
        return stack.size();
    }
}
''',
test=r'''
class MinimumLengthAfterRemovalTest {

    private final MinimumLengthAfterRemoval solution = new MinimumLengthAfterRemoval();

    @Test
    void examples() {
        assertEquals(2, solution.minLength("ABFCACDB"));
        assertEquals(5, solution.minLength("ACBBD"));
        assertEquals(0, solution.minLength("ACDB"));
    }
}
''',
trace=r'''
function run(s) {
  const K = []; A.step('The stack is empty.', A.chars('s', s), A.stack('stack', K)); [...s].forEach((c, i) => { const t = K.at(-1), p = (c === 'B' && t === 'A') || (c === 'D' && t === 'C'); if (p) K.pop(); else K.push(c); A.step(p ? `${t}${c} is a pair: remove ${t}.` : `Push ${c}.`, A.chars('s', s, { hl: { [i]: p ? 'ok' : 'cur' } }), A.stack('stack', K)); }); A.step(`${K.length} letter${K.length === 1 ? '' : 's'} left${K.length ? `: ${K.join('')}` : ''}.`, A.text('Result', K.length, 'ok'));
}
A.scenario('Pairs inside pairs', '"ABFCACDB"', () => run('ABFCACDB'));
A.scenario('Nothing to remove', '"ACBBD"', () => run('ACBBD'));
'''),

P(num=2439, slug="minimize-maximum-of-array", title="Minimize Maximum of Array", diff="Medium", topic="Greedy", cls="MinimizeMaximum",
idea="Values can only move to the left, so each prefix keeps at least its own sum.",
vname="Average of each prefix",
variants=[dict(
name="Binary search over the maximum",
idea="Test a limit by pushing everything above it to the left.",
approach=r'''
**Test from the right.** For a limit, go from right to left and carry the excess to the left neighbour. The limit is possible if the first number stays within it.

* Time: **O(n log V)** — `V` is the largest number; one pass per test.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MinimizeMaximum {

    public int minimizeArrayValue(int[] nums) {
        int lo = 0, hi = 0;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (possible(nums, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean possible(int[] nums, int limit) {
        long excess = 0;
        for (int i = nums.length - 1; i > 0; i--) excess = Math.max(0, excess + nums[i] - limit);
        return excess + nums[0] <= limit;
    }
}
''',
trace=r'''
function run(a) {
  let l = 0, h = Math.max(...a); A.step(`The answer is between 0 and ${h}.`, A.arr('nums', a), A.vars({ lo: l, hi: h })); while (l < h) { const m = (l + h) >> 1, B = a.slice(); for (let i = a.length - 1; i > 0; i--) if (B[i] > m) { B[i - 1] += B[i] - m; B[i] = m; } const o = B[0] <= m; if (o) h = m; else l = m + 1; A.step(`Limit ${m}: push the excess to the left. ${B[0]} at the front is ${o ? 'fine' : 'too much'}.`, A.arr('after pushing', B, { hl: { 0: o ? 'ok' : 'bad' } }), A.vars({ lo: l, hi: h })); } A.step('Only one value is left.', A.vars({ lo: l, hi: h })); A.step(`The maximum is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Large number in the middle', '[3,7,1,6]', () => run([3, 7, 1, 6]));
''',
)],
spec=r'''
One operation chooses an index `i > 0` with `nums[i] > 0`, decreases `nums[i]` by 1 and increases `nums[i-1]` by 1. Return the smallest possible maximum after any number of operations.

**Example**
```
[3,7,1,6] → 5
[10,1]    → 10
```

**Constraints**
* up to `10^5` numbers up to `10^9`
''',
approach=r'''
**Lower limit that is reached.** The sum of the first `i + 1` numbers can never become smaller, so the maximum is at least their average, rounded up. The largest of these averages is also sufficient, because everything above it can be pushed to the left.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinimizeMaximum {

    public int minimizeArrayValue(int[] nums) {
        long sum = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            best = Math.max(best, (sum + i) / (i + 1));
        }
        return (int) best;
    }
}
''',
test=r'''
class MinimizeMaximumTest {

    private final MinimizeMaximum solution = new MinimizeMaximum();

    @Test
    void examples() {
        assertEquals(5, solution.minimizeArrayValue(new int[]{3, 7, 1, 6}));
        assertEquals(10, solution.minimizeArrayValue(new int[]{10, 1}));
        assertEquals(1000000000, solution.minimizeArrayValue(new int[]{1000000000, 1000000000, 1000000000}));
        assertEquals(3, solution.minimizeArrayValue(new int[]{0, 0, 8}));
    }
}
''',
trace=r'''
function run(a) {
  let s = 0, b = 0; A.step('Each prefix keeps at least its sum.', A.arr('nums', a)); a.forEach((x, i) => { s += x; const v = Math.ceil(s / (i + 1)), n = v > b; b = Math.max(b, v); A.step(`Sum ${s} on ${i + 1} place${i ? 's' : ''}: at least ${v}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: n ? 'ok' : 'cur' } }), A.vars({ sum: s, average: v, best: b })); }); A.step(`The maximum is ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Large number in the middle', '[3,7,1,6]', () => run([3, 7, 1, 6]));
A.scenario('Large number at the end', '[2,0,1,0,12]', () => run([2, 0, 1, 0, 12]));
'''),

P(num=813, slug="largest-sum-of-averages", title="Largest Sum of Averages", diff="Medium", topic="Dynamic Programming", cls="SumOfAverages",
idea="The best score of a prefix with p parts ends with one last part; try all its beginnings.",
vname="One more part per round",
variants=[dict(
name="Try all splits",
idea="Choose the end of the first part, then split the rest.",
approach=r'''
**Recursion.** The same suffixes are solved again and again, so this only works for short arrays.

* Time: **O(2^n)** — all ways to set the borders.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class SumOfAverages {

    public double largestSumOfAverages(int[] nums, int k) {
        return split(nums, 0, k);
    }

    private double split(int[] nums, int from, int k) {
        if (from == nums.length) return 0;
        if (k == 0) return Double.NEGATIVE_INFINITY;
        double best = 0, sum = 0;
        for (int to = from; to < nums.length; to++) {
            sum += nums[to];
            best = Math.max(best, sum / (to - from + 1) + split(nums, to + 1, k - 1));
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  const f = x => +x.toFixed(2), C = []; let b = 0; A.step(`Try all ways with at most ${k} parts.`, A.arr('nums', a)); const g = (s, S) => { if (s === a.length) { const v = S.reduce((x, y) => x + y, 0), o = v > b; b = Math.max(b, v); A.step(`${S.map(f).join(' + ')} = ${f(v)}${o ? ', the best so far' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, ['ok', 'alt', 'cur'][C.filter(c => c <= i).length % 3]])) }), A.vars({ best: f(b) })); return; } if (S.length === k) return; let t = 0; for (let e = s; e < a.length; e++) { t += a[e]; C.push(e + 1); g(e + 1, [...S, t / (e - s + 1)]); C.pop(); } }; g(0, []); A.step(`Largest score ${f(b)}.`, A.text('Result', f(b), 'ok'));
}
A.scenario('Large numbers at the ends', 'k = 3', () => run([9, 1, 2, 3, 9], 3));
''',
)],
spec=r'''
Split the array into at most `k` neighbouring, non-empty parts. The score is the sum of the averages of all parts. Return the largest score.

**Example**
```
[9,1,2,3,9], k = 3     → 20.0   (9 + 2 + 9)
[1,2,3,4,5,6,7], k = 4 → 20.5
```

**Constraints**
* `1 <= k <= n <= 100`
''',
approach=r'''
**DP over prefixes.** `best[i]` is the largest score of the first `i` numbers with the current number of parts. With one more part, the last part begins at some `j`: `best[j] + average(j … i)`. Prefix sums give the average at once. Going from long to short prefixes, one array is enough. More parts never reduce the score, so exactly `k` parts are optimal.

* Time: **O(k · n²)** — for each number of parts, all pairs of `i` and `j`.
* Space: **O(n)** — prefix sums and one row.
''',
tc="n3", sc="n",
java=r'''
public class SumOfAverages {

    public double largestSumOfAverages(int[] nums, int k) {
        int n = nums.length;
        int[] prefix = new int[n + 1];
        double[] best = new double[n + 1];
        for (int i = 1; i <= n; i++) {
            prefix[i] = prefix[i - 1] + nums[i - 1];
            best[i] = (double) prefix[i] / i;
        }
        for (int parts = 2; parts <= k; parts++)
            for (int i = n; i >= parts; i--)
                for (int j = parts - 1; j < i; j++)
                    best[i] = Math.max(best[i], best[j] + (double) (prefix[i] - prefix[j]) / (i - j));
        return best[n];
    }
}
''',
test=r'''
class SumOfAveragesTest {

    private final SumOfAverages solution = new SumOfAverages();

    @Test
    void examples() {
        assertEquals(20.0, solution.largestSumOfAverages(new int[]{9, 1, 2, 3, 9}, 3), 1e-6);
        assertEquals(20.5, solution.largestSumOfAverages(new int[]{1, 2, 3, 4, 5, 6, 7}, 4), 1e-6);
        assertEquals(4.0, solution.largestSumOfAverages(new int[]{4}, 1), 1e-6);
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, f = x => +x.toFixed(2), P = [0], B = [0]; a.forEach((x, i) => { P.push(P[i] + x); B.push(P[i + 1] / (i + 1)); }); A.step('Prefix sums give the average of every part.', A.arr('nums', a), A.arr('prefix', P)); A.step('With one part, the score is the average of the prefix.', A.arr('best, 1 part', B.map(f))); for (let p = 2; p <= k; p++) for (let i = n; i >= p; i--) { let w = -1; for (let j = p - 1; j < i; j++) { const v = B[j] + (P[i] - P[j]) / (i - j); if (v > B[i] + 1e-9) { B[i] = v; w = j; } } A.step(w >= 0 ? `First ${i} numbers with ${p} parts: the last part begins at ${w}, score ${f(B[i])}.` : `First ${i} numbers with ${p} parts: no improvement.`, A.arr('nums', a, w >= 0 ? { range: [w, i - 1] } : {}), A.arr(`best, ${p} parts`, B.map(f), { hl: { [i]: 'ok', [w]: 'alt' } })); } A.step(`Largest score ${f(B[n])}.`, A.text('Result', f(B[n]), 'ok'));
}
A.scenario('Large numbers at the ends', 'k = 3', () => run([9, 1, 2, 3, 9], 3));
A.scenario('Ascending numbers', 'k = 4', () => run([1, 2, 3, 4, 5, 6, 7], 4));
'''),

P(num=3076, slug="shortest-uncommon-substring-in-an-array", title="Shortest Uncommon Substring in an Array", diff="Medium", topic="Hash Map", cls="UncommonSubstring",
idea="A substring is uncommon if exactly one word contains it.",
vname="Count the words per substring",
variants=[dict(
name="Search in all other words",
idea="Test each substring directly against every other word.",
approach=r'''
**Brute force.** Go through the lengths in ascending order and ask all other words with `contains`.

* Time: **O(n² · L⁴)** — `L²` substrings per word, each searched in `n` words in up to `L²` steps.
* Space: **O(L)** — one substring at a time.
''',
tc="n2", sc="1",
java=r'''
public class UncommonSubstring {

    public String[] shortestSubstrings(String[] arr) {
        String[] out = new String[arr.length];
        for (int w = 0; w < arr.length; w++) {
            out[w] = "";
            for (int length = 1; length <= arr[w].length() && out[w].isEmpty(); length++) {
                for (int i = 0; i + length <= arr[w].length(); i++) {
                    String part = arr[w].substring(i, i + length);
                    boolean better = out[w].isEmpty() || part.compareTo(out[w]) < 0;
                    if (better && isUncommon(arr, w, part)) out[w] = part;
                }
            }
        }
        return out;
    }

    private boolean isUncommon(String[] arr, int own, String part) {
        for (int i = 0; i < arr.length; i++) if (i != own && arr[i].contains(part)) return false;
        return true;
    }
}
''',
trace=r'''
function run(W) {
  const R = W.map(() => '?'), q = r => r.map(x => (x === '' ? '""' : x)); A.step('Search each substring in the other words.', A.arr('arr', W)); W.forEach((w, k) => { let b = ''; for (let l = 1; l <= w.length && !b; l++) for (let i = 0; i + l <= w.length; i++) { const p = w.slice(i, i + l), j = W.findIndex((o, x) => x !== k && o.includes(p)); if (j < 0 && (!b || p < b)) b = p; A.step(j < 0 ? `${p} is in no other word.` : `${p} is also in ${W[j]}.`, A.chars('word', w, { range: [i, i + l - 1] }), A.arr('arr', W, { hl: { [k]: 'cur', [j]: 'bad' } }), A.arr('answer', q(R))); } R[k] = b; }); A.step('All words are done.', A.arr('Result', q(R)));
}
A.scenario('Two words without an answer', '4 words', () => run(['cab', 'ad', 'bad', 'c']));
''',
)],
spec=r'''
For each string of `arr`, return its shortest substring that occurs in no other string of the array. For equal lengths, take the lexicographically smallest one; if there is none, return `""`.

**Example**
```
["cab","ad","bad","c"] → ["ab","","ba",""]
["abc","bcd","abcd"]   → ["","","abcd"]
```

**Constraints**
* up to `100` strings with up to `20` letters
''',
approach=r'''
**Two passes.** First, count for every substring in how many different words it occurs; a set per word avoids counting it twice. Then go through the substrings of each word by length. If the count is 1, the substring belongs only to this word.

* Time: **O(n · L³)** — each word has about `L²` substrings with up to `L` letters.
* Space: **O(n · L³)** — the stored substrings.
''',
tc="n", sc="n",
java=r'''
public class UncommonSubstring {

    public String[] shortestSubstrings(String[] arr) {
        MyHashMap<String, Integer> words = new MyHashMap<>();
        for (String word : arr) {
            MyHashSet<String> own = new MyHashSet<>();
            for (int i = 0; i < word.length(); i++)
                for (int j = i + 1; j <= word.length(); j++)
                    if (own.add(word.substring(i, j))) words.merge(word.substring(i, j), 1, Integer::sum);
        }
        String[] out = new String[arr.length];
        for (int w = 0; w < arr.length; w++) out[w] = shortest(arr[w], words);
        return out;
    }

    private String shortest(String word, MyHashMap<String, Integer> words) {
        for (int length = 1; length <= word.length(); length++) {
            String best = "";
            for (int i = 0; i + length <= word.length(); i++) {
                String part = word.substring(i, i + length);
                if (words.get(part) == 1 && (best.isEmpty() || part.compareTo(best) < 0)) best = part;
            }
            if (!best.isEmpty()) return best;
        }
        return "";
    }
}
''',
test=r'''
class UncommonSubstringTest {

    private final UncommonSubstring solution = new UncommonSubstring();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"ab","","ba",""}, solution.shortestSubstrings(new String[]{"cab","ad","bad","c"}));
        assertArrayEquals(new String[]{"","","abcd"}, solution.shortestSubstrings(new String[]{"abc","bcd","abcd"}));
        assertArrayEquals(new String[]{"aa","b"}, solution.shortestSubstrings(new String[]{"aa","ab"}));
    }
}
''',
trace=r'''
function run(W) {
  const C = {}, R = W.map(() => '?'), subs = w => { const s = new Set(); for (let i = 0; i < w.length; i++) for (let j = i + 1; j <= w.length; j++) s.add(w.slice(i, j)); return [...s]; }; A.step('First count the words for each substring.', A.arr('arr', W)); W.forEach((w, i) => { const S = subs(w); S.forEach(x => (C[x] = (C[x] || 0) + 1)); A.step(`${w}: ${S.join(', ')}.`, A.arr('arr', W, { hl: { [i]: 'cur' } }), A.map('words per substring', C)); }); W.forEach((w, i) => { let b = ''; for (let l = 1; l <= w.length && !b; l++) { const P = subs(w).filter(x => x.length === l); b = P.filter(x => C[x] === 1).sort()[0] || ''; A.step(`${w}, length ${l}: ${P.map(x => `${x} in ${C[x]}`).join(', ')}${b ? `. Take ${b}` : ''}.`, A.arr('arr', W, { hl: { [i]: b ? 'ok' : 'cur' } }), A.map('words per substring', C, { hl: b })); } R[i] = b; A.step(b ? `Answer for ${w}: ${b}.` : `Every substring of ${w} occurs elsewhere.`, A.arr('answer', R.map(x => (x === '' ? '""' : x)), { hl: { [i]: b ? 'ok' : 'bad' } })); }); A.step('All words are done.', A.arr('Result', R.map(x => (x === '' ? '""' : x))));
}
A.scenario('Two words without an answer', '4 words', () => run(['cab', 'ad', 'bad', 'c']));
A.scenario('Two similar words', '2 words', () => run(['aa', 'ab']));
'''),

P(num=1356, slug="sort-integers-by-the-number-of-1-bits", title="Sort Integers by The Number of 1 Bits", diff="Easy", topic="Sorting", cls="SortByBits",
idea="Put the number of bits in front of the value, so ordinary sorting does both comparisons.",
vname="One number as the key",
variants=[dict(
name="Insertion sort with two criteria",
idea="Move each number to the left as long as its neighbour belongs behind it.",
approach=r'''
**Own comparison.** `before(a, b)` compares the bit counts first and then the values.

* Time: **O(n²)** — up to `n` moves per number.
* Space: **O(1)** — in place.
''',
tc="n2", sc="1",
java=r'''
public class SortByBits {

    public int[] sortByBits(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            int x = arr[i], j = i;
            for (; j > 0 && before(x, arr[j - 1]); j--) arr[j] = arr[j - 1];
            arr[j] = x;
        }
        return arr;
    }

    private boolean before(int a, int b) {
        int bitsA = Integer.bitCount(a), bitsB = Integer.bitCount(b);
        return bitsA != bitsB ? bitsA < bitsB : a < b;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const B = x => x.toString(2).split('1').length - 1; const V = h => [A.arr('arr', a, { hl: h }), A.arr('number of ones', a.map(B))]; A.step('Sort by the number of ones, then by value.', V({})); for (let i = 1; i < a.length; i++) { const x = a[i]; let j = i; while (j && (B(x) !== B(a[j - 1]) ? B(x) < B(a[j - 1]) : x < a[j - 1])) { a[j] = a[j - 1]; j--; } a[j] = x; A.step(j === i ? `${x} stays.` : `${x} moves from ${i} to ${j}.`, V({ [j]: 'ok' })); } A.step('Sorted.', A.arr('Result', a));
}
A.scenario('Different counts', '[7,8,3,5,1]', () => run([7, 8, 3, 5, 1]));
''',
)],
spec=r'''
Sort the numbers by the count of ones in their binary representation; for equal counts, by value.

**Example**
```
[0,1,2,3,4,5,6,7,8] → [0,1,2,4,8,3,5,6,7]
```

**Constraints**
* up to `500` numbers up to `10^4`
''',
approach=r'''
**Combined key.** `bits · 100000 + value` is sorted first by the bits and then by the value, because each value is smaller than 100000. After sorting, `key % 100000` gives the value back. A primitive array needs no comparator.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the keys.
''',
tc="nlogn", sc="n",
java=r'''
public class SortByBits {

    public int[] sortByBits(int[] arr) {
        int[] keys = new int[arr.length];
        for (int i = 0; i < arr.length; i++) keys[i] = Integer.bitCount(arr[i]) * 100000 + arr[i];
        Arrays.sort(keys);
        for (int i = 0; i < keys.length; i++) keys[i] %= 100000;
        return keys;
    }
}
''',
test=r'''
class SortByBitsTest {

    private final SortByBits solution = new SortByBits();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 1, 2, 4, 8, 3, 5, 6, 7}, solution.sortByBits(new int[]{0, 1, 2, 3, 4, 5, 6, 7, 8}));
        assertArrayEquals(new int[]{1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024}, solution.sortByBits(new int[]{1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1}));
        assertArrayEquals(new int[]{10000, 10000}, solution.sortByBits(new int[]{10000, 10000}));
    }
}
''',
trace=r'''
function run(a) {
  const K = [], B = x => x.toString(2).split('1').length - 1; A.step('The numbers in binary.', A.arr('arr', a), A.arr('in binary', a.map(x => x.toString(2)))); a.forEach((x, i) => { K.push(B(x) * 100000 + x); A.step(`${x} has ${B(x)} one${B(x) === 1 ? '' : 's'}: key ${K[i]}.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('keys', K, { hl: { [i]: 'ok' } })); }); K.sort((x, y) => x - y); A.step('Sort the keys.', A.arr('keys', K)); A.step('Remove the bit counts from the keys.', A.arr('Result', K.map(x => x % 100000)));
}
A.scenario('Different counts', '[7,8,3,5,1]', () => run([7, 8, 3, 5, 1]));
A.scenario('Equal counts', '[16,2,8,4]', () => run([16, 2, 8, 4]));
'''),

P(num=2544, slug="alternating-digit-sum", title="Alternating Digit Sum", diff="Easy", topic="Math", cls="AlternatingDigits",
idea="Subtracting the old sum from each new digit makes the signs fit automatically.",
vname="From the right, without knowing the length",
variants=[dict(
name="Read the text from the left",
idea="Convert to text and alternate the sign.",
approach=r'''
**Direct translation.** The sign begins with `+1` and changes after each digit.

* Time: **O(log n)** — one step per digit.
* Space: **O(log n)** — the text.
''',
tc="logn", sc="logn",
java=r'''
public class AlternatingDigits {

    public int alternateDigitSum(int n) {
        int sum = 0, sign = 1;
        for (char c : String.valueOf(n).toCharArray()) {
            sum += sign * (c - '0');
            sign = -sign;
        }
        return sum;
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n); let t = 0; A.step('Begin at the first digit with a plus.', A.chars('n', s), A.vars({ sum: 0 })); [...s].forEach((c, i) => { t += i % 2 ? -c : +c; A.step(`${i % 2 ? 'Subtract' : 'Add'} ${c}: ${t}.`, A.chars('n', s, { hl: { [i]: i % 2 ? 'bad' : 'ok' } }), A.vars({ sum: t })); }); A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', '521', () => run(521));
A.scenario('Six digits', '886996', () => run(886996));
''',
)],
spec=r'''
The first (most significant) digit of `n` is positive, and the signs of the following digits alternate. Return the sum of all digits with their signs.

**Example**
```
521    → 4   (5 − 2 + 1)
111    → 1
886996 → 0
```

**Constraints**
* `1 <= n <= 10^9`
''',
approach=r'''
**Turn around each time.** Read the digits from right to left and set `sum = digit - sum`. This changes the sign of all digits read so far. The digit read last, the first one of the number, is positive, as required.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class AlternatingDigits {

    public int alternateDigitSum(int n) {
        int sum = 0;
        for (; n > 0; n /= 10) sum = n % 10 - sum;
        return sum;
    }
}
''',
test=r'''
class AlternatingDigitsTest {

    private final AlternatingDigits solution = new AlternatingDigits();

    @Test
    void examples() {
        assertEquals(4, solution.alternateDigitSum(521));
        assertEquals(1, solution.alternateDigitSum(111));
        assertEquals(0, solution.alternateDigitSum(886996));
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n); let t = 0; A.step('Begin at the last digit.', A.chars('n', s), A.vars({ sum: 0 })); for (let i = s.length - 1; i >= 0; i--) { const o = t; t = +s[i] - t; A.step(`${s[i]} − ${o < 0 ? `(${o})` : o} = ${t}.`, A.chars('n', s, { hl: { [i]: 'cur' } }), A.arr('signs so far', [...s].map((_, j) => (j < i ? '' : (j - i) % 2 ? '−' : '+')), { noIdx: true }), A.vars({ sum: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', '521', () => run(521));
A.scenario('Six digits', '886996', () => run(886996));
'''),

P(num=1380, slug="lucky-numbers-in-a-matrix", title="Lucky Numbers in a Matrix", diff="Easy", topic="Matrix", cls="LuckyNumbers",
idea="Compute both extremes first; a lucky number is equal to both.",
vname="Row minima and column maxima",
variants=[dict(
name="Test each cell",
idea="Look through the whole row and column of every cell.",
approach=r'''
**Definition as code.** Stop as soon as a smaller number in the row or a larger one in the column is found.

* Time: **O(m · n · (m + n))** — up to one row and one column per cell.
* Space: **O(1)** — besides the result.
''',
tc="n3", sc="1",
java=r'''
public class LuckyNumbers {

    public List<Integer> luckyNumbers(int[][] matrix) {
        List<Integer> lucky = new ArrayList<>();
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++) if (isLucky(matrix, r, c)) lucky.add(matrix[r][c]);
        return lucky;
    }

    private boolean isLucky(int[][] matrix, int r, int c) {
        for (int x : matrix[r]) if (x < matrix[r][c]) return false;
        for (int[] row : matrix) if (row[c] > matrix[r][c]) return false;
        return true;
    }
}
''',
trace=r'''
function run(M) {
  const L = []; A.step('Test every cell.', A.grid('matrix', M)); M.forEach((row, r) => row.forEach((x, c) => { const i = row.findIndex(y => y < x), j = M.findIndex(q => q[c] > x), o = i < 0 && j < 0; if (o) L.push(x); A.step(i >= 0 ? `${x}: ${row[i]} in the row is smaller.` : j >= 0 ? `${x}: ${M[j][c]} in the column is larger.` : `${x} is lucky.`, A.grid('matrix', M, { hl: { [`${r},${c}`]: o ? 'ok' : 'cur', ...(i >= 0 ? { [`${r},${i}`]: 'bad' } : j >= 0 ? { [`${j},${c}`]: 'bad' } : {}) } }), A.arr('lucky', L, { noIdx: true })); })); A.step(L.length ? `Lucky: ${L.join(', ')}.` : 'There is no lucky number.', A.arr('Result', L, { noIdx: true }));
}
A.scenario('One lucky number', '3 × 4', () => run([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]));
''',
)],
spec=r'''
All numbers of the matrix are different. A lucky number is the smallest in its row and the largest in its column. Return all lucky numbers.

**Example**
```
[[3,7,8],[9,11,13],[15,16,17]]     → [15]
[[1,10,4,2],[9,3,8,7],[15,16,17,12]] → [12]
```

**Constraints**
* up to `50 × 50` numbers
''',
approach=r'''
**Two arrays.** One pass gives the minimum of each row and the maximum of each column. Then compare each row minimum with each column maximum: since all numbers are different, equal values mean the same cell.

* Time: **O(m · n)** — two passes.
* Space: **O(m + n)** — the two arrays.
''',
tc="n2", sc="n",
java=r'''
public class LuckyNumbers {

    public List<Integer> luckyNumbers(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[] rowMin = new int[m], colMax = new int[n];
        Arrays.fill(rowMin, Integer.MAX_VALUE);
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                rowMin[r] = Math.min(rowMin[r], matrix[r][c]);
                colMax[c] = Math.max(colMax[c], matrix[r][c]);
            }
        }
        List<Integer> lucky = new ArrayList<>();
        for (int min : rowMin) for (int max : colMax) if (min == max) lucky.add(min);
        return lucky;
    }
}
''',
test=r'''
class LuckyNumbersTest {

    private final LuckyNumbers solution = new LuckyNumbers();

    @Test
    void examples() {
        assertEquals(List.of(15), solution.luckyNumbers(new int[][]{{3, 7, 8}, {9, 11, 13}, {15, 16, 17}}));
        assertEquals(List.of(12), solution.luckyNumbers(new int[][]{{1, 10, 4, 2}, {9, 3, 8, 7}, {15, 16, 17, 12}}));
        assertEquals(List.of(7), solution.luckyNumbers(new int[][]{{7, 8}, {1, 2}}));
        assertEquals(List.of(), solution.luckyNumbers(new int[][]{{1, 4}, {3, 2}}));
    }
}
''',
trace=r'''
function run(M) {
  const R = M.map(r => Math.min(...r)), C = M[0].map((_, c) => Math.max(...M.map(r => r[c]))), L = []; A.step('First the smallest number of each row.', A.grid('matrix', M)); M.forEach((r, i) => A.step(`Row ${i}: ${R[i]}.`, A.grid('matrix', M, { hl: { [`${i},${r.indexOf(R[i])}`]: 'alt' } }), A.arr('row minimum', R.slice(0, i + 1)))); C.forEach((x, c) => A.step(`Column ${c}: largest number ${x}.`, A.grid('matrix', M, { hl: { [`${M.findIndex(r => r[c] === x)},${c}`]: 'cur' } }), A.arr('row minimum', R), A.arr('column maximum', C.slice(0, c + 1)))); R.forEach((x, i) => { const c = C.indexOf(x); if (c >= 0) L.push(x); A.step(c >= 0 ? `${x} is in both arrays: lucky.` : `${x} is not a column maximum.`, A.grid('matrix', M, { hl: { [`${i},${M[i].indexOf(x)}`]: c >= 0 ? 'ok' : 'bad' } }), A.arr('row minimum', R, { hl: { [i]: c >= 0 ? 'ok' : 'bad' } }), A.arr('column maximum', C, { hl: { [c]: 'ok' } })); }); A.step(L.length ? `Lucky: ${L.join(', ')}.` : 'There is no lucky number.', A.arr('Result', L, { noIdx: true }));
}
A.scenario('One lucky number', '3 × 4', () => run([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]));
A.scenario('No lucky number', '2 × 2', () => run([[1, 4], [3, 2]]));
'''),

P(num=2094, slug="finding-3-digit-even-numbers", title="Finding 3-Digit Even Numbers", diff="Easy", topic="Enumeration", cls="ThreeDigitEven",
idea="There are only 450 candidates, so check for each one whether its digits are available.",
vname="Test all even numbers",
variants=[dict(
name="Combine all triples",
idea="Choose three different indices and collect the numbers in a sorted set.",
approach=r'''
**Brute force.** The set removes duplicates and sorts at the same time; it never holds more than 450 numbers.

* Time: **O(n³)** — all ordered triples.
* Space: **O(1)** — at most 450 numbers.
''',
tc="n3", sc="1",
java=r'''
public class ThreeDigitEven {

    public int[] findEvenNumbers(int[] digits) {
        TreeSet<Integer> found = new TreeSet<>();
        int n = digits.length;
        for (int a = 0; a < n; a++) {
            for (int b = 0; b < n; b++) {
                for (int c = 0; c < n; c++) {
                    if (a == b || b == c || a == c || digits[a] == 0 || digits[c] % 2 == 1) continue;
                    found.add(100 * digits[a] + 10 * digits[b] + digits[c]);
                }
            }
        }
        return found.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
trace=r'''
function run(D) {
  const S = new Set(), n = D.length, V = () => A.arr('found', [...S].sort((x, y) => x - y), { noIdx: true }); A.step('Choose three different indices.', A.arr('digits', D)); for (let a = 0; a < n; a++) { if (!D[a]) { A.step('0 cannot be the first digit.', A.arr('digits', D, { hl: { [a]: 'bad' } }), V()); continue; } for (let b = 0; b < n; b++) { if (a === b) continue; const N = []; for (let c = 0; c < n; c++) if (c !== a && c !== b && D[c] % 2 === 0) { const x = 100 * D[a] + 10 * D[b] + D[c]; N.push(x); S.add(x); } A.step(`Begin with ${D[a]}${D[b]}: ${N.length ? N.join(', ') : 'no even last digit is left'}.`, A.arr('digits', D, { hl: { [a]: 'cur', [b]: 'alt' } }), V()); } } A.step(`${S.size} numbers.`, A.arr('Result', [...S].sort((x, y) => x - y), { noIdx: true }));
}
A.scenario('Different digits', '[2,1,3,0]', () => run([2, 1, 3, 0]));
''',
)],
spec=r'''
Choose three of the given digits and join them in any order. Return all different even numbers without a leading zero, in ascending order.

**Example**
```
[2,1,3,0]   → [102,120,130,132,210,230,302,310,312,320]
[2,2,8,8,2] → [222,228,282,288,822,828,882]
[3,7,5]     → []
```

**Constraints**
* `3 <= digits.length <= 100`
''',
approach=r'''
**Turn the question around.** Count the given digits. Then go through 100, 102, …, 998 and compare the digits of each number with the counters. The results are sorted and different automatically.

* Time: **O(n)** — counting the digits; the 450 candidates are a constant.
* Space: **O(1)** — ten counters, besides the result.
''',
tc="n", sc="1",
java=r'''
public class ThreeDigitEven {

    public int[] findEvenNumbers(int[] digits) {
        int[] count = new int[10];
        for (int d : digits) count[d]++;
        List<Integer> out = new ArrayList<>();
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            count[a]--;
            count[b]--;
            count[c]--;
            if (count[a] >= 0 && count[b] >= 0 && count[c] >= 0) out.add(x);
            count[a]++;
            count[b]++;
            count[c]++;
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
test=r'''
class ThreeDigitEvenTest {

    private final ThreeDigitEven solution = new ThreeDigitEven();

    @Test
    void examples() {
        assertArrayEquals(new int[]{102, 120, 130, 132, 210, 230, 302, 310, 312, 320}, solution.findEvenNumbers(new int[]{2, 1, 3, 0}));
        assertArrayEquals(new int[]{222, 228, 282, 288, 822, 828, 882}, solution.findEvenNumbers(new int[]{2, 2, 8, 8, 2}));
        assertArrayEquals(new int[]{}, solution.findEvenNumbers(new int[]{3, 7, 5}));
    }
}
''',
trace=r'''
function run(D) {
  const C = new Array(10).fill(0), O = []; D.forEach(d => C[d]++); A.step('Count the digits.', A.arr('digits', D), A.arr('count', C)); for (let h = 1; h < 10; h++) { if (!C[h]) continue; const N = []; for (let x = h * 100; x < h * 100 + 100; x += 2) { const c = C.slice(); [...String(x)].forEach(d => c[d]--); if (c.every(v => v >= 0)) N.push(x); } O.push(...N); A.step(`Numbers from ${h}00 to ${h}98: ${N.length ? N.join(', ') : 'none is possible'}.`, A.arr('count', C, { hl: { [h]: 'cur' } }), A.arr('found', O, { noIdx: true, hl: Object.fromEntries(N.map((_, i) => [O.length - 1 - i, 'ok'])) })); } A.step('For all other first digits, there is no such digit.', A.arr('count', C, { hl: Object.fromEntries(C.map((v, i) => [i, v ? '' : 'bad'])) })); A.step(`${O.length} numbers.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Different digits', '[2,1,3,0]', () => run([2, 1, 3, 0]));
A.scenario('Repeated digits', '[2,2,8,8,2,4]', () => run([2, 2, 8, 8, 2, 4]));
'''),

P(num=2843, slug="count-symmetric-integers", title="Count Symmetric Integers", diff="Easy", topic="Math", cls="SymmetricIntegers",
idea="Count all symmetric numbers up to a limit by their left half, and subtract two such counts.",
vname="Count up to a limit",
variants=[dict(
name="Test every number",
idea="Split each number of the range into its halves.",
approach=r'''
**Brute force.** Numbers with one, three or five digits are skipped.

* Time: **O(V)** — constant work for each of up to `10^4` numbers.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SymmetricIntegers {

    public int countSymmetricIntegers(int low, int high) {
        int total = 0;
        for (int x = low; x <= high; x++) {
            if (x >= 10 && x < 100 && x / 10 == x % 10) total++;
            if (x >= 1000 && x < 10000 && x / 1000 + x / 100 % 10 == x / 10 % 10 + x % 10) total++;
        }
        return total;
    }
}
''',
trace=r'''
function run(lo, hi) {
  let t = 0; A.step(`Test all numbers from ${lo} to ${hi}.`, A.vars({ total: 0 })); for (let x = lo; x <= hi; x++) { const s = String(x), h = s.length / 2; if (s.length % 2) { A.step(`${x} has an odd number of digits.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, 'bad'])) }), A.vars({ total: t })); continue; } const f = p => [...p].reduce((a, c) => a + +c, 0), a = f(s.slice(0, h)), b = f(s.slice(h)), o = a === b; if (o) t++; A.step(`${x}: ${a} and ${b}${o ? ', symmetric' : ''}.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, o ? 'ok' : i < h ? 'cur' : 'alt'])) }), A.vars({ total: t })); } A.step(`${t} symmetric number${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Four digits', '1200 to 1230', () => run(1200, 1230));
''',
)],
spec=r'''
A number with `2n` digits is symmetric if the sum of its first `n` digits equals the sum of its last `n` digits. Return how many symmetric numbers lie in `[low, high]`.

**Example**
```
1 to 100     → 9   (11, 22, …, 99)
1200 to 1230 → 4   (1203, 1212, 1221, 1230)
```

**Constraints**
* `1 <= low <= high <= 10^4`
''',
approach=r'''
**Difference of two counts.** With two digits, the symmetric numbers are the multiples of 11. With four digits, take the left half: for its digit sum `s`, there are `s + 1` fitting right halves if `s <= 9`, otherwise `19 - s`. Only for the last left half, the right halves must be tested one by one.

* Time: **O(√V)** — `V` is `high`; at most 90 left halves and 100 right halves.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SymmetricIntegers {

    public int countSymmetricIntegers(int low, int high) {
        return upTo(high) - upTo(low - 1);
    }

    private int upTo(int x) {
        int total = Math.min(x, 99) / 11, left = x / 100;
        for (int half = 10; half < Math.min(left, 100); half++) {
            int s = digitSum(half);
            total += s <= 9 ? s + 1 : 19 - s;
        }
        if (left >= 10 && left < 100)
            for (int right = 0; right <= x % 100; right++) if (digitSum(right) == digitSum(left)) total++;
        return total;
    }

    private int digitSum(int half) {
        return half / 10 + half % 10;
    }
}
''',
test=r'''
class SymmetricIntegersTest {

    private final SymmetricIntegers solution = new SymmetricIntegers();

    @Test
    void examples() {
        assertEquals(9, solution.countSymmetricIntegers(1, 100));
        assertEquals(4, solution.countSymmetricIntegers(1200, 1230));
        assertEquals(624, solution.countSymmetricIntegers(1, 10000));
        assertEquals(493, solution.countSymmetricIntegers(56, 7788));
    }
}
''',
trace=r'''
function run(lo, hi) {
  const S = h => Math.floor(h / 10) + h % 10; const U = x => { let t = Math.floor(Math.min(x, 99) / 11); const l = Math.floor(x / 100); A.step(`Up to ${x}: ${t} number${t === 1 ? '' : 's'} with two digits.`, A.arr('two digits', [...Array(t).keys()].map(i => 11 * (i + 1)), { noIdx: true }), A.vars({ total: t })); for (let h = 10; h < Math.min(l, 100); h++) { const s = S(h), w = s <= 9 ? s + 1 : 19 - s; t += w; A.step(`Left half ${h} has the digit sum ${s}: ${w} right halves.`, A.arr('numbers', [...Array(100).keys()].filter(r => S(r) === s).map(r => h * 100 + r), { noIdx: true }), A.vars({ total: t })); } if (l >= 10 && l < 100) { const R = [...Array(x % 100 + 1).keys()].filter(r => S(r) === S(l)); t += R.length; A.step(`Left half ${l}, right halves only up to ${x % 100}: ${R.length} fit${R.length === 1 ? 's' : ''}.`, A.arr('numbers', R.map(r => l * 100 + r), { noIdx: true }), A.vars({ total: t })); } return t; }; A.step(`Count up to ${hi} and up to ${lo - 1}.`, A.vars({ low: lo, high: hi })); const a = U(hi), b = U(lo - 1); A.step(`${a} − ${b} = ${a - b}.`, A.vars({ 'up to high': a, 'below low': b })); A.step(`${a - b} symmetric numbers.`, A.text('Result', a - b, 'ok'));
}
A.scenario('Four digits', '1200 to 1230', () => run(1200, 1230));
A.scenario('Two digits', '30 to 100', () => run(30, 100));
'''),

P(num=2276, slug="count-integers-in-intervals", title="Count Integers in Intervals", diff="Hard", topic="Design", cls="CountIntervals",
idea="Keep the intervals disjoint; a new one swallows all that it touches.",
vname="Sorted map of separate intervals",
variants=[dict(
name="List of intervals",
idea="Compare the new interval with every stored one.",
approach=r'''
**Without sorting.** All overlapping intervals leave the list and extend the new one. Since the stored intervals are disjoint, one pass is enough.

* Time: **O(n)** — for `add`; `count` takes O(1).
* Space: **O(n)** — the intervals.
''',
tc="n", sc="n",
java=r'''
public class CountIntervals {

    private List<int[]> intervals = new ArrayList<>();
    private int count;

    public void add(int left, int right) {
        List<int[]> rest = new ArrayList<>();
        int newLeft = left, newRight = right;
        for (int[] other : intervals) {
            if (other[1] < left || other[0] > right) {
                rest.add(other);
                continue;
            }
            newLeft = Math.min(newLeft, other[0]);
            newRight = Math.max(newRight, other[1]);
            count -= other[1] - other[0] + 1;
        }
        rest.add(new int[]{newLeft, newRight});
        count += newRight - newLeft + 1;
        intervals = rest;
    }

    public int count() {
        return count;
    }
}
''',
trace=r'''
function run(Q) {
  let I = [], c = 0; const F = L => L.map(([a, b]) => `${a}–${b}`); A.step('The list is empty.', A.arr('intervals', [], { noIdx: true }), A.vars({ count: 0 })); for (const [l, r] of Q) { const O = I.map(([a, b]) => b >= l && a <= r); let x = l, y = r; I.forEach(([a, b], i) => { if (O[i]) { x = Math.min(x, a); y = Math.max(y, b); c -= b - a + 1; } }); if (I.length) A.step(`Compare ${l} to ${r} with all ${I.length} interval${I.length > 1 ? 's' : ''}: ${O.filter(Boolean).length} overlap${O.filter(Boolean).length === 1 ? 's' : ''}.`, A.arr('intervals', F(I), { noIdx: true, hl: Object.fromEntries(O.map((o, i) => [i, o ? 'bad' : 'sel'])) })); I = I.filter((_, i) => !O[i]); I.push([x, y]); c += y - x + 1; A.step(`Append ${x} to ${y}: ${c} numbers.`, A.arr('intervals', F(I), { noIdx: true, hl: { [I.length - 1]: 'ok' } }), A.vars({ count: c })); } A.step(`${c} numbers are covered.`, A.text('Result', c, 'ok'));
}
A.scenario('Several swallowed at once', '4 intervals', () => run([[1, 2], [4, 5], [9, 11], [2, 9]]));
''',
)],
spec=r'''
`add(left, right)` adds the interval `[left, right]` to a set of intervals. `count()` returns how many whole numbers lie in at least one interval.

**Example**
```
add(2,3), add(7,10), count() → 6
add(5,8), count() → 8
```

**Constraints**
* numbers up to `10^9`, up to `10^5` calls
''',
approach=r'''
**Merge on insertion.** A `TreeMap` stores each interval as `left → right`. `floorEntry(right)` finds the last interval that begins at or before the new end. As long as it overlaps, remove it, subtract its size and extend the new interval. Each interval is removed at most once, so the work is spread over all calls.

* Time: **O(log n)** — amortised for `add`; `count` takes O(1).
* Space: **O(n)** — the intervals.
''',
tc="logn", sc="n",
java=r'''
public class CountIntervals {

    private final TreeMap<Integer, Integer> intervals = new TreeMap<>();
    private int count;

    public void add(int left, int right) {
        Map.Entry<Integer, Integer> other = intervals.floorEntry(right);
        while (other != null && other.getValue() >= left) {
            left = Math.min(left, other.getKey());
            right = Math.max(right, other.getValue());
            count -= other.getValue() - other.getKey() + 1;
            intervals.remove(other.getKey());
            other = intervals.floorEntry(right);
        }
        intervals.put(left, right);
        count += right - left + 1;
    }

    public int count() {
        return count;
    }
}
''',
test=r'''
class CountIntervalsTest {

    @Test
    void examples() {
        CountIntervals c = new CountIntervals();
        assertEquals(0, c.count());
        c.add(2, 3);
        c.add(7, 10);
        assertEquals(6, c.count());
        c.add(5, 8);
        assertEquals(8, c.count());
        c.add(1, 20);
        assertEquals(20, c.count());
        c.add(4, 5);
        assertEquals(20, c.count());
        c.add(1000000000, 1000000000);
        assertEquals(21, c.count());
    }
}
''',
trace=r'''
function run(Q, m) {
  let I = [], c = 0; const V = (l, r) => [A.arr('number line', [...Array(m + 1).keys()], { noIdx: true, hl: { ...Object.fromEntries([...Array(m + 1).keys()].map(x => [x, I.some(([a, b]) => a <= x && x <= b) ? 'ok' : ''])), ...(l === undefined ? {} : Object.fromEntries([...Array(r - l + 1).keys()].map(i => [l + i, 'cur']))) } }), A.arr('intervals', I.map(([a, b]) => `${a}–${b}`), { noIdx: true }), A.vars({ count: c })]; A.step('There is no interval yet.', V()); for (let [l, r] of Q) { A.step(`Add ${l} to ${r}.`, V(l, r)); for (;;) { const o = I.filter(([a]) => a <= r).at(-1); if (!o || o[1] < l) break; I = I.filter(x => x !== o); c -= o[1] - o[0] + 1; l = Math.min(l, o[0]); r = Math.max(r, o[1]); A.step(`${o[0]} to ${o[1]} overlaps: remove it, the new interval is ${l} to ${r}.`, V(l, r)); } I.push([l, r]); I.sort((x, y) => x[0] - y[0]); c += r - l + 1; A.step(`Store ${l} to ${r}: ${c} numbers.`, V()); } A.step(`${c} numbers are covered.`, A.text('Result', c, 'ok'));
}
A.scenario('One overlap', '3 intervals', () => run([[2, 3], [7, 10], [5, 8]], 12));
A.scenario('Several swallowed at once', '4 intervals', () => run([[1, 2], [4, 5], [9, 11], [2, 9]], 12));
'''),

P(num=2241, slug="design-an-atm-machine", title="Design an ATM Machine", diff="Medium", topic="Design", cls="ATM",
idea="From the largest note down, take as many as needed and available.",
vname="Divide by each note",
variants=[dict(
name="One note after the other",
idea="Take single notes as long as they fit.",
approach=r'''
**Simulation.** The same rule without a division. For large amounts, this takes many steps.

* Time: **O(A / 20)** — `A` is the amount; one step per note.
* Space: **O(1)** — five counters.
''',
tc="n", sc="1",
java=r'''
public class ATM {

    private static final int[] VALUE = {20, 50, 100, 200, 500};
    private final long[] stock = new long[5];

    public void deposit(int[] banknotesCount) {
        for (int i = 0; i < 5; i++) stock[i] += banknotesCount[i];
    }

    public int[] withdraw(int amount) {
        int[] notes = new int[5];
        for (int i = 4; i >= 0; i--) {
            while (amount >= VALUE[i] && stock[i] > 0) {
                amount -= VALUE[i];
                stock[i]--;
                notes[i]++;
            }
        }
        if (amount == 0) return notes;
        for (int i = 0; i < 5; i++) stock[i] += notes[i]; // put everything back
        return new int[]{-1};
    }
}
''',
trace=r'''
function run(S, a) {
  const V = [20, 50, 100, 200, 500], N = [0, 0, 0, 0, 0]; S = S.slice(); const W = i => [A.arr('value', V, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('stock', S, { noIdx: true }), A.arr('notes', N, { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ rest: a })]; A.step(`Withdraw ${a}.`, W(-1)); for (let i = 4; i >= 0; i--) { if (a < V[i] || !S[i]) A.step(a < V[i] ? `${V[i]} is more than ${a}.` : `There is no note of ${V[i]}.`, W(i)); while (a >= V[i] && S[i]) { a -= V[i]; S[i]--; N[i]++; A.step(`Take one ${V[i]}: ${a} left.`, W(i)); } } if (a) { N.forEach((c, i) => { S[i] += c; N[i] = 0; }); A.step('Something is left: put all notes back.', W(-1)); A.step('Not possible.', A.text('Result', '[-1]', 'bad')); } else A.step('The amount is complete.', A.arr('Result', N, { noIdx: true }));
}
A.scenario('Successful withdrawal', '890 dollars', () => run([2, 1, 3, 2, 1], 890));
A.scenario('Rejected', '600 dollars', () => run([0, 0, 0, 3, 1], 600));
''',
)],
spec=r'''
A machine holds notes of 20, 50, 100, 200 and 500 dollars. `deposit(banknotesCount)` adds notes in this order. `withdraw(amount)` always prefers larger notes and returns the number of notes of each kind, or `[-1]` if this does not work out; then no notes are taken.

**Example**
```
deposit([0,0,1,2,1]), withdraw(600) → [0,0,1,0,1]
deposit([0,1,0,1,1]), withdraw(600) → [-1]
withdraw(550) → [0,1,0,0,1]
```

**Constraints**
* up to `5000` calls, counts and amounts up to `10^9`
''',
approach=r'''
**Prescribed greedy.** For each note, take `min(available, amount / value)`. The machine must not try another combination: 600 with notes of 500 and three of 200 is rejected, because the 500 is taken first. Reduce the stock only after success. The counters are `long`, since many deposits may add up.

* Time: **O(1)** — five notes per call.
* Space: **O(1)** — five counters.
''',
tc="1", sc="1",
java=r'''
public class ATM {

    private static final int[] VALUE = {20, 50, 100, 200, 500};
    private final long[] stock = new long[5];

    public void deposit(int[] banknotesCount) {
        for (int i = 0; i < 5; i++) stock[i] += banknotesCount[i];
    }

    public int[] withdraw(int amount) {
        int[] notes = new int[5];
        for (int i = 4; i >= 0; i--) {
            notes[i] = (int) Math.min(stock[i], amount / VALUE[i]);
            amount -= notes[i] * VALUE[i];
        }
        if (amount > 0) return new int[]{-1};
        for (int i = 0; i < 5; i++) stock[i] -= notes[i];
        return notes;
    }
}
''',
test=r'''
class ATMTest {

    @Test
    void examples() {
        ATM atm = new ATM();
        atm.deposit(new int[]{0, 0, 1, 2, 1});
        assertArrayEquals(new int[]{0, 0, 1, 0, 1}, atm.withdraw(600));
        atm.deposit(new int[]{0, 1, 0, 1, 1});
        assertArrayEquals(new int[]{-1}, atm.withdraw(600));
        assertArrayEquals(new int[]{0, 1, 0, 0, 1}, atm.withdraw(550));
    }
}
''',
trace=r'''
function run(Q) {
  const V = [20, 50, 100, 200, 500], S = [0, 0, 0, 0, 0]; let L; A.step('The machine is empty.', A.arr('value', V, { noIdx: true }), A.arr('stock', S, { noIdx: true })); for (const q of Q) { if (Array.isArray(q)) { q.forEach((c, i) => (S[i] += c)); A.step(`Deposit ${q.map((c, i) => (c ? `${c} × ${V[i]}` : '')).filter(Boolean).join(', ')}.`, A.arr('value', V, { noIdx: true }), A.arr('stock', S, { noIdx: true, hl: Object.fromEntries(q.map((c, i) => [i, c ? 'ok' : ''])) })); continue; } let a = q; const N = [0, 0, 0, 0, 0]; for (let i = 4; i >= 0; i--) { const w = Math.floor(a / V[i]); N[i] = Math.min(S[i], w); a -= N[i] * V[i]; A.step(`Withdraw ${q}: ${w} × ${V[i]} needed, ${S[i]} available, take ${N[i]}. ${a} remain${a === 1 ? 's' : ''}.`, A.arr('value', V, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('stock', S, { noIdx: true }), A.arr('notes', N, { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ rest: a })); } if (a) { L = [-1]; A.step(`${a} cannot be paid: nothing is taken.`, A.arr('stock', S, { noIdx: true }), A.arr('answer', L, { noIdx: true, hl: { 0: 'bad' } })); } else { N.forEach((c, i) => (S[i] -= c)); L = N; A.step(`Pay out ${q}.`, A.arr('stock', S, { noIdx: true }), A.arr('answer', N, { noIdx: true })); } } A.step('This is the last answer.', A.arr('Result', L, { noIdx: true }));
}
A.scenario('Successful withdrawal', '600 dollars', () => run([[0, 0, 1, 2, 1], 600]));
A.scenario('Rejected, then paid', '600 and 550 dollars', () => run([[0, 1, 0, 3, 1], 600, 550]));
'''),

P(num=3487, slug="maximum-unique-subarray-sum-after-deletion", title="Maximum Unique Subarray Sum After Deletion", diff="Easy", topic="Greedy", cls="UniqueSubarraySum",
idea="Deletions remove everything disturbing, so take each positive value once.",
vname="Sum of different positive numbers",
variants=[dict(
name="Sort and go down",
idea="In sorted order, equal numbers are neighbours.",
approach=r'''
**From the largest number down.** Always take the first one. Then add each further number as long as it is positive, and skip it if it equals the one before.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class UniqueSubarraySum {

    public int maxSum(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int sum = sorted[sorted.length - 1];
        for (int i = sorted.length - 2; i >= 0 && sorted[i] > 0; i--) if (sorted[i] != sorted[i + 1]) sum += sorted[i];
        return sum;
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y), n = s.length, H = { [n - 1]: 'ok' }; let t = s[n - 1]; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them.', A.arr('sorted', s)); A.step(`Always take the largest number ${t}.`, A.arr('sorted', s, { hl: H }), A.vars({ sum: t })); for (let i = n - 2; i >= 0; i--) { if (s[i] <= 0) { A.step(`${s[i]} is not positive: stop.`, A.arr('sorted', s, { hl: { ...H, [i]: 'bad' } }), A.vars({ sum: t })); break; } const o = s[i] !== s[i + 1]; if (o) { t += s[i]; H[i] = 'ok'; } A.step(o ? `Add ${s[i]}.` : `${s[i]} again: skip it.`, A.arr('sorted', s, { hl: { ...H, [i]: o ? 'ok' : 'bad' } }), A.vars({ sum: t })); } A.step(`Sum ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Duplicates and negatives', '[1,2,-1,-2,1,0,-1]', () => run([1, 2, -1, -2, 1, 0, -1]));
A.scenario('Only negatives', '[-7,-3,-3,-9]', () => run([-7, -3, -3, -9]));
''',
)],
spec=r'''
Delete any numbers of the array, but not all. Then choose a subarray in which all values are different. Return its largest possible sum.

**Example**
```
[1,2,3,4,5]         → 15
[1,1,0,1,1]         → 1
[1,2,-1,-2,1,0,-1]  → 3
```

**Constraints**
* up to `100` numbers from `-100` to `100`
''',
approach=r'''
**Free choice.** Because of the deletions, any subset can become the subarray. Every different positive value helps once; zeros and negative numbers never do. If there is no positive value, one number must still be chosen: the largest.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 101 marks.
''',
tc="n", sc="1",
java=r'''
public class UniqueSubarraySum {

    public int maxSum(int[] nums) {
        boolean[] used = new boolean[101];
        int sum = 0, largest = nums[0];
        for (int x : nums) {
            largest = Math.max(largest, x);
            if (x <= 0 || used[x]) continue;
            used[x] = true;
            sum += x;
        }
        return largest > 0 ? sum : largest;
    }
}
''',
test=r'''
class UniqueSubarraySumTest {

    private final UniqueSubarraySum solution = new UniqueSubarraySum();

    @Test
    void examples() {
        assertEquals(15, solution.maxSum(new int[]{1, 2, 3, 4, 5}));
        assertEquals(1, solution.maxSum(new int[]{1, 1, 0, 1, 1}));
        assertEquals(3, solution.maxSum(new int[]{1, 2, -1, -2, 1, 0, -1}));
        assertEquals(-5, solution.maxSum(new int[]{-100, -5, -5}));
    }
}
''',
trace=r'''
function run(a) {
  const U = new Set(), H = {}; let s = 0, m = -Infinity; A.step('Take each positive value once.', A.arr('nums', a)); a.forEach((x, i) => { m = Math.max(m, x); const o = x > 0 && !U.has(x); if (o) { U.add(x); s += x; H[i] = 'ok'; } A.step(o ? `Take ${x}.` : x > 0 ? `${x} is already used: delete it.` : `${x} does not help: delete it.`, A.arr('nums', a, { hl: { ...H, [i]: o ? 'ok' : 'bad' } }), A.arr('used', [...U], { noIdx: true }), A.vars({ sum: s, largest: m })); }); const r = m > 0 ? s : m; A.step(m > 0 ? `Sum ${s}.` : `No positive number: keep only the largest, ${m}.`, A.text('Result', r, 'ok'));
}
A.scenario('Duplicates and negatives', '[1,2,-1,-2,1,0,-1]', () => run([1, 2, -1, -2, 1, 0, -1]));
A.scenario('Only negatives', '[-7,-3,-3,-9]', () => run([-7, -3, -3, -9]));
'''),

P(num=2258, slug="escape-the-spreading-fire", title="Escape the Spreading Fire", diff="Hard", topic="Graph BFS", cls="SpreadingFire",
idea="Measure once for the person and once for the fire; the difference at the goal is the time to wait.",
vname="Compare two arrival times",
variants=[dict(
name="Binary search over the waiting time",
idea="If you can wait t minutes, you can also wait fewer; test single times.",
approach=r'''
**Really walk.** The times of the fire are computed once. For a waiting time, a search enters a cell only if you are there before the fire; at the goal, the same minute is enough. If waiting `m · n` minutes works, the fire never comes.

* Time: **O(m · n · log(m · n))** — one search per tested time.
* Space: **O(m · n)** — times and marks.
''',
tc="nlogn", sc="n",
java=r'''
public class SpreadingFire {

    public int maximumMinutes(int[][] grid) {
        int cells = grid.length * grid[0].length;
        int[][] fire = fireTimes(grid);
        if (arrives(grid, fire, cells)) return 1_000_000_000;
        int lo = -1, hi = cells - 1;
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            if (arrives(grid, fire, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private int[][] fireTimes(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] time = new int[m][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                time[r][c] = grid[r][c] == 1 ? 0 : Integer.MAX_VALUE;
                if (grid[r][c] == 1) queue.add(new int[]{r, c});
            }
        }
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] != Integer.MAX_VALUE) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        return time;
    }

    private boolean arrives(int[][] grid, int[][] fire, int wait) {
        int m = grid.length, n = grid[0].length;
        boolean[][] seen = new boolean[m][n];
        seen[0][0] = true;
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0, wait});
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            int now = cell[2] + 1;
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || seen[r][c]) continue;
                if (r == m - 1 && c == n - 1 && now <= fire[r][c]) return true;
                if (now >= fire[r][c]) continue;
                seen[r][c] = true;
                queue.add(new int[]{r, c, now});
            }
        }
        return false;
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, F = G.map(r => r.map(x => (x === 1 ? 0 : Infinity))), Q = []; G.forEach((r, i) => r.forEach((x, j) => x === 1 && Q.push([i, j]))); const nb = (r, c) => [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]].filter(([a, b]) => G[a]?.[b] === 0); for (const [r, c] of Q) for (const [a, b] of nb(r, c)) if (F[a][b] === Infinity) { F[a][b] = F[r][c] + 1; Q.push([a, b]); } const go = w => { const D = { '0,0': w }, q = [[0, 0]]; let o = false; for (const [r, c] of q) for (const [a, b] of nb(r, c)) { const t = D[`${r},${c}`] + 1, g = a === m - 1 && b === n - 1; if (`${a},${b}` in D || (g ? t > F[a][b] : t >= F[a][b])) continue; D[`${a},${b}`] = t; if (g) o = true; else q.push([a, b]); } A.step(`Wait ${w} minute${w === 1 ? '' : 's'}: the goal is ${o ? 'reached' : 'not reached'}.`, A.grid('your arrival', G.map((r, i) => r.map((x, j) => (x === 2 ? '█' : D[`${i},${j}`] ?? ''))), { hl: { ...Object.fromEntries(Object.keys(D).map(k => [k, 'ok'])), ...(o ? {} : { [`${m - 1},${n - 1}`]: 'bad' }) } })); return o; }; A.step('Compute the minute in which each cell burns.', A.grid('fire', G.map((r, i) => r.map((x, j) => (x === 2 ? '█' : F[i][j] === Infinity ? '' : F[i][j]))))); if (go(m * n)) { A.step('The fire never comes.', A.text('Result', 1000000000, 'ok')); return; } let l = -1, h = m * n - 1; while (l < h) { const k = (l + h + 1) >> 1; if (go(k)) l = k; else h = k - 1; A.step(l < h ? `The answer is between ${l} and ${h}.` : 'Only one value is left.', A.vars({ lo: l, hi: h })); } A.step(l < 0 ? 'Even without waiting, you do not arrive.' : `Wait ${l} minute${l === 1 ? '' : 's'}.`, A.text('Result', l, l < 0 ? 'bad' : 'ok'));
}
A.scenario('Some time to wait', '5 × 7', () => run([[0, 2, 0, 0, 0, 0, 0], [0, 0, 0, 2, 2, 1, 0], [0, 2, 0, 0, 1, 2, 0], [0, 0, 2, 2, 2, 0, 2], [0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Too late', '3 × 4', () => run([[0, 0, 0, 0], [0, 1, 2, 0], [0, 2, 0, 0]]));
''',
)],
spec=r'''
In the grid, 0 is grass, 1 is fire and 2 is a wall. You go from the upper left to the lower right cell, one cell per minute. After each of your moves, the fire spreads to all neighbouring grass cells. The goal may be reached in the same minute as the fire. Return the largest number of minutes you can wait before starting, `-1` if you cannot arrive, or `10^9` if you can wait forever.

**Example**
```
[[0,0,0,0],[0,1,2,0],[0,2,0,0]] → -1
[[0,0,0],[2,2,0],[1,2,0]]       → 1000000000
```

**Constraints**
* up to `2 * 10^4` cells
''',
approach=r'''
**Two searches.** If the fire can never reach the goal, waiting is free. If you cannot reach it, or the fire is faster, the answer is `-1`. Otherwise, `spare = fire − person` at the goal.
**Same minute.** With `spare` minutes of waiting, both arrive together. This is allowed only if the fire does not follow you on your last step: one neighbour of the goal must have a larger difference than `spare`. Otherwise, the answer is one less.

* Time: **O(m · n)** — two searches.
* Space: **O(m · n)** — two tables of times.
''',
tc="n", sc="n",
java=r'''
public class SpreadingFire {

    public int maximumMinutes(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] fire = times(grid, true), person = times(grid, false);
        if (person[m - 1][n - 1] < 0) return -1;
        if (fire[m - 1][n - 1] < 0) return 1_000_000_000;
        int spare = fire[m - 1][n - 1] - person[m - 1][n - 1];
        if (spare < 0) return -1;
        boolean above = person[m - 2][n - 1] >= 0 && fire[m - 2][n - 1] - person[m - 2][n - 1] > spare;
        boolean left = person[m - 1][n - 2] >= 0 && fire[m - 1][n - 2] - person[m - 1][n - 2] > spare;
        return above || left ? spare : spare - 1;
    }

    private int[][] times(int[][] grid, boolean fire) {
        int m = grid.length, n = grid[0].length;
        int[][] time = new int[m][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                time[r][c] = -1;
                if (fire ? grid[r][c] != 1 : r + c > 0) continue;
                time[r][c] = 0;
                queue.add(new int[]{r, c});
            }
        }
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] >= 0) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        return time;
    }
}
''',
test=r'''
class SpreadingFireTest {

    private final SpreadingFire solution = new SpreadingFire();

    @Test
    void examples() {
        assertEquals(3, solution.maximumMinutes(new int[][]{{0, 2, 0, 0, 0, 0, 0}, {0, 0, 0, 2, 2, 1, 0}, {0, 2, 0, 0, 1, 2, 0}, {0, 0, 2, 2, 2, 0, 2}, {0, 0, 0, 0, 0, 0, 0}}));
        assertEquals(-1, solution.maximumMinutes(new int[][]{{0, 0, 0, 0}, {0, 1, 2, 0}, {0, 2, 0, 0}}));
        assertEquals(1000000000, solution.maximumMinutes(new int[][]{{0, 0, 0}, {2, 2, 0}, {1, 2, 0}}));
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length; const T = f => { const D = G.map(r => r.map(() => -1)), Q = []; G.forEach((r, i) => r.forEach((x, j) => { if (f ? x === 1 : i + j === 0) { D[i][j] = 0; Q.push([i, j]); } })); for (const [r, c] of Q) for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (G[a]?.[b] === 0 && D[a][b] < 0) { D[a][b] = D[r][c] + 1; Q.push([a, b]); } return D; }; const F = T(true), P = T(false), S = (D, t, k) => A.grid(k === 'cur' ? 'you' : 'fire', G.map((r, i) => r.map((x, j) => (x === 2 ? '█' : D[i][j] >= 0 && D[i][j] <= t ? D[i][j] : ''))), { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x !== 2 && D[i][j] >= 0 && D[i][j] <= t ? [[`${i},${j}`, D[i][j] === t ? k : k === 'bad' ? 'bad' : 'sel']] : [])))) }); A.step('Two searches: one for you, one for the fire.', A.grid('grid', G.map(r => r.map(x => ['·', 'F', '█'][x])))); const X = Math.max(...F.flat(), ...P.flat()); for (let t = 0; t <= X; t++) A.step(`Minute ${t}.`, S(P, t, 'cur'), S(F, t, 'bad')); const p = P[m - 1][n - 1], f = F[m - 1][n - 1], R = (x, s) => A.step(s, A.text('Result', x, x < 0 ? 'bad' : 'ok')); if (p < 0) return R(-1, 'You cannot reach the goal.'); if (f < 0) return R(1000000000, 'The fire never reaches the goal: wait as long as you like.'); const s = f - p; if (s < 0) return R(-1, `The fire needs ${f} minutes, you need ${p}: too late.`); const N = [[m - 2, n - 1], [m - 1, n - 2]].filter(([r, c]) => P[r][c] >= 0), o = N.some(([r, c]) => F[r][c] - P[r][c] > s); A.step(`At the goal: ${f} − ${p} = ${s} spare minute${s === 1 ? '' : 's'}.`, S(P, X, 'cur'), S(F, X, 'bad'), A.vars({ spare: s })); A.step(`Differences beside the goal: ${N.map(([r, c]) => F[r][c] - P[r][c]).join(' and ')}. ${o ? 'The fire comes from another side' : 'The fire follows you, so start one minute earlier'}.`, A.vars({ spare: s, answer: o ? s : s - 1 })); R(o ? s : s - 1, `${o ? s : s - 1}.`);
}
A.scenario('Some time to wait', '5 × 7', () => run([[0, 2, 0, 0, 0, 0, 0], [0, 0, 0, 2, 2, 1, 0], [0, 2, 0, 0, 1, 2, 0], [0, 0, 2, 2, 2, 0, 2], [0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Fire behind a wall', '3 × 3', () => run([[0, 0, 0], [2, 2, 0], [1, 2, 0]]));
A.scenario('Too late', '3 × 4', () => run([[0, 0, 0, 0], [0, 1, 2, 0], [0, 2, 0, 0]]));
'''),

P(num=1478, slug="allocate-mailboxes", title="Allocate Mailboxes", diff="Hard", topic="Dynamic Programming", cls="AllocateMailboxes",
idea="Each mailbox serves a group of neighbours and stands best at their median.",
vname="Groups of neighbouring houses",
variants=[dict(
name="Try all groups",
idea="Choose the first group, then serve the rest with one mailbox less.",
approach=r'''
**Recursion.** The distance to the median is computed anew for each group, and the same suffixes are solved repeatedly.

* Time: **O(n · 2^n)** — all ways to set the borders between groups.
* Space: **O(n)** — sorted copy and recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class AllocateMailboxes {

    public int minDistance(int[] houses, int k) {
        int[] h = houses.clone();
        Arrays.sort(h);
        return serve(h, 0, k);
    }

    private int serve(int[] h, int from, int k) {
        if (from == h.length) return 0;
        if (k == 0) return Integer.MAX_VALUE;
        int best = Integer.MAX_VALUE;
        for (int to = from; to < h.length; to++) {
            int rest = serve(h, to + 1, k - 1);
            if (rest == Integer.MAX_VALUE) continue;
            int median = h[(from + to) >>> 1];
            for (int i = from; i <= to; i++) rest += Math.abs(h[i] - median);
            best = Math.min(best, rest);
        }
        return best;
    }
}
''',
trace=r'''
function run(H, k) {
  const h = H.slice().sort((a, b) => a - b), C = []; let b = Infinity; A.step('Sort the houses and try all groups.', A.arr('houses', h)); const g = (s, S, M) => { if (s === h.length) { const v = S.reduce((x, y) => x + y, 0), o = v < b; b = Math.min(b, v); A.step(`Mailbox${M.length > 1 ? 'es' : ''} at ${M.join(', ')}: ${S.join(' + ')} = ${v}${o ? ', the best so far' : ''}.`, A.arr('houses', h, { hl: Object.fromEntries(h.map((_, i) => [i, ['ok', 'alt', 'cur'][C.filter(c => c <= i).length % 3]])) }), A.vars({ best: b })); return; } if (S.length === k) return; for (let e = s; e < h.length; e++) { const m = h[(s + e) >> 1]; C.push(e + 1); g(e + 1, [...S, h.slice(s, e + 1).reduce((t, x) => t + Math.abs(x - m), 0)], [...M, m]); C.pop(); } }; g(0, [], []); A.step(`Smallest sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three mailboxes', 'k = 3', () => run([1, 4, 8, 10, 20], 3));
''',
)],
spec=r'''
Place `k` mailboxes along a street with the given houses. Return the smallest possible sum of the distances from each house to its nearest mailbox.

**Example**
```
[1,4,8,10,20], k = 3  → 5
[2,3,5,12,18], k = 2  → 9
```

**Constraints**
* `1 <= k <= n <= 100`
''',
approach=r'''
**Cost of a group.** Sort the houses. For the group `i … j`, the median is optimal, and the outer two houses together cost `h[j] - h[i]`, wherever the mailbox stands between them. So `cost[i][j] = cost[i+1][j-1] + h[j] - h[i]`.
**DP over groups.** `best[j]` is the smallest sum for the first `j` houses. With one more mailbox, try all beginnings `i` of the last group: `best[i] + cost[i][j-1]`.

* Time: **O(k · n²)** — plus O(n²) for the costs.
* Space: **O(n²)** — the costs.
''',
tc="n3", sc="n2",
java=r'''
public class AllocateMailboxes {

    public int minDistance(int[] houses, int k) {
        int n = houses.length;
        int[] h = houses.clone();
        Arrays.sort(h);
        int[][] cost = new int[n][n];
        for (int i = n - 2; i >= 0; i--)
            for (int j = i + 1; j < n; j++) cost[i][j] = h[j] - h[i] + (i + 1 < j ? cost[i + 1][j - 1] : 0);
        int[] best = new int[n + 1];
        for (int j = 1; j <= n; j++) best[j] = cost[0][j - 1];
        for (int boxes = 2; boxes <= k; boxes++)
            for (int j = n; j > 0; j--)
                for (int i = 0; i < j; i++) best[j] = Math.min(best[j], best[i] + cost[i][j - 1]);
        return best[n];
    }
}
''',
test=r'''
class AllocateMailboxesTest {

    private final AllocateMailboxes solution = new AllocateMailboxes();

    @Test
    void examples() {
        assertEquals(5, solution.minDistance(new int[]{1, 4, 8, 10, 20}, 3));
        assertEquals(9, solution.minDistance(new int[]{2, 3, 5, 12, 18}, 2));
        assertEquals(8, solution.minDistance(new int[]{7, 4, 6, 1}, 1));
        assertEquals(0, solution.minDistance(new int[]{3, 6, 14, 10}, 4));
    }
}
''',
trace=r'''
function run(H, k) {
  const h = H.slice().sort((a, b) => a - b), n = h.length, C = h.map(() => new Array(n).fill(0)); for (let i = n - 2; i >= 0; i--) for (let j = i + 1; j < n; j++) C[i][j] = h[j] - h[i] + (i + 1 < j ? C[i + 1][j - 1] : 0); A.step('Sort the houses.', A.arr('houses', h)); A.step(`Cost of each group with one mailbox. Example: houses 0 to ${n - 1} cost ${C[0][n - 1]}.`, A.grid('cost from i to j', C.map((r, i) => r.map((x, j) => (j < i ? '' : x))), { hl: { [`0,${n - 1}`]: 'cur' } })); const B = [0, ...C[0]]; A.step('One mailbox for the first houses.', A.arr('best, 1 mailbox', B)); for (let p = 2; p <= k; p++) for (let j = n; j > 0; j--) { let w = -1; for (let i = 0; i < j; i++) if (B[i] + C[i][j - 1] < B[j]) { B[j] = B[i] + C[i][j - 1]; w = i; } A.step(w >= 0 ? `First ${j} houses: the last group begins at ${w}, ${B[w]} + ${C[w][j - 1]} = ${B[j]}.` : `First ${j} house${j > 1 ? 's' : ''}: ${B[j]} stays.`, A.arr('houses', h, w >= 0 ? { range: [w, j - 1] } : {}), A.arr(`best, ${p} mailboxes`, B, { hl: { [j]: 'ok', [w]: 'alt' } })); } A.step(`Smallest sum ${B[n]}.`, A.text('Result', B[n], 'ok'));
}
A.scenario('Three mailboxes', 'k = 3', () => run([1, 4, 8, 10, 20], 3));
A.scenario('Two mailboxes', 'k = 2', () => run([2, 3, 5, 12, 18], 2));
'''),

P(num=3315, slug="construct-the-minimum-bitwise-array-ii", title="Construct the Minimum Bitwise Array II", diff="Medium", topic="Bit Manipulation", cls="MinimumBitwiseArray",
idea="OR with the successor fills the lowest zero, so the answer lacks exactly one of the trailing ones.",
vname="Remove one of the last ones",
variants=[dict(
name="Try to remove each bit",
idea="Turn off one bit after the other and test the condition.",
approach=r'''
**Search with a test.** `a` differs from `x` in only one bit, so 30 candidates are enough. Begin with the highest bit: the first success is the smallest answer.

* Time: **O(30 · n)** — up to 30 tests per number.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] ans = new int[nums.size()];
        for (int i = 0; i < ans.length; i++) {
            int x = nums.get(i);
            ans[i] = -1;
            for (int bit = 1 << 29; bit > 0 && ans[i] < 0; bit >>= 1) {
                int a = x - bit;
                if ((x & bit) != 0 && (a | a + 1) == x) ans[i] = a;
            }
        }
        return ans;
    }
}
''',
trace=r'''
function run(N) {
  const R = N.map(() => ''); A.step('Turn off single bits, the highest first.', A.arr('nums', N)); N.forEach((x, i) => { const b = x.toString(2), W = b.length; R[i] = -1; for (let k = W - 1; k >= 0 && R[i] < 0; k--) { if (!((x >> k) & 1)) continue; const a = x - (1 << k), o = (a | (a + 1)) === x; if (o) R[i] = a; A.step(`${x} without ${1 << k}: ${a} OR ${a + 1} = ${a | (a + 1)}${o ? ', correct' : `, not ${x}`}.`, A.chars('a', a.toString(2).padStart(W, '0'), { hl: { [W - 1 - k]: o ? 'ok' : 'bad' } }), A.arr('ans', R, { hl: { [i]: o ? 'ok' : 'cur' } })); } }); A.step('All numbers are done.', A.arr('Result', R));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
A.scenario('Longer endings', '[11,23,31]', () => run([11, 23, 31]));
''',
)],
spec=r'''
For each prime number `x` in `nums`, find the smallest `a` with `a OR (a + 1) = x`, or `-1` if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `10^9`
''',
approach=r'''
**What the OR does.** Adding 1 turns the lowest zero of `a` into a one; `a OR (a + 1)` is `a` with this zero filled. Read backwards: turn one of the trailing ones of `x` into a zero. The highest one of them saves the most. `x + 1` has its lowest set bit directly above the trailing ones, and half of this bit is the one we need. The even prime 2 has no trailing one.

* Time: **O(n)** — constant work per number.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] ans = new int[nums.size()];
        for (int i = 0; i < ans.length; i++) {
            int x = nums.get(i), above = x + 1 & -(x + 1);
            ans[i] = x == 2 ? -1 : x - above / 2;
        }
        return ans;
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
        assertArrayEquals(new int[]{999999936}, solution.minBitwiseArray(List.of(999999937)));
    }
}
''',
trace=r'''
function run(N) {
  const R = N.map(() => ''); A.step('Look at the ones at the end of each number.', A.arr('nums', N), A.arr('in binary', N.map(x => x.toString(2)))); N.forEach((x, i) => { const b = x.toString(2), W = b.length; if (x === 2) { R[i] = -1; A.step('2 is even: there is no one at the end.', A.chars('x', b, { hl: { [W - 1]: 'bad' } }), A.arr('ans', R, { hl: { [i]: 'bad' } })); return; } const l = (x + 1) & -(x + 1), t = Math.log2(l), a = x - l / 2; R[i] = a; A.step(`${x} ends with ${t} one${t > 1 ? 's' : ''}; the highest of them is worth ${l / 2}.`, A.chars('x', b, { hl: Object.fromEntries([...Array(t).keys()].map(k => [W - 1 - k, k === t - 1 ? 'cur' : 'sel'])) }), A.vars({ x, 'lowest bit of x + 1': l })); A.step(`${x} − ${l / 2} = ${a}. Check: ${a} OR ${a + 1} = ${a | (a + 1)}.`, A.chars('a', a.toString(2).padStart(W, '0'), { hl: { [W - t]: 'ok' } }), A.chars('a + 1', (a + 1).toString(2).padStart(W, '0')), A.arr('ans', R, { hl: { [i]: 'ok' } })); }); A.step('All numbers are done.', A.arr('Result', R));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
A.scenario('Longer endings', '[11,23,31]', () => run([11, 23, 31]));
'''),

P(num=795, slug="number-of-subarrays-with-bounded-maximum", title="Number of Subarrays with Bounded Maximum", diff="Medium", topic="Two Pointers", cls="BoundedMaximum",
idea="For each end, only the last number that is too large and the last one that is large enough matter.",
vname="Two positions decide",
variants=[dict(
name="All subarrays",
idea="Extend from each start and keep the maximum.",
approach=r'''
**Brute force.** Stop as soon as the maximum is above `right`.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BoundedMaximum {

    public int numSubarrayBoundedMax(int[] nums, int left, int right) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            int max = 0;
            for (int j = i; j < nums.length; j++) {
                max = Math.max(max, nums[j]);
                if (max > right) break;
                if (max >= left) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(a, l, r) {
  let t = 0; A.step(`The maximum must be between ${l} and ${r}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let m = 0; for (let j = i; j < a.length; j++) { m = Math.max(m, a[j]); const o = m >= l && m <= r; if (o) t++; A.step(`${i} to ${j}: maximum ${m}${o ? ', counted' : m > r ? ', too large: stop' : ', too small'}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'bad' } }), A.vars({ total: t })); if (m > r) break; } } A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('A number that is too large', '2 to 8', () => run([2, 9, 2, 5, 6], 2, 8));
''',
), dict(
name="Difference of two counts",
idea="Count the subarrays with a maximum of at most right, and subtract those below left.",
approach=r'''
**Simpler question.** The number of subarrays with all numbers up to a limit is easy: at each end, add the length of the current run of allowed numbers. The answer is `atMost(right) - atMost(left - 1)`.

* Time: **O(n)** — two passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BoundedMaximum {

    public int numSubarrayBoundedMax(int[] nums, int left, int right) {
        return atMost(nums, right) - atMost(nums, left - 1);
    }

    private int atMost(int[] nums, int limit) {
        int total = 0, run = 0;
        for (int x : nums) {
            run = x <= limit ? run + 1 : 0;
            total += run;
        }
        return total;
    }
}
''',
trace=r'''
function run(a, l, r) {
  A.step('Count two simpler things and subtract.', A.arr('nums', a)); const f = m => { let t = 0, u = 0; a.forEach((x, i) => { u = x <= m ? u + 1 : 0; t += u; A.step(`Limit ${m}, end ${i}: ${u} subarray${u === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(u).keys()].map(k => [i - k, 'ok'])), ...(u ? {} : { [i]: 'bad' }) } }), A.vars({ limit: m, total: t })); }); return t; }; const x = f(r), y = f(l - 1); A.step(`${x} − ${y} = ${x - y}.`, A.text('Result', x - y, 'ok'));
}
A.scenario('A number that is too large', '2 to 8', () => run([2, 9, 2, 5, 6], 2, 8));
''',
)],
spec=r'''
Return the number of non-empty subarrays whose maximum lies in `[left, right]`.

**Example**
```
[2,1,4,3], left = 2, right = 3   → 3
[2,9,2,5,6], left = 2, right = 8 → 7
```

**Constraints**
* up to `10^5` numbers up to `10^9`
''',
approach=r'''
**Count by the end.** Let the subarray end at `i`. It must begin after the last number above `right` (`tooLarge`), and it must contain a number that is at least `left`, so it begins at or before the last such position (`enough`). This gives `enough - tooLarge` starts. A number that is too large sets both to `i`, so nothing is counted.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BoundedMaximum {

    public int numSubarrayBoundedMax(int[] nums, int left, int right) {
        int total = 0, tooLarge = -1, enough = -1;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] > right) tooLarge = i;
            if (nums[i] >= left) enough = i;
            total += enough - tooLarge;
        }
        return total;
    }
}
''',
test=r'''
class BoundedMaximumTest {

    private final BoundedMaximum solution = new BoundedMaximum();

    @Test
    void examples() {
        assertEquals(3, solution.numSubarrayBoundedMax(new int[]{2, 1, 4, 3}, 2, 3));
        assertEquals(7, solution.numSubarrayBoundedMax(new int[]{2, 9, 2, 5, 6}, 2, 8));
        assertEquals(0, solution.numSubarrayBoundedMax(new int[]{1, 1, 9}, 2, 8));
    }
}
''',
trace=r'''
function run(a, l, r) {
  let t = 0, b = -1, e = -1; A.step(`The maximum must be between ${l} and ${r}.`, A.arr('nums', a), A.vars({ tooLarge: b, enough: e })); a.forEach((x, i) => { if (x > r) b = i; if (x >= l) e = i; t += e - b; A.step(`${x} is ${x > r ? 'too large' : x >= l ? 'in the range' : 'small'}: ${e - b} start${e - b === 1 ? '' : 's'}${e > b ? ` from ${b + 1} to ${e}` : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(e - b).keys()].map(k => [b + 1 + k, 'ok'])), [b]: 'bad', ...(e < i ? { [i]: 'cur' } : {}) } }), A.vars({ tooLarge: b, enough: e, total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('A number that is too large', '2 to 8', () => run([2, 9, 2, 5, 6], 2, 8));
A.scenario('Small numbers between', '3 to 5', () => run([1, 4, 1, 1, 5, 2, 7, 1], 3, 5));
'''),

P(num=3445, slug="maximum-difference-between-even-and-odd-frequency-ii", title="Maximum Difference Between Even and Odd Frequency II", diff="Hard", topic="Sliding Window", cls="FrequencyDifference",
idea="Fix the two characters, then combine each end with the best earlier start of the right parity.",
vname="Best prefix per parity",
variants=[dict(
name="Count every substring",
idea="Extend from each start and look at the five counts.",
approach=r'''
**Brute force.** In a fixed substring, the best choice is the largest odd count and the smallest even count above 0.

* Time: **O(5 · n²)** — five counts for each substring.
* Space: **O(1)** — five counters.
''',
tc="n2", sc="1",
java=r'''
public class FrequencyDifference {

    public int maxDifference(String s, int k) {
        int best = Integer.MIN_VALUE;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[5];
            for (int j = i; j < s.length(); j++) {
                count[s.charAt(j) - '0']++;
                if (j - i + 1 < k) continue;
                int odd = 0, even = Integer.MAX_VALUE;
                for (int c : count) {
                    if (c % 2 == 1) odd = Math.max(odd, c);
                    else if (c > 0) even = Math.min(even, c);
                }
                if (odd > 0 && even < Integer.MAX_VALUE) best = Math.max(best, odd - even);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(s, k) {
  let b = -Infinity; const f = x => (Number.isFinite(x) ? x : '–'); A.step(`All substrings of length at least ${k}.`, A.chars('s', s)); for (let i = 0; i < s.length; i++) { const C = {}; for (let j = i; j < s.length; j++) { C[s[j]] = (C[s[j]] || 0) + 1; if (j - i + 1 < k) continue; const V = Object.values(C), o = Math.max(...V.filter(x => x % 2), -Infinity), e = Math.min(...V.filter(x => x % 2 === 0), Infinity), g = Number.isFinite(o) && Number.isFinite(e); if (g) b = Math.max(b, o - e); A.step(g ? `${s.slice(i, j + 1)}: ${o} − ${e} = ${o - e}.` : `${s.slice(i, j + 1)}: no ${Number.isFinite(o) ? 'even' : 'odd'} frequency.`, A.chars('s', s, { range: [i, j] }), A.map('frequency', C), A.vars({ best: f(b) })); } } A.step(`Largest difference ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two characters', 'k = 3', () => run('1122211', 3));
A.scenario('Three characters', 'k = 4', () => run('12233', 4));
''',
)],
spec=r'''
`s` consists of the digits 0 to 4. In a substring of length at least `k`, let `a` be a character with an odd frequency and `b` one with an even frequency greater than 0. Return the largest `freq[a] - freq[b]`.

**Example**
```
"12233", k = 4   → -1
"1122211", k = 3 → 1
"110", k = 3     → -1
```

**Constraints**
* up to `3 * 10^4` characters
''',
approach=r'''
**Prefix differences.** There are only 20 pairs `(a, b)`. For a pair, let `d` be the count of `a` minus the count of `b` in a prefix. The value of a substring is `d(end) - d(start)`, so the smallest `d(start)` is best. The parity of both counts decides which starts fit: `a` must change its parity, `b` must not. Therefore keep one minimum for each of the four parity combinations. A start is released only when the substring is long enough and contains `b`; the left pointer only moves forward.

* Time: **O(20 · n)** — one pass with two pointers per pair.
* Space: **O(1)** — four minima.
''',
tc="n", sc="1",
java=r'''
public class FrequencyDifference {

    public int maxDifference(String s, int k) {
        int best = Integer.MIN_VALUE;
        for (char a = '0'; a <= '4'; a++)
            for (char b = '0'; b <= '4'; b++) if (a != b) best = Math.max(best, difference(s, k, a, b));
        return best;
    }

    private int difference(String s, int k, char a, char b) {
        int none = Integer.MAX_VALUE / 2, best = Integer.MIN_VALUE;
        int[] min = {none, none, none, none};
        int endA = 0, endB = 0, startA = 0, startB = 0;
        for (int end = 1, start = 0; end <= s.length(); end++) {
            if (s.charAt(end - 1) == a) endA++;
            if (s.charAt(end - 1) == b) endB++;
            while (end - start >= k && endB > startB) {
                int parity = startA % 2 * 2 + startB % 2;
                min[parity] = Math.min(min[parity], startA - startB);
                if (s.charAt(start) == a) startA++;
                if (s.charAt(start) == b) startB++;
                start++;
            }
            int fitting = min[(endA + 1) % 2 * 2 + endB % 2];
            if (fitting != none) best = Math.max(best, endA - endB - fitting);
        }
        return best;
    }
}
''',
test=r'''
class FrequencyDifferenceTest {

    private final FrequencyDifference solution = new FrequencyDifference();

    @Test
    void examples() {
        assertEquals(-1, solution.maxDifference("12233", 4));
        assertEquals(1, solution.maxDifference("1122211", 3));
        assertEquals(-1, solution.maxDifference("110", 3));
        assertEquals(1, solution.maxDifference("0012031220143", 5));
    }
}
''',
trace=r'''
function run(s, k) {
  const U = [...new Set(s)].sort(), N = ['even, even', 'even, odd', 'odd, even', 'odd, odd']; let B = -Infinity; const f = x => (Number.isFinite(x) ? x : '–'); A.step(`Substrings of length at least ${k}. Test each pair of characters.`, A.chars('s', s)); for (const a of U) for (const b of U) { if (a === b) continue; const M = [Infinity, Infinity, Infinity, Infinity]; let A1 = 0, B1 = 0, A0 = 0, B0 = 0, st = 0; for (let e = 1; e <= s.length; e++) { if (s[e - 1] === a) A1++; if (s[e - 1] === b) B1++; const o = st; while (e - st >= k && B1 > B0) { const p = A0 % 2 * 2 + B0 % 2; M[p] = Math.min(M[p], A0 - B0); if (s[st] === a) A0++; if (s[st] === b) B0++; st++; } const q = (A1 + 1) % 2 * 2 + B1 % 2, v = A1 - B1 - M[q]; if (M[q] < Infinity) B = Math.max(B, v); if (e < k) continue; A.step(`a = ${a}, b = ${b}, end ${e - 1}: ${st > o ? `${st - o} new start${st - o > 1 ? 's' : ''}, ` : ''}${M[q] < Infinity ? `${A1 - B1} − ${M[q] < 0 ? `(${M[q]})` : M[q]} = ${v}` : 'no fitting start'}.`, A.chars('s', s, { hl: Object.fromEntries([...s].slice(0, e).map((c, i) => [i, c === a ? 'ok' : c === b ? 'alt' : ''])) }), A.map('smallest start by parity of a and b', Object.fromEntries(N.map((n, i) => [n, f(M[i])])), { hl: N[q] }), A.vars({ best: f(B) })); } } A.step(`Largest difference ${B}.`, A.text('Result', B, 'ok'));
}
A.scenario('Two characters', 'k = 3', () => run('1122211', 3));
A.scenario('Three characters', 'k = 4', () => run('12233', 4));
'''),
]
