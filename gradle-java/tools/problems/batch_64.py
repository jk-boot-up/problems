PROBLEMS = [
P(num=2591, slug="distribute-money-to-maximum-children", title="Distribute Money to Maximum Children", diff="Easy", topic="Math", cls="DistributeMoney",
idea="After one dollar for everybody, a child needs seven more to have exactly eight.",
vname="Give one dollar, then sevens",
variants=[dict(
name="Try every number of eights",
idea="Go down from all children and take the first number that leaves a valid rest.",
approach=r'''
**Check the rest.** With `e` children at 8, the others need at least 1 dollar each. The rest is impossible if nobody is left to take it, or if a single child would get 4.

* Time: **O(c)** — one check per possible number.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DistributeMoney {

    public int distMoney(int money, int children) {
        for (int eights = children; eights >= 0; eights--) {
            int rest = money - 8 * eights, others = children - eights;
            if (rest < others || others == 0 && rest > 0 || others == 1 && rest == 4) continue;
            return eights;
        }
        return -1;
    }
}
''',
trace=r'''
function run(m, c) {
  A.step(`Try ${c}, ${c - 1}, … children with 8 dollars.`, A.vars({ money: m, children: c })); for (let e = c; e >= 0; e--) { const r = m - 8 * e, o = c - e, t = r < 0 ? 'too expensive' : r < o ? 'the others would get nothing' : !o && r ? `${r} dollars are left over` : o === 1 && r === 4 ? 'the last child would get 4' : ''; A.step(`${e} times 8: ${t || `${r} dollars for ${o} other${o === 1 ? '' : 's'} is possible`}.`, A.arr('children', [...Array(c)].map((_, i) => (i < e ? 8 : '?')), { hl: Object.fromEntries([...Array(e).keys()].map(i => [i, t ? 'bad' : 'ok'])) }), A.vars({ rest: r, others: o })); if (!t) { A.step(`${e} child${e === 1 ? '' : 'ren'}.`, A.text('Result', e, 'ok')); return; } } A.step('Impossible.', A.text('Result', -1, 'bad'));
}
A.scenario('Avoid the four', '20 dollars, 3 children', () => run(20, 3));
A.scenario('Not enough money', '2 dollars, 3 children', () => run(2, 3));
''',
)],
spec=r'''
Distribute all the money so that every child gets at least 1 dollar and nobody gets exactly 4. Return the largest possible number of children with exactly 8 dollars, or -1 if it is impossible.

**Example**
```
money = 20, children = 3 → 1   (8, 9, 3)
money = 16, children = 2 → 2
```

**Constraints**
* `1 <= money <= 200`, `2 <= children <= 30`
''',
approach=r'''
**Two special cases.** Give everybody 1 dollar; then `rest / 7` children can be raised to 8. If all children have 8 but money is left, one of them must take it. If a single child is left with 1 + 3 = 4 dollars, another child must help out. In both cases the answer is one less.

* Time: **O(1)** — a few calculations.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class DistributeMoney {

    public int distMoney(int money, int children) {
        int rest = money - children;
        if (rest < 0) return -1;
        int eights = Math.min(rest / 7, children);
        rest -= 7 * eights;
        boolean tooMuch = eights == children && rest > 0, four = eights == children - 1 && rest == 3;
        return tooMuch || four ? eights - 1 : eights;
    }
}
''',
test=r'''
class DistributeMoneyTest {

    private final DistributeMoney solution = new DistributeMoney();

    @Test
    void examples() {
        assertEquals(1, solution.distMoney(20, 3));
        assertEquals(2, solution.distMoney(16, 2));
        assertEquals(-1, solution.distMoney(2, 3));
        assertEquals(1, solution.distMoney(17, 2));
        assertEquals(0, solution.distMoney(12, 2));
        assertEquals(0, solution.distMoney(3, 3));
    }
}
''',
trace=r'''
function run(m, c) {
  const a = new Array(c).fill(1); let r = m - c; if (r < 0) { A.step(`${m} dollars for ${c} children.`, A.vars({ money: m, children: c })); A.step('Not everybody can get one dollar.', A.vars({ missing: -r })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } A.step('Give one dollar to every child.', A.arr('children', a), A.vars({ rest: r })); let e = 0; const hl = {}; while (r >= 7 && e < c) { a[e] = 8; r -= 7; hl[e++] = 'ok'; A.step(`Seven more for child ${e - 1}: exactly 8.`, A.arr('children', a, { hl }), A.vars({ rest: r })); } if (e === c && r > 0) { a[c - 1] += r; e--; hl[c - 1] = 'bad'; A.step(`${r} dollars are left and must go to somebody: one 8 is lost.`, A.arr('children', a, { hl })); } else if (e === c - 1 && r === 3) { a[c - 1] = 3; a[e - 1 < 0 ? 0 : e - 1] += e ? 1 : 0; e--; hl[e] = 'bad'; hl[c - 1] = 'alt'; A.step('The last child would get 4. Move one dollar to a child with 8.', A.arr('children', a, { hl })); } else if (r) { a[c - 1] += r; if (a[c - 1] === 8) a[c - 1]--, a[c - 2]++; A.step(`Give the remaining ${r} to a child without 8.`, A.arr('children', a, { hl: { ...hl, [c - 1]: 'alt' } })); } else A.step('Nothing is left.', A.arr('children', a, { hl })); A.step(`${e} child${e === 1 ? '' : 'ren'} with exactly 8.`, A.text('Result', e, 'ok'));
}
A.scenario('Avoid the four', '20 dollars, 3 children', () => run(20, 3));
A.scenario('Too much money', '30 dollars, 3 children', () => run(30, 3));
'''),

P(num=784, slug="letter-case-permutation", title="Letter Case Permutation", diff="Medium", topic="Backtracking", cls="LetterCasePermutation",
idea="Every letter doubles the number of results; digits only pass through.",
vname="Backtracking over the letters",
variants=[dict(
name="Grow a list",
idea="Extend all strings built so far by the next character.",
approach=r'''
**Breadth first.** Start with one empty string. A digit is appended to every string; a letter replaces the list by one with both versions of each string.

* Time: **O(n · 2^k)** — copying all strings.
* Space: **O(n · 2^k)** — the whole list exists all the time.
''',
tc="exp", sc="exp",
java=r'''
public class LetterCasePermutation {

    public List<String> letterCasePermutation(String s) {
        List<String> out = List.of("");
        for (char c : s.toCharArray()) {
            List<String> next = new ArrayList<>();
            for (String t : out) {
                next.add(t + Character.toLowerCase(c));
                if (Character.isLetter(c)) next.add(t + Character.toUpperCase(c));
            }
            out = next;
        }
        return out;
    }
}
''',
trace=r'''
function run(s) {
  let o = ['']; A.step('Start with an empty string.', A.chars('s', s)); [...s].forEach((c, i) => { const l = /[a-z]/i.test(c); o = o.flatMap(t => (l ? [t + c.toLowerCase(), t + c.toUpperCase()] : [t + c])); A.step(l ? `Letter ${c}: the list doubles to ${o.length}.` : `Digit ${c}: append it everywhere.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('strings', o, { noIdx: true })); }); A.step(`${o.length} strings.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Letters and digits', '"a1b2"', () => run('a1b2'));
''',
)],
spec=r'''
Each letter of `s` may become lower or upper case. Return all possible strings in any order.

**Example**
```
"a1b2" → ["a1b2","a1B2","A1b2","A1B2"]
"3z4"  → ["3z4","3Z4"]
```

**Constraints**
* `1 <= s.length <= 12`, letters and digits
''',
approach=r'''
**One array, two choices.** Go through the positions. At a letter, continue once with the lower and once with the upper case; the bit 32 is the only difference between the two. At the end, the array is one result.

* Time: **O(n · 2^k)** — `k` letters, each result is copied.
* Space: **O(n)** — array and recursion, besides the result.
''',
tc="exp", sc="n",
java=r'''
public class LetterCasePermutation {

    public List<String> letterCasePermutation(String s) {
        List<String> out = new ArrayList<>();
        build(s.toCharArray(), 0, out);
        return out;
    }

    private void build(char[] a, int i, List<String> out) {
        if (i == a.length) {
            out.add(new String(a));
            return;
        }
        build(a, i + 1, out);
        if (!Character.isLetter(a[i])) return;
        a[i] ^= 32;
        build(a, i + 1, out);
        a[i] ^= 32;
    }
}
''',
test=r'''
class LetterCasePermutationTest {

    private final LetterCasePermutation solution = new LetterCasePermutation();

    private void check(String s, String... expected) {
        List<String> out = new ArrayList<>(solution.letterCasePermutation(s));
        Collections.sort(out);
        Arrays.sort(expected);
        assertEquals(List.of(expected), out);
    }

    @Test
    void examples() {
        check("a1b2", "a1b2", "a1B2", "A1b2", "A1B2");
        check("3z4", "3z4", "3Z4");
        check("12", "12");
        check("C", "c", "C");
    }
}
''',
trace=r'''
function run(s) {
  const o = [], a = [...s]; A.step('Decide the case letter by letter.', A.chars('s', a)); const W = c => (c === c.toLowerCase() ? c.toUpperCase() : c.toLowerCase()); (function f(i) { if (i === a.length) { o.push(a.join('')); A.step(`Complete: "${a.join('')}".`, A.chars('s', a, { hl: Object.fromEntries(a.map((_, k) => [k, 'ok'])) }), A.arr('results', o, { noIdx: true })); return; } f(i + 1); if (!/[a-z]/i.test(a[i])) return; a[i] = W(a[i]); A.step(`Back at position ${i}: change to ${a[i]}.`, A.chars('s', a, { hl: { [i]: 'cur' } }), A.arr('results', o, { noIdx: true })); f(i + 1); a[i] = W(a[i]); })(0); A.step(`${o.length} strings.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Letters and digits', '"a1b2"', () => run('a1b2'));
A.scenario('Three letters', '"xYz"', () => run('xYz'));
'''),

P(num=2561, slug="rearranging-fruits", title="Rearranging Fruits", diff="Hard", topic="Greedy", cls="RearrangingFruits",
idea="Move the cheap half of the surplus fruits directly, or swap twice with the cheapest fruit of all.",
vname="Count the surplus, use the cheapest as helper",
variants=[dict(
name="Sort both baskets",
idea="Remove common fruits with two pointers and match the cheapest surplus with the most expensive one.",
approach=r'''
**Two lists.** Merge the sorted baskets: equal fruits stay. What is only in one basket goes to its surplus list, where every price must occur in pairs, one of which moves. Pair the lists in opposite order, so that the cheap fruits of both sides pay.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the surplus lists.
''',
tc="nlogn", sc="n",
java=r'''
public class RearrangingFruits {

    public long minCost(int[] basket1, int[] basket2) {
        int[] a = basket1.clone(), b = basket2.clone();
        Arrays.sort(a);
        Arrays.sort(b);
        List<Integer> fromA = new ArrayList<>(), fromB = new ArrayList<>();
        int n = a.length, i = 0, j = 0;
        while (i < n || j < n) {
            if (i < n && j < n && a[i] == b[j]) {
                i++;
                j++;
            } else if (j == n || i < n && a[i] < b[j]) {
                if (i + 1 == n || a[i + 1] != a[i]) return -1;
                fromA.add(a[i]);
                i += 2;
            } else {
                if (j + 1 == n || b[j + 1] != b[j]) return -1;
                fromB.add(b[j]);
                j += 2;
            }
        }
        long cost = 0;
        int cheapest = Math.min(a[0], b[0]), m = fromA.size();
        for (int k = 0; k < m; k++) cost += Math.min(2 * cheapest, Math.min(fromA.get(k), fromB.get(m - 1 - k)));
        return cost;
    }
}
''',
trace=r'''
function run(a, b) {
  a = a.slice().sort((x, y) => x - y); b = b.slice().sort((x, y) => x - y); const P = [], Q = [], n = a.length; let i = 0, j = 0; const V = (h, g) => [A.arr('basket 1', a, { hl: h }), A.arr('basket 2', b, { hl: g }), A.arr('leave basket 1', P), A.arr('leave basket 2', Q)]; A.step('Sort both baskets.', V({}, {})); while (i < n || j < n) { if (i < n && j < n && a[i] === b[j]) { A.step(`${a[i]} is in both: it stays.`, V({ [i]: 'ok' }, { [j]: 'ok' })); i++; j++; } else if (j === n || (i < n && a[i] < b[j])) { P.push(a[i]); A.step(`Two fruits of ${a[i]} only in basket 1: one must leave.`, V({ [i]: 'cur', [i + 1]: 'cur' }, {})); i += 2; } else { Q.push(b[j]); A.step(`Two fruits of ${b[j]} only in basket 2: one must leave.`, V({}, { [j]: 'cur', [j + 1]: 'cur' })); j += 2; } } let s = 0; const mn = Math.min(a[0], b[0]); P.forEach((x, k) => { const y = Q[P.length - 1 - k], c = Math.min(x, y, 2 * mn); s += c; A.step(`Pair ${x} with ${y}: cost min(${x}, ${y}, 2 × ${mn}) = ${c}.`, A.arr('leave basket 1', P, { hl: { [k]: 'cur' } }), A.arr('leave basket 2', Q, { hl: { [P.length - 1 - k]: 'cur' } }), A.vars({ cost: s })); }); A.step(`Total cost ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Cheap helper', '6 fruits each', () => run([1, 1, 8, 8, 9, 9], [1, 1, 7, 7, 6, 6]));
''',
)],
spec=r'''
Both baskets hold `n` fruits. Swapping a fruit from each basket costs the smaller of the two prices. Return the lowest total cost to make both baskets equal (as multisets), or -1.

**Example**
```
[4,2,2,2], [1,4,1,2] → 1
[2,3,4,1], [3,2,5,1] → -1
```

**Constraints**
* `1 <= n <= 10^5`, prices up to `10^9`
''',
approach=r'''
**Surplus.** Count each price: plus for basket 1, minus for basket 2. An odd difference is impossible to fix. Half of each difference has to change sides. With `m` moving fruits there are `m / 2` swaps, and the cheaper half pays. Instead of a direct swap, two swaps with the cheapest fruit of all cost `2 · min`.

* Time: **O(n log n)** — the sorted map.
* Space: **O(n)** — counts and moving fruits.
''',
tc="nlogn", sc="n",
java=r'''
public class RearrangingFruits {

    public long minCost(int[] basket1, int[] basket2) {
        TreeMap<Integer, Integer> surplus = new TreeMap<>();
        for (int x : basket1) surplus.merge(x, 1, Integer::sum);
        for (int x : basket2) surplus.merge(x, -1, Integer::sum);
        long moving = 0;
        for (int n : surplus.values()) {
            if (n % 2 != 0) return -1;
            moving += Math.abs(n) / 2;
        }
        long swaps = moving / 2, cost = 0;
        int cheapest = surplus.firstKey();
        for (Map.Entry<Integer, Integer> e : surplus.entrySet()) {
            long now = Math.min(swaps, Math.abs(e.getValue()) / 2);
            cost += now * Math.min(e.getKey(), 2 * cheapest);
            swaps -= now;
        }
        return cost;
    }
}
''',
test=r'''
class RearrangingFruitsTest {

    private final RearrangingFruits solution = new RearrangingFruits();

    @Test
    void examples() {
        assertEquals(1L, solution.minCost(new int[]{4, 2, 2, 2}, new int[]{1, 4, 1, 2}));
        assertEquals(-1L, solution.minCost(new int[]{2, 3, 4, 1}, new int[]{3, 2, 5, 1}));
        assertEquals(0L, solution.minCost(new int[]{5}, new int[]{5}));
        assertEquals(4L, solution.minCost(new int[]{1, 1, 8, 8, 9, 9}, new int[]{1, 1, 7, 7, 6, 6}));
    }
}
''',
trace=r'''
function run(a, b) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); b.forEach(x => (c[x] = (c[x] || 0) - 1)); const K = Object.keys(c).map(Number), mn = K[0]; A.step('Count the surplus: plus for basket 1, minus for basket 2.', A.arr('basket 1', a), A.arr('basket 2', b), A.map('surplus', c)); const o = K.find(k => c[k] % 2); if (o !== undefined) { A.step(`Price ${o} occurs an odd number of times in total.`, A.map('surplus', c, { hl: o })); A.step('It cannot be divided equally.', A.text('Result', -1, 'bad')); return; } const M = K.flatMap(k => new Array(Math.abs(c[k]) / 2).fill(k)); A.step('Half of each surplus has to change sides.', A.arr('moving fruits', M)); let s = 0; const h = M.length / 2; A.step(`${M.length} moving fruits make ${h} swap${h === 1 ? '' : 's'}; the cheaper fruit pays.`, A.arr('moving fruits', M, { hl: Object.fromEntries([...Array(h).keys()].map(i => [i, 'ok'])) })); for (let i = 0; i < h; i++) { const p = Math.min(M[i], 2 * mn); s += p; A.step(M[i] <= 2 * mn ? `Swap directly for ${M[i]}.` : `Direct cost ${M[i]}; two swaps with the cheapest fruit cost only 2 × ${mn} = ${2 * mn}.`, A.arr('moving fruits', M, { hl: { [i]: 'cur' } }), A.vars({ cost: s })); } A.step(`Total cost ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One swap', '4 fruits each', () => run([4, 2, 2, 2], [1, 4, 1, 2]));
A.scenario('Cheap helper', '6 fruits each', () => run([1, 1, 8, 8, 9, 9], [1, 1, 7, 7, 6, 6]));
A.scenario('Impossible', '4 fruits each', () => run([2, 3, 4, 1], [3, 2, 5, 1]));
'''),

P(num=2163, slug="minimum-difference-in-sums-after-removal-of-elements", title="Minimum Difference in Sums After Removal of Elements", diff="Hard", topic="Heap", cls="MinimumDifferenceAfterRemoval",
idea="For each border, take the n smallest numbers on the left and the n largest on the right.",
vname="Two heaps from both ends",
variants=[dict(
name="Sort both sides for each border",
idea="Try every border and sort the numbers on both sides.",
approach=r'''
**Direct solution.** For a border, sort copies of the two sides and add up the `n` smallest and the `n` largest numbers.

* Time: **O(n² log n)** — sorting for `n + 1` borders.
* Space: **O(n)** — the copies.
''',
tc="n2", sc="n",
java=r'''
public class MinimumDifferenceAfterRemoval {

    public long minimumDifference(int[] nums) {
        int n = nums.length / 3;
        long best = Long.MAX_VALUE;
        for (int border = n; border <= 2 * n; border++) {
            int[] left = Arrays.copyOfRange(nums, 0, border), right = Arrays.copyOfRange(nums, border, 3 * n);
            Arrays.sort(left);
            Arrays.sort(right);
            long difference = 0;
            for (int i = 0; i < n; i++) difference += left[i] - right[right.length - 1 - i];
            best = Math.min(best, difference);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length / 3, U = x => x.slice().sort((p, q) => p - q), sum = x => x.reduce((p, q) => p + q, 0); let b = Infinity; A.step('Try every border.', A.arr('nums', a)); for (let k = n; k <= 2 * n; k++) { const l = U(a.slice(0, k)), r = U(a.slice(k)), x = sum(l.slice(0, n)), y = sum(r.slice(-n)); b = Math.min(b, x - y); A.step(`Border ${k}: ${x} − ${y} = ${x - y}.`, A.arr('left, sorted', l, { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(i => [i, 'ok'])) }), A.arr('right, sorted', r, { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(i => [r.length - 1 - i, 'alt'])) }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Six numbers', 'n = 2', () => run([7, 9, 5, 8, 1, 3]));
''',
)],
spec=r'''
`nums` has `3n` elements. Remove `n` of them; of the rest (in order), the first `n` form the first part and the others the second. Return the smallest possible `sum(first) - sum(second)`.

**Example**
```
[3,1,2]       → -1
[7,9,5,8,1,3] → 1
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Choose a border.** The first part lies left of some border between index `n` and `2n`, the second one right of it. A max-heap run from the left keeps the `n` smallest numbers and their sum for every border. A min-heap run from the right keeps the `n` largest. Combine both sums at each border.

* Time: **O(n log n)** — two runs with heap operations.
* Space: **O(n)** — heaps and sums.
''',
tc="nlogn", sc="n",
java=r'''
public class MinimumDifferenceAfterRemoval {

    public long minimumDifference(int[] nums) {
        int n = nums.length / 3;
        long[] left = new long[n + 1]; // smallest n of the first n + i numbers
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.reverseOrder());
        long sum = 0;
        for (int i = 0; i < 2 * n; i++) {
            heap.add(nums[i]);
            sum += nums[i];
            if (i >= n) sum -= heap.poll();
            if (i >= n - 1) left[i - n + 1] = sum;
        }
        heap = new PriorityQueue<>();
        sum = 0;
        long best = Long.MAX_VALUE;
        for (int i = 3 * n - 1; i >= n; i--) {
            heap.add(nums[i]);
            sum += nums[i];
            if (i < 2 * n) sum -= heap.poll();
            if (i <= 2 * n) best = Math.min(best, left[i - n] - sum);
        }
        return best;
    }
}
''',
test=r'''
class MinimumDifferenceAfterRemovalTest {

    private final MinimumDifferenceAfterRemoval solution = new MinimumDifferenceAfterRemoval();

    @Test
    void examples() {
        assertEquals(-1L, solution.minimumDifference(new int[]{3, 1, 2}));
        assertEquals(1L, solution.minimumDifference(new int[]{7, 9, 5, 8, 1, 3}));
        assertEquals(-18L, solution.minimumDifference(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length / 3, S = [], S2 = {}; let h = []; const sum = x => x.reduce((p, q) => p + q, 0); A.step(`Remove ${n} of ${3 * n} numbers. The border lies between ${n} and ${2 * n}.`, A.arr('nums', a)); for (let i = 0; i < 2 * n; i++) { h.push(a[i]); h.sort((x, y) => y - x); const d = h.length > n ? h.shift() : null; if (h.length === n) { S.push(sum(h)); A.step(`Left of border ${i + 1}: ${d !== null ? `drop ${d}, ` : ''}the ${n} smallest sum to ${S.at(-1)}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('smallest', h, { noIdx: true })); } } h = []; let b = Infinity; for (let i = 3 * n - 1; i >= n; i--) { h.push(a[i]); h.sort((x, y) => x - y); const d = h.length > n ? h.shift() : null; if (h.length === n) { const s = sum(h), l = S[i - n]; b = Math.min(b, l - s); A.step(`Right of border ${i}: ${d !== null ? `drop ${d}, ` : ''}the ${n} largest sum to ${s}. Difference ${l} − ${s} = ${l - s}.`, A.arr('nums', a, { range: [i, 3 * n - 1], hl: { [i]: 'alt' } }), A.arr('largest', h, { noIdx: true }), A.vars({ best: b })); } } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Six numbers', 'n = 2', () => run([7, 9, 5, 8, 1, 3]));
A.scenario('Nine numbers', 'n = 3', () => run([4, 1, 9, 6, 2, 8, 3, 7, 5]));
'''),

P(num=2365, slug="task-scheduler-ii", title="Task Scheduler II", diff="Medium", topic="Hash Map", cls="TaskSchedulerInOrder",
idea="Jump directly to the first day on which the next task is allowed.",
vname="Remember the last day of each type",
variants=[dict(
name="Look back at recent tasks",
idea="Store the day of each task and search backwards for the same type.",
approach=r'''
**Short search.** Only the last `space` tasks can force a break, because older ones are far enough away in any case. Without a map, this search costs up to `space` steps.

* Time: **O(n · space)** — a backwards search per task.
* Space: **O(n)** — the days.
''',
tc="n2", sc="n",
java=r'''
public class TaskSchedulerInOrder {

    public long taskSchedulerII(int[] tasks, int space) {
        long[] day = new long[tasks.length];
        for (int i = 0; i < tasks.length; i++) {
            day[i] = i == 0 ? 1 : day[i - 1] + 1;
            for (int j = i - 1; j >= Math.max(0, i - space); j--) {
                if (tasks[j] != tasks[i]) continue;
                day[i] = Math.max(day[i], day[j] + space + 1);
                break;
            }
        }
        return day[tasks.length - 1];
    }
}
''',
trace=r'''
function run(a, s) {
  const d = []; A.step(`For each task, look back at ${s} tasks at most.`, A.arr('tasks', a)); a.forEach((t, i) => { d[i] = i ? d[i - 1] + 1 : 1; let j = i - 1; while (j >= Math.max(0, i - s) && a[j] !== t) j--; const f = j >= Math.max(0, i - s); if (f) d[i] = Math.max(d[i], d[j] + s + 1); A.step(f ? `Task ${t} was last done on day ${d[j]}: day ${d[i]}.` : `No ${t} among the last ${Math.min(i, s)} tasks: day ${d[i]}.`, A.arr('tasks', a, { hl: { ...(f ? { [j]: 'alt' } : {}), [i]: 'cur' } }), A.arr('day', d, { hl: { [i]: 'ok' } })); }); A.step(`${d.at(-1)} days.`, A.text('Result', d.at(-1), 'ok'));
}
A.scenario('Waiting twice', 'space = 3', () => run([1, 2, 1, 2, 3, 1], 3));
''',
)],
spec=r'''
Complete the tasks in the given order, one per day. After a task, at least `space` days must pass before the next one of the same type. Return the smallest number of days.

**Example**
```
tasks = [1,2,1,2,3,1], space = 3 → 9
tasks = [5,8,8,5], space = 2     → 6
```

**Constraints**
* `1 <= tasks.length <= 10^5`
''',
approach=r'''
**No choice.** The order is fixed, so do each task as early as possible: on the next day, or on `last day of this type + space + 1` if that is later.

* Time: **O(n)** — one map operation per task.
* Space: **O(n)** — one entry per type.
''',
tc="n", sc="n",
java=r'''
public class TaskSchedulerInOrder {

    public long taskSchedulerII(int[] tasks, int space) {
        MyHashMap<Integer, Long> last = new MyHashMap<>();
        long day = 0;
        for (int t : tasks) {
            day++;
            Long before = last.get(t);
            if (before != null) day = Math.max(day, before + space + 1);
            last.put(t, day);
        }
        return day;
    }
}
''',
test=r'''
class TaskSchedulerInOrderTest {

    private final TaskSchedulerInOrder solution = new TaskSchedulerInOrder();

    @Test
    void examples() {
        assertEquals(9L, solution.taskSchedulerII(new int[]{1, 2, 1, 2, 3, 1}, 3));
        assertEquals(6L, solution.taskSchedulerII(new int[]{5, 8, 8, 5}, 2));
        assertEquals(3L, solution.taskSchedulerII(new int[]{1, 2, 3}, 1));
        assertEquals(7L, solution.taskSchedulerII(new int[]{4, 4, 4}, 2));
    }
}
''',
trace=r'''
function run(a, s) {
  const l = {}, D = []; let d = 0; A.step(`At least ${s} days between equal tasks.`, A.arr('tasks', a)); a.forEach((t, i) => { const e = d + 1, m = l[t] === undefined ? 0 : l[t] + s + 1; d = Math.max(e, m); for (let k = e; k < d; k++) D.push('–'); D.push(t); l[t] = d; A.step(d > e ? `Task ${t}: allowed from day ${m}, so rest ${d - e} day${d - e > 1 ? 's' : ''}.` : `Task ${t} on day ${d}.`, A.arr('tasks', a, { hl: { [i]: 'cur' } }), A.arr('days', D, { hl: { [d - 1]: 'ok' } }), A.map('last day', l, { hl: t })); }); A.step(`${d} days.`, A.text('Result', d, 'ok'));
}
A.scenario('Waiting twice', 'space = 3', () => run([1, 2, 1, 2, 3, 1], 3));
A.scenario('Equal neighbours', 'space = 2', () => run([5, 8, 8, 5], 2));
'''),

P(num=917, slug="reverse-only-letters", title="Reverse Only Letters", diff="Easy", topic="Two Pointers", cls="ReverseOnlyLetters",
idea="Both pointers skip everything that is not a letter.",
vname="Swap from both ends",
variants=[dict(
name="Stack of letters",
idea="Collect the letters and take them back in reverse order.",
approach=r'''
**Two passes.** Push all letters. Then rebuild the string: a symbol is copied, a letter is replaced by the top of the stack.

* Time: **O(n)** — two passes.
* Space: **O(n)** — stack and result.
''',
tc="n", sc="n",
java=r'''
public class ReverseOnlyLetters {

    public String reverseOnlyLetters(String s) {
        Deque<Character> letters = new ArrayDeque<>();
        for (char c : s.toCharArray()) if (Character.isLetter(c)) letters.push(c);
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) out.append(Character.isLetter(c) ? letters.pop() : c);
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  const L = c => /[a-z]/i.test(c), t = [...s].filter(L); let o = ''; A.step('Push all letters.', A.chars('s', s), A.stack('letters', t)); [...s].forEach((c, i) => { o += L(c) ? t.pop() : c; A.step(L(c) ? `A letter: write ${o.at(-1)} from the stack.` : `Copy ${c}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('letters', t), A.chars('result', o, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.text('Result', o, 'ok'));
}
A.scenario('One hyphen', '"ab-cd"', () => run('ab-cd'));
''',
)],
spec=r'''
Reverse the letters of `s`; all other characters keep their places.

**Example**
```
"ab-cd"                → "dc-ba"
"a-bC-dEf-ghIj"        → "j-Ih-gfE-dCba"
"Test1ng-Leet=code-Q!" → "Qedo1ct-eeLg=ntse-T!"
```

**Constraints**
* `1 <= s.length <= 100`
''',
approach=r'''
**Two pointers.** If the left character is not a letter, move right; if the right one is not a letter, move left. Otherwise swap both.

* Time: **O(n)** — each position is passed once.
* Space: **O(n)** — the character array.
''',
tc="n", sc="n",
java=r'''
public class ReverseOnlyLetters {

    public String reverseOnlyLetters(String s) {
        char[] a = s.toCharArray();
        for (int l = 0, r = a.length - 1; l < r; ) {
            if (!Character.isLetter(a[l])) l++;
            else if (!Character.isLetter(a[r])) r--;
            else {
                char t = a[l];
                a[l++] = a[r];
                a[r--] = t;
            }
        }
        return new String(a);
    }
}
''',
test=r'''
class ReverseOnlyLettersTest {

    private final ReverseOnlyLetters solution = new ReverseOnlyLetters();

    @Test
    void examples() {
        assertEquals("dc-ba", solution.reverseOnlyLetters("ab-cd"));
        assertEquals("j-Ih-gfE-dCba", solution.reverseOnlyLetters("a-bC-dEf-ghIj"));
        assertEquals("Qedo1ct-eeLg=ntse-T!", solution.reverseOnlyLetters("Test1ng-Leet=code-Q!"));
        assertEquals("7_28]", solution.reverseOnlyLetters("7_28]"));
    }
}
''',
trace=r'''
function run(s) {
  const a = [...s], L = c => /[a-z]/i.test(c); let l = 0, r = a.length - 1; A.step('One pointer at each end.', A.chars('s', a, { hl: { [l]: 'cur', [r]: 'alt' } })); while (l < r) { if (!L(a[l])) { A.step(`${a[l]} is not a letter: skip it on the left.`, A.chars('s', a, { hl: { [l]: 'bad', [r]: 'alt' } })); l++; } else if (!L(a[r])) { A.step(`${a[r]} is not a letter: skip it on the right.`, A.chars('s', a, { hl: { [l]: 'cur', [r]: 'bad' } })); r--; } else { [a[l], a[r]] = [a[r], a[l]]; A.step(`Swap ${a[r]} and ${a[l]}.`, A.chars('s', a, { hl: { [l]: 'ok', [r]: 'ok' } })); l++; r--; } } A.step('The pointers met.', A.text('Result', a.join(''), 'ok'));
}
A.scenario('One hyphen', '"ab-cd"', () => run('ab-cd'));
A.scenario('Several symbols', '"a-bC-dEf!"', () => run('a-bC-dEf!'));
'''),

P(num=1574, slug="shortest-subarray-to-be-removed-to-make-array-sorted", title="Shortest Subarray to be Removed to Make Array Sorted", diff="Medium", topic="Two Pointers", cls="ShortestSubarrayToRemove",
idea="What remains is a sorted beginning and a sorted end that fit together.",
vname="Join a prefix and a suffix",
variants=[dict(
name="Binary search in the sorted end",
idea="For each element of the sorted beginning, search its partner.",
approach=r'''
**Independent searches.** The end is sorted, so the first value that is at least `arr[left]` can be found by binary search.

* Time: **O(n log n)** — one search per element of the beginning.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class ShortestSubarrayToRemove {

    public int findLengthOfShortestSubarray(int[] arr) {
        int n = arr.length, start = n - 1;
        while (start > 0 && arr[start - 1] <= arr[start]) start--;
        int best = start;
        for (int left = 0; left < start && (left == 0 || arr[left - 1] <= arr[left]); left++) {
            int lo = start, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (arr[mid] >= arr[left]) hi = mid;
                else lo = mid + 1;
            }
            best = Math.min(best, lo - left - 1);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length; let s = n - 1; while (s > 0 && a[s - 1] <= a[s]) s--; let b = s; A.step(`The sorted end starts at ${s}.`, A.arr('arr', a, { range: [s, n - 1] }), A.vars({ best: b })); for (let l = 0; l < s && (!l || a[l - 1] <= a[l]); l++) { let lo = s, hi = n; const p = []; while (lo < hi) { const m = (lo + hi) >> 1; p.push(m); if (a[m] >= a[l]) hi = m; else lo = m + 1; } b = Math.min(b, lo - l - 1); A.step(`First value ≥ ${a[l]}: ${lo < n ? `index ${lo}` : 'none'}. Remove ${lo - l - 1}.`, A.arr('arr', a, { range: [s, n - 1], hl: { ...Object.fromEntries(p.map(i => [i, 'alt'])), [l]: 'cur', ...(lo < n ? { [lo]: 'ok' } : {}) } }), A.vars({ best: b })); } A.step(`Shortest removal: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Remove the middle', '8 elements', () => run([1, 2, 3, 10, 4, 2, 3, 5]));
''',
)],
spec=r'''
Remove one subarray (possibly empty) so that the remaining elements never fall. Return its smallest length.

**Example**
```
[1,2,3,10,4,2,3,5] → 3   (remove [10,4,2])
[5,4,3,2,1]        → 4
[1,2,3]            → 0
```

**Constraints**
* `1 <= arr.length <= 10^5`
''',
approach=r'''
**Two pointers.** Find the start `right` of the longest sorted suffix. Removing everything before it is a first answer. Then go through the sorted prefix: for each `left`, move `right` forward until `arr[right] >= arr[left]`; the part between them must go. Larger `left` values need larger partners, so `right` never moves back.

* Time: **O(n)** — both pointers move only forward.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ShortestSubarrayToRemove {

    public int findLengthOfShortestSubarray(int[] arr) {
        int n = arr.length, right = n - 1;
        while (right > 0 && arr[right - 1] <= arr[right]) right--;
        if (right == 0) return 0;
        int best = right;
        for (int left = 0; left < right && (left == 0 || arr[left - 1] <= arr[left]); left++) {
            while (right < n && arr[right] < arr[left]) right++;
            best = Math.min(best, right - left - 1);
        }
        return best;
    }
}
''',
test=r'''
class ShortestSubarrayToRemoveTest {

    private final ShortestSubarrayToRemove solution = new ShortestSubarrayToRemove();

    @Test
    void examples() {
        assertEquals(3, solution.findLengthOfShortestSubarray(new int[]{1, 2, 3, 10, 4, 2, 3, 5}));
        assertEquals(4, solution.findLengthOfShortestSubarray(new int[]{5, 4, 3, 2, 1}));
        assertEquals(0, solution.findLengthOfShortestSubarray(new int[]{1, 2, 3}));
        assertEquals(1, solution.findLengthOfShortestSubarray(new int[]{1, 3, 2, 4}));
        assertEquals(0, solution.findLengthOfShortestSubarray(new int[]{7}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length; let r = n - 1; A.step('Look for a sorted end.', A.arr('arr', a)); while (r > 0 && a[r - 1] <= a[r]) r--; const S = q => Object.fromEntries([...Array(n - q).keys()].map(i => [q + i, 'sel'])); if (!r) { A.step('The whole array is sorted already.', A.arr('arr', a, { hl: S(0) })); A.step('Nothing has to be removed.', A.text('Result', 0, 'ok')); return; } let b = r; A.step(`The sorted end starts at ${r}. Removing everything before it costs ${r}.`, A.arr('arr', a, { hl: S(r) }), A.vars({ best: b })); for (let l = 0; l < r; l++) { if (l && a[l - 1] > a[l]) { A.step(`${a[l]} is smaller than ${a[l - 1]}: the sorted beginning ends here.`, A.arr('arr', a, { hl: { [l]: 'bad' } })); break; } while (r < n && a[r] < a[l]) r++; b = Math.min(b, r - l - 1); A.step(r < n ? `Keep up to ${a[l]}, go on with ${a[r]}: remove ${r - l - 1}.` : `Nothing in the end is at least ${a[l]}: remove ${r - l - 1}.`, A.arr('arr', a, { hl: { ...Object.fromEntries(a.map((_, i) => [i, i <= l || i >= r ? 'ok' : 'bad'])) } }), A.vars({ best: b })); } A.step(`Shortest removal: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Remove the middle', '8 elements', () => run([1, 2, 3, 10, 4, 2, 3, 5]));
A.scenario('Falling array', '5 elements', () => run([5, 4, 3, 2, 1]));
'''),

P(num=962, slug="maximum-width-ramp", title="Maximum Width Ramp", diff="Medium", topic="Monotonic Stack", cls="MaximumWidthRamp",
idea="Only elements smaller than everything before them can start a widest ramp.",
vname="Stack of possible starts",
variants=[dict(
name="Check all pairs",
idea="For every start, look for the last end that fits.",
approach=r'''
**Brute force.** Search from the right for each start and stop at the first fitting value, or as soon as the width cannot beat the best.

* Time: **O(n²)** — all pairs in the worst case.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumWidthRamp {

    public int maxWidthRamp(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = nums.length - 1; j - i > best; j--)
                if (nums[i] <= nums[j]) best = j - i;
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Search the widest partner for every start.', A.arr('nums', a)); a.forEach((x, i) => { let j = a.length - 1; while (j - i > b && a[j] < x) j--; const f = j - i > b; if (f) b = j - i; A.step(f ? `From ${x} at ${i}: ${a[j]} at ${j}, width ${b}.` : `From ${x} at ${i}: nothing wider than ${b}.`, A.arr('nums', a, { hl: { [i]: 'cur', ...(f ? { [j]: 'ok' } : {}) } }), A.vars({ best: b })); }); A.step(`Widest ramp: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Wide ramp', '[6,0,8,2,1,5]', () => run([6, 0, 8, 2, 1, 5]));
''',
), dict(
name="Sort the indices by value",
idea="In order of value, each index pairs with the smallest index seen before.",
approach=r'''
**Order by value.** After a stable sort by value, every earlier index has a value that is not larger. The best partner for `j` is the smallest index so far.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the indices.
''',
tc="nlogn", sc="n",
java=r'''
public class MaximumWidthRamp {

    public int maxWidthRamp(int[] nums) {
        Integer[] order = new Integer[nums.length];
        for (int i = 0; i < order.length; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> nums[i]));
        int best = 0, first = nums.length;
        for (int j : order) {
            best = Math.max(best, j - first);
            first = Math.min(first, j);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const o = a.map((_, i) => i).sort((x, y) => a[x] - a[y]); let b = 0, f = Infinity; A.step('Sort the indices by their values.', A.arr('nums', a), A.arr('indices', o, { noIdx: true })); o.forEach((j, k) => { const t = f === Infinity ? 'the first index' : j > f ? `width ${j} − ${f} = ${j - f}` : `smaller than ${f}: the new smallest index`; b = Math.max(b, f === Infinity ? 0 : j - f); f = Math.min(f, j); A.step(`Index ${j} with value ${a[j]}: ${t}.`, A.arr('nums', a, { hl: { [f]: 'sel', [j]: 'cur' } }), A.arr('indices', o, { noIdx: true, hl: { [k]: 'cur' } }), A.vars({ 'smallest index': f, best: b })); }); A.step(`Widest ramp: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Wide ramp', '[6,0,8,2,1,5]', () => run([6, 0, 8, 2, 1, 5]));
''',
)],
spec=r'''
A ramp is a pair `i < j` with `nums[i] <= nums[j]`; its width is `j - i`. Return the largest width, or 0.

**Example**
```
[6,0,8,2,1,5]         → 4   (0 at 1, 5 at 5)
[9,8,1,0,1,9,4,0,4,1] → 7
```

**Constraints**
* `2 <= nums.length <= 5 * 10^4`
''',
approach=r'''
**Falling stack, then from the right.** Push an index only if its value is smaller than the top; other starts are beaten by an earlier, smaller one. Go through `j` from the right: while the top fits, record the width and pop it. A popped start can never get wider, since later `j` are further left.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class MaximumWidthRamp {

    public int maxWidthRamp(int[] nums) {
        Deque<Integer> starts = new ArrayDeque<>();
        for (int i = 0; i < nums.length; i++)
            if (starts.isEmpty() || nums[i] < nums[starts.peek()]) starts.push(i);
        int best = 0;
        for (int j = nums.length - 1; j > best; j--)
            while (!starts.isEmpty() && nums[starts.peek()] <= nums[j]) best = Math.max(best, j - starts.pop());
        return best;
    }
}
''',
test=r'''
class MaximumWidthRampTest {

    private final MaximumWidthRamp solution = new MaximumWidthRamp();

    @Test
    void examples() {
        assertEquals(4, solution.maxWidthRamp(new int[]{6, 0, 8, 2, 1, 5}));
        assertEquals(7, solution.maxWidthRamp(new int[]{9, 8, 1, 0, 1, 9, 4, 0, 4, 1}));
        assertEquals(0, solution.maxWidthRamp(new int[]{3, 2, 1}));
        assertEquals(1, solution.maxWidthRamp(new int[]{2, 2}));
    }
}
''',
trace=r'''
function run(a) {
  const s = []; a.forEach((x, i) => { if (!s.length || x < a[s.at(-1)]) s.push(i); }); let b = 0; const V = h => [A.arr('nums', a, { hl: { ...Object.fromEntries(s.map(i => [i, 'sel'])), ...h } }), A.stack('possible starts', s.map(i => `${a[i]} at ${i}`))]; A.step('Starts: each is smaller than all numbers before it.', V({})); for (let j = a.length - 1; j > b; j--) { const p = []; while (s.length && a[s.at(-1)] <= a[j]) { const i = s.pop(); b = Math.max(b, j - i); p.push(`${j} − ${i} = ${j - i}`); } A.step(p.length ? `${a[j]} fits: ${p.join(', ')}.` : `${a[j]} is smaller than every start left.`, V({ [j]: p.length ? 'ok' : 'bad' }), A.vars({ best: b })); } A.step(b ? `No further end can be wider than ${b}.` : 'There is no ramp.', A.text('Result', b, 'ok'));
}
A.scenario('Wide ramp', '[6,0,8,2,1,5]', () => run([6, 0, 8, 2, 1, 5]));
A.scenario('Two pops at the end', '10 numbers', () => run([9, 8, 1, 0, 1, 9, 4, 0, 4, 1]));
'''),

P(num=1604, slug="alert-using-same-key-card-three-or-more-times-in-a-one-hour-period", title="Alert Using Same Key-Card Three or More Times in a One Hour Period", diff="Medium", topic="Sorting", cls="KeyCardAlert",
idea="Three uses within an hour are three neighbours in the sorted times.",
vname="Sort the times of each person",
variants=[dict(
name="Sort all records together",
idea="Text like \"name time\" sorts by name first and then by time.",
approach=r'''
**One big list.** `"HH:MM"` sorts correctly as text. After sorting, compare each record with the one two places before: same name and at most 60 minutes. A name is added only once.

* Time: **O(n log n)** — sorting the records.
* Space: **O(n)** — the records.
''',
tc="nlogn", sc="n",
java=r'''
public class KeyCardAlert {

    public List<String> alertNames(String[] keyName, String[] keyTime) {
        String[][] uses = new String[keyName.length][];
        for (int i = 0; i < uses.length; i++) uses[i] = new String[]{keyName[i], keyTime[i]};
        Arrays.sort(uses, Comparator.comparing((String[] u) -> u[0]).thenComparing(u -> u[1]));
        List<String> out = new ArrayList<>();
        for (int i = 2; i < uses.length; i++) {
            String name = uses[i][0];
            if (!name.equals(uses[i - 2][0]) || !out.isEmpty() && out.getLast().equals(name)) continue;
            if (minute(uses[i][1]) - minute(uses[i - 2][1]) <= 60) out.add(name);
        }
        return out;
    }

    private int minute(String t) {
        return 60 * Integer.parseInt(t.substring(0, 2)) + Integer.parseInt(t.substring(3));
    }
}
''',
trace=r'''
function run(N, T) {
  const u = N.map((n, i) => [n, T[i]]).sort((a, b) => (a.join(' ') < b.join(' ') ? -1 : 1)), L = u.map(x => x.join(' ')), M = t => +t.slice(0, 2) * 60 + +t.slice(3), o = []; A.step('Sort all records by name and time.', A.arr('uses', L, { noIdx: true })); for (let i = 2; i < u.length; i++) { const s = u[i][0] === u[i - 2][0], d = M(u[i][1]) - M(u[i - 2][1]), f = s && d <= 60; if (f && o.at(-1) !== u[i][0]) o.push(u[i][0]); A.step(s ? `${u[i][0]}: ${d} minutes for three uses${f ? ', alert' : ''}.` : 'Different names: skip.', A.arr('uses', L, { noIdx: true, hl: { [i - 2]: f ? 'bad' : 'cur', [i - 1]: f ? 'bad' : 'cur', [i]: f ? 'bad' : 'cur' } }), A.arr('alerts', o, { noIdx: true })); } A.step(`Alerts: ${o.join(', ') || 'none'}.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('One alert', '7 uses', () => run(['alice', 'alice', 'alice', 'bob', 'bob', 'bob', 'bob'], ['12:01', '12:00', '18:00', '21:00', '21:20', '21:30', '23:00']));
''',
)],
spec=r'''
`keyName[i]` used the key-card at `keyTime[i]` (`"HH:MM"`, all on one day). Return the names, in alphabetical order, of everybody who used it at least three times within one hour (60 minutes included).

**Example**
```
daniel 10:00, 10:40, 11:00; luis 09:00, 11:00, 13:00, 15:00 → ["daniel"]
alice 12:01, 12:00, 18:00; bob 21:00, 21:20, 21:30, 23:00   → ["bob"]
```

**Constraints**
* up to `10^5` uses
''',
approach=r'''
**Group and sort.** Collect the minutes since midnight per name and sort them. If any three uses lie within an hour, then so do three consecutive ones: check `times[i] - times[i - 2] <= 60`. A `TreeMap` delivers the names in order.

* Time: **O(n log n)** — sorting names and times.
* Space: **O(n)** — the groups.
''',
tc="nlogn", sc="n",
java=r'''
public class KeyCardAlert {

    public List<String> alertNames(String[] keyName, String[] keyTime) {
        TreeMap<String, List<Integer>> uses = new TreeMap<>();
        for (int i = 0; i < keyName.length; i++) {
            String t = keyTime[i];
            int minute = 60 * Integer.parseInt(t.substring(0, 2)) + Integer.parseInt(t.substring(3));
            uses.computeIfAbsent(keyName[i], k -> new ArrayList<>()).add(minute);
        }
        List<String> out = new ArrayList<>();
        uses.forEach((name, times) -> {
            Collections.sort(times);
            for (int i = 2; i < times.size(); i++) {
                if (times.get(i) - times.get(i - 2) > 60) continue;
                out.add(name);
                break;
            }
        });
        return out;
    }
}
''',
test=r'''
class KeyCardAlertTest {

    private final KeyCardAlert solution = new KeyCardAlert();

    @Test
    void examples() {
        assertEquals(List.of("daniel"), solution.alertNames(new String[]{"daniel","daniel","daniel","luis","luis","luis","luis"}, new String[]{"10:00","10:40","11:00","09:00","11:00","13:00","15:00"}));
        assertEquals(List.of("bob"), solution.alertNames(new String[]{"alice","alice","alice","bob","bob","bob","bob"}, new String[]{"12:01","12:00","18:00","21:00","21:20","21:30","23:00"}));
        assertEquals(List.of(), solution.alertNames(new String[]{"john","john","john"}, new String[]{"23:58","23:59","00:01"}));
        assertEquals(List.of("a","b"), solution.alertNames(new String[]{"b","b","b","a","a","a"}, new String[]{"01:00","01:10","01:20","05:00","05:01","06:00"}));
    }
}
''',
trace=r'''
function run(N, T) {
  const g = {}; A.step('Group the uses by name.', A.arr('uses', N.map((n, i) => `${n} ${T[i]}`), { noIdx: true })); N.forEach((n, i) => (g[n] ||= []).push(T[i])); const o = [], M = t => +t.slice(0, 2) * 60 + +t.slice(3); for (const n of Object.keys(g).sort()) { const t = g[n].sort(); A.step(`${n}: sort the times.`, A.arr(n, t)); let f = false; for (let i = 2; i < t.length && !f; i++) { const d = M(t[i]) - M(t[i - 2]); f = d <= 60; A.step(`${t[i - 2]} to ${t[i]}: ${d} minutes${f ? '. Alert!' : ', too long'}.`, A.arr(n, t, { range: [i - 2, i], hl: { [i - 2]: f ? 'bad' : 'cur', [i - 1]: f ? 'bad' : 'cur', [i]: f ? 'bad' : 'cur' } })); } if (f) o.push(n); } A.step(`Alerts: ${o.join(', ') || 'none'}.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('One alert', '7 uses', () => run(['alice', 'alice', 'alice', 'bob', 'bob', 'bob', 'bob'], ['12:01', '12:00', '18:00', '21:00', '21:20', '21:30', '23:00']));
A.scenario('Exactly one hour', '7 uses', () => run(['daniel', 'daniel', 'daniel', 'luis', 'luis', 'luis', 'luis'], ['10:00', '10:40', '11:00', '09:00', '11:00', '13:00', '15:00']));
'''),

P(num=2034, slug="stock-price-fluctuation", title="Stock Price Fluctuation", diff="Medium", topic="Design", cls="StockPrice",
idea="Remove the old price of a corrected record from a sorted multiset.",
vname="Sorted map of prices with counters",
variants=[dict(
name="Two heaps with lazy removal",
idea="Leave outdated records in the heaps and skip them when they reach the top.",
approach=r'''
**Check on reading.** Every update adds the record to a max-heap and a min-heap. When reading, remove records from the top whose price is no longer the one in the map.

* Time: **O(log n)** — amortized; each record is removed at most once per heap.
* Space: **O(u)** — all `u` updates stay in the heaps until they surface.
''',
tc="logn", sc="n",
java=r'''
public class StockPrice {

    private final MyHashMap<Integer, Integer> priceAt = new MyHashMap<>();
    private final PriorityQueue<int[]> highest = new PriorityQueue<>((a, b) -> Integer.compare(b[1], a[1]));
    private final PriorityQueue<int[]> lowest = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
    private int latest;

    public StockPrice() {
    }

    public void update(int timestamp, int price) {
        priceAt.put(timestamp, price);
        int[] record = {timestamp, price};
        highest.add(record);
        lowest.add(record);
        latest = Math.max(latest, timestamp);
    }

    public int current() {
        return priceAt.get(latest);
    }

    public int maximum() {
        return top(highest);
    }

    public int minimum() {
        return top(lowest);
    }

    private int top(PriorityQueue<int[]> heap) {
        while (priceAt.get(heap.peek()[0]) != heap.peek()[1]) heap.poll();
        return heap.peek()[1];
    }
}
''',
trace=r'''
function run(O) {
  const P = {}, H = [], L = []; let l = 0; const V = () => [A.map('price at time', P), A.arr('max-heap (price at time)', H.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } }), A.arr('min-heap (price at time)', L.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } })]; A.step('No records yet.', V()); for (const [o, t, p] of O) { if (o === 'u') { P[t] = p; l = Math.max(l, t); H.push([t, p]); H.sort((a, b) => b[1] - a[1]); L.push([t, p]); L.sort((a, b) => a[1] - b[1]); A.step(`update(${t}, ${p}): add to both heaps.`, V()); } else if (o === 'current') A.step(`current() → ${P[l]}.`, V(), A.text('Result', P[l], 'ok')); else { const h = o === 'maximum' ? H : L, d = []; while (P[h[0][0]] !== h[0][1]) d.push(h.shift()); A.step(`${o}(): ${d.length ? `remove outdated ${d.map(x => `${x[1]} at ${x[0]}`).join(', ')}. ` : ''}Top is ${h[0][1]}.`, V(), A.text('Result', h[0][1], 'ok')); } }
}
A.scenario('The maximum is corrected', '8 calls', () => run([['u', 1, 10], ['u', 2, 5], ['current'], ['maximum'], ['u', 1, 3], ['maximum'], ['u', 4, 2], ['minimum']]));
''',
)],
spec=r'''
Records `(timestamp, price)` arrive in any order; a later record for the same timestamp corrects the earlier one. Support `update`, `current()` (price at the latest timestamp), `maximum()` and `minimum()`.

**Example**
```
update(1,10), update(2,5), current() → 5, maximum() → 10
update(1,3), maximum() → 5, update(4,2), minimum() → 2
```

**Constraints**
* up to `10^5` calls
''',
approach=r'''
**Two structures.** A hash map gives the price for a timestamp. A `TreeMap` counts how many timestamps have each price: a correction lowers the count of the old price and raises that of the new one. The first and last keys are the extremes.

* Time: **O(log n)** — per `update`, `maximum` and `minimum`; `current` takes O(1).
* Space: **O(n)** — one entry per timestamp.
''',
tc="logn", sc="n",
java=r'''
public class StockPrice {

    private final MyHashMap<Integer, Integer> priceAt = new MyHashMap<>();
    private final TreeMap<Integer, Integer> prices = new TreeMap<>();
    private int latest;

    public StockPrice() {
    }

    public void update(int timestamp, int price) {
        Integer old = priceAt.get(timestamp);
        if (old != null) prices.computeIfPresent(old, (k, n) -> n == 1 ? null : n - 1);
        priceAt.put(timestamp, price);
        prices.merge(price, 1, Integer::sum);
        latest = Math.max(latest, timestamp);
    }

    public int current() {
        return priceAt.get(latest);
    }

    public int maximum() {
        return prices.lastKey();
    }

    public int minimum() {
        return prices.firstKey();
    }
}
''',
test=r'''
class StockPriceTest {

    @Test
    void examples() {
        StockPrice s = new StockPrice();
        s.update(1, 10);
        s.update(2, 5);
        assertEquals(5, s.current());
        assertEquals(10, s.maximum());
        s.update(1, 3);
        assertEquals(5, s.maximum());
        s.update(4, 2);
        assertEquals(2, s.minimum());
        s.update(4, 5);
        s.update(2, 4);
        assertEquals(5, s.current());
        assertEquals(5, s.maximum());
        assertEquals(3, s.minimum());
    }
}
''',
trace=r'''
function run(O) {
  const P = {}; let l = 0; const C = () => { const c = {}; Object.values(P).forEach(p => (c[p] = (c[p] || 0) + 1)); return c; }; A.step('No records yet.', A.map('price at time', P)); for (const [o, t, p] of O) { if (o === 'u') { const old = P[t]; P[t] = p; l = Math.max(l, t); A.step(old === undefined ? `update(${t}, ${p}): a new record.` : `update(${t}, ${p}): correct the price ${old}.`, A.map('price at time', P, { hl: t }), A.map('sorted prices with counts', C(), { hl: p })); } else { const k = Object.keys(C()).map(Number), r = o === 'current' ? P[l] : o === 'maximum' ? k.at(-1) : k[0]; A.step(`${o}() → ${r}.`, A.map('price at time', P, { hl: o === 'current' ? l : undefined }), A.map('sorted prices with counts', C(), { hl: o === 'current' ? undefined : r }), A.text('Result', r, 'ok')); } }
}
A.scenario('The maximum is corrected', '8 calls', () => run([['u', 1, 10], ['u', 2, 5], ['current'], ['maximum'], ['u', 1, 3], ['maximum'], ['u', 4, 2], ['minimum']]));
A.scenario('Late record', '6 calls', () => run([['u', 5, 7], ['u', 3, 9], ['current'], ['maximum'], ['u', 5, 9], ['minimum']]));
'''),

P(num=719, slug="find-k-th-smallest-pair-distance", title="Find K-th Smallest Pair Distance", diff="Hard", topic="Binary Search", cls="KthSmallestPairDistance",
idea="For a limit, a sliding window counts the pairs that are at most this far apart.",
vname="Search the distance, count pairs",
variants=[dict(
name="Count every distance",
idea="Use one counter per possible distance.",
approach=r'''
**Buckets.** Compute all distances and count them; then add up the counters until `k` is reached. Sorting the distances is not necessary, but all pairs have to be formed.

* Time: **O(n² + V)** — all pairs, then the counters.
* Space: **O(V)** — `V` is the range of values.
''',
tc="n2", sc="n",
java=r'''
public class KthSmallestPairDistance {

    public int smallestDistancePair(int[] nums, int k) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1];
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < i; j++) count[Math.abs(nums[i] - nums[j])]++;
        int distance = 0;
        while (k > count[distance]) k -= count[distance++];
        return distance;
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, c = new Array(Math.max(...a) - Math.min(...a) + 1).fill(0); A.step('Count all distances.', A.arr('nums', a), A.arr('count by distance', c)); for (let i = 1; i < n; i++) { const d = a.slice(0, i).map(x => Math.abs(x - a[i])); d.forEach(x => c[x]++); A.step(`${a[i]} with all before it: ${d.join(', ')}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('count by distance', c, { hl: Object.fromEntries(d.map(x => [x, 'ok'])) })); } let s = 0, d = 0; while (s + c[d] < k) s += c[d++]; A.step(`${s} pairs are closer than ${d}; with distance ${d} there are ${s + c[d]}, so number ${k} is among them.`, A.arr('count by distance', c, { hl: { [d]: 'ok' } })); A.step(`The distance is ${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Five numbers', 'k = 4', () => run([9, 1, 4, 12, 6], 4));
''',
)],
spec=r'''
The distance of a pair is `|nums[i] - nums[j]|`. Return the `k`-th smallest distance among all pairs `i < j`.

**Example**
```
[1,3,1], k = 1 → 0
[1,1,1], k = 2 → 0
[1,6,1], k = 3 → 5
```

**Constraints**
* `2 <= n <= 10^4`, values up to `10^6`
''',
approach=r'''
**Binary search on the answer.** Sort. For a limit and each right end, move the left end until the distance fits; all elements in between form valid pairs with the right end. The answer is the smallest limit with at least `k` pairs.

* Time: **O(n log n + n log V)** — `V` is the range of values.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class KthSmallestPairDistance {

    public int smallestDistancePair(int[] nums, int k) {
        Arrays.sort(nums);
        int lo = 0, hi = nums[nums.length - 1] - nums[0];
        while (lo < hi) {
            int limit = (lo + hi) >>> 1, pairs = 0;
            for (int l = 0, r = 1; r < nums.length; r++) {
                while (nums[r] - nums[l] > limit) l++;
                pairs += r - l;
            }
            if (pairs >= k) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
}
''',
test=r'''
class KthSmallestPairDistanceTest {

    private final KthSmallestPairDistance solution = new KthSmallestPairDistance();

    @Test
    void examples() {
        assertEquals(0, solution.smallestDistancePair(new int[]{1, 3, 1}, 1));
        assertEquals(0, solution.smallestDistancePair(new int[]{1, 1, 1}, 2));
        assertEquals(5, solution.smallestDistancePair(new int[]{1, 6, 1}, 3));
        assertEquals(3, solution.smallestDistancePair(new int[]{9, 1, 4, 12, 6}, 4));
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let l = 0, h = a.at(-1) - a[0]; A.step('Sort the numbers.', A.arr('nums', a), A.vars({ k, low: l, high: h })); while (l < h) { const m = (l + h) >> 1, c = [0]; let q = 0, s = 0; for (let r = 1; r < a.length; r++) { while (a[r] - a[q] > m) q++; c[r] = r - q; s += r - q; } A.step(`Distance at most ${m}: ${s} pair${s === 1 ? '' : 's'}. ${s >= k ? 'Enough: try smaller.' : `Fewer than ${k}: go larger.`}`, A.arr('nums', a), A.arr('partners to the left', c, { hl: Object.fromEntries(c.map((x, i) => [i, x ? 'ok' : ''])) }), A.vars({ low: l, high: h })); if (s >= k) h = m; else l = m + 1; } A.step(`The distance is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Five numbers', 'k = 4', () => run([9, 1, 4, 12, 6], 4));
A.scenario('Largest distance', 'k = 3', () => run([1, 6, 1], 3));
'''),

P(num=1345, slug="jump-game-iv", title="Jump Game IV", diff="Hard", topic="Graph BFS", cls="JumpToEqualValues",
idea="When one index of a value is reached, all others are one step away; afterwards the group can be deleted.",
vname="BFS that uses each value once",
variants=[dict(
name="Scan for equal values each time",
idea="Look through the whole array for every index taken from the queue.",
approach=r'''
**Without preparation.** The same search, but the equal values are looked for again and again. With many equal numbers this becomes slow.

* Time: **O(n²)** — a scan per index.
* Space: **O(n)** — steps and queue.
''',
tc="n2", sc="n",
java=r'''
public class JumpToEqualValues {

    public int minJumps(int[] arr) {
        int n = arr.length;
        int[] steps = new int[n];
        Arrays.fill(steps, -1);
        steps[0] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        while (steps[n - 1] < 0) {
            int i = queue.poll();
            for (int j = 0; j < n; j++) {
                if (steps[j] >= 0 || arr[j] != arr[i] && Math.abs(i - j) != 1) continue;
                steps[j] = steps[i] + 1;
                queue.add(j);
            }
        }
        return steps[n - 1];
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, D = a.map(() => ''); D[0] = 0; const Q = [0]; A.step('Start at index 0.', A.arr('arr', a), A.arr('steps', D)); while (D[n - 1] === '') { const i = Q.shift(), N = []; a.forEach((x, j) => { if (D[j] === '' && (x === a[i] || Math.abs(i - j) === 1)) { D[j] = D[i] + 1; Q.push(j); N.push(j); } }); A.step(`From index ${i} (value ${a[i]}): ${N.length ? `reach ${N.join(', ')}` : 'nothing new'}.`, A.arr('arr', a, { hl: { ...Object.fromEntries(N.map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('steps', D), A.arr('queue', Q, { noIdx: true })); } A.step(`${D[n - 1]} steps.`, A.text('Result', D[n - 1], 'ok'));
}
A.scenario('Large group on the way', '[1,2,7,7,7,2,3]', () => run([1, 2, 7, 7, 7, 2, 3]));
''',
)],
spec=r'''
From index `i` you may go to `i + 1`, `i - 1`, or any `j` with `arr[j] == arr[i]`. Return the smallest number of steps from the first to the last index.

**Example**
```
[100,-23,-23,404,100,23,23,23,3,404] → 3
[7]                                  → 0
[7,6,9,6,9,6,9,7]                    → 1
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`
''',
approach=r'''
**Clear used groups.** Equal values form a complete graph with up to n² edges. But a breadth-first search needs them only once: the first index of the group adds all the others, and then the group is removed from the map.

* Time: **O(n)** — each index is queued once, each group used once.
* Space: **O(n)** — groups, marks and queue.
''',
tc="n", sc="n",
java=r'''
public class JumpToEqualValues {

    public int minJumps(int[] arr) {
        int n = arr.length;
        MyHashMap<Integer, List<Integer>> places = new MyHashMap<>();
        for (int i = 0; i < n; i++) places.computeIfAbsent(arr[i], k -> new ArrayList<>()).add(i);
        boolean[] seen = new boolean[n];
        seen[0] = true;
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        for (int steps = 0; ; steps++) {
            for (int left = queue.size(); left > 0; left--) {
                int i = queue.poll();
                if (i == n - 1) return steps;
                List<Integer> next = places.getOrDefault(arr[i], new ArrayList<>());
                places.remove(arr[i]);
                next.add(i + 1);
                if (i > 0) next.add(i - 1);
                for (int j : next) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    queue.add(j);
                }
            }
        }
    }
}
''',
test=r'''
class JumpToEqualValuesTest {

    private final JumpToEqualValues solution = new JumpToEqualValues();

    @Test
    void examples() {
        assertEquals(3, solution.minJumps(new int[]{100, -23, -23, 404, 100, 23, 23, 23, 3, 404}));
        assertEquals(0, solution.minJumps(new int[]{7}));
        assertEquals(1, solution.minJumps(new int[]{7, 6, 9, 6, 9, 6, 9, 7}));
        assertEquals(2, solution.minJumps(new int[]{6, 1, 9}));
        assertEquals(3, solution.minJumps(new int[]{11, 22, 7, 7, 7, 7, 7, 7, 7, 22, 13}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, D = a.map(() => ''), G = new Set(a); D[0] = 0; let L = [0]; A.step('Start at index 0.', A.arr('arr', a, { hl: { 0: 'cur' } }), A.arr('steps', D)); for (let s = 1; L.length; s++) { const N = [], u = []; for (const i of L) { const x = [i + 1, i - 1]; if (G.has(a[i])) { G.delete(a[i]); const e = a.map((v, j) => j).filter(j => a[j] === a[i]); if (e.length > 1) u.push(a[i]); x.push(...e); } for (const j of x) if (j >= 0 && j < n && D[j] === '') { D[j] = s; N.push(j); } } A.step(`Step ${s}: reach ${N.length ? `ind${N.length > 1 ? 'ices' : 'ex'} ${N.join(', ')}` : 'nothing new'}.${u.length ? ` The group${u.length > 1 ? 's' : ''} of ${u.join(', ')} ${u.length > 1 ? 'are' : 'is'} used up.` : ''}`, A.arr('arr', a, { hl: { ...Object.fromEntries(L.map(i => [i, 'sel'])), ...Object.fromEntries(N.map(i => [i, i === n - 1 ? 'ok' : 'cur'])) } }), A.arr('steps', D)); if (N.includes(n - 1)) { A.step(`${s} steps.`, A.text('Result', s, 'ok')); return; } L = N; }
}
A.scenario('Jump back once', '10 numbers', () => run([100, -23, -23, 404, 100, 23, 23, 23, 3, 404]));
A.scenario('Large group on the way', '[1,2,7,7,7,2,3]', () => run([1, 2, 7, 7, 7, 2, 3]));
'''),

P(num=718, slug="maximum-length-of-repeated-subarray", title="Maximum Length of Repeated Subarray", diff="Medium", topic="Multidimensional DP", cls="LongestRepeatedSubarray",
idea="If a common subarray of length L exists, shorter ones exist too, so the length can be searched.",
vname="Binary search with rolling hash",
variants=[dict(
name="DP over end positions",
idea="The common ending at two positions is one longer than the one before both.",
approach=r'''
**Common suffixes.** `length[j]` is the length of the longest common part that ends at `nums1[i]` and `nums2[j]`: 0 if they differ, otherwise one more than for `i - 1` and `j - 1`. Going through `j` from the right allows a single row.

* Time: **O(m · n)** — all pairs of positions.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class LongestRepeatedSubarray {

    public int findLength(int[] nums1, int[] nums2) {
        int[] length = new int[nums2.length + 1]; // length[j + 1] belongs to nums2[j]
        int best = 0;
        for (int x : nums1) {
            for (int j = nums2.length - 1; j >= 0; j--) {
                length[j + 1] = x == nums2[j] ? length[j] + 1 : 0;
                best = Math.max(best, length[j + 1]);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a, b) {
  const G = a.map(() => b.map(() => '')); let m = 0; A.step('Row: element of nums1. Column: element of nums2.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const h = {}; b.forEach((y, j) => { G[i][j] = x === y ? 1 + (i && j ? G[i - 1][j - 1] : 0) : 0; if (G[i][j]) h[`${i},${j}`] = 'ok'; m = Math.max(m, G[i][j]); }); A.step(`nums1[${i}] = ${x}: each match extends the value on the upper left diagonal.`, A.arr('nums2', b), A.grid('common length ending here', G, { hl: h }), A.vars({ best: m })); }); A.step(`Largest length: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three in common', '5 and 5 numbers', () => run([1, 2, 3, 2, 1], [3, 2, 1, 4, 7]));
''',
)],
spec=r'''
Return the largest length of a subarray that occurs in both `nums1` and `nums2`.

**Example**
```
[1,2,3,2,1], [3,2,1,4,7] → 3   ([3,2,1])
[0,0,0,0,0], [0,0,0,0,0] → 5
```

**Constraints**
* `1 <= lengths <= 1000`, `0 <= values <= 100`
''',
approach=r'''
**Search the length.** For a length, compute a hash for every window of the first array; moving the window by one updates the hash in constant time. Look up the window hashes of the second array. Equal hashes are confirmed by comparing the elements.

* Time: **O((m + n) log min(m, n))** — expected; one pass over both arrays per tested length.
* Space: **O(m)** — the hashes of the first array.
''',
tc="nlogn", sc="n",
java=r'''
public class LongestRepeatedSubarray {

    private static final long MOD = (1L << 31) - 1, BASE = 1_000_003;

    public int findLength(int[] nums1, int[] nums2) {
        int lo = 0, hi = Math.min(nums1.length, nums2.length);
        while (lo < hi) {
            int length = (lo + hi + 1) >>> 1;
            if (common(nums1, nums2, length)) lo = length;
            else hi = length - 1;
        }
        return lo;
    }

    private boolean common(int[] a, int[] b, int length) {
        long[] ha = hashes(a, length), hb = hashes(b, length);
        MyHashMap<Long, Integer> start = new MyHashMap<>();
        for (int i = 0; i < ha.length; i++) start.putIfAbsent(ha[i], i);
        for (int j = 0; j < hb.length; j++) {
            Integer i = start.get(hb[j]);
            if (i != null && Arrays.equals(a, i, i + length, b, j, j + length)) return true;
        }
        return false;
    }

    private long[] hashes(int[] a, int length) {
        long[] out = new long[a.length - length + 1];
        long hash = 0, top = 1;
        for (int i = 1; i < length; i++) top = top * BASE % MOD;
        for (int i = 0; i < a.length; i++) {
            if (i >= length) hash = (hash + MOD - (a[i - length] + 1) * top % MOD) % MOD;
            hash = (hash * BASE + a[i] + 1) % MOD;
            if (i >= length - 1) out[i - length + 1] = hash;
        }
        return out;
    }
}
''',
test=r'''
class LongestRepeatedSubarrayTest {

    private final LongestRepeatedSubarray solution = new LongestRepeatedSubarray();

    @Test
    void examples() {
        assertEquals(3, solution.findLength(new int[]{1, 2, 3, 2, 1}, new int[]{3, 2, 1, 4, 7}));
        assertEquals(5, solution.findLength(new int[]{0, 0, 0, 0, 0}, new int[]{0, 0, 0, 0, 0}));
        assertEquals(0, solution.findLength(new int[]{1}, new int[]{2}));
        assertEquals(2, solution.findLength(new int[]{0, 1, 1, 1, 1}, new int[]{1, 0, 1, 0, 1}));
    }
}
''',
trace=r'''
function run(a, b) {
  let l = 0, h = Math.min(a.length, b.length); const W = (x, k) => x.slice(0, x.length - k + 1).map((_, i) => x.slice(i, i + k).join('')); A.step('Search the largest common length.', A.arr('nums1', a), A.arr('nums2', b), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h + 1) >> 1, p = W(a, m), q = W(b, m), j = q.findIndex(x => p.includes(x)), i = j < 0 ? -1 : p.indexOf(q[j]); A.step(`Length ${m}: ${j < 0 ? 'no common window. Go shorter.' : `window ${q[j]} is in both. Try longer.`}`, A.arr('windows of nums1 (hashed)', p, { noIdx: true, hl: i < 0 ? {} : { [i]: 'ok' } }), A.arr('windows of nums2', q, { noIdx: true, hl: j < 0 ? Object.fromEntries(q.map((_, k) => [k, 'bad'])) : { [j]: 'ok' } }), A.vars({ low: l, high: h })); if (j < 0) h = m - 1; else l = m; } A.step(`Largest length: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Three in common', '5 and 5 numbers', () => run([1, 2, 3, 2, 1], [3, 2, 1, 4, 7]));
A.scenario('Longer arrays', '9 and 8 numbers', () => run([4, 1, 5, 9, 2, 6, 5, 3, 5], [1, 5, 9, 2, 7, 6, 5, 3]));
'''),

P(num=2239, slug="find-closest-number-to-zero", title="Find Closest Number to Zero", diff="Easy", topic="Array", cls="ClosestToZero",
idea="Compare the absolute values, and for a tie the numbers themselves.",
vname="One pass with two criteria",
variants=[dict(
name="Sort by distance",
idea="Put the numbers in the wanted order and take the first.",
approach=r'''
**Comparator.** Sort by absolute value, then by the number in falling order. More work than necessary, but the rule is written down directly.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the boxed numbers.
''',
tc="nlogn", sc="n",
java=r'''
public class ClosestToZero {

    public int findClosestNumber(int[] nums) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        list.sort((a, b) -> Math.abs(a) != Math.abs(b) ? Integer.compare(Math.abs(a), Math.abs(b)) : Integer.compare(b, a));
        return list.getFirst();
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice(); A.step('Sort by insertion: closer numbers first, larger ones first in a tie.', A.arr('nums', a)); const c = (x, y) => Math.abs(x) - Math.abs(y) || y - x; for (let i = 1; i < s.length; i++) { let j = i; const x = s[i]; while (j && c(x, s[j - 1]) < 0) { s[j] = s[j - 1]; j--; } s[j] = x; A.step(`Insert ${x} at place ${j}.`, A.arr('sorted part', s, { range: [0, i], hl: { [j]: 'cur' } })); } A.step(`The first one is ${s[0]}.`, A.arr('sorted', s, { hl: { 0: 'ok' } })); A.step(`Closest: ${s[0]}.`, A.text('Result', s[0], 'ok'));
}
A.scenario('Several signs', '[4,-4,8,-2,1]', () => run([4, -4, 8, -2, 1]));
''',
)],
spec=r'''
Return the number closest to 0; if two are equally close, return the larger one.

**Example**
```
[-4,-2,1,4,8] → 1
[2,-1,1]      → 1
```

**Constraints**
* `1 <= n <= 1000`
''',
approach=r'''
**Keep the best.** A number replaces the best one if its absolute value is smaller, or equal and the number is larger.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ClosestToZero {

    public int findClosestNumber(int[] nums) {
        int best = nums[0];
        for (int x : nums) {
            int a = Math.abs(x), b = Math.abs(best);
            if (a < b || a == b && x > best) best = x;
        }
        return best;
    }
}
''',
test=r'''
class ClosestToZeroTest {

    private final ClosestToZero solution = new ClosestToZero();

    @Test
    void examples() {
        assertEquals(1, solution.findClosestNumber(new int[]{-4, -2, 1, 4, 8}));
        assertEquals(1, solution.findClosestNumber(new int[]{2, -1, 1}));
        assertEquals(-3, solution.findClosestNumber(new int[]{-3, 5, -7}));
    }
}
''',
trace=r'''
function run(a) {
  let b = a[0]; A.step(`Start with ${b}.`, A.arr('nums', a, { hl: { 0: 'ok' } }), A.vars({ best: b })); a.forEach((x, i) => { if (!i) return; const p = Math.abs(x), q = Math.abs(b), w = p < q || (p === q && x > b), t = p === q ? `equally close${w ? ', but larger' : ', not larger'}` : p < q ? 'closer' : 'further away'; const o = b; if (w) b = x; A.step(`${x} is ${t} compared with ${o}.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'bad' } }), A.vars({ best: b })); }); A.step(`Closest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Several signs', '[-4,-2,1,4,8]', () => run([-4, -2, 1, 4, 8]));
A.scenario('A tie', '[2,-1,1]', () => run([2, -1, 1]));
'''),

P(num=1014, slug="best-sightseeing-pair", title="Best Sightseeing Pair", diff="Medium", topic="1D DP", cls="BestSightseeingPair",
idea="Split the score into a left part values[i] + i and a right part values[j] - j.",
vname="Keep the best left spot",
variants=[dict(
name="Score all pairs",
idea="Compute the score for every pair.",
approach=r'''
**Brute force.** Two loops over all `i < j`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BestSightseeingPair {

    public int maxScoreSightseeingPair(int[] values) {
        int best = 0;
        for (int i = 0; i < values.length; i++)
            for (int j = i + 1; j < values.length; j++) best = Math.max(best, values[i] + values[j] + i - j);
        return best;
    }
}
''',
trace=r'''
function run(v) {
  let b = 0; A.step('Try all pairs.', A.arr('values', v)); for (let i = 0; i + 1 < v.length; i++) { const s = v.map((x, j) => (j > i ? v[i] + x + i - j : '')), m = Math.max(...s.slice(i + 1)); b = Math.max(b, m); A.step(`With ${v[i]} on the left, the best score is ${m}.`, A.arr('values', v, { hl: { [i]: 'cur' } }), A.arr('score with the right spot', s, { hl: { [s.indexOf(m)]: 'ok' } }), A.vars({ best: b })); } A.step(`Best score: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('The first spot is best', '[8,1,5,2,6]', () => run([8, 1, 5, 2, 6]));
''',
)],
spec=r'''
The score of `i < j` is `values[i] + values[j] + i - j`. Return the largest score.

**Example**
```
[8,1,5,2,6] → 11   (8 + 5 + 0 - 2)
[1,2]       → 2
```

**Constraints**
* `2 <= values.length <= 5 * 10^4`
''',
approach=r'''
**One pass.** For every `j`, the best partner is the one with the largest `values[i] + i` before it. Keep this maximum while going through the array.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BestSightseeingPair {

    public int maxScoreSightseeingPair(int[] values) {
        int left = values[0], best = 0;
        for (int j = 1; j < values.length; j++) {
            best = Math.max(best, left + values[j] - j);
            left = Math.max(left, values[j] + j);
        }
        return best;
    }
}
''',
test=r'''
class BestSightseeingPairTest {

    private final BestSightseeingPair solution = new BestSightseeingPair();

    @Test
    void examples() {
        assertEquals(11, solution.maxScoreSightseeingPair(new int[]{8, 1, 5, 2, 6}));
        assertEquals(2, solution.maxScoreSightseeingPair(new int[]{1, 2}));
        assertEquals(13, solution.maxScoreSightseeingPair(new int[]{1, 3, 5, 9, 5}));
    }
}
''',
trace=r'''
function run(v) {
  let l = v[0], p = 0, b = 0; A.step('Left part: value plus index.', A.arr('values', v), A.vars({ 'best left': l })); for (let j = 1; j < v.length; j++) { const s = l + v[j] - j, w = s > b, q = p; b = Math.max(b, s); const n = v[j] + j > l; if (n) { l = v[j] + j; p = j; } A.step(`Spot ${j}: ${s - v[j] + j} + (${v[j]} − ${j}) = ${s}${w ? ', best so far' : ''}.${n ? ` ${v[j]} + ${j} = ${l} is the new best left part.` : ''}`, A.arr('values', v, { hl: { [q]: 'sel', [j]: w ? 'ok' : 'cur' } }), A.vars({ 'best left': l, best: b })); } A.step(`Best score: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('The first spot is best', '[8,1,5,2,6]', () => run([8, 1, 5, 2, 6]));
A.scenario('The left spot changes', '[1,3,5,9,5]', () => run([1, 3, 5, 9, 5]));
'''),

P(num=961, slug="n-repeated-element-in-size-2n-array", title="N-Repeated Element in Size 2N Array", diff="Easy", topic="Arrays & Hashing", cls="RepeatedNTimes",
idea="The element fills half of the array, so two copies must be close together.",
vname="Two equal elements within four places",
variants=[dict(
name="Hash set",
idea="The first value seen twice is the answer.",
approach=r'''
**Remember values.** All other values occur once, so any repetition is enough.

* Time: **O(n)** — expected.
* Space: **O(n)** — the set.
''',
tc="n", sc="n",
java=r'''
public class RepeatedNTimes {

    public int repeatedNTimes(int[] nums) {
        MyHashSet<Integer> seen = new MyHashSet<>();
        for (int x : nums) {
            if (seen.contains(x)) return x;
            seen.add(x);
        }
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  const s = new Set(); A.step('Remember every value.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const f = s.has(a[i]); A.step(f ? `${a[i]} is already in the set.` : `${a[i]} is new.`, A.arr('nums', a, { hl: { [i]: f ? 'ok' : 'cur' } }), A.hashTable('seen', s.add(a[i]), { hl: a[i] })); if (f) { A.step(`Element ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } }
}
A.scenario('Far apart', '[9,5,6,9]', () => run([9, 5, 6, 9]));
''',
)],
spec=r'''
`nums` has `2n` elements and `n + 1` different values; one value occurs `n` times. Return it.

**Example**
```
[1,2,3,3]         → 3
[2,1,2,5,3,2]     → 2
[5,1,5,2,5,3,5,4] → 5
```

**Constraints**
* `2 <= n <= 5000`
''',
approach=r'''
**Pigeonhole.** If all copies were at least four places apart, `n` copies would need `4(n - 1) + 1` places, which is more than `2n` for `n >= 2`. So somewhere two copies have a distance of at most three; all other values occur only once. Compare each element with the three before it.

* Time: **O(n)** — three comparisons per element.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RepeatedNTimes {

    public int repeatedNTimes(int[] nums) {
        for (int i = 1; ; i++)
            for (int j = Math.max(0, i - 3); j < i; j++) if (nums[i] == nums[j]) return nums[i];
    }
}
''',
test=r'''
class RepeatedNTimesTest {

    private final RepeatedNTimes solution = new RepeatedNTimes();

    @Test
    void examples() {
        assertEquals(3, solution.repeatedNTimes(new int[]{1, 2, 3, 3}));
        assertEquals(2, solution.repeatedNTimes(new int[]{2, 1, 2, 5, 3, 2}));
        assertEquals(5, solution.repeatedNTimes(new int[]{5, 1, 5, 2, 5, 3, 5, 4}));
        assertEquals(9, solution.repeatedNTimes(new int[]{9, 5, 6, 9}));
    }
}
''',
trace=r'''
function run(a) {
  A.step('Compare every element with the three before it.', A.arr('nums', a), A.vars({ n: a.length / 2 })); for (let i = 1; ; i++) { const f = Math.max(0, i - 3); let j = f; while (j < i && a[j] !== a[i]) j++; const o = j < i; A.step(o ? `${a[i]} was already at index ${j}.` : `${a[i]} differs from ${a.slice(f, i).join(', ')}.`, A.arr('nums', a, { range: [f, i], hl: { ...Object.fromEntries([...Array(i - f).keys()].map(k => [f + k, 'sel'])), ...(o ? { [j]: 'ok' } : {}), [i]: o ? 'ok' : 'cur' } })); if (o) { A.step('Only the wanted element occurs more than once.', A.arr('nums', a, { hl: Object.fromEntries(a.map((x, k) => [k, x === a[i] ? 'ok' : ''])) })); A.step(`Element ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } }
}
A.scenario('Far apart', '[9,5,6,9]', () => run([9, 5, 6, 9]));
A.scenario('Later in the array', '[1,4,2,6,3,7,3,3]', () => run([1, 4, 2, 6, 3, 7, 3, 3]));
'''),

P(num=2149, slug="rearrange-array-elements-by-sign", title="Rearrange Array Elements by Sign", diff="Medium", topic="Two Pointers", cls="RearrangeBySign",
idea="Positive numbers go to the even places, negative ones to the odd places.",
vname="Two write positions",
variants=[dict(
name="Separate, then merge",
idea="Collect both signs in lists and take from them in turn.",
approach=r'''
**Two lists.** Easy to extend when the numbers of positive and negative values differ: append the rest at the end.

* Time: **O(n)** — two passes.
* Space: **O(n)** — lists and result.
''',
tc="n", sc="n",
java=r'''
public class RearrangeBySign {

    public int[] rearrangeArray(int[] nums) {
        List<Integer> positive = new ArrayList<>(), negative = new ArrayList<>();
        for (int x : nums) (x > 0 ? positive : negative).add(x);
        int[] out = new int[nums.length];
        for (int i = 0; i < positive.size(); i++) {
            out[2 * i] = positive.get(i);
            out[2 * i + 1] = negative.get(i);
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const p = [], n = [], o = []; A.step('Collect the numbers by sign.', A.arr('nums', a)); a.forEach((x, i) => { (x > 0 ? p : n).push(x); A.step(`${x} is ${x > 0 ? 'positive' : 'negative'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('positive', p), A.arr('negative', n)); }); p.forEach((x, i) => { o.push(x, n[i]); A.step(`Take ${x} and ${n[i]}.`, A.arr('positive', p, { hl: { [i]: 'ok' } }), A.arr('negative', n, { hl: { [i]: 'alt' } }), A.arr('result', o)); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Mixed order', '6 numbers', () => run([3, 1, -2, -5, 2, -4]));
''',
)],
spec=r'''
`nums` has equally many positive and negative numbers. Return an array that starts with a positive number and alternates the signs, keeping the order within each sign.

**Example**
```
[3,1,-2,-5,2,-4] → [3,-2,1,-5,2,-4]
[-1,1]           → [1,-1]
```

**Constraints**
* `2 <= nums.length <= 2 * 10^5`
''',
approach=r'''
**Write directly.** One pointer starts at 0, the other at 1; both advance by two. Reading from left to right preserves the order.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class RearrangeBySign {

    public int[] rearrangeArray(int[] nums) {
        int[] out = new int[nums.length];
        int positive = 0, negative = 1;
        for (int x : nums) {
            if (x > 0) {
                out[positive] = x;
                positive += 2;
            } else {
                out[negative] = x;
                negative += 2;
            }
        }
        return out;
    }
}
''',
test=r'''
class RearrangeBySignTest {

    private final RearrangeBySign solution = new RearrangeBySign();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, -2, 1, -5, 2, -4}, solution.rearrangeArray(new int[]{3, 1, -2, -5, 2, -4}));
        assertArrayEquals(new int[]{1, -1}, solution.rearrangeArray(new int[]{-1, 1}));
        assertArrayEquals(new int[]{5, -1, 6, -2}, solution.rearrangeArray(new int[]{-1, -2, 5, 6}));
    }
}
''',
trace=r'''
function run(a) {
  const o = a.map(() => ''); let p = 0, n = 1; A.step('Even places are for positive, odd ones for negative numbers.', A.arr('nums', a), A.arr('result', o)); a.forEach((x, i) => { const k = x > 0 ? p : n; o[k] = x; if (x > 0) p += 2; else n += 2; A.step(`${x} goes to place ${k}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('result', o, { hl: { [k]: x > 0 ? 'ok' : 'alt' } })); }); A.step('The signs alternate.', A.arr('Result', o));
}
A.scenario('Mixed order', '6 numbers', () => run([3, 1, -2, -5, 2, -4]));
A.scenario('Negative numbers first', '4 numbers', () => run([-1, -2, 5, 6]));
'''),

P(num=1488, slug="avoid-flood-in-the-city", title="Avoid Flood in The City", diff="Medium", topic="Greedy", cls="AvoidFlood",
idea="When it rains on a full lake, use the first dry day after its last rain.",
vname="Sorted set of dry days",
variants=[dict(
name="Scan for a dry day",
idea="Search forward from the last rain for an unused dry day.",
approach=r'''
**Without a sorted set.** The answer array marks used dry days. For each repeated lake, walk from its last rain to the first free one.

* Time: **O(n²)** — a scan per rainy day.
* Space: **O(n)** — the full lakes.
''',
tc="n2", sc="n",
java=r'''
public class AvoidFlood {

    public int[] avoidFlood(int[] rains) {
        int[] out = new int[rains.length];
        MyHashMap<Integer, Integer> lastRain = new MyHashMap<>();
        for (int day = 0; day < rains.length; day++) {
            int lake = rains[day];
            if (lake == 0) continue;
            out[day] = -1;
            Integer last = lastRain.put(lake, day);
            if (last == null) continue;
            int dry = last;
            while (dry < day && out[dry] != 0) dry++;
            if (dry == day) return new int[0];
            out[dry] = lake;
        }
        for (int i = 0; i < out.length; i++) if (out[i] == 0) out[i] = 1;
        return out;
    }
}
''',
trace=r'''
function run(r) {
  const o = r.map(() => 0), l = {}; A.step('0 in the answer means: not decided yet.', A.arr('rains', r), A.arr('answer', o)); for (let i = 0; i < r.length; i++) { const x = r[i]; if (!x) { A.step(`Day ${i} is dry.`, A.arr('rains', r, { hl: { [i]: 'alt' } }), A.arr('answer', o)); continue; } o[i] = -1; const p = l[x]; l[x] = i; if (p === undefined) { A.step(`Lake ${x} gets full.`, A.arr('rains', r, { hl: { [i]: 'cur' } }), A.arr('answer', o)); continue; } let k = p; while (k < i && o[k] !== 0) k++; if (k === i) { A.step(`Lake ${x}: no free dry day between ${p} and ${i}.`, A.arr('rains', r, { range: [p, i], hl: { [i]: 'bad' } }), A.arr('answer', o)); A.step('A flood cannot be avoided.', A.text('Result', '[]', 'bad')); return; } o[k] = x; A.step(`Lake ${x}: walk from day ${p} to the first free dry day ${k}.`, A.arr('rains', r, { range: [p, k], hl: { [i]: 'cur' } }), A.arr('answer', o, { hl: { [k]: 'ok' } })); } A.step('No flood. Unused dry days get lake 1.', A.arr('Result', o.map(x => x || 1)));
}
A.scenario('Order of drying', '[1,2,0,0,2,1]', () => run([1, 2, 0, 0, 2, 1]));
''',
)],
spec=r'''
`rains[i] > 0`: it rains on this lake, which becomes full; a full lake must not get rain again. `rains[i] == 0`: choose one lake to dry. Return an array with -1 for rainy days and the chosen lake for dry days, or an empty array if a flood cannot be avoided. Any valid answer is fine.

**Example**
```
[1,2,3,4]     → [-1,-1,-1,-1]
[1,2,0,0,2,1] → [-1,-1,2,1,-1,-1]
[1,2,0,1,2]   → []
```

**Constraints**
* `1 <= rains.length <= 10^5`
''',
approach=r'''
**Decide late.** Keep the unused dry days in a sorted set. When a full lake gets rain again, it must have been dried after its last rain: take the earliest such day. Later days stay available, since they can serve more lakes. If there is none, a flood is certain. Unused dry days get any lake, for example 1.

* Time: **O(n log n)** — operations on the sorted set.
* Space: **O(n)** — full lakes and dry days.
''',
tc="nlogn", sc="n",
java=r'''
public class AvoidFlood {

    public int[] avoidFlood(int[] rains) {
        int[] out = new int[rains.length];
        MyHashMap<Integer, Integer> lastRain = new MyHashMap<>();
        TreeSet<Integer> dryDays = new TreeSet<>();
        for (int day = 0; day < rains.length; day++) {
            int lake = rains[day];
            if (lake == 0) {
                dryDays.add(day);
                out[day] = 1;
                continue;
            }
            out[day] = -1;
            Integer last = lastRain.get(lake);
            if (last != null) {
                Integer dry = dryDays.higher(last);
                if (dry == null) return new int[0];
                out[dry] = lake;
                dryDays.remove(dry);
            }
            lastRain.put(lake, day);
        }
        return out;
    }
}
''',
test=r'''
class AvoidFloodTest {

    private final AvoidFlood solution = new AvoidFlood();

    private void valid(int... rains) {
        int[] out = solution.avoidFlood(rains);
        assertEquals(rains.length, out.length);
        Set<Integer> full = new HashSet<>();
        for (int i = 0; i < rains.length; i++) {
            if (rains[i] > 0) {
                assertEquals(-1, out[i]);
                assertTrue(full.add(rains[i]));
            } else {
                assertTrue(out[i] > 0);
                full.remove(out[i]);
            }
        }
    }

    @Test
    void examples() {
        valid(1, 2, 3, 4);
        valid(1, 2, 0, 0, 2, 1);
        valid(69, 0, 0, 0, 69);
        valid(1, 0, 2, 0, 2, 1);
        assertArrayEquals(new int[]{}, solution.avoidFlood(new int[]{1, 2, 0, 1, 2}));
        assertArrayEquals(new int[]{}, solution.avoidFlood(new int[]{0, 1, 1}));
    }
}
''',
trace=r'''
function run(r) {
  const o = [], l = {}; let d = []; const V = h => [A.arr('rains', r, { hl: h }), A.arr('answer', o), A.map('last rain (full lakes)', l), A.arr('free dry days', d, { noIdx: true })]; A.step('A 0 is a dry day. Decide later which lake it dries.', V({})); for (let i = 0; i < r.length; i++) { const x = r[i]; if (!x) { d.push(i); o[i] = '?'; A.step(`Day ${i} is dry: keep it for later.`, V({ [i]: 'alt' })); continue; } o[i] = -1; if (l[x] === undefined) { l[x] = i; A.step(`Lake ${x} gets full.`, V({ [i]: 'cur' })); continue; } const k = d.find(y => y > l[x]); if (k === undefined) { A.step(`Lake ${x} is full since day ${l[x]}, and there is no free dry day after it.`, V({ [i]: 'bad', [l[x]]: 'sel' })); A.step('A flood cannot be avoided.', A.text('Result', '[]', 'bad')); return; } o[k] = x; d = d.filter(y => y !== k); const p = l[x]; l[x] = i; A.step(`Lake ${x} is full since day ${p}: dry it on day ${k}.`, V({ [i]: 'cur', [p]: 'sel', [k]: 'ok' })); } A.step('No flood. Unused dry days get lake 1.', A.arr('Result', o.map(x => (x === '?' ? 1 : x))));
}
A.scenario('Order of drying', '[1,2,0,0,2,1]', () => run([1, 2, 0, 0, 2, 1]));
A.scenario('Flood', '[1,2,0,1,2]', () => run([1, 2, 0, 1, 2]));
A.scenario('Dry day too early', '[0,1,2,0,2,0,1]', () => run([0, 1, 2, 0, 2, 0, 1]));
'''),

P(num=3071, slug="minimum-operations-to-write-the-letter-y-on-a-grid", title="Minimum Operations to Write the Letter Y on a Grid", diff="Medium", topic="Counting", cls="WriteLetterY",
idea="Count each value on the Y and off it; then compare the nine combinations.",
vname="Count values inside and outside",
variants=[dict(
name="Try all six patterns",
idea="Compare the grid with each possible picture.",
approach=r'''
**Brute force.** There are only six pictures: three values for the Y, two for the rest. Count the differing cells for each of them.

* Time: **O(n²)** — six passes over the grid.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class WriteLetterY {

    public int minimumOperationsToWriteY(int[][] grid) {
        int n = grid.length, best = n * n;
        for (int a = 0; a < 3; a++) {
            for (int b = 0; b < 3; b++) {
                if (a == b) continue;
                int changes = 0;
                for (int r = 0; r < n; r++) {
                    for (int c = 0; c < n; c++) {
                        boolean y = r > n / 2 ? c == n / 2 : c == r || c + r == n - 1;
                        if (grid[r][c] != (y ? a : b)) changes++;
                    }
                }
                best = Math.min(best, changes);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(g) {
  const n = g.length, Y = (r, c) => (r <= n >> 1 ? c === r || c === n - 1 - r : c === n >> 1); let m = n * n; A.step('Compare with every possible picture.', A.grid('grid', g)); for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) { if (a === b) continue; const h = {}; let k = 0; const p = g.map((q, r) => q.map((x, c) => { const w = Y(r, c) ? a : b; if (w !== x) { h[`${r},${c}`] = 'bad'; k++; } else h[`${r},${c}`] = 'ok'; return w; })); m = Math.min(m, k); A.step(`Y of ${a} on ${b}: ${k} cells differ.`, A.grid('grid', g, { hl: h }), A.grid('picture', p), A.vars({ best: m })); } A.step(`${m} changes.`, A.text('Result', m, 'ok'));
}
A.scenario('Small grid', '3 × 3', () => run([[1, 2, 2], [1, 1, 0], [0, 1, 0]]));
''',
)],
spec=r'''
In an `n × n` grid (`n` odd) with values 0, 1, 2, the letter Y consists of the two diagonals from the upper corners to the centre and the vertical line from the centre down. All Y cells must be equal, all other cells must be equal, and both values must differ. Return the smallest number of changed cells.

**Example**
```
[[1,2,2],[1,1,0],[0,1,0]]                                   → 3
[[0,1,0,1,0],[2,1,0,1,2],[2,2,2,0,1],[2,2,2,2,2],[2,1,2,2,2]] → 12
```

**Constraints**
* `3 <= n <= 49`
''',
approach=r'''
**Keep as many as possible.** Cell `(r, c)` belongs to the Y if `r <= n/2` and it lies on a diagonal, or `r > n/2` and `c = n/2`. Count the values in both areas. For a value `a` inside and `b ≠ a` outside, `inside[a] + outside[b]` cells stay as they are.

* Time: **O(n²)** — one pass over the grid.
* Space: **O(1)** — six counters.
''',
tc="n2", sc="1",
java=r'''
public class WriteLetterY {

    public int minimumOperationsToWriteY(int[][] grid) {
        int n = grid.length, keep = 0;
        int[] inside = new int[3], outside = new int[3];
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                boolean y = r <= n / 2 ? c == r || c == n - 1 - r : c == n / 2;
                (y ? inside : outside)[grid[r][c]]++;
            }
        }
        for (int a = 0; a < 3; a++)
            for (int b = 0; b < 3; b++) if (a != b) keep = Math.max(keep, inside[a] + outside[b]);
        return n * n - keep;
    }
}
''',
test=r'''
class WriteLetterYTest {

    private final WriteLetterY solution = new WriteLetterY();

    @Test
    void examples() {
        assertEquals(3, solution.minimumOperationsToWriteY(new int[][]{{1, 2, 2}, {1, 1, 0}, {0, 1, 0}}));
        assertEquals(12, solution.minimumOperationsToWriteY(new int[][]{{0, 1, 0, 1, 0}, {2, 1, 0, 1, 2}, {2, 2, 2, 0, 1}, {2, 2, 2, 2, 2}, {2, 1, 2, 2, 2}}));
        assertEquals(4, solution.minimumOperationsToWriteY(new int[][]{{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}));
    }
}
''',
trace=r'''
function run(g) {
  const n = g.length, Y = (r, c) => (r <= n >> 1 ? c === r || c === n - 1 - r : c === n >> 1), I = [0, 0, 0], O = [0, 0, 0], h = {}; g.forEach((q, r) => q.forEach((_, c) => { if (Y(r, c)) h[`${r},${c}`] = 'sel'; })); A.step('The marked cells form the Y.', A.grid('grid', g, { hl: h })); g.forEach((q, r) => { q.forEach((x, c) => (Y(r, c) ? I : O)[x]++); A.step(`Count row ${r}.`, A.grid('grid', g, { hl: { ...h, ...Object.fromEntries(q.map((_, c) => [`${r},${c}`, Y(r, c) ? 'ok' : 'cur'])) } }), A.arr('on the Y', I), A.arr('elsewhere', O)); }); let k = 0; for (let a = 0; a < 3; a++) { const b = [0, 1, 2].filter(x => x !== a).sort((x, y) => O[y] - O[x])[0], s = I[a] + O[b]; k = Math.max(k, s); A.step(`Y of ${a}: the best other value is ${b}; ${I[a]} + ${O[b]} = ${s} cells can stay.`, A.arr('on the Y', I, { hl: { [a]: 'ok' } }), A.arr('elsewhere', O, { hl: { [b]: 'ok' } }), A.vars({ 'most cells kept': k })); } A.step(`${n * n} − ${k} = ${n * n - k} changes.`, A.text('Result', n * n - k, 'ok'));
}
A.scenario('Small grid', '3 × 3', () => run([[1, 2, 2], [1, 1, 0], [0, 1, 0]]));
A.scenario('Larger grid', '5 × 5', () => run([[0, 1, 0, 1, 0], [2, 1, 0, 1, 2], [2, 2, 2, 0, 1], [2, 2, 2, 2, 2], [2, 1, 2, 2, 2]]));
'''),

P(num=3108, slug="minimum-cost-walk-in-weighted-graph", title="Minimum Cost Walk in Weighted Graph", diff="Hard", topic="Union Find", cls="MinimumCostWalk",
idea="Edges may be repeated, so a walk can use every edge of its component; more ANDs never increase the cost.",
vname="Union with the AND of all weights",
variants=[dict(
name="Search each component",
idea="Label the components with a breadth-first search and compute the AND on the way.",
approach=r'''
**Adjacency lists.** Each search visits one component, looks at all its edges, and stores their AND under the component's number. Queries compare the labels.

* Time: **O(n + e + q)** — every edge is looked at twice.
* Space: **O(n + e)** — the adjacency lists.
''',
tc="n", sc="n",
java=r'''
public class MinimumCostWalk {

    public int[] minimumCost(int n, int[][] edges, int[][] query) {
        List<List<int[]>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(new int[]{e[1], e[2]});
            next.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[] label = new int[n];
        Arrays.fill(label, -1);
        List<Integer> cost = new ArrayList<>();
        for (int start = 0; start < n; start++) {
            if (label[start] >= 0) continue;
            int id = cost.size(), all = -1;
            label[start] = id;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            while (!queue.isEmpty()) {
                for (int[] e : next.get(queue.poll())) {
                    all &= e[1];
                    if (label[e[0]] >= 0) continue;
                    label[e[0]] = id;
                    queue.add(e[0]);
                }
            }
            cost.add(all);
        }
        int[] out = new int[query.length];
        for (int i = 0; i < out.length; i++)
            out[i] = label[query[i][0]] == label[query[i][1]] ? cost.get(label[query[i][0]]) : -1;
        return out;
    }
}
''',
trace=r'''
function run(n, E, Q) {
  const N = [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(140 - 105 * Math.cos(2 * Math.PI * i / n)) })), L = new Array(n).fill(''), C = []; const V = h => A.graph('graph with weights', N, E.map(e => [e[0], e[1], e[2]]), { hl: h }); A.step('Search the graph group by group.', V({}), A.arr('group of each node', L)); for (let s = 0; s < n; s++) { if (L[s] !== '') continue; const g = C.length; let a = -1; L[s] = g; const q = [s]; while (q.length) { const x = q.shift(), w = E.filter(e => e[0] === x || e[1] === x); w.forEach(e => { a &= e[2]; const y = e[0] === x ? e[1] : e[0]; if (L[y] === '') { L[y] = g; q.push(y); } }); A.step(w.length ? `Node ${x}: edges with weights ${w.map(e => e[2]).join(', ')}, AND so far ${a}.` : `Node ${x} has no edges.`, V({ ...Object.fromEntries(L.map((l, i) => [i, l === g ? 'sel' : ''])), [x]: 'cur' }), A.arr('group of each node', L)); } C.push(a); } const o = Q.map(([s, t]) => { const r = L[s] === L[t] ? C[L[s]] : -1; A.step(r < 0 ? `${s} and ${t} are in different groups.` : `${s} and ${t} are both in group ${L[s]}: cost ${r}.`, V({ [s]: r < 0 ? 'bad' : 'ok', [t]: r < 0 ? 'bad' : 'ok' }), A.arr('group of each node', L)); return r; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Detour lowers the cost', '5 nodes', () => run(5, [[0, 1, 7], [1, 3, 7], [1, 2, 1]], [[0, 3], [3, 4]]));
''',
)],
spec=r'''
The cost of a walk is the bitwise AND of all its edge weights; edges and nodes may be repeated. For each query `[s, t]`, return the lowest cost of a walk from `s` to `t`, or -1 if none exists.

**Example**
```
n = 5, edges = [[0,1,7],[1,3,7],[1,2,1]], query = [[0,3],[3,4]] → [1,-1]
n = 3, edges = [[0,2,7],[0,1,15],[1,2,6],[1,2,1]], query = [[1,2]] → [0]
```

**Constraints**
* up to `10^5` nodes, edges and queries; `s != t`
''',
approach=r'''
**One value per component.** Visiting all edges of the component gives the AND of all its weights, and no walk can be below that. Union-find stores this value at the root: joining combines both values and the new weight; an edge within a component only adds its weight.

* Time: **O(n + e + q)** — practically; nearly constant time per operation.
* Space: **O(n)** — parents and values.
''',
tc="n", sc="n",
java=r'''
public class MinimumCostWalk {

    public int[] minimumCost(int n, int[][] edges, int[][] query) {
        int[] parent = new int[n], cost = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        Arrays.fill(cost, -1); // all bits set
        for (int[] e : edges) {
            int a = find(parent, e[0]), b = find(parent, e[1]);
            parent[a] = b;
            cost[b] &= cost[a] & e[2];
        }
        int[] out = new int[query.length];
        for (int i = 0; i < out.length; i++) {
            int a = find(parent, query[i][0]);
            out[i] = a == find(parent, query[i][1]) ? cost[a] : -1;
        }
        return out;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class MinimumCostWalkTest {

    private final MinimumCostWalk solution = new MinimumCostWalk();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, -1}, solution.minimumCost(5, new int[][]{{0, 1, 7}, {1, 3, 7}, {1, 2, 1}}, new int[][]{{0, 3}, {3, 4}}));
        assertArrayEquals(new int[]{0}, solution.minimumCost(3, new int[][]{{0, 2, 7}, {0, 1, 15}, {1, 2, 6}, {1, 2, 1}}, new int[][]{{1, 2}}));
        assertArrayEquals(new int[]{-1}, solution.minimumCost(2, new int[][]{}, new int[][]{{0, 1}}));
        assertArrayEquals(new int[]{6, 4}, solution.minimumCost(4, new int[][]{{0, 1, 6}, {2, 3, 12}, {3, 2, 5}}, new int[][]{{0, 1}, {2, 3}}));
    }
}
''',
trace=r'''
function run(n, E, Q) {
  const N = [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(140 - 105 * Math.cos(2 * Math.PI * i / n)) })), p = [...Array(n).keys()], c = p.map(() => -1), f = x => (p[x] === x ? x : f(p[x])), G = E.map(e => [e[0], e[1], e[2]]); const V = h => A.graph('graph with weights', N, G, { hl: h }), C = () => A.map('AND of each group', Object.fromEntries(p.map((_, i) => i).filter(i => f(i) === i && p.some((_, j) => j !== i && f(j) === i)).map(i => [p.map((_, j) => j).filter(j => f(j) === i).join(', '), `${c[i]} (${c[i].toString(2)})`]))); A.step('A walk may use all edges of its group, as often as needed.', V({})); for (const [a, b, w] of E) { const x = f(a), y = f(b); p[x] = y; c[y] &= c[x] & w; A.step(`Edge ${a}–${b} with weight ${w} (${w.toString(2)}): the group now has the value ${c[y]}.`, V({ [a]: 'cur', [b]: 'cur' }), C()); } const o = Q.map(([s, t]) => { const r = f(s) === f(t) ? c[f(s)] : -1; A.step(r < 0 ? `${s} and ${t} are not connected.` : `${s} and ${t} are in one group: cost ${r}.`, V({ [s]: r < 0 ? 'bad' : 'ok', [t]: r < 0 ? 'bad' : 'ok' }), C()); return r; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Detour lowers the cost', '5 nodes', () => run(5, [[0, 1, 7], [1, 3, 7], [1, 2, 1]], [[0, 3], [3, 4]]));
A.scenario('Two groups', '4 nodes', () => run(4, [[0, 1, 6], [2, 3, 12], [3, 2, 5]], [[0, 1], [2, 3], [1, 2]]));
'''),
]
