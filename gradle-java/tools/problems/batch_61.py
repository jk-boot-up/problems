PROBLEMS = [
P(num=368, slug="largest-divisible-subset", title="Largest Divisible Subset", diff="Medium", topic="Dynamic Programming", cls="LargestDivisibleSubset",
idea="In sorted order, a number only has to be divisible by the last one of a chain.",
vname="Sort and chain divisors",
variants=[dict(
name="Take or skip",
idea="Go through the sorted numbers and decide for each whether it joins the chain.",
approach=r'''
**Backtracking.** A number can join if the last one chosen divides it. Try both possibilities and keep the largest set. A branch that cannot beat the best size any more is cut off.

* Time: **O(2^n)** — two choices per number in the worst case.
* Space: **O(n)** — the current set and recursion.
''',
tc="exp", sc="n",
java=r'''
public class LargestDivisibleSubset {

    private List<Integer> best;

    public List<Integer> largestDivisibleSubset(int[] nums) {
        Arrays.sort(nums);
        best = List.of();
        choose(nums, 0, new ArrayList<>());
        return best;
    }

    private void choose(int[] nums, int i, List<Integer> chain) {
        if (chain.size() > best.size()) best = new ArrayList<>(chain);
        if (i == nums.length || chain.size() + nums.length - i <= best.size()) return;
        if (chain.isEmpty() || nums[i] % chain.getLast() == 0) {
            chain.add(nums[i]);
            choose(nums, i + 1, chain);
            chain.removeLast();
        }
        choose(nums, i + 1, chain);
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let b = []; A.step('Sort, then take or skip each number.', A.arr('nums', a)); (function f(i, c) { if (c.length > b.length) { b = c.slice(); A.step(`New best chain: ${b.map(j => a[j]).join(', ')}.`, A.arr('nums', a, { hl: Object.fromEntries(c.map(j => [j, 'ok'])) }), A.vars({ size: b.length })); } if (i === a.length) return; if (c.length + a.length - i <= b.length) { A.step(`Chain ${c.map(j => a[j]).join(', ') || 'empty'}: ${a.length - i} numbers left cannot beat ${b.length}. Stop.`, A.arr('nums', a, { hl: Object.fromEntries(c.map(j => [j, 'sel'])) })); return; } if (!c.length || a[i] % a[c.at(-1)] === 0) f(i + 1, [...c, i]); f(i + 1, c); })(0, []); A.step(`Largest subset: ${b.length} numbers.`, A.arr('Result', b.map(j => a[j])));
}
A.scenario('Powers and others', '[3,4,16,8,2]', () => run([3, 4, 16, 8, 2]));
''',
)],
spec=r'''
Return the largest subset of the different positive numbers `nums` in which for each pair one number divides the other. Any largest subset is accepted.

**Example**
```
[1,2,3]   → [1,2]   (or [1,3])
[1,2,4,8] → [1,2,4,8]
```

**Constraints**
* `1 <= nums.length <= 1000`, `1 <= nums[i] <= 2 * 10^9`
''',
approach=r'''
**Longest chain.** After sorting, if `x` is divisible by the largest number of a set, it is divisible by all others too. `size[i]` is the longest chain ending at `i`; `before[i]` remembers the previous element so that the chain can be read back.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — two arrays.
''',
tc="n2", sc="n",
java=r'''
public class LargestDivisibleSubset {

    public List<Integer> largestDivisibleSubset(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length, last = 0;
        int[] size = new int[n], before = new int[n];
        for (int i = 0; i < n; i++) {
            before[i] = -1;
            for (int j = 0; j < i; j++) {
                if (nums[i] % nums[j] != 0 || size[j] + 1 <= size[i]) continue;
                size[i] = size[j] + 1;
                before[i] = j;
            }
            if (size[i] > size[last]) last = i;
        }
        LinkedList<Integer> out = new LinkedList<>();
        for (int i = last; i >= 0; i = before[i]) out.addFirst(nums[i]);
        return out;
    }
}
''',
test=r'''
class LargestDivisibleSubsetTest {

    private final LargestDivisibleSubset solution = new LargestDivisibleSubset();

    private void check(int size, int... nums) {
        List<Integer> out = new ArrayList<>(solution.largestDivisibleSubset(nums.clone()));
        assertEquals(size, out.size());
        Collections.sort(out);
        for (int i = 0; i < size; i++) {
            int x = out.get(i);
            assertTrue(Arrays.stream(nums).anyMatch(y -> y == x));
            for (int j = 0; j < i; j++) assertEquals(0, x % out.get(j));
        }
    }

    @Test
    void examples() {
        check(2, 1, 2, 3);
        check(4, 1, 2, 4, 8);
        check(1, 7);
        check(4, 3, 4, 16, 8, 2);
        check(6, 9, 18, 54, 90, 108, 180, 360, 540, 720);
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); const n = a.length, s = a.map(() => 1), p = a.map(() => -1); let l = 0; A.step('Sort the numbers.', A.arr('nums', a)); a.forEach((x, i) => { const d = []; for (let j = 0; j < i; j++) if (x % a[j] === 0) { d.push(j); if (s[j] + 1 > s[i]) { s[i] = s[j] + 1; p[i] = j; } } if (s[i] > s[l]) l = i; A.step(d.length ? `${x} is divisible by ${d.map(j => a[j]).join(', ')}. The longest chain continues ${a[p[i]]}: length ${s[i]}.` : `${x} has no divisor before it: length 1.`, A.arr('nums', a, { hl: { ...Object.fromEntries(d.map(j => [j, 'sel'])), ...(p[i] >= 0 ? { [p[i]]: 'ok' } : {}), [i]: 'cur' } }), A.arr('length', s.slice(0, i + 1))); }); const o = []; for (let i = l; i >= 0; i = p[i]) o.unshift(i); A.step('Read the longest chain backwards.', A.arr('nums', a, { hl: Object.fromEntries(o.map(i => [i, 'ok'])) }), A.arr('Result', o.map(i => a[i])));
}
A.scenario('Powers and others', '[3,4,16,8,2]', () => run([3, 4, 16, 8, 2]));
A.scenario('Two possible chains', '[1,2,3,6,9,18]', () => run([1, 2, 3, 6, 9, 18]));
'''),

P(num=1876, slug="substrings-of-size-three-with-distinct-characters", title="Substrings of Size Three with Distinct Characters", diff="Easy", topic="Sliding Window", cls="GoodSubstringsOfThree",
idea="Look at each group of three neighbouring letters and test whether all differ.",
vname="Compare three letters",
variants=[dict(
name="Window with letter counts",
idea="Keep the counts of the window and the number of different letters.",
approach=r'''
**General form.** This works for any window length: add the new letter, drop the old one, and compare the number of different letters with the length.

* Time: **O(n)** — each letter enters and leaves once.
* Space: **O(1)** — 26 counters.
''',
tc="n", sc="1",
java=r'''
public class GoodSubstringsOfThree {

    public int countGoodSubstrings(String s) {
        int size = 3, different = 0, good = 0;
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) {
            if (count[s.charAt(i) - 'a']++ == 0) different++;
            if (i >= size && --count[s.charAt(i - size) - 'a'] == 0) different--;
            if (different == size) good++;
        }
        return good;
    }
}
''',
trace=r'''
function run(s) {
  const c = {}; let g = 0; A.step('Count the letters inside the window.', A.chars('s', s)); [...s].forEach((x, i) => { c[x] = (c[x] || 0) + 1; if (i >= 3 && !--c[s[i - 3]]) delete c[s[i - 3]]; const d = Object.keys(c).length; if (d === 3) g++; A.step(`Add ${x}${i >= 3 ? `, drop ${s[i - 3]}` : ''}: ${d} different letter${d > 1 ? 's' : ''}.`, A.chars('s', s, { range: [Math.max(0, i - 2), i], hl: { [i]: d === 3 ? 'ok' : 'cur' } }), A.map('count', c), A.vars({ good: g })); }); A.step(`${g} good substrings.`, A.text('Result', g, 'ok'));
}
A.scenario('One good group', '"xyzzaz"', () => run('xyzzaz'));
''',
)],
spec=r'''
Return how many substrings of length three have no repeated letter; equal substrings at different places count separately.

**Example**
```
"xyzzaz"    → 1
"aababcabc" → 4
```

**Constraints**
* `1 <= s.length <= 100`
''',
approach=r'''
**Fixed window.** With only three letters, three comparisons are enough.

* Time: **O(n)** — three comparisons per position.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class GoodSubstringsOfThree {

    public int countGoodSubstrings(String s) {
        int good = 0;
        for (int i = 2; i < s.length(); i++) {
            char a = s.charAt(i - 2), b = s.charAt(i - 1), c = s.charAt(i);
            if (a != b && b != c && a != c) good++;
        }
        return good;
    }
}
''',
test=r'''
class GoodSubstringsOfThreeTest {

    private final GoodSubstringsOfThree solution = new GoodSubstringsOfThree();

    @Test
    void examples() {
        assertEquals(1, solution.countGoodSubstrings("xyzzaz"));
        assertEquals(4, solution.countGoodSubstrings("aababcabc"));
        assertEquals(0, solution.countGoodSubstrings("ab"));
    }
}
''',
trace=r'''
function run(s) {
  let g = 0; A.step('Slide a window of three letters.', A.chars('s', s)); for (let i = 0; i + 3 <= s.length; i++) { const w = s.slice(i, i + 3), ok = new Set(w).size === 3; if (ok) g++; A.step(`"${w}": ${ok ? 'all different' : 'a letter repeats'}.`, A.chars('s', s, { hl: Object.fromEntries([0, 1, 2].map(k => [i + k, ok ? 'ok' : 'bad'])) }), A.vars({ good: g })); } A.step(`${g} good substrings.`, A.text('Result', g, 'ok'));
}
A.scenario('One good group', '"xyzzaz"', () => run('xyzzaz'));
A.scenario('Several good groups', '"aababcabc"', () => run('aababcabc'));
'''),

P(num=2366, slug="minimum-replacements-to-sort-the-array", title="Minimum Replacements to Sort the Array", diff="Hard", topic="Greedy", cls="MinimumReplacements",
idea="Each number must become parts no larger than what follows; use as few and as even parts as possible.",
vname="From the right, split evenly",
variants=[dict(
name="Search the number of parts",
idea="Raise the number of parts by one until the largest part fits.",
approach=r'''
**Step by step.** Start with one part and add another as long as the largest one, `⌈x / parts⌉`, is above the limit. Easy to see, but slow for a large number before a small one.

* Time: **O(n · V)** — up to `V` parts per element, `V` being the largest value.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MinimumReplacements {

    public long minimumReplacement(int[] nums) {
        long operations = 0;
        int limit = nums[nums.length - 1];
        for (int i = nums.length - 2; i >= 0; i--) {
            int parts = 1;
            while (nums[i] > (long) parts * limit) parts++;
            operations += parts - 1;
            limit = nums[i] / parts;
        }
        return operations;
    }
}
''',
trace=r'''
function run(a) {
  let l = a.at(-1), t = 0; A.step(`Start from the right with the limit ${l}.`, A.arr('nums', a, { hl: { [a.length - 1]: 'ok' } })); for (let i = a.length - 2; i >= 0; i--) { let k = 1; for (; a[i] > k * l; k++) A.step(`${a[i]} in ${k} part${k > 1 ? 's' : ''}: the largest is ${Math.ceil(a[i] / k)}, above ${l}.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.vars({ parts: k, limit: l })); t += k - 1; const q = Math.floor(a[i] / k); A.step(`${a[i]} in ${k} part${k > 1 ? 's' : ''}: fits. The smallest part ${q} is the next limit.`, A.arr('nums', a, { hl: { [i]: 'ok' } }), A.vars({ parts: k, operations: t })); l = q; } A.step(`${t} operations.`, A.text('Result', t, 'ok'));
}
A.scenario('Uneven splits', '[8,13,7,5]', () => run([8, 13, 7, 5]));
''',
)],
spec=r'''
One operation replaces an element by two positive numbers with the same sum. Return the fewest operations after which `nums` is sorted in non-decreasing order.

**Example**
```
[3,9,3]     → 2   (9 becomes 3 + 3 + 3)
[1,2,3,4,5] → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`
''',
approach=r'''
**Keep the first part large.** The last element stays as it is. Going to the left, `limit` is the largest allowed value. A number `x` needs `⌈x / limit⌉` parts, one operation less than that. Splitting evenly makes the smallest part `⌊x / parts⌋` as large as possible, which is the best limit for the next element.

* Time: **O(n)** — constant work per element.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinimumReplacements {

    public long minimumReplacement(int[] nums) {
        long operations = 0;
        int limit = nums[nums.length - 1];
        for (int i = nums.length - 2; i >= 0; i--) {
            int parts = (nums[i] + limit - 1) / limit;
            operations += parts - 1;
            limit = nums[i] / parts;
        }
        return operations;
    }
}
''',
test=r'''
class MinimumReplacementsTest {

    private final MinimumReplacements solution = new MinimumReplacements();

    @Test
    void examples() {
        assertEquals(2L, solution.minimumReplacement(new int[]{3, 9, 3}));
        assertEquals(0L, solution.minimumReplacement(new int[]{1, 2, 3, 4, 5}));
        assertEquals(6L, solution.minimumReplacement(new int[]{12, 9, 7, 6, 17, 19, 21}));
        assertEquals(99999L, solution.minimumReplacement(new int[]{100000, 1}));
    }
}
''',
trace=r'''
function run(a) {
  let l = a.at(-1), t = 0; const P = a.map(x => String(x)); A.step(`The last number ${l} stays. It limits everything before it.`, A.arr('nums', a, { hl: { [a.length - 1]: 'ok' } })); for (let i = a.length - 2; i >= 0; i--) { const k = Math.ceil(a[i] / l), q = Math.floor(a[i] / k), r = a[i] % k; t += k - 1; P[i] = [...Array(k).keys()].map(j => q + (j >= k - r ? 1 : 0)).join('+'); A.step(k === 1 ? `${a[i]} is at most ${l}: keep it.` : `${a[i]} is larger than ${l}: split it into ${k} parts ${P[i]}, ${k - 1} operation${k > 2 ? 's' : ''}.`, A.arr('parts', P, { noIdx: true, hl: { [i]: k === 1 ? 'ok' : 'cur' } }), A.vars({ operations: t, 'next limit': q })); l = q; } A.step(`${t} operations.`, A.text('Result', t, 'ok'));
}
A.scenario('One number to split', '[3,9,3]', () => run([3, 9, 3]));
A.scenario('Uneven splits', '[8,13,7,5]', () => run([8, 13, 7, 5]));
'''),

P(num=1696, slug="jump-game-vi", title="Jump Game VI", diff="Medium", topic="Queue", cls="JumpGameSix",
idea="Keep the best scores of the last k positions in a deque; the front is always the maximum.",
vname="Monotonic deque",
variants=[dict(
name="Plain DP",
idea="Look at all k positions before each index.",
approach=r'''
**Direct recurrence.** For each index, scan the reachable positions before it for the best score.

* Time: **O(n · k)** — `k` candidates per index.
* Space: **O(n)** — the scores.
''',
tc="n2", sc="n",
java=r'''
public class JumpGameSix {

    public int maxResult(int[] nums, int k) {
        int n = nums.length;
        int[] score = new int[n];
        score[0] = nums[0];
        for (int i = 1; i < n; i++) {
            int best = Integer.MIN_VALUE;
            for (int j = Math.max(0, i - k); j < i; j++) best = Math.max(best, score[j]);
            score[i] = nums[i] + best;
        }
        return score[n - 1];
    }
}
''',
trace=r'''
function run(a, k) {
  const s = [a[0]]; A.step(`Start with ${a[0]}.`, A.arr('nums', a), A.arr('score', s)); for (let i = 1; i < a.length; i++) { const f = Math.max(0, i - k), b = Math.max(...s.slice(f)); s.push(a[i] + b); A.step(`Index ${i}: the best score among ${f} to ${i - 1} is ${b}, plus ${a[i]} makes ${s[i]}.`, A.arr('nums', a, { range: [f, i - 1], hl: { [i]: 'cur' } }), A.arr('score', s, { hl: { [s.lastIndexOf(b, i - 1)]: 'ok' } })); } A.step(`Largest score: ${s.at(-1)}.`, A.text('Result', s.at(-1), 'ok'));
}
A.scenario('Avoid large losses', 'k = 2', () => run([1, -1, -2, 4, -7, 3], 2));
''',
), dict(
name="Max-heap",
idea="Take the best score from a heap and throw away tops that are out of reach.",
approach=r'''
**Lazy deletion.** The heap may contain old indices. Remove them only when they are on top; the first reachable top is the maximum.

* Time: **O(n log n)** — each index is added and removed at most once.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class JumpGameSix {

    public int maxResult(int[] nums, int k) {
        PriorityQueue<int[]> best = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        int score = nums[0];
        best.add(new int[]{score, 0});
        for (int i = 1; i < nums.length; i++) {
            while (best.peek()[1] < i - k) best.poll();
            score = best.peek()[0] + nums[i];
            best.add(new int[]{score, i});
        }
        return score;
    }
}
''',
trace=r'''
function run(a, k) {
  let h = [[a[0], 0]], s = a[0]; const V = () => A.arr('heap: score (index)', h.map(x => `${x[0]} (${x[1]})`), { noIdx: true, hl: { 0: 'ok' } }); A.step(`Start with ${s}.`, A.arr('nums', a, { hl: { 0: 'cur' } }), V()); for (let i = 1; i < a.length; i++) { const o = []; while (h[0][1] < i - k) o.push(h.shift()[1]); const t = h[0]; s = t[0] + a[i]; h.push([s, i]); h.sort((x, y) => y[0] - x[0]); A.step(`${o.length ? `Remove index ${o.join(', ')}, out of reach. ` : ''}Index ${i}: ${t[0]} + ${a[i]} = ${s}.`, A.arr('nums', a, { hl: { [t[1]]: 'ok', [i]: 'cur' } }), V()); } A.step(`Largest score: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Avoid large losses', 'k = 2', () => run([1, -1, -2, 4, -7, 3], 2));
''',
)],
spec=r'''
Start at index 0 and jump at most `k` steps forward each time until the last index. The score is the sum of all visited numbers. Return the largest score.

**Example**
```
[1,-1,-2,4,-7,3], k = 2 → 7   (1, -1, 4, 3)
[10,-5,-2,4,0,3], k = 3 → 17
```

**Constraints**
* `1 <= nums.length, k <= 10^5`
''',
approach=r'''
**DP with a sliding maximum.** `score[i] = nums[i] + max(score[i - k .. i - 1])`. A deque holds indices with falling scores. Drop the front when it is out of reach, and drop scores at the back that are not better than the new one: they can never be the maximum again.

* Time: **O(n)** — each index enters and leaves the deque once.
* Space: **O(n)** — scores; the deque holds up to `k` indices.
''',
tc="n", sc="n",
java=r'''
public class JumpGameSix {

    public int maxResult(int[] nums, int k) {
        int n = nums.length;
        int[] score = new int[n];
        Deque<Integer> best = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (!best.isEmpty() && best.peekFirst() < i - k) best.pollFirst();
            score[i] = nums[i] + (best.isEmpty() ? 0 : score[best.peekFirst()]);
            while (!best.isEmpty() && score[best.peekLast()] <= score[i]) best.pollLast();
            best.addLast(i);
        }
        return score[n - 1];
    }
}
''',
test=r'''
class JumpGameSixTest {

    private final JumpGameSix solution = new JumpGameSix();

    @Test
    void examples() {
        assertEquals(7, solution.maxResult(new int[]{1, -1, -2, 4, -7, 3}, 2));
        assertEquals(17, solution.maxResult(new int[]{10, -5, -2, 4, 0, 3}, 3));
        assertEquals(0, solution.maxResult(new int[]{1, -5, -20, 4, -1, 3, -6, -3}, 2));
        assertEquals(-5, solution.maxResult(new int[]{-5}, 9));
    }
}
''',
trace=r'''
function run(a, k) {
  const s = [], q = []; A.step(`Each position uses the best of the last ${k} scores.`, A.arr('nums', a)); a.forEach((x, i) => { let o = -1; if (q.length && q[0] < i - k) o = q.shift(); const f = q[0]; s.push(x + (q.length ? s[f] : 0)); const v = s[i]; const d = []; while (q.length && s[q.at(-1)] <= v) d.push(q.pop()); q.push(i); A.step(`${o >= 0 ? `Index ${o} is out of reach. ` : ''}${f === undefined ? `Start with ${v}` : `Best reachable is index ${f} with ${s[f]}: ${s[f]} + ${x} = ${v}`}.${d.length ? ` It beats index ${d.join(', ')} in the deque.` : ''}`, A.arr('nums', a, { hl: { [i]: 'cur', ...(f === undefined ? {} : { [f]: 'ok' }) } }), A.arr('score', s), A.arr('deque: index (score)', q.map(j => `${j} (${s[j]})`), { noIdx: true })); }); A.step(`Largest score: ${s.at(-1)}.`, A.text('Result', s.at(-1), 'ok'));
}
A.scenario('Avoid large losses', 'k = 2', () => run([1, -1, -2, 4, -7, 3], 2));
A.scenario('Longer jumps', 'k = 3', () => run([10, -5, -2, 4, 0, 3], 3));
'''),

P(num=1751, slug="maximum-number-of-events-that-can-be-attended-ii", title="Maximum Number of Events That Can Be Attended II", diff="Hard", topic="Multidimensional DP", cls="EventsByValue",
idea="For each event, choose between skipping it and adding it to the best plan that ends before it starts.",
vname="Sort by end day, binary search",
variants=[dict(
name="Take or skip without memory",
idea="Decide for each event in order of its start.",
approach=r'''
**Recursion.** Either skip the event, or take it if it starts after the last attended one ended and there are events left to choose.

* Time: **O(2^n)** — two choices per event.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class EventsByValue {

    public int maxValue(int[][] events, int k) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[0]));
        return best(e, 0, 0, k);
    }

    private int best(int[][] e, int i, int busyUntil, int k) {
        if (i == e.length || k == 0) return 0;
        int skip = best(e, i + 1, busyUntil, k);
        if (e[i][0] <= busyUntil) return skip;
        return Math.max(skip, e[i][2] + best(e, i + 1, e[i][1], k - 1));
    }
}
''',
trace=r'''
function run(E, k) {
  const e = E.slice().sort((a, b) => a[0] - b[0]), L = e.map(x => `days ${x[0]}–${x[1]}: ${x[2]}`); let b = 0; A.step('Sort by the start day and decide for each event.', A.arr('events', L, { noIdx: true })); (function f(i, u, c) { if (i === e.length || c.length === k) { const t = c.reduce((s, j) => s + e[j][2], 0), w = t > b; b = Math.max(b, t); A.step(`${c.length ? `Attend ${c.map(j => `event ${j}`).join(', ')}` : 'Attend nothing'}: ${t}${w ? ', new best' : ''}.`, A.arr('events', L, { noIdx: true, hl: Object.fromEntries(c.map(j => [j, w ? 'ok' : 'cur'])) }), A.vars({ best: b })); return; } if (e[i][0] > u) f(i + 1, e[i][1], [...c, i]); f(i + 1, u, c); })(0, 0, []); A.step(`Largest value: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One valuable event', 'k = 2', () => run([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2));
''',
)],
spec=r'''
`events[i] = [start, end, value]`, with both days included. Attend at most `k` events, completely and without overlap (not even on a single day). Return the largest total value.

**Example**
```
[[1,2,4],[3,4,3],[2,3,1]], k = 2        → 7
[[1,2,4],[3,4,3],[2,3,10]], k = 2       → 10
[[1,1,1],[2,2,2],[3,3,3],[4,4,4]], k = 3 → 9
```

**Constraints**
* `k * events.length <= 10^6`
''',
approach=r'''
**Rows by number of events.** Sort by end day. `best[i]` for `j` events over the first `i` events is the maximum of `best[i - 1]` and `value + row(j - 1)[p]`, where `p` is the number of events that end before this one starts. Find each `p` once by binary search.

* Time: **O(n log n + n · k)** — sorting and searching, then the table.
* Space: **O(n)** — two rows and `p`.
''',
tc="nlogn", sc="n",
java=r'''
public class EventsByValue {

    public int maxValue(int[][] events, int k) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[1]));
        int n = e.length;
        int[] earlier = new int[n], row = new int[n + 1];
        for (int i = 0; i < n; i++) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (e[mid][1] < e[i][0]) lo = mid + 1;
                else hi = mid;
            }
            earlier[i] = lo;
        }
        for (int j = 1; j <= k; j++) {
            int[] next = new int[n + 1];
            for (int i = 0; i < n; i++) next[i + 1] = Math.max(next[i], e[i][2] + row[earlier[i]]);
            row = next;
        }
        return row[n];
    }
}
''',
test=r'''
class EventsByValueTest {

    private final EventsByValue solution = new EventsByValue();

    @Test
    void examples() {
        assertEquals(7, solution.maxValue(new int[][]{{1, 2, 4}, {3, 4, 3}, {2, 3, 1}}, 2));
        assertEquals(10, solution.maxValue(new int[][]{{1, 2, 4}, {3, 4, 3}, {2, 3, 10}}, 2));
        assertEquals(9, solution.maxValue(new int[][]{{1, 1, 1}, {2, 2, 2}, {3, 3, 3}, {4, 4, 4}}, 3));
        assertEquals(5, solution.maxValue(new int[][]{{1, 3, 5}, {3, 5, 4}}, 2));
    }
}
''',
trace=r'''
function run(E, k) {
  const e = E.slice().sort((a, b) => a[1] - b[1]), n = e.length, L = e.map(x => `days ${x[0]}–${x[1]}: ${x[2]}`), p = e.map(x => e.filter(y => y[1] < x[0]).length); let r = new Array(n + 1).fill(0); A.step('Sort by the end day.', A.arr('events', L, { noIdx: true })); A.step('For each event, count the events that end before it starts.', A.arr('events', L, { noIdx: true }), A.arr('earlier', p)); for (let j = 1; j <= k; j++) { const x = [0]; for (let i = 0; i < n; i++) { const t = e[i][2] + r[p[i]], w = t > x[i]; x.push(Math.max(x[i], t)); A.step(`At most ${j} event${j > 1 ? 's' : ''}, event ${i}: ${e[i][2]} + ${r[p[i]]} = ${t}, ${w ? 'better than' : 'not better than'} ${x[i]}.`, A.arr('events', L, { noIdx: true, hl: { [i]: w ? 'ok' : 'cur' } }), A.arr(`best with ${j - 1}`, r, { hl: { [p[i]]: 'alt' } }), A.arr(`best with ${j}`, x, { hl: { [i + 1]: 'cur' } })); } r = x; } A.step(`Largest value: ${r[n]}.`, A.text('Result', r[n], 'ok'));
}
A.scenario('One valuable event', 'k = 2', () => run([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2));
A.scenario('Two events together', 'k = 2', () => run([[1, 2, 4], [3, 4, 3], [2, 3, 1]], 2));
'''),

P(num=679, slug="24-game", title="24 Game", diff="Hard", topic="Backtracking", cls="TwentyFourGame",
idea="Pick two numbers, replace them by one result, and go on until a single number is left.",
vname="Combine two numbers at a time",
variants=[dict(
name="Sets of values for each subset",
idea="Compute all values that each subset of cards can produce.",
approach=r'''
**Combine subsets.** A set of cards is split into two parts in every way; each value of the first is combined with each value of the second. Fractions are stored as reduced pairs of whole numbers, so nothing is rounded.

* Time: **O(1)** — 15 subsets with a limited number of values.
* Space: **O(1)** — the sets of values.
''',
tc="1", sc="1",
java=r'''
public class TwentyFourGame {

    public boolean judgePoint24(int[] cards) {
        List<MyHashSet<Long>> values = new ArrayList<>(); // fraction p/q stored as p * 2^20 + q
        for (int set = 0; set < 16; set++) {
            MyHashSet<Long> out = new MyHashSet<>();
            values.add(out);
            if (Integer.bitCount(set) == 1) out.add(pack(cards[Integer.numberOfTrailingZeros(set)], 1));
            for (int a = set - 1 & set; a > 0; a = a - 1 & set) {
                for (long x : values.get(a)) {
                    for (long y : values.get(set ^ a)) {
                        long p = x >> 20, q = x & 0xFFFFF, r = y >> 20, s = y & 0xFFFFF;
                        out.add(pack(p * s + r * q, q * s));
                        out.add(pack(Math.abs(p * s - r * q), q * s));
                        out.add(pack(p * r, q * s));
                        if (r != 0) out.add(pack(p * s, q * r));
                    }
                }
            }
        }
        return values.get(15).contains(pack(24, 1));
    }

    private long pack(long p, long q) {
        long a = p, b = q;
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return (p / a << 20) + q / a;
    }
}
''',
trace=r'''
function run(c) {
  const f = x => (Math.abs(x - Math.round(x)) < 1e-9 ? String(Math.round(x)) : x.toFixed(2)), V = []; A.step('Find all values for each set of cards, from small to large sets.', A.arr('cards', c)); const order = [...Array(16).keys()].slice(1); for (const s of order) { const m = new Map(); const add = v => { if (isFinite(v)) m.set(v.toFixed(6), v); }; const idx = [0, 1, 2, 3].filter(i => s >> i & 1); if (idx.length === 1) add(c[idx[0]]); for (let a = (s - 1) & s; a; a = (a - 1) & s) for (const x of V[a]) for (const y of V[s ^ a]) { add(x + y); add(Math.abs(x - y)); add(x * y); if (y) add(x / y); } V[s] = [...m.values()].sort((x, y) => x - y); if (idx.length > 1) A.step(`Cards ${idx.map(i => c[i]).join(', ')}: ${V[s].length} values${V[s].length > 14 ? ', the first are shown' : ''}.`, A.arr('cards', c, { hl: Object.fromEntries(idx.map(i => [i, 'cur'])) }), A.arr('values', V[s].slice(0, 14).map(f), { noIdx: true })); } const o = V[15].some(x => Math.abs(x - 24) < 1e-6); A.step(o ? '24 is among the values of all four cards.' : '24 is not among the values of all four cards.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Impossible', '[1,2,1,2]', () => run([1, 2, 1, 2]));
A.scenario('Whole numbers', '[4,1,8,7]', () => run([4, 1, 8, 7]));
''',
)],
spec=r'''
Four cards show numbers from 1 to 9. Return whether `+ - * /` and parentheses can combine all four to 24. Division is exact (not integer division); signs cannot be used as a unary minus, and digits cannot be joined.

**Example**
```
[4,1,8,7] → true   ((8 − 4) × (7 − 1))
[1,2,1,2] → false
```

**Constraints**
* exactly four cards
''',
approach=r'''
**Every expression is a sequence of pairings.** Some operation is computed first, on two of the numbers; its result replaces them. Try all pairs and all operations (both orders for minus and divide). With four, three and two numbers there are only a few thousand sequences. Compare with 24 up to a tiny tolerance, as divisions are not exact in `double`.

* Time: **O(1)** — at most 6 · 6 · 3 · 6 · 1 · 6 = 3888 sequences.
* Space: **O(1)** — at most three nested lists.
''',
tc="1", sc="1",
java=r'''
public class TwentyFourGame {

    public boolean judgePoint24(int[] cards) {
        double[] a = new double[4];
        for (int i = 0; i < 4; i++) a[i] = cards[i];
        return solve(a);
    }

    private boolean solve(double[] a) {
        int n = a.length;
        if (n == 1) return Math.abs(a[0] - 24) < 1e-6;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                double[] next = new double[n - 1];
                for (int k = 0, m = 0; k < n; k++) if (k != i && k != j) next[m++] = a[k];
                double x = a[i], y = a[j];
                for (double r : new double[]{x + y, x - y, y - x, x * y, x / y, y / x}) {
                    if (Double.isInfinite(r) || Double.isNaN(r)) continue;
                    next[n - 2] = r;
                    if (solve(next)) return true;
                }
            }
        }
        return false;
    }
}
''',
test=r'''
class TwentyFourGameTest {

    private final TwentyFourGame solution = new TwentyFourGame();

    @Test
    void examples() {
        assertTrue(solution.judgePoint24(new int[]{4, 1, 8, 7}));
        assertFalse(solution.judgePoint24(new int[]{1, 2, 1, 2}));
        assertTrue(solution.judgePoint24(new int[]{3, 3, 8, 8}));
        assertTrue(solution.judgePoint24(new int[]{1, 3, 4, 6}));
        assertFalse(solution.judgePoint24(new int[]{1, 1, 1, 1}));
    }
}
''',
trace=r'''
function run(c) {
  const f = x => (Math.abs(x - Math.round(x)) < 1e-9 ? String(Math.round(x)) : x.toFixed(2)); let tried = 0; const fin = []; const S = (a, h) => { if (a.length === 1) { tried++; if (fin.length < 200) fin.push(a[0]); return Math.abs(a[0] - 24) < 1e-6 ? h : null; } for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const r = a.filter((_, k) => k !== i && k !== j), x = a[i], y = a[j]; for (const [o, p, q, v] of [['+', x, y, x + y], ['−', x, y, x - y], ['−', y, x, y - x], ['×', x, y, x * y], ['÷', x, y, x / y], ['÷', y, x, y / x]]) { if (!isFinite(v)) continue; const z = S([...r, v], [...h, { a, i, j, t: `${f(p)} ${o} ${f(q)} = ${f(v)}` }]); if (z) return z; } } return null; }; A.step('Combine two numbers and put the result back.', A.arr('numbers', c, { noIdx: true })); A.step('A pair has six possible results: sum, two differences, product, and two quotients.', A.arr('numbers', c, { noIdx: true, hl: { 0: 'cur', 1: 'cur' } })); const r = S(c, []); if (!r) { const u = [...new Set(fin.map(f))].slice(0, 16); A.step(`All ${tried} sequences end with other numbers, for example these.`, A.arr('last numbers', u, { noIdx: true })); const b = fin.reduce((x, y) => (Math.abs(y - 24) < Math.abs(x - 24) ? y : x)); A.step(`Among the first ones, the closest is ${f(b)}.`, A.vars({ closest: f(b) })); A.step('24 is impossible.', A.text('Result', false, 'bad')); return; } r.forEach(s => A.step(`${s.t}.`, A.arr('numbers', s.a.map(f), { noIdx: true, hl: { [s.i]: 'ok', [s.j]: 'ok' } }))); A.step(`24 is reached, after ${tried} tested sequence${tried > 1 ? 's' : ''}.`, A.text('Result', true, 'ok'));
}
A.scenario('Whole numbers', '[4,1,8,7]', () => run([4, 1, 8, 7]));
A.scenario('Needs a fraction', '[3,3,8,8]', () => run([3, 3, 8, 8]));
A.scenario('Impossible', '[1,2,1,2]', () => run([1, 2, 1, 2]));
'''),

P(num=1481, slug="least-number-of-unique-integers-after-k-removals", title="Least Number of Unique Integers after K Removals", diff="Medium", topic="Greedy", cls="LeastUniqueIntegers",
idea="A value disappears only when all its copies are removed, so start with the smallest counts.",
vname="Remove rare values first, with buckets",
variants=[dict(
name="Sort the counts",
idea="Sort the frequencies and remove the smallest ones as long as possible.",
approach=r'''
**Greedy.** Subtract the counts from `k` in increasing order. The first one that does not fit ends the process.

* Time: **O(n log n)** — sorting the counts.
* Space: **O(n)** — map and list.
''',
tc="nlogn", sc="n",
java=r'''
public class LeastUniqueIntegers {

    public int findLeastNumOfUniqueInts(int[] arr, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : arr) count.merge(x, 1, Integer::sum);
        List<Integer> counts = new ArrayList<>();
        for (int f : count.values()) counts.add(f);
        Collections.sort(counts);
        int gone = 0;
        while (gone < counts.size() && counts.get(gone) <= k) k -= counts.get(gone++);
        return counts.size() - gone;
    }
}
''',
trace=r'''
function run(a, k) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); A.step('Count each value.', A.arr('arr', a), A.map('count', c)); const s = Object.entries(c).sort((x, y) => x[1] - y[1]), L = s.map(x => `${x[0]}: ${x[1]}×`); A.step('Sort by frequency.', A.arr('counts', L, { noIdx: true })); let g = 0; for (; g < s.length; g++) { const ok = s[g][1] <= k; A.step(ok ? `Remove all ${s[g][1]} copies of ${s[g][0]}.` : `${s[g][0]} occurs ${s[g][1]} times, but only ${k} removal${k === 1 ? ' is' : 's are'} left.`, A.arr('counts', L, { noIdx: true, hl: { ...Object.fromEntries([...Array(g).keys()].map(i => [i, 'sel'])), [g]: ok ? 'ok' : 'bad' } }), A.vars({ 'removals left': ok ? k - s[g][1] : k })); if (!ok) break; k -= s[g][1]; } A.step(`${s.length - g} different values remain.`, A.text('Result', s.length - g, 'ok'));
}
A.scenario('Two rare values', 'k = 3', () => run([4, 3, 1, 1, 3, 3, 2], 3));
''',
)],
spec=r'''
Remove exactly `k` elements from `arr`. Return the smallest possible number of different values that remain.

**Example**
```
[5,5,4], k = 1         → 1
[4,3,1,1,3,3,2], k = 3 → 2
```

**Constraints**
* `1 <= arr.length <= 10^5`, `0 <= k <= arr.length`
''',
approach=r'''
**Counting sort of the counts.** Count each value, then count how many values have each frequency. Go through the frequencies from 1 upwards: with `k` removals left, `min(k / f, values with f)` values can be removed completely.

* Time: **O(n)** — frequencies are at most `n`, so no sorting is needed.
* Space: **O(n)** — map and buckets.
''',
tc="n", sc="n",
java=r'''
public class LeastUniqueIntegers {

    public int findLeastNumOfUniqueInts(int[] arr, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : arr) count.merge(x, 1, Integer::sum);
        int[] values = new int[arr.length + 1]; // values[f]: how many values occur f times
        for (int f : count.values()) values[f]++;
        int left = count.size();
        for (int f = 1; f <= k; f++) {
            int gone = Math.min(k / f, values[f]);
            left -= gone;
            k -= gone * f;
        }
        return left;
    }
}
''',
test=r'''
class LeastUniqueIntegersTest {

    private final LeastUniqueIntegers solution = new LeastUniqueIntegers();

    @Test
    void examples() {
        assertEquals(1, solution.findLeastNumOfUniqueInts(new int[]{5, 5, 4}, 1));
        assertEquals(2, solution.findLeastNumOfUniqueInts(new int[]{4, 3, 1, 1, 3, 3, 2}, 3));
        assertEquals(0, solution.findLeastNumOfUniqueInts(new int[]{1, 1}, 2));
        assertEquals(3, solution.findLeastNumOfUniqueInts(new int[]{1, 2, 3}, 0));
    }
}
''',
trace=r'''
function run(a, k) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); const m = Math.max(...Object.values(c)), b = new Array(m + 1).fill(0); A.step(`Remove ${k} elements.`, A.arr('arr', a)); Object.values(c).forEach(f => b[f]++); let l = Object.keys(c).length; A.step('Count each value.', A.arr('arr', a), A.map('count', c)); A.step('Count how many values have each frequency.', A.map('count', c), A.arr('values per frequency', b), A.vars({ different: l })); for (let f = 1; f <= m; f++) { if (f > k) { A.step(`${k} removal${k === 1 ? '' : 's'} left: not enough for a value that occurs ${f} times.`, A.arr('values per frequency', b, { hl: { [f]: 'bad' } }), A.vars({ different: l })); break; } const g = Math.min(Math.floor(k / f), b[f]); l -= g; k -= g * f; A.step(b[f] ? `Frequency ${f}: remove ${g} of ${b[f]} value${b[f] > 1 ? 's' : ''} completely. ${k} removals left.` : `No value occurs ${f} times.`, A.arr('values per frequency', b, { hl: { [f]: 'ok' } }), A.vars({ different: l })); } A.step(`${l} different values remain.`, A.text('Result', l, 'ok'));
}
A.scenario('Two rare values', 'k = 3', () => run([4, 3, 1, 1, 3, 3, 2], 3));
A.scenario('Not enough removals', 'k = 2', () => run([5, 5, 5, 6, 6, 6, 7], 2));
'''),

P(num=554, slug="brick-wall", title="Brick Wall", diff="Medium", topic="Hashmap", cls="BrickWall",
idea="A line crosses every row except those with a brick edge at its position.",
vname="Most common edge position",
variants=[dict(
name="Test every position",
idea="For each unit of the width, count the rows without an edge there.",
approach=r'''
**Brute force.** For each possible position, walk through each row to see whether an edge lies exactly there. Only usable for small widths; positions without any edge need no test, so candidates are taken from the rows themselves.

* Time: **O(b²)** — each of `b` edges is compared with all bricks.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BrickWall {

    public int leastBricks(List<List<Integer>> wall) {
        int best = wall.size();
        for (List<Integer> row : wall) {
            int at = 0;
            for (int i = 0; i < row.size() - 1; i++) {
                at += row.get(i);
                best = Math.min(best, crossed(wall, at));
            }
        }
        return best;
    }

    private int crossed(List<List<Integer>> wall, int position) {
        int count = 0;
        for (List<Integer> row : wall) {
            int at = 0;
            for (int width : row) if ((at += width) >= position) break;
            if (at != position) count++;
        }
        return count;
    }
}
''',
trace=r'''
function run(W) {
  const w = W[0].reduce((a, b) => a + b), E = W.map(r => { let p = 0; return r.slice(0, -1).map(x => (p += x)); }), G = W.map(r => r.flatMap(x => [...Array(x).keys()].map(i => (i ? '' : x)))); let b = W.length; const P = [...new Set(E.flat())].sort((x, y) => x - y); A.step('Test each edge position as the line.', A.grid('wall', G)); P.forEach(p => { const c = E.map(e => !e.includes(p)), n = c.filter(Boolean).length; b = Math.min(b, n); A.step(`Line before column ${p}: crosses ${n} brick${n === 1 ? '' : 's'}.`, A.grid('wall', G, { hl: Object.fromEntries(c.map((x, i) => [`${i},${p}`, x ? 'bad' : 'ok'])) }), A.vars({ best: b })); }); A.step(`At least ${b} crossed bricks.`, A.text('Result', b, 'ok'));
}
A.scenario('Six rows', 'width 6', () => run([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]));
''',
)],
spec=r'''
`wall[i]` lists the brick widths of row `i`; all rows have the same total width. A vertical line (not along the outer edges) crosses a brick unless it runs through the edge between two bricks. Return the fewest crossed bricks.

**Example**
```
[[1,2,2,1],[3,1,2],[1,3,2],[2,4],[3,1,2],[1,3,1,1]] → 2
[[1],[1],[1]]                                       → 3
```

**Constraints**
* up to `10^4` rows, `2 * 10^4` bricks
''',
approach=r'''
**Count the edges.** Add up the widths in each row; every sum except the last is the position of an inner edge. Count each position in a map. The line at the most frequent position crosses `rows - count` bricks.

* Time: **O(b)** — `b` is the number of bricks.
* Space: **O(b)** — the different edge positions.
''',
tc="n", sc="n",
java=r'''
public class BrickWall {

    public int leastBricks(List<List<Integer>> wall) {
        MyHashMap<Integer, Integer> edges = new MyHashMap<>();
        int most = 0;
        for (List<Integer> row : wall) {
            int at = 0;
            for (int i = 0; i < row.size() - 1; i++) {
                at += row.get(i);
                most = Math.max(most, edges.merge(at, 1, Integer::sum));
            }
        }
        return wall.size() - most;
    }
}
''',
test=r'''
class BrickWallTest {

    private final BrickWall solution = new BrickWall();

    @Test
    void examples() {
        assertEquals(2, solution.leastBricks(List.of(List.of(1, 2, 2, 1), List.of(3, 1, 2), List.of(1, 3, 2), List.of(2, 4), List.of(3, 1, 2), List.of(1, 3, 1, 1))));
        assertEquals(3, solution.leastBricks(List.of(List.of(1), List.of(1), List.of(1))));
        assertEquals(0, solution.leastBricks(List.of(List.of(1, 1), List.of(1, 1))));
    }
}
''',
trace=r'''
function run(W) {
  const w = W[0].reduce((a, b) => a + b), G = W.map(r => r.flatMap(x => [...Array(x).keys()].map(i => (i ? '' : x)))), C = W.map(r => r.flatMap((x, i) => new Array(x).fill(i % 2 ? 'alt' : 'sel'))), e = {}; const hl = Object.fromEntries(C.flatMap((r, i) => r.map((c, j) => [`${i},${j}`, c]))); A.step('Colours show the bricks; a number is the width.', A.grid('wall', G, { hl })); let m = 0; W.forEach((r, i) => { let p = 0; const q = []; r.slice(0, -1).forEach(x => { p += x; q.push(p); e[p] = (e[p] || 0) + 1; m = Math.max(m, e[p]); }); A.step(`Row ${i}: ${q.length ? `edges at ${q.join(', ')}` : 'no inner edge'}.`, A.grid('wall', G, { hl: { ...hl, ...Object.fromEntries(q.map(x => [`${i},${x}`, 'cur'])) } }), A.map('edges by position', e)); }); const b = Object.keys(e).find(k => e[k] === m); A.step(m ? `Position ${b} has ${m} edges.` : 'There is no inner edge at all.', A.map('edges by position', e, { hl: b })); A.step(`${W.length} − ${m} = ${W.length - m} crossed bricks.`, A.text('Result', W.length - m, 'ok'));
}
A.scenario('Six rows', 'width 6', () => run([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]));
A.scenario('Single bricks', 'width 2', () => run([[2], [2], [2]]));
'''),

P(num=1281, slug="subtract-the-product-and-sum-of-digits-of-an-integer", title="Subtract the Product and Sum of Digits of an Integer", diff="Easy", topic="Math", cls="ProductMinusSum",
idea="Read the digits with modulo 10 and update product and sum together.",
vname="Take off digits",
variants=[dict(
name="Work on the text",
idea="Convert the number to a string and read its characters.",
approach=r'''
**Character by character.** Same calculation with `c - '0'` as the digit.

* Time: **O(log n)** — one step per digit.
* Space: **O(log n)** — the text.
''',
tc="logn", sc="logn",
java=r'''
public class ProductMinusSum {

    public int subtractProductAndSum(int n) {
        int product = 1, sum = 0;
        for (char c : String.valueOf(n).toCharArray()) {
            product *= c - '0';
            sum += c - '0';
        }
        return product - sum;
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n); let p = 1, t = 0; A.step('Write the number as text.', A.chars('text', s)); [...s].forEach((c, i) => { p *= +c; t += +c; A.step(`Character '${c}' is the digit ${c}.`, A.chars('text', s, { hl: { [i]: 'cur' } }), A.vars({ product: p, sum: t })); }); A.step(`${p} − ${t} = ${p - t}.`, A.text('Result', p - t, 'ok'));
}
A.scenario('Three digits', 'n = 234', () => run(234));
''',
)],
spec=r'''
Return the product of the digits of `n` minus their sum.

**Example**
```
234  → 15   (24 − 9)
4421 → 21
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**One loop.** `n % 10` is the last digit and `n / 10` removes it.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class ProductMinusSum {

    public int subtractProductAndSum(int n) {
        int product = 1, sum = 0;
        for (; n > 0; n /= 10) {
            product *= n % 10;
            sum += n % 10;
        }
        return product - sum;
    }
}
''',
test=r'''
class ProductMinusSumTest {

    private final ProductMinusSum solution = new ProductMinusSum();

    @Test
    void examples() {
        assertEquals(15, solution.subtractProductAndSum(234));
        assertEquals(21, solution.subtractProductAndSum(4421));
        assertEquals(0, solution.subtractProductAndSum(7));
        assertEquals(-1, solution.subtractProductAndSum(100000));
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n); let p = 1, t = 0; A.step('Take the digits from the right.', A.chars('n', s), A.vars({ product: 1, sum: 0 })); for (let i = s.length - 1; i >= 0; i--) { p *= +s[i]; t += +s[i]; A.step(`Digit ${s[i]}: multiply and add.`, A.chars('n', s, { hl: { [i]: 'cur' } }), A.vars({ product: p, sum: t })); } A.step(`${p} − ${t} = ${p - t}.`, A.text('Result', p - t, 'ok'));
}
A.scenario('Three digits', 'n = 234', () => run(234));
A.scenario('With a zero', 'n = 5073', () => run(5073));
'''),

P(num=898, slug="bitwise-ors-of-subarrays", title="Bitwise ORs of Subarrays", diff="Medium", topic="Bit Manipulation", cls="SubarrayBitwiseOrs",
idea="The subarrays that end at one place have at most 31 different OR values.",
vname="Values ending here",
variants=[dict(
name="All subarrays",
idea="Extend every start and put each OR value into a set.",
approach=r'''
**Brute force.** The OR of a longer subarray is the previous one OR the new element.

* Time: **O(n²)** — all subarrays.
* Space: **O(n · 31)** — the different values.
''',
tc="n2", sc="n",
java=r'''
public class SubarrayBitwiseOrs {

    public int subarrayBitwiseORs(int[] arr) {
        MyHashSet<Integer> all = new MyHashSet<>();
        for (int i = 0; i < arr.length; i++) {
            int or = 0;
            for (int j = i; j < arr.length; j++) all.add(or |= arr[j]);
        }
        return all.size();
    }
}
''',
trace=r'''
function run(a) {
  const S = new Set(); A.step('Extend every start.', A.arr('arr', a)); for (let i = 0; i < a.length; i++) { let o = 0; for (let j = i; j < a.length; j++) { o |= a[j]; const w = !S.has(o); S.add(o); A.step(`From ${i} to ${j}: ${o}${w ? ', new' : ', known'}.`, A.arr('arr', a, { range: [i, j] }), A.arr('all values', [...S], { noIdx: true, hl: { [[...S].indexOf(o)]: w ? 'ok' : 'alt' } })); } } A.step(`${S.size} different values.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Shared bits', '[5,1,6,4]', () => run([5, 1, 6, 4]));
''',
)],
spec=r'''
Return the number of different values of the bitwise OR over all non-empty subarrays of `arr`.

**Example**
```
[0]     → 1
[1,1,2] → 3   (1, 2, 3)
[1,2,4] → 6
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`, `0 <= arr[i] <= 10^9`
''',
approach=r'''
**Few values per end.** Extending a subarray to the left can only add bits, so for a fixed end there are at most 31 different values, one more per new bit. The values for the next end are `x` itself and every former value OR `x`. Equal ones are neighbours in this order, so a list without repeats is enough. A set collects all of them.

* Time: **O(n · 31)** — up to 31 values per element.
* Space: **O(n · 31)** — the collected values.
''',
tc="n", sc="n",
java=r'''
public class SubarrayBitwiseOrs {

    public int subarrayBitwiseORs(int[] arr) {
        MyHashSet<Integer> all = new MyHashSet<>();
        List<Integer> ending = List.of();
        for (int x : arr) {
            List<Integer> next = new ArrayList<>(List.of(x));
            for (int y : ending) if ((y | x) != next.getLast()) next.add(y | x);
            for (int y : next) all.add(y);
            ending = next;
        }
        return all.size();
    }
}
''',
test=r'''
class SubarrayBitwiseOrsTest {

    private final SubarrayBitwiseOrs solution = new SubarrayBitwiseOrs();

    @Test
    void examples() {
        assertEquals(1, solution.subarrayBitwiseORs(new int[]{0}));
        assertEquals(3, solution.subarrayBitwiseORs(new int[]{1, 1, 2}));
        assertEquals(6, solution.subarrayBitwiseORs(new int[]{1, 2, 4}));
        assertEquals(6, solution.subarrayBitwiseORs(new int[]{3, 8, 4}));
    }
}
''',
trace=r'''
function run(a) {
  let e = []; const S = new Set(); A.step('Collect the OR values of all subarrays that end at each place.', A.arr('arr', a)); a.forEach((x, i) => { const n = [x]; e.forEach(y => { if ((y | x) !== n.at(-1)) n.push(y | x); }); const w = n.filter(y => !S.has(y)); n.forEach(y => S.add(y)); A.step(`Ending at ${x}: ${n.join(', ')}. ${w.length ? `New: ${w.join(', ')}.` : 'Nothing new.'}`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('values ending here', n, { noIdx: true }), A.arr('all values', [...S], { noIdx: true, hl: Object.fromEntries([...S].map((y, k) => [k, w.includes(y) ? 'ok' : ''])) })); e = n; }); A.step(`${S.size} different values.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Separate bits', '[1,2,4]', () => run([1, 2, 4]));
A.scenario('Shared bits', '[5,1,6,4]', () => run([5, 1, 6, 4]));
'''),

P(num=1877, slug="minimize-maximum-pair-sum-in-array", title="Minimize Maximum Pair Sum in Array", diff="Medium", topic="Greedy", cls="MinimizeMaxPairSum",
idea="Sort and pair the ends; the largest number gets the smallest partner.",
vname="Smallest with largest",
variants=[dict(
name="Counting sort",
idea="Count the values and match from both ends of the value range.",
approach=r'''
**Pairs of values.** Two pointers move over the counters. Match as many pairs of the current values as possible, then move the pointer whose counter is used up.

* Time: **O(n + V)** — `V` is the largest value.
* Space: **O(V)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class MinimizeMaxPairSum {

    public int minPairSum(int[] nums) {
        int max = 0, worst = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1];
        for (int x : nums) count[x]++;
        for (int lo = 0, hi = max; lo <= hi; ) {
            if (count[lo] == 0) lo++;
            else if (count[hi] == 0) hi--;
            else {
                worst = Math.max(worst, lo + hi);
                int pairs = lo == hi ? count[lo] : Math.min(count[lo], count[hi]);
                count[lo] -= pairs;
                if (lo != hi) count[hi] -= pairs;
            }
        }
        return worst;
    }
}
''',
trace=r'''
function run(a) {
  const M = Math.max(...a), c = new Array(M + 1).fill(0); a.forEach(x => c[x]++); let w = 0, l = 0, h = M; A.step('Count each value.', A.arr('nums', a), A.arr('count', c)); while (l <= h) { if (!c[l]) { l++; continue; } if (!c[h]) { h--; continue; } const p = l === h ? c[l] / 2 : Math.min(c[l], c[h]); w = Math.max(w, l + h); A.step(`${p} pair${p > 1 ? 's' : ''} of ${l} and ${h}: sum ${l + h}.`, A.arr('count', c, { hl: { [l]: 'ok', [h]: 'ok' } }), A.vars({ largest: w })); if (l === h) c[l] = 0; else { c[l] -= p; c[h] -= p; } } A.step('All numbers are paired.', A.arr('count', c)); A.step(`Largest pair sum: ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Six numbers', '[3,5,4,2,4,6]', () => run([3, 5, 4, 2, 4, 6]));
''',
)],
spec=r'''
Divide the elements of `nums` (even length) into pairs so that the largest pair sum is as small as possible, and return it.

**Example**
```
[3,5,2,3]     → 7   ((3, 3), (5, 2))
[3,5,4,2,4,6] → 8
```

**Constraints**
* `2 <= n <= 10^5`, values up to `10^5`
''',
approach=r'''
**Exchange argument.** If the largest number were paired with something other than the smallest, swapping partners would not make the maximum larger. So pair from both ends of the sorted array.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MinimizeMaxPairSum {

    public int minPairSum(int[] nums) {
        Arrays.sort(nums);
        int worst = 0;
        for (int i = 0, j = nums.length - 1; i < j; i++, j--) worst = Math.max(worst, nums[i] + nums[j]);
        return worst;
    }
}
''',
test=r'''
class MinimizeMaxPairSumTest {

    private final MinimizeMaxPairSum solution = new MinimizeMaxPairSum();

    @Test
    void examples() {
        assertEquals(7, solution.minPairSum(new int[]{3, 5, 2, 3}));
        assertEquals(8, solution.minPairSum(new int[]{3, 5, 4, 2, 4, 6}));
        assertEquals(2, solution.minPairSum(new int[]{1, 1}));
    }
}
''',
trace=r'''
function run(a) {
  A.step('The numbers.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); let w = 0; A.step('Sort them.', A.arr('nums', a)); const D = {}; for (let i = 0, j = a.length - 1; i < j; i++, j--) { w = Math.max(w, a[i] + a[j]); A.step(`Pair ${a[i]} with ${a[j]}: ${a[i] + a[j]}.`, A.arr('nums', a, { hl: { ...D, [i]: 'ok', [j]: 'ok' } }), A.vars({ largest: w })); D[i] = D[j] = 'sel'; } A.step(`Largest pair sum: ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Six numbers', '[3,5,4,2,4,6]', () => run([3, 5, 4, 2, 4, 6]));
A.scenario('One large number', '[1,9,2,3]', () => run([1, 9, 2, 3]));
'''),

P(num=939, slug="minimum-area-rectangle", title="Minimum Area Rectangle", diff="Medium", topic="Hashmap", cls="MinimumAreaRectangle",
idea="Two points with different x and y fix a rectangle; look up the other two corners in a set.",
vname="Two points as a diagonal",
variants=[dict(
name="Column by column",
idea="For each pair of heights in a column, remember the last column that had the same pair.",
approach=r'''
**Vertical sides.** Sort the points by x, then y. In every column, each pair of heights is a possible right side. If the same pair occurred before, the nearest earlier column gives the smallest rectangle for it.

* Time: **O(n²)** — pairs inside the columns, plus sorting.
* Space: **O(n²)** — the stored pairs in the worst case.
''',
tc="n2", sc="n",
java=r'''
public class MinimumAreaRectangle {

    public int minAreaRect(int[][] points) {
        int[][] p = points.clone();
        Arrays.sort(p, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        MyHashMap<Long, Integer> last = new MyHashMap<>();
        int best = Integer.MAX_VALUE;
        for (int j = 0; j < p.length; j++) {
            for (int i = j - 1; i >= 0 && p[i][0] == p[j][0]; i--) {
                long pair = p[i][1] * 100_000L + p[j][1];
                Integer before = last.put(pair, p[j][0]);
                if (before != null) best = Math.min(best, (p[j][0] - before) * (p[j][1] - p[i][1]));
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }
}
''',
trace=r'''
function run(P) {
  const Q = P.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), X = Math.max(...P.map(p => p[0])), Y = Math.max(...P.map(p => p[1])), G = [...Array(Y + 1)].map((_, r) => [...Array(X + 1)].map((_, c) => (P.some(p => p[0] === c && p[1] === Y - r) ? '●' : ''))), K = (x, y) => `${Y - y},${x}`, L = {}; let b = Infinity; A.step('Go through the columns from left to right.', A.grid('points', G)); Q.forEach(([x, y], j) => { for (let i = j - 1; i >= 0 && Q[i][0] === x; i--) { const k = `${Q[i][1]}–${y}`, o = L[k]; if (o !== undefined) b = Math.min(b, (x - o) * (y - Q[i][1])); A.step(o === undefined ? `Column ${x}: heights ${k} are new.` : `Column ${x}: heights ${k} were in column ${o} too, area ${(x - o) * (y - Q[i][1])}.`, A.grid('points', G, { hl: { [K(x, y)]: 'cur', [K(x, Q[i][1])]: 'cur', ...(o === undefined ? {} : { [K(o, y)]: 'ok', [K(o, Q[i][1])]: 'ok' }) } }), A.map('last column', { ...L, [k]: x }), A.vars({ best: b === Infinity ? '–' : b })); L[k] = x; } }); A.step('All columns are done.', A.grid('points', G)); A.step(`Smallest area: ${b === Infinity ? 0 : b}.`, A.text('Result', b === Infinity ? 0 : b, 'ok'));
}
A.scenario('Two sizes', '6 points', () => run([[1, 1], [1, 3], [3, 1], [3, 3], [4, 1], [4, 3]]));
''',
)],
spec=r'''
Return the smallest area of a rectangle with sides parallel to the axes whose four corners are in `points`, or 0 if there is none.

**Example**
```
[[1,1],[1,3],[3,1],[3,3],[2,2]]       → 4
[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] → 2
```

**Constraints**
* up to `500` points, `0 <= x, y <= 4 * 10^4`
''',
approach=r'''
**Diagonals.** Store all points in a hash set as one number. For each pair that differs in both coordinates, the missing corners are `(x1, y2)` and `(x2, y1)`. If both exist, compare the area.

* Time: **O(n²)** — all pairs, with two lookups each.
* Space: **O(n)** — the set.
''',
tc="n2", sc="n",
java=r'''
public class MinimumAreaRectangle {

    public int minAreaRect(int[][] points) {
        MyHashSet<Integer> set = new MyHashSet<>();
        for (int[] p : points) set.add(p[0] * 40_001 + p[1]);
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < points.length; i++) {
            for (int j = i + 1; j < points.length; j++) {
                int[] a = points[i], b = points[j];
                int area = Math.abs(a[0] - b[0]) * Math.abs(a[1] - b[1]);
                if (area == 0 || area >= best) continue;
                if (set.contains(a[0] * 40_001 + b[1]) && set.contains(b[0] * 40_001 + a[1])) best = area;
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }
}
''',
test=r'''
class MinimumAreaRectangleTest {

    private final MinimumAreaRectangle solution = new MinimumAreaRectangle();

    @Test
    void examples() {
        assertEquals(4, solution.minAreaRect(new int[][]{{1, 1}, {1, 3}, {3, 1}, {3, 3}, {2, 2}}));
        assertEquals(2, solution.minAreaRect(new int[][]{{1, 1}, {1, 3}, {3, 1}, {3, 3}, {4, 1}, {4, 3}}));
        assertEquals(0, solution.minAreaRect(new int[][]{{0, 0}, {1, 1}, {2, 2}}));
        assertEquals(1600000000, solution.minAreaRect(new int[][]{{0, 0}, {0, 40000}, {40000, 0}, {40000, 40000}}));
    }
}
''',
trace=r'''
function run(P) {
  const X = Math.max(...P.map(p => p[0])), Y = Math.max(...P.map(p => p[1])), G = [...Array(Y + 1)].map((_, r) => [...Array(X + 1)].map((_, c) => (P.some(p => p[0] === c && p[1] === Y - r) ? '●' : ''))), K = (x, y) => `${Y - y},${x}`, H = (x, y) => P.some(p => p[0] === x && p[1] === y); let b = Infinity; A.step('Take two points as opposite corners.', A.grid('points', G)); for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) { const [a, c] = P[i], [d, e] = P[j], s = Math.abs(a - d) * Math.abs(c - e); if (!s) continue; const o = H(a, e) && H(d, c), w = o && s < b; if (w) b = s; A.step(`(${a}, ${c}) and (${d}, ${e}): ${o ? `both other corners exist, area ${s}${w ? ', smallest so far' : ''}` : 'a corner is missing'}.`, A.grid('points', G, { hl: { [K(a, c)]: 'cur', [K(d, e)]: 'cur', [K(a, e)]: H(a, e) ? 'ok' : 'bad', [K(d, c)]: H(d, c) ? 'ok' : 'bad' } }), A.vars({ best: b === Infinity ? '–' : b })); } A.step(`Smallest area: ${b === Infinity ? 0 : b}.`, A.text('Result', b === Infinity ? 0 : b, 'ok'));
}
A.scenario('One rectangle', '5 points', () => run([[1, 1], [1, 3], [3, 1], [3, 3], [2, 2]]));
A.scenario('Two sizes', '6 points', () => run([[1, 1], [1, 3], [3, 1], [3, 3], [4, 1], [4, 3]]));
'''),

P(num=2008, slug="maximum-earnings-from-taxi", title="Maximum Earnings From Taxi", diff="Medium", topic="1D DP", cls="TaxiEarnings",
idea="At each point, either drive on empty or finish the best ride that ends here.",
vname="DP over the road",
variants=[dict(
name="Sort rides and binary search",
idea="Treat it as weighted interval scheduling, independent of the length of the road.",
approach=r'''
**Weighted intervals.** Sort the rides by end. For each ride, find by binary search how many rides end at or before its start, and choose between taking and skipping it.

* Time: **O(r log r)** — sorting and one search per ride.
* Space: **O(r)** — the table.
''',
tc="nlogn", sc="n",
java=r'''
public class TaxiEarnings {

    public long maxTaxiEarnings(int n, int[][] rides) {
        int[][] r = rides.clone();
        Arrays.sort(r, Comparator.comparingInt(x -> x[1]));
        long[] best = new long[r.length + 1];
        for (int i = 0; i < r.length; i++) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (r[mid][1] <= r[i][0]) lo = mid + 1;
                else hi = mid;
            }
            best[i + 1] = Math.max(best[i], best[lo] + r[i][1] - r[i][0] + r[i][2]);
        }
        return best[r.length];
    }
}
''',
trace=r'''
function run(R) {
  const r = R.slice().sort((a, b) => a[1] - b[1]), b = [0], L = r.map(x => `${x[0]}→${x[1]}: ${x[1] - x[0] + x[2]}`); A.step('Sort the rides by their end.', A.arr('rides', L, { noIdx: true })); r.forEach((x, i) => { const p = r.slice(0, i).filter(y => y[1] <= x[0]).length, v = b[p] + x[1] - x[0] + x[2], w = v > b[i]; b.push(Math.max(b[i], v)); A.step(`Ride ${L[i]}: ${p} ride${p === 1 ? '' : 's'} end in time, ${b[p]} + ${x[1] - x[0] + x[2]} = ${v}. ${w ? 'Take it.' : 'Skip it.'}`, A.arr('rides', L, { noIdx: true, hl: { ...Object.fromEntries([...Array(p).keys()].map(k => [k, 'sel'])), [i]: w ? 'ok' : 'cur' } }), A.arr('best', b, { hl: { [p]: 'alt', [i + 1]: 'cur' } })); }); A.step(`Largest earnings: ${b.at(-1)}.`, A.text('Result', b.at(-1), 'ok'));
}
A.scenario('Six rides', 'n = 20', () => run([[1, 6, 1], [3, 10, 2], [10, 12, 3], [11, 12, 2], [12, 15, 2], [13, 18, 1]]));
''',
)],
spec=r'''
A taxi drives from point 1 to `n` without turning back. Ride `[start, end, tip]` pays `end - start + tip`. Only one passenger at a time is possible, but one may get in where another gets out. Return the largest earnings.

**Example**
```
n = 5, [[2,5,4],[1,5,1]]                                            → 7
n = 20, [[1,6,1],[3,10,2],[10,12,3],[11,12,2],[12,15,2],[13,18,1]] → 20
```

**Constraints**
* `n <= 10^5`, up to `3 * 10^4` rides
''',
approach=r'''
**Group rides by end.** `best[p]` is the most money that can be made up to point `p`. It is at least `best[p - 1]`. Each ride ending at `p` offers `best[start] + pay`.

* Time: **O(n + r)** — points and rides once.
* Space: **O(n + r)** — the array and the grouped rides.
''',
tc="n", sc="n",
java=r'''
public class TaxiEarnings {

    public long maxTaxiEarnings(int n, int[][] rides) {
        List<List<int[]>> ending = new ArrayList<>();
        for (int p = 0; p <= n; p++) ending.add(new ArrayList<>());
        for (int[] r : rides) ending.get(r[1]).add(r);
        long[] best = new long[n + 1];
        for (int p = 1; p <= n; p++) {
            best[p] = best[p - 1];
            for (int[] r : ending.get(p)) best[p] = Math.max(best[p], best[r[0]] + p - r[0] + r[2]);
        }
        return best[n];
    }
}
''',
test=r'''
class TaxiEarningsTest {

    private final TaxiEarnings solution = new TaxiEarnings();

    @Test
    void examples() {
        assertEquals(7L, solution.maxTaxiEarnings(5, new int[][]{{2, 5, 4}, {1, 5, 1}}));
        assertEquals(20L, solution.maxTaxiEarnings(20, new int[][]{{1, 6, 1}, {3, 10, 2}, {10, 12, 3}, {11, 12, 2}, {12, 15, 2}, {13, 18, 1}}));
        assertEquals(6L, solution.maxTaxiEarnings(4, new int[][]{{1, 2, 1}, {2, 4, 2}, {1, 4, 1}}));
    }
}
''',
trace=r'''
function run(n, R) {
  const b = new Array(n + 1).fill(0), L = R.map(r => `${r[0]}→${r[1]}: ${r[1] - r[0] + r[2]}`); A.step('Each ride with its pay. best[p] is the most money up to point p.', A.arr('rides', L, { noIdx: true }), A.arr('best', b)); for (let p = 1; p <= n; p++) { b[p] = b[p - 1]; const E = R.map((r, i) => i).filter(i => R[i][1] === p); if (!E.length) { if (p === 1 || p === n || R.some(r => r[1] === p + 1)) A.step(`No ride ends at ${p}: keep ${b[p]}.`, A.arr('rides', L, { noIdx: true }), A.arr('best', b, { hl: { [p]: 'cur' } })); continue; } let w = -1; E.forEach(i => { const v = b[R[i][0]] + p - R[i][0] + R[i][2]; if (v > b[p]) { b[p] = v; w = i; } }); A.step(w >= 0 ? `Point ${p}: ride ${L[w]} on top of best[${R[w][0]}] = ${b[R[w][0]]} gives ${b[p]}.` : `Point ${p}: no ride ending here is better.`, A.arr('rides', L, { noIdx: true, hl: { ...Object.fromEntries(E.map(i => [i, 'sel'])), ...(w >= 0 ? { [w]: 'ok' } : {}) } }), A.arr('best', b, { hl: { [p]: 'cur', ...(w >= 0 ? { [R[w][0]]: 'ok' } : {}) } })); } A.step(`Largest earnings: ${b[n]}.`, A.text('Result', b[n], 'ok'));
}
A.scenario('Two rides in a row', 'n = 7', () => run(7, [[1, 3, 1], [2, 6, 2], [3, 5, 4], [5, 7, 1]]));
A.scenario('One ride is best', 'n = 5', () => run(5, [[2, 5, 4], [1, 5, 1]]));
'''),

P(num=365, slug="water-and-jug-problem", title="Water and Jug Problem", diff="Medium", topic="Math", cls="WaterAndJug",
idea="Exactly the multiples of gcd(x, y) up to x + y can be measured.",
vname="Greatest common divisor",
variants=[dict(
name="Search all states",
idea="Run a breadth-first search over the contents of both jugs.",
approach=r'''
**State graph.** A state is the pair of amounts. From each there are six moves: fill, empty or pour, for both jugs. Stop when the sum equals the target.

* Time: **O(x · y)** — each state is visited at most once.
* Space: **O(x · y)** — the visited states.
''',
tc="n2", sc="n2",
java=r'''
public class WaterAndJug {

    public boolean canMeasureWater(int x, int y, int target) {
        boolean[][] seen = new boolean[x + 1][y + 1];
        Deque<int[]> queue = new ArrayDeque<>(List.of(new int[]{0, 0}));
        seen[0][0] = true;
        while (!queue.isEmpty()) {
            int[] s = queue.poll();
            int a = s[0], b = s[1];
            if (a + b == target) return true;
            int right = Math.min(a, y - b), left = Math.min(b, x - a);
            int[][] next = {{x, b}, {a, y}, {0, b}, {a, 0}, {a - right, b + right}, {a + left, b - left}};
            for (int[] t : next) {
                if (seen[t[0]][t[1]]) continue;
                seen[t[0]][t[1]] = true;
                queue.add(t);
            }
        }
        return false;
    }
}
''',
trace=r'''
function run(x, y, t) {
  const S = [...Array(x + 1)].map(() => new Array(y + 1).fill('')); S[0][0] = '·'; const Q = [[0, 0, ['(0, 0)']]]; A.step('Row: litres in jug x, column: litres in jug y.', A.grid('visited states', S, { hl: { '0,0': 'cur' } })); while (Q.length) { const [a, b, p] = Q.shift(); if (a + b === t) { A.step(`${a} + ${b} = ${t}: reached by ${p.join(' → ')}.`, A.grid('visited states', S, { hl: { [`${a},${b}`]: 'ok' } }), A.text('Result', true, 'ok')); return; } const r = Math.min(a, y - b), l = Math.min(b, x - a), n = []; for (const [c, d] of [[x, b], [a, y], [0, b], [a, 0], [a - r, b + r], [a + l, b - l]]) if (!S[c][d]) { S[c][d] = '·'; Q.push([c, d, [...p, `(${c}, ${d})`]]); n.push(`(${c}, ${d})`); } A.step(`From (${a}, ${b}): ${n.length ? `new states ${n.join(', ')}` : 'nothing new'}.`, A.grid('visited states', S, { hl: { [`${a},${b}`]: 'cur' } })); } A.step('All states are visited, none has the wanted sum.', A.text('Result', false, 'bad'));
}
A.scenario('Reachable amount', 'x = 3, y = 5, target = 4', () => run(3, 5, 4));
A.scenario('Only even amounts', 'x = 2, y = 6, target = 5', () => run(2, 6, 5));
''',
)],
spec=r'''
There are two jugs with `x` and `y` litres and unlimited water. You may fill a jug, empty it, or pour one into the other until it is full or the first is empty. Return whether both jugs together can hold exactly `target` litres.

**Example**
```
x = 3, y = 5, target = 4 → true
x = 2, y = 6, target = 5 → false
x = 1, y = 2, target = 3 → true
```

**Constraints**
* `1 <= x, y, target <= 10^3`
''',
approach=r'''
**Bézout's identity.** Every step changes the total amount by a whole jug, so it is always `a·x + b·y`, a multiple of the greatest common divisor. Conversely, each multiple up to `x + y` can be reached. Euclid's algorithm computes the divisor.

* Time: **O(log(x + y))** — Euclid's algorithm.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class WaterAndJug {

    public boolean canMeasureWater(int x, int y, int target) {
        if (target > x + y) return false;
        int a = x, b = y;
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return target % a == 0;
    }
}
''',
test=r'''
class WaterAndJugTest {

    private final WaterAndJug solution = new WaterAndJug();

    @Test
    void examples() {
        assertTrue(solution.canMeasureWater(3, 5, 4));
        assertFalse(solution.canMeasureWater(2, 6, 5));
        assertTrue(solution.canMeasureWater(1, 2, 3));
        assertFalse(solution.canMeasureWater(1, 2, 4));
    }
}
''',
trace=r'''
function run(x, y, t) {
  A.step(`Jugs with ${x} and ${y} litres. Wanted: ${t}.`, A.vars({ x, y, target: t })); if (t > x + y) { A.step(`${t} is more than both jugs hold together (${x + y}).`, A.vars({ target: t, 'x + y': x + y })); } let a = x, b = y; while (b) { A.step(`${a} mod ${b} = ${a % b}.`, A.vars({ a, b })); [a, b] = [b, a % b]; } A.step(`The greatest common divisor is ${a}: only multiples of ${a} are possible.`, A.arr('possible amounts', [...Array(Math.floor((x + y) / a) + 1).keys()].map(i => i * a), { noIdx: true })); const o = t <= x + y && t % a === 0; A.step(`${t} is ${o ? '' : 'not '}among them.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Any amount works', 'x = 3, y = 5, target = 4', () => run(3, 5, 4));
A.scenario('Only even amounts', 'x = 2, y = 6, target = 5', () => run(2, 6, 5));
'''),

P(num=336, slug="palindrome-pairs", title="Palindrome Pairs", diff="Hard", topic="Hashmap", cls="PalindromePairs",
idea="If one part of a word is a palindrome, the reverse of the other part is the partner.",
vname="Split each word and look up the reverse",
variants=[dict(
name="Test all pairs",
idea="Join each pair and check whether the result is a palindrome.",
approach=r'''
**Brute force.** Compare letters from both ends of the joined word without building it.

* Time: **O(w² · l)** — all pairs, each checked in O(l).
* Space: **O(1)** — besides the result.
''',
tc="n3", sc="1",
java=r'''
public class PalindromePairs {

    public List<List<Integer>> palindromePairs(String[] words) {
        List<List<Integer>> out = new ArrayList<>();
        for (int i = 0; i < words.length; i++)
            for (int j = 0; j < words.length; j++)
                if (i != j && palindrome(words[i], words[j])) out.add(List.of(i, j));
        return out;
    }

    private boolean palindrome(String a, String b) {
        int n = a.length() + b.length();
        for (int i = 0; i < n / 2; i++) if (at(a, b, i) != at(a, b, n - 1 - i)) return false;
        return true;
    }

    private char at(String a, String b, int i) {
        return i < a.length() ? a.charAt(i) : b.charAt(i - a.length());
    }
}
''',
trace=r'''
function run(W) {
  const o = []; A.step('Join every pair of words.', A.arr('words', W)); W.forEach((a, i) => W.forEach((b, j) => { if (i === j) return; const s = a + b, p = s === [...s].reverse().join(''); if (p) o.push(`${i}, ${j}`); A.step(`"${a}" + "${b}" = "${s}": ${p ? 'a palindrome' : 'no palindrome'}.`, A.arr('words', W, { hl: { [i]: p ? 'ok' : 'cur', [j]: p ? 'ok' : 'alt' } }), A.arr('pairs', o, { noIdx: true })); })); A.step(`${o.length} pairs.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Three words', '"bat", "tab", "cat"', () => run(['bat', 'tab', 'cat']));
''',
)],
spec=r'''
Return all pairs `[i, j]`, `i != j`, for which `words[i] + words[j]` is a palindrome. All words are different.

**Example**
```
["abcd","dcba","lls","s","sssll"] → [[0,1],[1,0],[3,2],[2,4]]
["bat","tab","cat"]               → [[0,1],[1,0]]
["a",""]                          → [[0,1],[1,0]]
```

**Constraints**
* up to `5000` words with up to `300` letters
''',
approach=r'''
**Two cases.** Map each reversed word to its index. Split a word into `left + right`. If `left` is a palindrome and `right` is the reverse of another word, that word belongs in front. If `right` is a palindrome and `left` is the reverse of another word, it belongs behind. Skip the empty right part in the second case, as the same pair is found by the other word.

* Time: **O(w · l²)** — `w` words of length `l`, each with `l` splits that cost O(l).
* Space: **O(w · l)** — the map.
''',
tc="n2", sc="n",
java=r'''
public class PalindromePairs {

    public List<List<Integer>> palindromePairs(String[] words) {
        MyHashMap<String, Integer> reversed = new MyHashMap<>();
        for (int i = 0; i < words.length; i++) reversed.put(new StringBuilder(words[i]).reverse().toString(), i);
        List<List<Integer>> out = new ArrayList<>();
        for (int i = 0; i < words.length; i++) {
            String w = words[i];
            for (int cut = 0; cut <= w.length(); cut++) {
                if (palindrome(w, 0, cut - 1)) {
                    Integer j = reversed.get(w.substring(cut));
                    if (j != null && j != i) out.add(List.of(j, i));
                }
                if (cut < w.length() && palindrome(w, cut, w.length() - 1)) {
                    Integer j = reversed.get(w.substring(0, cut));
                    if (j != null && j != i) out.add(List.of(i, j));
                }
            }
        }
        return out;
    }

    private boolean palindrome(String s, int i, int j) {
        while (i < j) if (s.charAt(i++) != s.charAt(j--)) return false;
        return true;
    }
}
''',
test=r'''
class PalindromePairsTest {

    private final PalindromePairs solution = new PalindromePairs();

    private List<List<Integer>> solve(String... words) {
        List<List<Integer>> out = new ArrayList<>(solution.palindromePairs(words));
        out.sort(Comparator.comparing(Object::toString));
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of(List.of(0, 1), List.of(1, 0), List.of(2, 4), List.of(3, 2)), solve("abcd", "dcba", "lls", "s", "sssll"));
        assertEquals(List.of(List.of(0, 1), List.of(1, 0)), solve("bat", "tab", "cat"));
        assertEquals(List.of(List.of(0, 1), List.of(1, 0)), solve("a", ""));
        assertEquals(List.of(), solve("abc", "abd"));
    }
}
''',
trace=r'''
function run(W) {
  const r = s => [...s].reverse().join(''), P = s => s === r(s), M = Object.fromEntries(W.map((w, i) => [r(w), i])), o = []; A.step('Store the reverse of every word.', A.arr('words', W), A.map('reversed word: index', M)); W.forEach((w, i) => { const f = []; for (let c = 0; c <= w.length; c++) { const l = w.slice(0, c), q = w.slice(c); if (P(l) && M[q] !== undefined && M[q] !== i) { o.push([M[q], i]); f.push([M[q], i, `"${l}" is a palindrome and "${q}" is the reverse of word ${M[q]}`]); } if (q && P(q) && M[l] !== undefined && M[l] !== i) { o.push([i, M[l]]); f.push([i, M[l], `"${q}" is a palindrome and "${l}" is the reverse of word ${M[l]}`]); } } if (!f.length) A.step(`"${w}": no split leads to a partner.`, A.arr('words', W, { hl: { [i]: 'cur' } })); f.forEach(([a, b, t], k) => A.step(`"${w}": ${t}. Pair: "${W[a]}" + "${W[b]}".`, A.arr('words', W, { hl: { [a]: 'ok', [b]: 'ok' } }), A.arr('pairs', o.slice(0, o.length - f.length + k + 1).map(p => p.join(', ')), { noIdx: true }))); }); A.step(`${o.length} pairs.`, A.arr('Result', o.map(p => p.join(', ')), { noIdx: true }));
}
A.scenario('Words of different length', '5 words', () => run(['abcd', 'dcba', 'lls', 's', 'sssll']));
A.scenario('With an empty word', '3 words', () => run(['a', '', 'ab']));
'''),

P(num=488, slug="zuma-game", title="Zuma Game", diff="Hard", topic="Backtracking", cls="ZumaGame",
idea="Try useful insertions only: next to a ball of the same colour, or between two equal balls.",
vname="Breadth-first search with pruning",
variants=[dict(
name="Depth-first over all insertions",
idea="Try every ball at every place and keep the best result.",
approach=r'''
**No pruning rules.** The recursion returns the fewest further balls for a board and a hand; a map stores the results, since the same state is reached in many orders.

* Time: **O((n + h)^h · n)** — all sequences of insertions, fewer with the memo.
* Space: **O(number of states)** — the memo and recursion.
''',
tc="exp", sc="exp",
java=r'''
public class ZumaGame {

    private final MyHashMap<String, Integer> memo = new MyHashMap<>();

    public int findMinStep(String board, String hand) {
        char[] h = hand.toCharArray();
        Arrays.sort(h);
        int best = solve(board, new String(h));
        return best > hand.length() ? -1 : best;
    }

    private int solve(String board, String hand) {
        if (board.isEmpty()) return 0;
        if (hand.isEmpty()) return 100;
        String key = board + " " + hand;
        if (memo.containsKey(key)) return memo.get(key);
        int best = 100;
        for (int k = 0; k < hand.length(); k++) {
            if (k > 0 && hand.charAt(k) == hand.charAt(k - 1)) continue;
            String rest = hand.substring(0, k) + hand.substring(k + 1);
            for (int i = 0; i <= board.length(); i++)
                best = Math.min(best, 1 + solve(collapse(board.substring(0, i) + hand.charAt(k) + board.substring(i)), rest));
        }
        memo.put(key, best);
        return best;
    }

    private String collapse(String s) {
        for (int i = 0, j; i < s.length(); i = j) {
            for (j = i; j < s.length() && s.charAt(j) == s.charAt(i); ) j++;
            if (j - i >= 3) return collapse(s.substring(0, i) + s.substring(j));
        }
        return s;
    }
}
''',
trace=r'''
function run(B, H) {
  const col = s => { for (let i = 0, j; i < s.length; i = j) { for (j = i; j < s.length && s[j] === s[i];) j++; if (j - i >= 3) return col(s.slice(0, i) + s.slice(j)); } return s; }, M = new Map(); let shown = 0; A.step('Try every ball at every place.', A.chars('board', B), A.chars('hand', H)); const f = (b, h) => { if (!b) return 0; if (!h) return 100; const K = `${b} ${h}`; if (M.has(K)) return M.get(K); let m = 100, g = ''; for (let k = 0; k < h.length; k++) { if (h[k] === h[k - 1]) continue; for (let i = 0; i <= b.length; i++) { const v = 1 + f(col(b.slice(0, i) + h[k] + b.slice(i)), h.slice(0, k) + h.slice(k + 1)); if (v < m) { m = v; g = `${h[k]} at ${i}`; } } } M.set(K, m); if (shown++ < 24) A.step(m >= 100 ? `Board ${b} with ${h}: no way to clear it.` : `Board ${b} with ${h}: ${m} ball${m > 1 ? 's' : ''}, first ${g}.`, A.chars('board', b), A.chars('hand', h), A.vars({ states: M.size })); return m; }; const r = f(B, [...H].sort().join('')); A.step(`${M.size} states were solved.`, A.vars({ states: M.size })); A.step(r >= 100 ? 'Impossible.' : `${r} balls.`, A.text('Result', r >= 100 ? -1 : r, r >= 100 ? 'bad' : 'ok'));
}
A.scenario('One ball on the board', '"G"', () => run('G', 'GGR'));
A.scenario('Two colours', '"RRBB"', () => run('RRBB', 'RB'));
''',
)],
spec=r'''
Insert balls from `hand` anywhere into the row `board`. Groups of three or more equal neighbours vanish, and this can go on in a chain. Return the fewest balls needed to clear the board, or -1.

**Example**
```
board = "WRRBBW", hand = "RB"      → -1
board = "WWRRBBWW", hand = "WRBRW" → 2
board = "G", hand = "GGGGG"        → 2
```

**Constraints**
* up to `16` balls on the board and `5` in the hand
''',
approach=r'''
**States and useful moves.** A state is the board plus the sorted hand; a breadth-first search finds the fewest moves. Inserting a ball matters only in front of an equal one, or as a separator between two equal balls. Everything else can be postponed. Visited states are stored in a set.

* Time: **O((n + h)^h · n)** — at most `h` insertions, each at one of about `n + h` places; pruning keeps it far smaller.
* Space: **O(number of states)** — the visited states.
''',
tc="exp", sc="exp",
java=r'''
public class ZumaGame {

    public int findMinStep(String board, String hand) {
        char[] h = hand.toCharArray();
        Arrays.sort(h);
        MyHashSet<String> seen = new MyHashSet<>();
        Deque<String[]> queue = new ArrayDeque<>();
        queue.add(new String[]{board, new String(h)});
        for (int steps = 1; !queue.isEmpty(); steps++) {
            for (int left = queue.size(); left > 0; left--) {
                String[] state = queue.poll();
                String b = state[0], balls = state[1];
                for (int k = 0; k < balls.length(); k++) {
                    char c = balls.charAt(k);
                    if (k > 0 && balls.charAt(k - 1) == c) continue;
                    String rest = balls.substring(0, k) + balls.substring(k + 1);
                    for (int i = 0; i < b.length(); i++) {
                        if (i > 0 && b.charAt(i - 1) == c) continue; // same as inserting before this group
                        boolean joins = b.charAt(i) == c, separates = i > 0 && b.charAt(i - 1) == b.charAt(i);
                        if (!joins && !separates) continue;
                        String next = collapse(b.substring(0, i) + c + b.substring(i));
                        if (next.isEmpty()) return steps;
                        if (!rest.isEmpty() && seen.add(next + " " + rest)) queue.add(new String[]{next, rest});
                    }
                }
            }
        }
        return -1;
    }

    private String collapse(String s) {
        for (int i = 0, j; i < s.length(); i = j) {
            for (j = i; j < s.length() && s.charAt(j) == s.charAt(i); ) j++;
            if (j - i >= 3) return collapse(s.substring(0, i) + s.substring(j));
        }
        return s;
    }
}
''',
test=r'''
class ZumaGameTest {

    private final ZumaGame solution = new ZumaGame();

    @Test
    void examples() {
        assertEquals(-1, solution.findMinStep("WRRBBW", "RB"));
        assertEquals(2, solution.findMinStep("WWRRBBWW", "WRBRW"));
        assertEquals(2, solution.findMinStep("G", "GGGGG"));
        assertEquals(2, solution.findMinStep("RRWWRRBBRR", "WB"));
        assertEquals(-1, solution.findMinStep("WWBBWBBWW", "BB"));
    }
}
''',
trace=r'''
function run(B, H) {
  const col = s => { for (let i = 0, j; i < s.length; i = j) { for (j = i; j < s.length && s[j] === s[i];) j++; if (j - i >= 3) return col(s.slice(0, i) + s.slice(j)); } return s; }; const seen = new Set(), Q = [[B, [...H].sort().join(''), []]]; let R = null, n = 0; while (Q.length && !R) { const [b, h, p] = Q.shift(); for (let k = 0; k < h.length && !R; k++) { if (h[k] === h[k - 1]) continue; const r = h.slice(0, k) + h.slice(k + 1); for (let i = 0; i < b.length; i++) { if (b[i - 1] === h[k]) continue; if (b[i] !== h[k] && !(i && b[i - 1] === b[i])) continue; const w = b.slice(0, i) + h[k] + b.slice(i), x = col(w), q = [...p, { w, i, x, r, c: h[k] }]; n++; if (!x) { R = q; break; } if (r && !seen.has(x + ' ' + r)) { seen.add(x + ' ' + r); Q.push([x, r, q]); } } } } A.step('Search level by level for the shortest sequence of insertions.', A.chars('board', B), A.chars('hand', H)); A.step(`${n} insertions were tried, ${seen.size} different states were stored.`, A.vars({ insertions: n, states: seen.size })); if (!R) { const s = [...seen].slice(0, 8); A.step('For example, these states appear, but none can be cleared.', A.arr('board and hand left', s, { noIdx: true })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } R.forEach((m, i) => { A.step(`Insert ${m.c} at ${m.i}.`, A.chars('board', m.w, { hl: { [m.i]: 'ok' } }), A.chars('hand left', m.r)); A.step(m.x === m.w ? 'Nothing vanishes yet.' : m.x ? 'Groups of three vanish.' : 'Everything vanishes in a chain.', A.chars('board', m.x), A.vars({ used: i + 1 })); }); A.step(`${R.length} balls.`, A.text('Result', R.length, 'ok'));
}
A.scenario('Chain reaction', '"WWRRBBWW"', () => run('WWRRBBWW', 'WRBRW'));
A.scenario('Separate first', '"RRWWRRBBRR"', () => run('RRWWRRBBRR', 'WB'));
A.scenario('Not enough balls', '"WRRBBW"', () => run('WRRBBW', 'RB'));
'''),

P(num=1262, slug="greatest-sum-divisible-by-three", title="Greatest Sum Divisible by Three", diff="Medium", topic="Dynamic Programming", cls="GreatestSumDivisibleByThree",
idea="Keep the largest sum for each remainder modulo 3 and extend it by every number.",
vname="Best sum per remainder",
variants=[dict(
name="Remove as little as possible",
idea="Take everything, then repair the remainder with the smallest suitable numbers.",
approach=r'''
**Greedy.** If the total leaves remainder `r`, remove either the smallest number with remainder `r`, or the two smallest with remainder `3 - r`. Track the two smallest numbers for both remainders.

* Time: **O(n)** — one pass.
* Space: **O(1)** — four values.
''',
tc="n", sc="1",
java=r'''
public class GreatestSumDivisibleByThree {

    public int maxSumDivThree(int[] nums) {
        int none = 100_000, sum = 0;
        int[][] small = {{none, none}, {none, none}, {none, none}};
        for (int x : nums) {
            sum += x;
            int[] s = small[x % 3];
            if (x < s[0]) {
                s[1] = s[0];
                s[0] = x;
            } else if (x < s[1]) s[1] = x;
        }
        int r = sum % 3;
        if (r == 0) return sum;
        return Math.max(0, sum - Math.min(small[r][0], small[3 - r][0] + small[3 - r][1]));
    }
}
''',
trace=r'''
function run(a) {
  const s = a.reduce((x, y) => x + y), r = s % 3; A.step(`The sum of all is ${s}, remainder ${r}.`, A.arr('nums', a), A.arr('remainders', a.map(x => x % 3))); if (!r) { A.step('Nothing has to be removed.', A.text('Result', s, 'ok')); return; } const o = a.filter(x => x % 3 === r).sort((x, y) => x - y), t = a.filter(x => x % 3 === 3 - r).sort((x, y) => x - y); A.step(`Remove one number with remainder ${r}: ${o.length ? `the smallest is ${o[0]}` : 'there is none'}.`, A.arr(`remainder ${r}`, o, { noIdx: true, hl: { 0: 'cur' } })); A.step(`Or two numbers with remainder ${3 - r}: ${t.length > 1 ? `${t[0]} + ${t[1]} = ${t[0] + t[1]}` : 'there are not enough'}.`, A.arr(`remainder ${3 - r}`, t, { noIdx: true, hl: { 0: 'cur', 1: 'cur' } })); const m = Math.min(o[0] ?? Infinity, t.length > 1 ? t[0] + t[1] : Infinity); A.step(`The cheaper way costs ${m}.`, A.vars({ sum: s, remove: m })); A.step(`${s} − ${m} = ${s - m}.`, A.text('Result', s - m, 'ok'));
}
A.scenario('Two ways to repair', '[2,6,2,2,7]', () => run([2, 6, 2, 2, 7]));
A.scenario('Leave out one number', '[3,6,5,1,8]', () => run([3, 6, 5, 1, 8]));
''',
)],
spec=r'''
Return the largest sum of elements of `nums` that is divisible by three (0 if nothing fits).

**Example**
```
[3,6,5,1,8] → 18
[4]         → 0
[1,2,3,4,4] → 12
```

**Constraints**
* `1 <= nums.length <= 4 * 10^4`
''',
approach=r'''
**Three states.** `best[r]` is the largest sum with remainder `r`, impossible ones start very low. Each number can be added to all three old sums, which leads to the remainder `(r + x) % 3`.

* Time: **O(n)** — three updates per number.
* Space: **O(1)** — three values.
''',
tc="n", sc="1",
java=r'''
public class GreatestSumDivisibleByThree {

    public int maxSumDivThree(int[] nums) {
        int none = -1_000_000_000;
        int[] best = {0, none, none};
        for (int x : nums) {
            int[] next = best.clone();
            for (int r = 0; r < 3; r++) next[(r + x) % 3] = Math.max(next[(r + x) % 3], best[r] + x);
            best = next;
        }
        return best[0];
    }
}
''',
test=r'''
class GreatestSumDivisibleByThreeTest {

    private final GreatestSumDivisibleByThree solution = new GreatestSumDivisibleByThree();

    @Test
    void examples() {
        assertEquals(18, solution.maxSumDivThree(new int[]{3, 6, 5, 1, 8}));
        assertEquals(0, solution.maxSumDivThree(new int[]{4}));
        assertEquals(12, solution.maxSumDivThree(new int[]{1, 2, 3, 4, 4}));
        assertEquals(15, solution.maxSumDivThree(new int[]{2, 6, 2, 2, 7}));
    }
}
''',
trace=r'''
function run(a) {
  let b = [0, -Infinity, -Infinity]; const S = r => r.map(x => (x === -Infinity ? '–' : x)); A.step('Only the empty sum exists.', A.arr('nums', a), A.arr('best sum for remainder 0, 1, 2', S(b))); a.forEach((x, i) => { const n = b.slice(), hl = {}; b.forEach((s, r) => { const t = (((s + x) % 3) + 3) % 3; if (s > -Infinity && s + x > n[t]) { n[t] = s + x; hl[t] = 'ok'; } }); b = n; A.step(`Try to add ${x}: ${Object.keys(hl).length ? `better for remainder ${Object.keys(hl).join(', ')}` : 'nothing improves'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('best sum for remainder 0, 1, 2', S(b), { hl })); }); A.step(`Largest sum: ${b[0]}.`, A.text('Result', b[0], 'ok'));
}
A.scenario('Leave out one number', '[3,6,5,1,8]', () => run([3, 6, 5, 1, 8]));
A.scenario('Several remainders', '[1,2,3,4,4]', () => run([1, 2, 3, 4, 4]));
'''),

P(num=652, slug="find-duplicate-subtrees", title="Find Duplicate Subtrees", diff="Medium", topic="Tree", cls="DuplicateSubtrees",
idea="A subtree is described by its value and the numbers of its children, so keys stay short.",
vname="Number each kind of subtree", helpers=["TreeNode"],
variants=[dict(
name="Serialize every subtree",
idea="Write each subtree as text and count equal texts.",
approach=r'''
**Full text as key.** The text contains the whole subtree, including marks for missing children. In a chain, the texts together grow quadratically.

* Time: **O(n²)** — building and hashing long texts.
* Space: **O(n²)** — all texts.
''',
tc="n2", sc="n2",
java=r'''
public class DuplicateSubtrees {

    public List<TreeNode> findDuplicateSubtrees(TreeNode root) {
        List<TreeNode> out = new ArrayList<>();
        text(root, new MyHashMap<>(), out);
        return out;
    }

    private String text(TreeNode node, MyHashMap<String, Integer> count, List<TreeNode> out) {
        if (node == null) return "#";
        String s = node.val + "(" + text(node.left, count, out) + "," + text(node.right, count, out) + ")";
        if (count.merge(s, 1, Integer::sum) == 2) out.add(node);
        return s;
    }
}
''',
trace=r'''
function run(v) {
  const r = A.mkTree(v), C = {}, D = {}; A.step('Write each subtree as text; # is a missing child.', A.tree('tree', r)); const t = n => { if (!n) return '#'; const s = `${n.val}(${t(n.left)},${t(n.right)})`; C[s] = (C[s] || 0) + 1; if (C[s] === 2) D[n.id] = 'ok'; A.step(`Node ${n.val}: ${s}${C[s] > 1 ? `, seen ${C[s]} times` : ''}.`, A.tree('tree', r, { hl: { ...D, [n.id]: C[s] > 1 ? 'ok' : 'cur' } }), A.map('count', C, { hl: s })); return s; }; t(r); A.step('The green nodes are duplicates.', A.tree('tree', r, { hl: D }));
}
A.scenario('Two duplicate kinds', '7 nodes', () => run([1, 2, 3, 4, null, 2, 4, null, null, 4]));
''',
)],
spec=r'''
Return one root for each kind of subtree that occurs at least twice (same structure and values).

**Example**
```
[1,2,3,4,null,2,4,null,null,4] → [[2,4],[4]]
[2,1,1]                        → [[1]]
[2,2,2,3,null,3,null]          → [[2,3],[3]]
```

**Constraints**
* up to `5000` nodes, `-200 <= val <= 200`
''',
approach=r'''
**Identifiers.** Process the children first. The triple of left number, value and right number describes the subtree completely; a new triple gets the next free number, 0 means no child. Count each number and report the subtree when the count becomes 2.

* Time: **O(n)** — one short key per node.
* Space: **O(n)** — map, counts and recursion.
''',
tc="n", sc="n",
java=r'''
public class DuplicateSubtrees {

    private MyHashMap<String, Integer> numbers;
    private MyHashMap<Integer, Integer> count;
    private List<TreeNode> out;

    public List<TreeNode> findDuplicateSubtrees(TreeNode root) {
        numbers = new MyHashMap<>();
        count = new MyHashMap<>();
        out = new ArrayList<>();
        number(root);
        return out;
    }

    private int number(TreeNode node) {
        if (node == null) return 0;
        String key = number(node.left) + "," + node.val + "," + number(node.right);
        numbers.putIfAbsent(key, numbers.size() + 1);
        int id = numbers.get(key);
        if (count.merge(id, 1, Integer::sum) == 2) out.add(node);
        return id;
    }
}
''',
test=r'''
class DuplicateSubtreesTest {

    private final DuplicateSubtrees solution = new DuplicateSubtrees();

    private List<String> solve(Integer... v) {
        List<String> out = new ArrayList<>();
        for (TreeNode n : solution.findDuplicateSubtrees(TreeNode.of(v))) out.add(TreeNode.toList(n).toString());
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("[2, 4]", "[4]"), solve(1, 2, 3, 4, null, 2, 4, null, null, 4));
        assertEquals(List.of("[1]"), solve(2, 1, 1));
        assertEquals(List.of("[2, 3]", "[3]"), solve(2, 2, 2, 3, null, 3, null));
        assertEquals(List.of(), solve(1, 2, 3));
    }
}
''',
trace=r'''
function run(v) {
  const r = A.mkTree(v), N = {}, C = {}, D = {}; const id = n => { if (!n) return 0; const k = `${id(n.left)},${n.val},${id(n.right)}`, w = N[k] === undefined; if (w) N[k] = Object.keys(N).length + 1; C[N[k]] = (C[N[k]] || 0) + 1; const t = C[N[k]]; if (t === 2) D[n.id] = 'ok'; A.step(w ? `Node ${n.val}: key ${k} is new and gets number ${N[k]}.` : `Node ${n.val}: key ${k} is number ${N[k]} again${t === 2 ? ', a duplicate' : ''}.`, A.tree('tree', r, { hl: { ...D, [n.id]: w ? 'cur' : 'ok' } }), A.map('key (left, value, right): number', N, { hl: k })); return N[k]; }; A.step('Give equal subtrees the same number, starting at the leaves.', A.tree('tree', r)); id(r); A.step(`${Object.keys(D).length} kind${Object.keys(D).length === 1 ? '' : 's'} of subtree occur${Object.keys(D).length === 1 ? 's' : ''} twice or more.`, A.tree('tree', r, { hl: D }));
}
A.scenario('Two duplicate kinds', '7 nodes', () => run([1, 2, 3, 4, null, 2, 4, null, null, 4]));
A.scenario('Equal halves', '5 nodes', () => run([2, 2, 2, 3, null, 3, null]));
'''),

P(num=541, slug="reverse-string-ii", title="Reverse String II", diff="Easy", topic="Strings", cls="ReverseStringTwo",
idea="Jump forward by 2k and reverse the first k letters of each block.",
vname="Reverse in blocks",
variants=[dict(
name="Build the result piece by piece",
idea="Append each piece of k letters, reversed for even pieces.",
approach=r'''
**Alternate.** Cut the string into pieces of `k` letters. The pieces with an even number are appended in reverse, the others unchanged.

* Time: **O(n)** — each letter is appended once.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class ReverseStringTwo {

    public String reverseStr(String s, int k) {
        StringBuilder out = new StringBuilder();
        for (int from = 0, piece = 0; from < s.length(); from += k, piece++) {
            StringBuilder part = new StringBuilder(s.substring(from, Math.min(from + k, s.length())));
            out.append(piece % 2 == 0 ? part.reverse() : part);
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(s, k) {
  let o = ''; A.step(`Cut into pieces of ${k} letters.`, A.chars('s', s)); for (let f = 0, p = 0; f < s.length; f += k, p++) { const t = s.slice(f, f + k), r = p % 2 ? t : [...t].reverse().join(''); o += r; A.step(`Piece "${t}": ${p % 2 ? 'append it unchanged' : `append it reversed, "${r}"`}.`, A.chars('s', s, { range: [f, Math.min(f + k, s.length) - 1] }), A.chars('result', o)); } A.step(`Result: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Two blocks', '"abcdefg", k = 2', () => run('abcdefg', 2));
''',
)],
spec=r'''
For every `2k` letters from the start, reverse the first `k`. At the end, if fewer than `k` letters are left, reverse them all.

**Example**
```
"abcdefg", k = 2 → "bacdfeg"
"abcd", k = 2    → "bacd"
```

**Constraints**
* `1 <= s.length, k <= 10^4`
''',
approach=r'''
**Two pointers per block.** A block starts at `from`; its reversed part ends at `from + k - 1` or at the end of the string, whichever comes first.

* Time: **O(n)** — each letter moves at most once.
* Space: **O(n)** — the character array.
''',
tc="n", sc="n",
java=r'''
public class ReverseStringTwo {

    public String reverseStr(String s, int k) {
        char[] c = s.toCharArray();
        for (int from = 0; from < c.length; from += 2 * k) {
            for (int i = from, j = Math.min(from + k, c.length) - 1; i < j; i++, j--) {
                char t = c[i];
                c[i] = c[j];
                c[j] = t;
            }
        }
        return new String(c);
    }
}
''',
test=r'''
class ReverseStringTwoTest {

    private final ReverseStringTwo solution = new ReverseStringTwo();

    @Test
    void examples() {
        assertEquals("bacdfeg", solution.reverseStr("abcdefg", 2));
        assertEquals("bacd", solution.reverseStr("abcd", 2));
        assertEquals("cba", solution.reverseStr("abc", 5));
        assertEquals("abc", solution.reverseStr("abc", 1));
    }
}
''',
trace=r'''
function run(s, k) {
  const c = [...s]; A.step(`Blocks of ${2 * k} letters; reverse the first ${k} of each.`, A.chars('s', c)); for (let f = 0; f < c.length; f += 2 * k) { const e = Math.min(f + k, c.length); A.step(`Block from ${f}: reverse positions ${f} to ${e - 1}.`, A.chars('s', c, { range: [f, Math.min(f + 2 * k, c.length) - 1], hl: Object.fromEntries([...Array(e - f).keys()].map(i => [f + i, 'cur'])) })); for (let i = f, j = e - 1; i < j; i++, j--) { [c[i], c[j]] = [c[j], c[i]]; A.step(`Swap positions ${i} and ${j}.`, A.chars('s', c, { hl: { [i]: 'ok', [j]: 'ok' } })); } } A.step(`Result: "${c.join('')}".`, A.text('Result', c.join(''), 'ok'));
}
A.scenario('Two blocks', '"abcdefg", k = 2', () => run('abcdefg', 2));
A.scenario('Short rest', '"abcdefgh", k = 3', () => run('abcdefgh', 3));
'''),

P(num=420, slug="strong-password-checker", title="Strong Password Checker", diff="Hard", topic="Greedy", cls="StrongPassword",
idea="Replacements break runs and add missing kinds at once; use forced deletions where they save the most replacements.",
vname="Combine the three rules",
variants=[dict(
name="Delete one by one from a heap",
idea="Give each forced deletion to the run where it brings the next saving soonest.",
approach=r'''
**Priority queue.** The runs are ordered by `length % 3`: at remainder 0, a single deletion saves a replacement. Each forced deletion shortens the best run by one and puts it back. Afterwards the remaining runs need `length / 3` replacements each.

* Time: **O(n log n)** — up to `n` deletions, each a heap operation.
* Space: **O(n)** — the runs.
''',
tc="nlogn", sc="n",
java=r'''
public class StrongPassword {

    public int strongPasswordChecker(String password) {
        int n = password.length(), kinds = 0, replacements = 0;
        PriorityQueue<Integer> runs = new PriorityQueue<>(Comparator.comparingInt((Integer x) -> x % 3).thenComparingInt(x -> x));
        for (int i = 0, j; i < n; i = j) {
            char c = password.charAt(i);
            kinds |= Character.isLowerCase(c) ? 1 : Character.isUpperCase(c) ? 2 : Character.isDigit(c) ? 4 : 0;
            for (j = i; j < n && password.charAt(j) == c; ) j++;
            if (j - i >= 3) runs.add(j - i);
        }
        int missing = 3 - Integer.bitCount(kinds);
        if (n < 6) return Math.max(6 - n, missing);
        int delete = Math.max(0, n - 20);
        for (int k = 0; k < delete && !runs.isEmpty(); k++) {
            int length = runs.poll() - 1;
            if (length >= 3) runs.add(length);
        }
        for (int length : runs) replacements += length / 3;
        return delete + Math.max(replacements, missing);
    }
}
''',
trace=r'''
function run(p) {
  const n = p.length, m = [/[a-z]/, /[A-Z]/, /[0-9]/].filter(x => !x.test(p)).length; let R = []; for (let i = 0, j; i < n; i = j) { for (j = i; j < n && p[j] === p[i];) j++; if (j - i > 2) R.push(j - i); } const O = () => R.sort((a, b) => a % 3 - b % 3 || a - b), d = n - 20; O(); A.step(`${n} characters: ${d} deletions are forced.`, A.chars('password', p), A.arr('runs, best first', R, { noIdx: true })); for (let k = 1; k <= d && R.length; k++) { const L = R.shift(); if (L > 3) R.push(L - 1); O(); A.step(`Deletion ${k}: shorten the run of ${L} to ${L - 1}${L % 3 === 0 ? ', which saves a replacement' : ''}.`, A.arr('runs, best first', R, { noIdx: true })); } const r = R.reduce((a, L) => a + Math.floor(L / 3), 0); A.step(`The runs left need ${r} replacements; ${m} kind${m === 1 ? ' is' : 's are'} missing.`, A.arr('runs', R, { noIdx: true }), A.vars({ replacements: r, missing: m })); A.step(`${d} + max(${r}, ${m}) = ${d + Math.max(r, m)}.`, A.text('Result', d + Math.max(r, m), 'ok'));
}
A.scenario('Too long', '23 characters', () => run('bbaaaaaaaaaaaaaaacccccc'));
''',
)],
spec=r'''
A strong password has 6 to 20 characters, at least one lower-case letter, one upper-case letter and one digit, and no three equal characters in a row. One step inserts, deletes or replaces a character. Return the fewest steps that make `password` strong.

**Example**
```
"a"        → 5
"aA1"      → 3
"1337C0d3" → 0
```

**Constraints**
* `1 <= password.length <= 50`
''',
approach=r'''
**Three cases.** *Too short:* the answer is `max(6 - n, missing kinds)`; insertions also break runs. *Right length:* a run of length `L` needs `L / 3` replacements, which can supply missing kinds: `max(replacements, missing)`. *Too long:* `n - 20` deletions are forced. Deleting 1 from a run with `L % 3 == 0`, 2 from one with `L % 3 == 1`, and 3 from any other saves one replacement, so use the deletions in this order.

* Time: **O(n)** — one pass and a few loops over the runs.
* Space: **O(n)** — the runs.
''',
tc="n", sc="n",
java=r'''
public class StrongPassword {

    public int strongPasswordChecker(String password) {
        int n = password.length(), lower = 1, upper = 1, digit = 1, replacements = 0;
        int[] runs = new int[3]; // number of long runs by length % 3
        for (int i = 0, j; i < n; i = j) {
            char c = password.charAt(i);
            if (Character.isLowerCase(c)) lower = 0;
            else if (Character.isUpperCase(c)) upper = 0;
            else if (Character.isDigit(c)) digit = 0;
            for (j = i; j < n && password.charAt(j) == c; ) j++;
            if (j - i < 3) continue;
            replacements += (j - i) / 3;
            runs[(j - i) % 3]++;
        }
        int missing = lower + upper + digit;
        if (n < 6) return Math.max(6 - n, missing);
        if (n <= 20) return Math.max(replacements, missing);
        int delete = n - 20, left = delete;
        for (int cost = 1; cost <= 2; cost++) {
            int saved = Math.min(runs[cost - 1], left / cost);
            replacements -= saved;
            left -= saved * cost;
        }
        replacements = Math.max(0, replacements - left / 3);
        return delete + Math.max(replacements, missing);
    }
}
''',
test=r'''
class StrongPasswordTest {

    private final StrongPassword solution = new StrongPassword();

    @Test
    void examples() {
        assertEquals(5, solution.strongPasswordChecker("a"));
        assertEquals(3, solution.strongPasswordChecker("aA1"));
        assertEquals(0, solution.strongPasswordChecker("1337C0d3"));
        assertEquals(2, solution.strongPasswordChecker("aaa111"));
        assertEquals(8, solution.strongPasswordChecker("bbaaaaaaaaaaaaaaacccccc"));
    }
}
''',
trace=r'''
function run(p) {
  const n = p.length, m = [[/[a-z]/, 'lower-case letter'], [/[A-Z]/, 'upper-case letter'], [/[0-9]/, 'digit']].filter(x => !x[0].test(p)).map(x => x[1]); A.step(`${n} characters: ${n < 6 ? 'too short' : n > 20 ? 'too long' : 'the length is fine'}.`, A.chars('password', p)); A.step(m.length ? `Missing: ${m.join(', ')}.` : 'All three kinds are there.', A.chars('password', p), A.vars({ missing: m.length })); const R = [], hl = {}; for (let i = 0, j; i < n; i = j) { for (j = i; j < n && p[j] === p[i];) j++; if (j - i > 2) { R.push(j - i); for (let k = i; k < j; k++) hl[k] = 'bad'; } } let r = R.reduce((a, L) => a + Math.floor(L / 3), 0); A.step(R.length ? `Runs of three or more: lengths ${R.join(', ')}. They need ${r} replacement${r > 1 ? 's' : ''}.` : 'No run of three equal characters.', A.chars('password', p, { hl })); let ans; if (n < 6) { ans = Math.max(6 - n, m.length); A.step(`Insertions fix everything: max(${6 - n}, ${m.length}) = ${ans}.`, A.vars({ 'too short by': 6 - n, missing: m.length })); } else if (n <= 20) { ans = Math.max(r, m.length); A.step(`A replacement can also add a missing kind: max(${r}, ${m.length}) = ${ans}.`, A.vars({ replacements: r, missing: m.length })); } else { const d = n - 20; let l = d; for (let c = 1; c < 3; c++) { const s = Math.min(R.filter(L => L % 3 === c - 1).length, Math.floor(l / c)); r -= s; l -= s * c; A.step(`Runs with remainder ${c - 1}: ${c} deletion${c > 1 ? 's' : ''} save${c > 1 ? '' : 's'} one replacement. Done ${s} time${s === 1 ? '' : 's'}.`, A.vars({ 'deletions left': l, replacements: r })); } r = Math.max(0, r - Math.floor(l / 3)); A.step('For the rest, three deletions save one replacement.', A.vars({ 'forced deletions': d, replacements: r, missing: m.length })); ans = d + Math.max(r, m.length); } A.step(`${ans} steps.`, A.text('Result', ans, 'ok'));
}
A.scenario('Too short', '"aA1"', () => run('aA1'));
A.scenario('Runs and a missing kind', '"aaa111"', () => run('aaa111'));
A.scenario('Too long', '23 characters', () => run('bbaaaaaaaaaaaaaaacccccc'));
'''),
]
