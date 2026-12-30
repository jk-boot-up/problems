PROBLEMS = [
P(num=992, slug="subarrays-with-k-different-integers", title="Subarrays with K Different Integers", diff="Hard", topic="Sliding Window", cls="SubarraysKDistinct",
idea="Counting \"exactly k distinct\" is hard to slide, but \"at most k\" is easy: subtract the two counts.",
vname="At most k minus at most k − 1",
variants=[dict(
name="Extend every start",
idea="From each start, extend to the right and count while the number of distinct values equals k.",
approach=r'''
**Brute force.** For each start, keep a set of seen values while moving the end. Count when it holds exactly `k` values and stop once it holds more.

* Time: **O(n²)** — every start and end.
* Space: **O(n)** — the seen marks.
''',
tc="n2", sc="n",
java=r'''
public class SubarraysKDistinct {

    public int subarraysWithKDistinct(int[] nums, int k) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            boolean[] seen = new boolean[nums.length + 1];
            int distinct = 0;
            for (int j = i; j < nums.length; j++) {
                if (!seen[nums[j]]) {
                    seen[nums[j]] = true;
                    distinct++;
                }
                if (distinct > k) break;
                if (distinct == k) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(a, k) {
  let t = 0; A.step(`From each start, extend until there are more than ${k} distinct values.`, A.arr('nums', a));
  a.forEach((_, i) => { const s = new Set(); let j = i, n = 0; for (; j < a.length; j++) { s.add(a[j]); if (s.size > k) break; if (s.size === k) n++; } t += n; A.step(`Start ${i}: ${n} good subarray${n === 1 ? '' : 's'}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: 'cur', ...(j < a.length ? { [j]: 'bad' } : {}) } }), A.vars({ total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two distinct values', '[1,2,1,2,3], k = 2', () => run([1, 2, 1, 2, 3], 2));
''',
)],
spec=r'''
Return the number of contiguous subarrays of `nums` that contain **exactly** `k` different integers.

**Example**
```
[1,2,1,2,3], k = 2 → 7
[1,2,1,3,4], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i], k <= nums.length`
''',
approach=r'''
**Exactly = at most − at most.** For a fixed right end, the smallest left end with at most `k` distinct values only moves right, and every start from there on is
valid: that adds `right - left + 1` subarrays. Run this for `k` and for `k - 1`; the difference is the count with exactly `k`.

* Time: **O(n)** — two sliding passes.
* Space: **O(n)** — a counter per value.
''',
tc="n", sc="n",
java=r'''
public class SubarraysKDistinct {

    public int subarraysWithKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private int atMost(int[] nums, int k) {
        int[] count = new int[nums.length + 1];
        int left = 0, distinct = 0, total = 0;
        for (int right = 0; right < nums.length; right++) {
            if (count[nums[right]]++ == 0) distinct++;
            while (distinct > k) if (--count[nums[left++]] == 0) distinct--;
            total += right - left + 1;
        }
        return total;
    }
}
''',
test=r'''
class SubarraysKDistinctTest {

    private final SubarraysKDistinct solution = new SubarraysKDistinct();

    @Test
    void examples() {
        assertEquals(7, solution.subarraysWithKDistinct(new int[]{1, 2, 1, 2, 3}, 2));
        assertEquals(3, solution.subarraysWithKDistinct(new int[]{1, 2, 1, 3, 4}, 3));
        assertEquals(1, solution.subarraysWithKDistinct(new int[]{1}, 1));
        assertEquals(6, solution.subarraysWithKDistinct(new int[]{2, 2, 2}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  const most = K => { const c = {}; let l = 0, t = 0; a.forEach((v, r) => { c[v] = (c[v] || 0) + 1; while (Object.keys(c).length > K) { if (!--c[a[l]]) delete c[a[l]]; l++; } t += r - l + 1; A.step(l > r ? `At most ${K}: no valid window ends at index ${r}.` : `At most ${K} distinct: ending at index ${r}, any start from ${l} works, adding ${r - l + 1}.`, A.arr('nums', a, { range: [l, r], hl: { [r]: 'cur' } }), A.map('counts in window', c), A.vars({ [`at most ${K}`]: t })); }); return t; };
  A.step(`Count windows with at most ${k} distinct values, then with at most ${k - 1}.`, A.arr('nums', a)); const x = most(k), y = most(k - 1);
  A.step(`Exactly ${k}: ${x} − ${y} = ${x - y}.`, A.text('Result', x - y, 'ok'));
}
A.scenario('Two distinct values', '[1,2,1,2,3], k = 2', () => run([1, 2, 1, 2, 3], 2));
A.scenario('Three distinct values', '[1,2,1,3,4], k = 3', () => run([1, 2, 1, 3, 4], 3));
'''),

P(num=907, slug="sum-of-subarray-minimums", title="Sum of Subarray Minimums", diff="Medium", topic="Monotonic Stack", cls="SumSubarrayMins",
idea="Ask how many subarrays each element is the minimum of, instead of finding the minimum of each subarray.",
vname="Monotonic stack of contributions",
variants=[dict(
name="Running minimum from every start",
idea="Extend each start to the right, keeping the minimum so far and adding it each time.",
approach=r'''
**Brute force.** For a fixed start, the minimum of the subarray ending at `j` is the smaller of the previous minimum and `arr[j]`.

* Time: **O(n²)** — every subarray once.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SumSubarrayMins {

    public int sumSubarrayMins(int[] arr) {
        long sum = 0;
        for (int i = 0; i < arr.length; i++) {
            int min = arr[i];
            for (int j = i; j < arr.length; j++) {
                min = Math.min(min, arr[j]);
                sum += min;
            }
        }
        return (int) (sum % 1_000_000_007);
    }
}
''',
trace=r'''
function run(a) {
  let sum = 0; A.step('Extend every start to the right and track the minimum.', A.arr('arr', a));
  for (let i = 0; i < a.length; i++) { let m = a[i]; for (let j = i; j < a.length; j++) { m = Math.min(m, a[j]); sum += m; A.step(`Subarray ${i}..${j}: minimum ${m}.`, A.arr('arr', a, { range: [i, j], hl: { [j]: 'cur' } }), A.vars({ min: m, sum })); } }
  A.step(`Sum: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('LeetCode example', '[3,1,2,4]', () => run([3, 1, 2, 4]));
''',
)],
spec=r'''
Return the sum of `min(b)` over every contiguous subarray `b` of `arr`, modulo `10^9 + 7`.

**Example**
```
[3,1,2,4]        → 17   (3+1+2+4 + 1+1+2 + 1+1 + 1)
[11,81,94,43,3]  → 444
```

**Constraints**
* `1 <= arr.length, arr[i] <= 3 * 10^4`
''',
approach=r'''
**Contribution of each element.** `arr[i]` is the minimum of all subarrays that stay between the previous smaller element at `l` and the next smaller-or-equal element at
`r`: `(i - l) * (r - i)` of them. A stack of rising values finds both borders: when an element is popped, the new element is its right border and
the one below it on the stack is its left border. Treating equal values as smaller on only one side avoids double counting.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class SumSubarrayMins {

    public int sumSubarrayMins(int[] arr) {
        int n = arr.length, top = -1;
        int[] stack = new int[n];
        long sum = 0;
        for (int r = 0; r <= n; r++) {
            while (top >= 0 && (r == n || arr[stack[top]] >= arr[r])) {
                int i = stack[top--], l = top >= 0 ? stack[top] : -1;
                sum += (long) arr[i] * (i - l) * (r - i);
            }
            if (r < n) stack[++top] = r;
        }
        return (int) (sum % 1_000_000_007);
    }
}
''',
test=r'''
class SumSubarrayMinsTest {

    private final SumSubarrayMins solution = new SumSubarrayMins();

    @Test
    void examples() {
        assertEquals(17, solution.sumSubarrayMins(new int[]{3, 1, 2, 4}));
        assertEquals(444, solution.sumSubarrayMins(new int[]{11, 81, 94, 43, 3}));
        assertEquals(12, solution.sumSubarrayMins(new int[]{2, 2, 2}));
        assertEquals(5, solution.sumSubarrayMins(new int[]{5}));
    }
}
''',
trace=r'''
function run(a) {
  const st = []; let sum = 0; A.step('Keep a stack of rising values. Popping a value reveals both of its borders.', A.arr('arr', a), A.stack('stack (values)', []));
  for (let r = 0; r <= a.length; r++) { while (st.length && (r === a.length || a[st.at(-1)] >= a[r])) { const i = st.pop(), l = st.length ? st.at(-1) : -1, c = (i - l) * (r - i); sum += a[i] * c; A.step(`${a[i]} is the minimum of ${i - l} × ${r - i} = ${c} subarrays: add ${a[i] * c}.`, A.arr('arr', a, { range: [l + 1, r - 1], hl: { [i]: 'ok', ...(r < a.length ? { [r]: 'bad' } : {}) } }), A.stack('stack (values)', st.map(x => a[x])), A.vars({ sum })); } if (r < a.length) { st.push(r); A.step(`Push ${a[r]}.`, A.arr('arr', a, { hl: { [r]: 'cur' } }), A.stack('stack (values)', st.map(x => a[x])), A.vars({ sum })); } }
  A.step(`The sum of all minimums is ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('LeetCode example', '[3,1,2,4]', () => run([3, 1, 2, 4]));
A.scenario('Equal values', '[2,2,2]', () => run([2, 2, 2]));
'''),

P(num=1423, slug="maximum-points-you-can-obtain-from-cards", title="Maximum Points You Can Obtain from Cards", diff="Medium", topic="Sliding Window", cls="MaxPointsFromCards",
idea="Taking k cards from the ends leaves one contiguous block of n − k cards; make that block as cheap as possible.",
vname="Window over the cards you leave",
variants=[dict(
name="Recursion on both ends",
idea="Try the left card and the right card at every step.",
approach=r'''
**Try everything.** `take(l, r, k)` is the better of taking card `l` or card `r` and solving the rest.

* Time: **O(2^k)** — two choices per step.
* Space: **O(k)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MaxPointsFromCards {

    public int maxScore(int[] cardPoints, int k) {
        return take(cardPoints, 0, cardPoints.length - 1, k);
    }

    private int take(int[] c, int l, int r, int k) {
        if (k == 0) return 0;
        return Math.max(c[l] + take(c, l + 1, r, k - 1), c[r] + take(c, l, r - 1, k - 1));
    }
}
''',
trace=r'''
function run(a, k) {
  let best = 0; A.step(`Each of the ${k} steps has two choices, so there are ${2 ** k} orders.`, A.arr('cards', a));
  (function f(l, r, left, s, w) { if (!left) { best = Math.max(best, s); A.step(`${w}: ${s} points.`, A.arr('cards', a, { hl: Object.fromEntries(a.map((_, i) => [i, i < l || i > r ? 'ok' : ''])) }), A.vars({ best })); return; } f(l + 1, r, left - 1, s + a[l], w + 'L'); f(l, r - 1, left - 1, s + a[r], w + 'R'); })(0, a.length - 1, k, 0, '');
  A.step(`Best score: ${best}. Many orders reached the same cards.`, A.text('Result', best, 'ok'));
}
A.scenario('Right side wins', '[1,2,3,4,5,6,1], k = 3', () => run([1, 2, 3, 4, 5, 6, 1], 3));
''',
)],
spec=r'''
Cards lie in a row. In each of exactly `k` steps you take one card from either end. Return the maximum total of `cardPoints` you can collect.

**Example**
```
[1,2,3,4,5,6,1],  k = 3 → 12
[2,2,2],          k = 2 → 4
[9,7,7,9,7,7,9],  k = 7 → 55
```

**Constraints**
* `1 <= k <= cardPoints.length <= 10^5`
''',
approach=r'''
**Trade one end for the other.** Start with the first `k` cards. Then give back the last of them and take a card from the right end instead, one at a time. These are all
`k + 1` possible splits; keep the best sum.

* Time: **O(k)** — one swap per split.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaxPointsFromCards {

    public int maxScore(int[] cardPoints, int k) {
        int sum = 0;
        for (int i = 0; i < k; i++) sum += cardPoints[i];
        int best = sum;
        for (int back = 1; back <= k; back++) {
            sum += cardPoints[cardPoints.length - back] - cardPoints[k - back];
            best = Math.max(best, sum);
        }
        return best;
    }
}
''',
test=r'''
class MaxPointsFromCardsTest {

    private final MaxPointsFromCards solution = new MaxPointsFromCards();

    @Test
    void examples() {
        assertEquals(12, solution.maxScore(new int[]{1, 2, 3, 4, 5, 6, 1}, 3));
        assertEquals(4, solution.maxScore(new int[]{2, 2, 2}, 2));
        assertEquals(55, solution.maxScore(new int[]{9, 7, 7, 9, 7, 7, 9}, 7));
        assertEquals(202, solution.maxScore(new int[]{1, 79, 80, 1, 1, 1, 200, 1}, 3));
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length; let s = a.slice(0, k).reduce((x, y) => x + y), best = s; const hl = f => Object.fromEntries(a.map((_, i) => [i, i < f || i >= n - (k - f) ? 'ok' : '']));
  A.step(`Take the first ${k} cards: ${s} points.`, A.arr('cards', a, { hl: hl(k) }), A.vars({ sum: s, best }));
  for (let b = 1; b <= k; b++) { s += a[n - b] - a[k - b]; best = Math.max(best, s); A.step(`Give back ${a[k - b]} on the left, take ${a[n - b]} on the right: ${s}.`, A.arr('cards', a, { hl: { ...hl(k - b), [n - b]: 'cur' } }), A.vars({ sum: s, best })); }
  A.step(`Best score: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Right side wins', '[1,2,3,4,5,6,1], k = 3', () => run([1, 2, 3, 4, 5, 6, 1], 3));
A.scenario('A big card near the end', '[1,79,80,1,1,1,200,1], k = 3', () => run([1, 79, 80, 1, 1, 1, 200, 1], 3));
'''),

P(num=1944, slug="number-of-visible-people-in-a-queue", title="Number of Visible People in a Queue", diff="Hard", topic="Monotonic Stack", cls="VisiblePeopleInQueue",
idea="Going from right to left, keep only people who are not hidden behind someone taller.",
vname="Monotonic stack from the right",
variants=[dict(
name="Look right from everyone",
idea="For each person walk to the right, counting everyone taller than all people passed so far.",
approach=r'''
**Simulate looking.** Keep the tallest height between. Person `j` is visible if taller than that; stop after the first person taller than the viewer.

* Time: **O(n²)** — one walk per person.
* Space: **O(1)** — besides the answer.
''',
tc="n2", sc="1",
java=r'''
public class VisiblePeopleInQueue {

    public int[] canSeePersonsCount(int[] heights) {
        int n = heights.length;
        int[] seen = new int[n];
        for (int i = 0; i < n; i++) {
            int tallest = 0;
            for (int j = i + 1; j < n && tallest < heights[i]; j++) {
                if (heights[j] > tallest) {
                    seen[i]++;
                    tallest = heights[j];
                }
            }
        }
        return seen;
    }
}
''',
trace=r'''
function run(h) {
  const ans = []; A.step('Everyone looks to the right until someone taller blocks the view.', A.arr('heights', h));
  h.forEach((x, i) => { let t = 0; const hl = { [i]: 'cur' }; let c = 0; for (let j = i + 1; j < h.length && t < x; j++) if (h[j] > t) { t = h[j]; hl[j] = 'ok'; c++; } else hl[j] = 'bad'; ans.push(c); A.step(`${x} sees ${c} ${c === 1 ? 'person' : 'people'}. Red ones are hidden.`, A.arr('heights', h, { hl }), A.arr('answer', ans)); });
  A.step(`Answer: [${ans}].`, A.arr('Result', ans));
}
A.scenario('LeetCode example', '[10,6,8,5,11,9]', () => run([10, 6, 8, 5, 11, 9]));
''',
)],
spec=r'''
People with distinct `heights` stand in a queue. Person `i` sees person `j > i` if everyone between them is shorter than both. Return how many people each one sees
to their right.

**Example**
```
[10,6,8,5,11,9] → [3,1,2,1,1,0]
[5,1,2,3,10]    → [4,1,1,1,0]
```

**Constraints**
* `1 <= n <= 10^5`, heights are distinct
''',
approach=r'''
**Who is still visible?** Scan from the right with a stack whose top is the nearest person. The current person sees everyone shorter on the stack, one after another, and
those become hidden for people further left, so pop them. If someone taller remains, that person is seen too and blocks the rest.

* Time: **O(n)** — each person is pushed and popped once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class VisiblePeopleInQueue {

    public int[] canSeePersonsCount(int[] heights) {
        int n = heights.length, top = -1;
        int[] seen = new int[n], stack = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            while (top >= 0 && stack[top] < heights[i]) {
                top--;
                seen[i]++;
            }
            if (top >= 0) seen[i]++;
            stack[++top] = heights[i];
        }
        return seen;
    }
}
''',
test=r'''
class VisiblePeopleInQueueTest {

    private final VisiblePeopleInQueue solution = new VisiblePeopleInQueue();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 1, 2, 1, 1, 0}, solution.canSeePersonsCount(new int[]{10, 6, 8, 5, 11, 9}));
        assertArrayEquals(new int[]{4, 1, 1, 1, 0}, solution.canSeePersonsCount(new int[]{5, 1, 2, 3, 10}));
        assertArrayEquals(new int[]{0}, solution.canSeePersonsCount(new int[]{4}));
        assertArrayEquals(new int[]{1, 1, 0}, solution.canSeePersonsCount(new int[]{3, 2, 1}));
    }
}
''',
trace=r'''
function run(h) {
  const st = [], ans = new Array(h.length).fill('·'); A.step('Go from right to left. The stack holds the people who can still be seen.', A.arr('heights', h), A.stack('stack', st));
  for (let i = h.length - 1; i >= 0; i--) { const p = []; while (st.length && st.at(-1) < h[i]) p.push(st.pop()); const t = st.at(-1); ans[i] = p.length + (t ? 1 : 0); st.push(h[i]); A.step(`${h[i]} sees ${[...p, ...(t ? [t] : [])].join(', ') || 'nobody'}${t ? `; ${t} is taller and blocks the rest` : ''}.`, A.arr('heights', h, { hl: { [i]: 'cur', ...Object.fromEntries(p.map(x => [h.indexOf(x), 'ok'])), ...(t ? { [h.indexOf(t)]: 'alt' } : {}) } }), A.stack('stack', st), A.arr('answer', ans)); }
  A.step(`Answer: [${ans}].`, A.arr('Result', ans));
}
A.scenario('LeetCode example', '[10,6,8,5,11,9]', () => run([10, 6, 8, 5, 11, 9]));
A.scenario('Rising heights', '[5,1,2,3,10]', () => run([5, 1, 2, 3, 10]));
'''),

P(num=696, slug="count-binary-substrings", title="Count Binary Substrings", diff="Easy", topic="Strings", cls="CountBinarySubstrings",
idea="Two neighbouring runs of lengths a and b contain exactly min(a, b) valid substrings.",
vname="Compare neighbouring runs",
variants=[dict(
name="Expand around every border",
idea="At each place where the digit changes, expand outwards while both sides stay uniform.",
approach=r'''
**Expand.** Every valid substring is centred on a border. From each border step left and right as long as the characters match the two sides.

* Time: **O(n)** — in total the expansions cannot exceed the run lengths; each is at most O(n).
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CountBinarySubstrings {

    public int countBinarySubstrings(String s) {
        int total = 0;
        for (int i = 1; i < s.length(); i++) {
            char left = s.charAt(i - 1), right = s.charAt(i);
            if (left == right) continue;
            for (int a = i - 1, b = i; a >= 0 && b < s.length() && s.charAt(a) == left && s.charAt(b) == right; a--, b++) total++;
        }
        return total;
    }
}
''',
trace=r'''
function run(s) {
  let t = 0; A.step('Look for places where the digit changes.', A.chars('s', s));
  for (let i = 1; i < s.length; i++) { if (s[i] === s[i - 1]) continue; for (let a = i - 1, b = i; a >= 0 && b < s.length && s[a] === s[i - 1] && s[b] === s[i]; a--, b++) { t++; A.step(`"${s.slice(a, b + 1)}" is balanced.`, A.chars('s', s, { range: [a, b], hl: { [a]: 'ok', [b]: 'ok' } }), A.vars({ total: t })); } }
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Pairs of digits', '"00110011"', () => run('00110011'));
''',
)],
spec=r'''
Count the substrings of a binary string `s` that have equally many 0s and 1s with all 0s together and all 1s together. Repeated substrings count each time.

**Example**
```
"00110011" → 6   (0011, 01, 1100, 10, 0011, 01)
"10101"    → 4
```

**Constraints**
* `1 <= s.length <= 10^5`
''',
approach=r'''
**Runs.** A valid substring sits across one border between runs, taking the same number of characters from each side, from 1 up to the shorter run. So add
`min(previous run, current run)` at every border. Only the last two run lengths are needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CountBinarySubstrings {

    public int countBinarySubstrings(String s) {
        int previous = 0, current = 1, total = 0;
        for (int i = 1; i < s.length(); i++) {
            if (s.charAt(i) == s.charAt(i - 1)) current++;
            else {
                total += Math.min(previous, current);
                previous = current;
                current = 1;
            }
        }
        return total + Math.min(previous, current);
    }
}
''',
test=r'''
class CountBinarySubstringsTest {

    private final CountBinarySubstrings solution = new CountBinarySubstrings();

    @Test
    void examples() {
        assertEquals(6, solution.countBinarySubstrings("00110011"));
        assertEquals(4, solution.countBinarySubstrings("10101"));
        assertEquals(0, solution.countBinarySubstrings("000"));
        assertEquals(3, solution.countBinarySubstrings("00011111"));
    }
}
''',
trace=r'''
function run(s) {
  const R = s.match(/0+|1+/g); let at = 0, t = 0; A.step(`Split into runs: ${R.join(' | ')}.`, A.chars('s', s), A.arr('run lengths', R.map(r => r.length)));
  R.forEach((r, i) => { if (i) { const p = R[i - 1].length, m = Math.min(p, r.length); t += m; A.step(`Border between "${R[i - 1]}" and "${r}": ${m} substring${m === 1 ? '' : 's'}.`, A.chars('s', s, { range: [at - m, at + m - 1], hl: { [at - 1]: 'cur', [at]: 'cur' } }), A.arr('run lengths', R.map(x => x.length), { hl: { [i - 1]: 'sel', [i]: 'sel' } }), A.vars({ total: t })); } at += r.length; });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Pairs of digits', '"00110011"', () => run('00110011'));
A.scenario('Uneven runs', '"0001111100"', () => run('0001111100'));
'''),

P(num=3161, slug="block-placement-queries", title="Block Placement Queries", diff="Hard", topic="Segment Tree", cls="BlockPlacementQueries",
idea="Store at each obstacle the free space just before it; a block fits if the largest gap up to x, or the last partial gap, is big enough.",
vname="Sorted obstacles with a tree of gaps",
variants=[dict(
name="Walk over the obstacles",
idea="Keep obstacles sorted and, for each question, walk from 0 to x looking for a big enough gap.",
approach=r'''
**Direct scan.** A `TreeSet` keeps the obstacles in order. For a question, visit those up to `x`, compare consecutive distances with `sz`, and check the last stretch.

* Time: **O(q²)** — a question may pass every obstacle.
* Space: **O(q)** — the obstacles.
''',
tc="n2", sc="n",
java=r'''
public class BlockPlacementQueries {

    public List<Boolean> getResults(int[][] queries) {
        TreeSet<Integer> obstacles = new TreeSet<>();
        List<Boolean> answers = new ArrayList<>();
        for (int[] q : queries) {
            if (q[0] == 1) {
                obstacles.add(q[1]);
                continue;
            }
            int last = 0;
            boolean fits = false;
            for (int o : obstacles.headSet(q[1], true)) {
                fits |= o - last >= q[2];
                last = o;
            }
            answers.add(fits || q[1] - last >= q[2]);
        }
        return answers;
    }
}
''',
trace=r'''
function run(qs) {
  const ob = [], out = []; A.step('Keep the obstacles sorted.', A.arr('obstacles', ob, { noIdx: true }));
  for (const [t, x, sz] of qs) { if (t === 1) { ob.push(x); ob.sort((a, b) => a - b); A.step(`Build at ${x}.`, A.arr('obstacles', ob, { noIdx: true, hl: { [ob.indexOf(x)]: 'cur' } })); } else { const pts = [0, ...ob.filter(o => o <= x), x], g = pts.slice(1).map((p, i) => p - pts[i]), ok = g.some(v => v >= sz); out.push(ok); A.step(`Within 0..${x} the gaps are ${g.join(', ')}. Size ${sz} ${ok ? 'fits' : 'does not fit'}.`, A.arr('obstacles', ob, { noIdx: true }), A.arr('gaps', g, { noIdx: true, hl: Object.fromEntries(g.map((v, i) => [i, v >= sz ? 'ok' : 'bad'])) })); } }
  A.step('All queries answered.', A.arr('Result', out, { noIdx: true }));
}
A.scenario('A gap is split', '5 queries', () => run([[1, 7], [2, 7, 6], [1, 2], [2, 7, 5], [2, 7, 6]]));
''',
)],
spec=r'''
On a number line starting at 0, handle two kinds of query: `[1, x]` builds an obstacle at `x`; `[2, x, sz]` asks whether a block of size `sz` can be placed somewhere within
`[0, x]` without crossing an obstacle (touching is fine). Return the answers to the second kind.

**Example**
```
[[1,2],[2,3,3],[2,3,1],[2,2,2]]         → [false,true,true]
[[1,7],[2,7,6],[1,2],[2,7,5],[2,7,6]]   → [true,true,false]
```

**Constraints**
* `1 <= queries.length <= 1.5 * 10^5`, `x, sz <= 5 * 10^4`
''',
approach=r'''
**Gaps in a segment tree.** A sorted set holds the obstacles. At each obstacle `p`, the tree stores its distance to the previous one. Building at `x` splits one gap: position
`x` gets `x - prev`, and the next obstacle gets `next - x`. For a question, the space is either a full gap ending at an obstacle `<= x` (a
prefix maximum) or the rest between the last obstacle and `x`.

* Time: **O(q log M)** — `M` is the largest coordinate.
* Space: **O(M)** — the tree.
''',
tc="nlogn", sc="n",
java=r'''
public class BlockPlacementQueries {

    private int size = 1;
    private int[] tree;

    public List<Boolean> getResults(int[][] queries) {
        int max = 0;
        for (int[] q : queries) max = Math.max(max, q[1]);
        size = 1;
        while (size <= max) size *= 2;
        tree = new int[2 * size];
        TreeSet<Integer> obstacles = new TreeSet<>(List.of(0));
        List<Boolean> answers = new ArrayList<>();
        for (int[] q : queries) {
            int x = q[1];
            if (q[0] == 1) {
                Integer next = obstacles.higher(x);
                set(x, x - obstacles.lower(x));
                if (next != null) set(next, next - x);
                obstacles.add(x);
            } else {
                int last = obstacles.floor(x);
                answers.add(Math.max(x - last, maxUpTo(last)) >= q[2]);
            }
        }
        return answers;
    }

    private void set(int i, int gap) {
        for (tree[i += size] = gap; i > 1; i /= 2) tree[i / 2] = Math.max(tree[i], tree[i ^ 1]);
    }

    private int maxUpTo(int r) {
        int best = 0;
        for (int l = size, h = r + size + 1; l < h; l /= 2, h /= 2) {
            if (l % 2 == 1) best = Math.max(best, tree[l++]);
            if (h % 2 == 1) best = Math.max(best, tree[--h]);
        }
        return best;
    }
}
''',
test=r'''
class BlockPlacementQueriesTest {

    private final BlockPlacementQueries solution = new BlockPlacementQueries();

    @Test
    void examples() {
        assertEquals(List.of(false, true, true), solution.getResults(new int[][]{{1, 2}, {2, 3, 3}, {2, 3, 1}, {2, 2, 2}}));
        assertEquals(List.of(true, true, false), solution.getResults(new int[][]{{1, 7}, {2, 7, 6}, {1, 2}, {2, 7, 5}, {2, 7, 6}}));
        assertEquals(List.of(true, false), solution.getResults(new int[][]{{2, 4, 4}, {2, 4, 5}}));
    }
}
''',
trace=r'''
function run(qs) {
  const M = Math.max(...qs.map(q => q[1])), ob = [0], gap = new Array(M + 1).fill(0), out = []; const V = hl => A.arr('gap before obstacle at', gap, { hl: { ...Object.fromEntries(ob.map(o => [o, 'alt'])), ...hl } });
  A.step('Obstacle positions are purple. Each stores the free space before it.', V({}));
  for (const [t, x, sz] of qs) {
    if (t === 1) { const p = Math.max(...ob.filter(o => o < x)), n = Math.min(...ob.filter(o => o > x)); gap[x] = x - p; ob.push(x); if (n < Infinity) gap[n] = n - x; A.step(`Build at ${x}: the gap before it is ${x - p}${n < Infinity ? `, and the gap before ${n} shrinks to ${n - x}` : ''}.`, V({ [x]: 'cur' })); }
    else { const p = Math.max(...ob.filter(o => o <= x)), full = Math.max(...gap.slice(0, p + 1)), ok = Math.max(full, x - p) >= sz; out.push(ok); A.step(`Size ${sz} within 0..${x}? Largest full gap ${full}, space after the last obstacle ${x - p}: ${ok ? 'yes' : 'no'}.`, V({ [p]: 'sel' }), A.arr('answers', out, { noIdx: true })); }
  }
  A.step('All queries answered.', A.arr('Result', out, { noIdx: true }));
}
A.scenario('One obstacle', '4 queries', () => run([[1, 2], [2, 3, 3], [2, 3, 1], [2, 2, 2]]));
A.scenario('A gap is split', '5 queries', () => run([[1, 7], [2, 7, 6], [1, 2], [2, 7, 5], [2, 7, 6]]));
'''),

P(num=924, slug="minimize-malware-spread", title="Minimize Malware Spread", diff="Hard", topic="Union Find", cls="MinimizeMalwareSpread",
idea="Removing a node only helps if it is the sole infected node of its component; pick the largest such component.",
vname="Component sizes and infected counts",
variants=[dict(
name="Simulate every removal",
idea="Leave out each infected node in turn, spread the malware, and count.",
approach=r'''
**Brute force.** For each candidate, run a graph search from all other infected nodes and count the reached nodes. Trying candidates in increasing order settles ties.

* Time: **O(k · n²)** — one search over the matrix per infected node.
* Space: **O(n)** — visited marks.
''',
tc="exp", sc="n",
java=r'''
public class MinimizeMalwareSpread {

    public int minMalwareSpread(int[][] graph, int[] initial) {
        int[] nodes = initial.clone();
        Arrays.sort(nodes);
        int best = nodes[0], fewest = Integer.MAX_VALUE;
        for (int removed : nodes) {
            boolean[] sick = new boolean[graph.length];
            int count = 0;
            for (int x : nodes) if (x != removed) count += spread(graph, x, sick);
            if (count < fewest) {
                fewest = count;
                best = removed;
            }
        }
        return best;
    }

    private int spread(int[][] graph, int x, boolean[] sick) {
        if (sick[x]) return 0;
        sick[x] = true;
        int count = 1;
        for (int y = 0; y < graph.length; y++) if (graph[x][y] == 1) count += spread(graph, y, sick);
        return count;
    }
}
''',
trace=r'''
function run(n, ed, init) {
  const nodes = [...Array(n).keys()].map(i => ({ id: i })); let best = -1, few = Infinity; A.step('Cure each infected node in turn and let the malware spread.', A.graph('network', nodes, ed, { hl: Object.fromEntries(init.map(x => [x, 'bad'])) }));
  for (const r of init.slice().sort((a, b) => a - b)) { const s = new Set(), st = init.filter(x => x !== r); st.forEach(x => s.add(x)); while (st.length) { const x = st.pop(); ed.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y >= 0 && !s.has(y)) { s.add(y); st.push(y); } }); } if (s.size < few) { few = s.size; best = r; } A.step(`Without ${r}, ${s.size} node${s.size === 1 ? '' : 's'} end up infected.`, A.graph('network', nodes, ed, { hl: { ...Object.fromEntries([...s].map(x => [x, 'bad'])), ...(s.has(r) ? {} : { [r]: 'ok' }) } }), A.vars({ best, fewest: few })); }
  A.step(`Remove node ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Save the larger component', '6 nodes', () => run(6, [[0, 1], [2, 3], [3, 4]], [0, 2]));
''',
)],
spec=r'''
Malware spreads from the nodes in `initial` through all connected nodes of an undirected `graph` (adjacency matrix). Remove exactly one node from `initial` so that the fewest
nodes end up infected. Return it; on ties return the smallest index.

**Example**
```
[[1,1,0],[1,1,0],[0,0,1]], initial = [0,1] → 0
[[1,0,0],[0,1,0],[0,0,1]], initial = [0,2] → 0
[[1,1,1],[1,1,1],[1,1,1]], initial = [1,2] → 1
```

**Constraints**
* `2 <= n <= 300`
''',
approach=r'''
**Think in components.** Union connected nodes. If a component has two infected nodes, it falls either way. If it has exactly one, removing that node saves the entire
component. Go through `initial` and take the node saving the most, preferring the smaller index. If nobody saves anything, that is just the
smallest index.

* Time: **O(n²)** — reading the matrix.
* Space: **O(n)** — the union–find.
''',
tc="n2", sc="n",
java=r'''
public class MinimizeMalwareSpread {

    public int minMalwareSpread(int[][] graph, int[] initial) {
        int n = graph.length;
        int[] parent = new int[n], size = new int[n], infected = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++) if (graph[i][j] == 1) parent[find(parent, i)] = find(parent, j);
        for (int i = 0; i < n; i++) size[find(parent, i)]++;
        for (int x : initial) infected[find(parent, x)]++;
        int best = -1, saved = -1;
        for (int x : initial) {
            int root = find(parent, x), s = infected[root] == 1 ? size[root] : 0;
            if (s > saved || s == saved && x < best) {
                saved = s;
                best = x;
            }
        }
        return best;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class MinimizeMalwareSpreadTest {

    private final MinimizeMalwareSpread solution = new MinimizeMalwareSpread();

    @Test
    void examples() {
        assertEquals(0, solution.minMalwareSpread(new int[][]{{1, 1, 0}, {1, 1, 0}, {0, 0, 1}}, new int[]{0, 1}));
        assertEquals(0, solution.minMalwareSpread(new int[][]{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, new int[]{0, 2}));
        assertEquals(1, solution.minMalwareSpread(new int[][]{{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}, new int[]{1, 2}));
        assertEquals(2, solution.minMalwareSpread(new int[][]{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 1}, {0, 0, 1, 1}}, new int[]{0, 2}));
    }
}
''',
trace=r'''
function run(n, ed, init) {
  const comp = []; const seen = new Set(), nodes = [...Array(n).keys()].map(i => ({ id: i })), sick = Object.fromEntries(init.map(x => [x, 'bad']));
  A.step(`Red nodes are infected: ${init.join(', ')}. Which one should be cured?`, A.graph('network', nodes, ed, { hl: sick }));
  for (let i = 0; i < n; i++) if (!seen.has(i)) { const c = [], st = [i]; seen.add(i); while (st.length) { const x = st.pop(); c.push(x); ed.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y >= 0 && !seen.has(y)) { seen.add(y); st.push(y); } }); } comp.push(c); const inf = c.filter(x => init.includes(x)); A.step(`Component {${c}}: size ${c.length}, ${inf.length} infected. ${inf.length === 1 ? `Curing ${inf[0]} saves it.` : inf.length ? 'One cure cannot save it.' : 'Already safe.'}`, A.graph('network', nodes, ed, { hl: { ...Object.fromEntries(c.map(x => [x, 'sel'])), ...sick } })); }
  let best = -1, sv = -1; for (const x of init) { const c = comp.find(k => k.includes(x)), s = c.filter(y => init.includes(y)).length === 1 ? c.length : 0; if (s > sv || (s === sv && x < best)) { sv = s; best = x; } A.step(`Removing ${x} saves ${s}. Best so far: ${best}.`, A.graph('network', nodes, ed, { hl: { ...sick, [x]: 'cur' } }), A.vars({ best, saved: sv })); }
  A.step(`Remove node ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Save the larger component', '6 nodes', () => run(6, [[0, 1], [2, 3], [3, 4]], [0, 2]));
A.scenario('Two infected together', '3 nodes', () => run(3, [[0, 1]], [0, 1]));
'''),

P(num=987, slug="vertical-order-traversal-of-a-binary-tree", title="Vertical Order Traversal of a Binary Tree", diff="Hard", topic="Binary Tree DFS", cls="VerticalTraversal",
idea="Give every node a column, row and value, sort by those three, and cut the list where the column changes.",
vname="DFS coordinates, then sort", helpers=["TreeNode"],
variants=[dict(
name="Nested sorted maps",
idea="Insert each value into a map from column to row to a heap of values.",
approach=r'''
**Let the containers sort.** A `TreeMap` of columns holds `TreeMap`s of rows, each with a priority queue for values in the same place. Reading everything in order gives the
answer.

* Time: **O(n log n)** — a few logarithmic inserts per node.
* Space: **O(n)** — the maps.
''',
tc="nlogn", sc="n",
java=r'''
public class VerticalTraversal {

    public List<List<Integer>> verticalTraversal(TreeNode root) {
        TreeMap<Integer, TreeMap<Integer, PriorityQueue<Integer>>> columns = new TreeMap<>();
        fill(root, 0, 0, columns);
        List<List<Integer>> out = new ArrayList<>();
        for (TreeMap<Integer, PriorityQueue<Integer>> rows : columns.values()) {
            List<Integer> column = new ArrayList<>();
            for (PriorityQueue<Integer> cell : rows.values()) while (!cell.isEmpty()) column.add(cell.poll());
            out.add(column);
        }
        return out;
    }

    private void fill(TreeNode n, int row, int col, TreeMap<Integer, TreeMap<Integer, PriorityQueue<Integer>>> columns) {
        if (n == null) return;
        columns.computeIfAbsent(col, k -> new TreeMap<>()).computeIfAbsent(row, k -> new PriorityQueue<>()).add(n.val);
        fill(n.left, row + 1, col - 1, columns);
        fill(n.right, row + 1, col + 1, columns);
    }
}
''',
trace=r'''
function run(arr) {
  const root = A.mkTree(arr), g = {}; const V = () => A.map('column → {row: values}', Object.fromEntries(Object.keys(g).map(Number).sort((a, b) => a - b).map(k => [`col ${k}`, g[k]])));
  A.step('Each column has a sorted map of rows.', A.tree('tree', root));
  (function f(n, r, k) { if (!n) return; ((g[k] ||= {})[r] ||= []).push(n.val); g[k][r].sort((a, b) => a - b); A.step(`Put ${n.val} into column ${k}, row ${r}.`, A.tree('tree', root, { hl: { [n.id]: 'cur' } }), V()); f(n.left, r + 1, k - 1); f(n.right, r + 1, k + 1); })(root, 0, 0);
  A.step('Read the maps from left to right and top to bottom.', V());
}
A.scenario('Two nodes in one place', '[1,2,3,4,6,5,7]', () => run([1, 2, 3, 4, 6, 5, 7]));
''',
)],
spec=r'''
The root is at `(row 0, col 0)`; children are at `(row + 1, col - 1)` and `(row + 1, col + 1)`. Return the values column by column from left to right, each column from top
to bottom; nodes in the same place are ordered by value.

**Example**
```
[3,9,20,null,null,15,7] → [[9],[3,15],[20],[7]]
[1,2,3,4,5,6,7]         → [[4],[2],[1,5,6],[3],[7]]
```

**Constraints**
* `1 <= number of nodes <= 1000`
''',
approach=r'''
**Sort by position.** A depth-first walk records `(col, row, val)` for every node. Sorting by these three keys gives exactly the requested order; start a new list whenever the
column changes.

* Time: **O(n log n)** — sorting all nodes.
* Space: **O(n)** — the records.
''',
tc="nlogn", sc="n",
java=r'''
public class VerticalTraversal {

    public List<List<Integer>> verticalTraversal(TreeNode root) {
        List<int[]> cells = new ArrayList<>();
        collect(root, 0, 0, cells);
        cells.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(a[2], b[2]));
        List<List<Integer>> columns = new ArrayList<>();
        int col = Integer.MIN_VALUE;
        for (int[] c : cells) {
            if (c[0] != col) {
                col = c[0];
                columns.add(new ArrayList<>());
            }
            columns.getLast().add(c[2]);
        }
        return columns;
    }

    private void collect(TreeNode node, int row, int col, List<int[]> cells) {
        if (node == null) return;
        cells.add(new int[]{col, row, node.val});
        collect(node.left, row + 1, col - 1, cells);
        collect(node.right, row + 1, col + 1, cells);
    }
}
''',
test=r'''
class VerticalTraversalTest {

    private final VerticalTraversal solution = new VerticalTraversal();

    @Test
    void examples() {
        assertEquals("[[9], [3, 15], [20], [7]]", solution.verticalTraversal(TreeNode.of(3, 9, 20, null, null, 15, 7)).toString());
        assertEquals("[[4], [2], [1, 5, 6], [3], [7]]", solution.verticalTraversal(TreeNode.of(1, 2, 3, 4, 5, 6, 7)).toString());
        assertEquals("[[4], [2], [1, 5, 6], [3], [7]]", solution.verticalTraversal(TreeNode.of(1, 2, 3, 4, 6, 5, 7)).toString());
    }
}
''',
trace=r'''
function run(arr) {
  const root = A.mkTree(arr), c = [], hl = {}; A.step('Walk the tree and note the position of every node.', A.tree('tree', root));
  (function f(n, r, k) { if (!n) return; c.push([k, r, n.val]); hl[n.id] = 'cur'; A.step(`${n.val} is in column ${k}, row ${r}.`, A.tree('tree', root, { hl }), A.arr('(col, row, value)', c.map(x => `(${x})`), { noIdx: true })); hl[n.id] = 'sel'; f(n.left, r + 1, k - 1); f(n.right, r + 1, k + 1); })(root, 0, 0);
  c.sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2]); A.step('Sort by column, then row, then value.', A.arr('(col, row, value)', c.map(x => `(${x})`), { noIdx: true }));
  const g = {}; c.forEach(x => (g[x[0]] ||= []).push(x[2])); const K = Object.keys(g).map(Number).sort((a, b) => a - b); A.step('Cut wherever the column changes.', A.grid('columns', K.map(k => [`col ${k}:`, ...g[k]])));
}
A.scenario('Small tree', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Two nodes in one place', '[1,2,3,4,6,5,7]', () => run([1, 2, 3, 4, 6, 5, 7]));
'''),

P(num=2402, slug="meeting-rooms-iii", title="Meeting Rooms III", diff="Hard", topic="Heap", cls="MeetingRoomsIII",
idea="One heap hands out the lowest free room; the other says which busy room frees up first.",
vname="Two heaps: free and busy rooms",
variants=[dict(
name="Scan the rooms",
idea="Store when each room becomes free and check all rooms for every meeting.",
approach=r'''
**Direct simulation.** `freeAt[r]` is the end of the last meeting in room `r`. For each meeting look for the first room with `freeAt <= start`; if there is none, use the one with the
smallest `freeAt`.

* Time: **O(m log m + m · n)** — a scan of all rooms per meeting.
* Space: **O(n + m)** — the free times and the sorted copy.
''',
tc="n2", sc="n",
java=r'''
public class MeetingRoomsIII {

    public int mostBooked(int n, int[][] meetings) {
        int[][] m = meetings.clone();
        Arrays.sort(m, Comparator.comparingInt(x -> x[0]));
        long[] freeAt = new long[n];
        int[] count = new int[n];
        for (int[] x : m) {
            int room = 0;
            for (int r = 0; r < n; r++) {
                if (freeAt[r] <= x[0]) {
                    room = r;
                    break;
                }
                if (freeAt[r] < freeAt[room]) room = r;
            }
            freeAt[room] = Math.max(freeAt[room], x[0]) + x[1] - x[0];
            count[room]++;
        }
        int best = 0;
        for (int i = 1; i < n; i++) if (count[i] > count[best]) best = i;
        return best;
    }
}
''',
trace=r'''
function run(n, ms) {
  const f = new Array(n).fill(0), c = new Array(n).fill(0); A.step('Remember when each room becomes free.', A.arr('free at', f), A.arr('meetings per room', c));
  for (const [s, e] of ms.slice().sort((a, b) => a[0] - b[0])) { let r = f.findIndex(t => t <= s); const w = r < 0; if (w) r = f.indexOf(Math.min(...f)); f[r] = Math.max(f[r], s) + e - s; c[r]++; A.step(`Meeting ${s}–${e}: ${w ? `all busy, room ${r} frees up first` : `room ${r} is the first free one`}. It is taken until ${f[r]}.`, A.arr('free at', f, { hl: { [r]: w ? 'alt' : 'ok' } }), A.arr('meetings per room', c, { hl: { [r]: 'cur' } })); }
  const b = c.indexOf(Math.max(...c)); A.step(`Room ${b} hosted the most.`, A.text('Result', b, 'ok'));
}
A.scenario('Three rooms', '5 meetings', () => run(3, [[1, 20], [2, 10], [3, 5], [4, 9], [6, 8]]));
''',
)],
spec=r'''
There are `n` rooms. Meetings `[start, end)` are served in order of start: each takes the lowest-numbered free room, or, if all are busy, waits for the first room to become free
and keeps its duration. Return the room that hosted the most meetings (lowest number on ties).

**Example**
```
n = 2, [[0,10],[1,5],[2,7],[3,4]]         → 0
n = 3, [[1,20],[2,10],[3,5],[4,9],[6,8]]  → 1
```

**Constraints**
* `1 <= n <= 100`, up to `10^5` meetings, start times are distinct
''',
approach=r'''
**Two heaps.** `free` holds room numbers; `busy` holds `(end time, room)`. At each meeting, move rooms that have ended to `free`. If one is free, use the lowest. Otherwise pop
the earliest `(end, room)` and book it again until `end + duration`. Delayed ends can exceed `int`, so use `long`.

* Time: **O(m log m + m log n)** — sorting, then heap operations.
* Space: **O(n + m)** — heaps and the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class MeetingRoomsIII {

    public int mostBooked(int n, int[][] meetings) {
        int[][] m = meetings.clone();
        Arrays.sort(m, Comparator.comparingInt(x -> x[0]));
        PriorityQueue<Integer> free = new PriorityQueue<>();
        PriorityQueue<long[]> busy = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Long.compare(a[0], b[0]) : Long.compare(a[1], b[1]));
        for (int i = 0; i < n; i++) free.add(i);
        int[] count = new int[n];
        for (int[] x : m) {
            while (!busy.isEmpty() && busy.peek()[0] <= x[0]) free.add((int) busy.poll()[1]);
            int room;
            long end = x[1];
            if (!free.isEmpty()) room = free.poll();
            else {
                long[] first = busy.poll();
                room = (int) first[1];
                end = first[0] + x[1] - x[0];
            }
            count[room]++;
            busy.add(new long[]{end, room});
        }
        int best = 0;
        for (int i = 1; i < n; i++) if (count[i] > count[best]) best = i;
        return best;
    }
}
''',
test=r'''
class MeetingRoomsIIITest {

    private final MeetingRoomsIII solution = new MeetingRoomsIII();

    @Test
    void examples() {
        assertEquals(0, solution.mostBooked(2, new int[][]{{0, 10}, {1, 5}, {2, 7}, {3, 4}}));
        assertEquals(1, solution.mostBooked(3, new int[][]{{1, 20}, {2, 10}, {3, 5}, {4, 9}, {6, 8}}));
        assertEquals(0, solution.mostBooked(4, new int[][]{{18, 19}, {3, 12}, {17, 19}, {2, 13}, {7, 10}}));
        assertEquals(0, solution.mostBooked(1, new int[][]{{5, 6}}));
    }
}
''',
trace=r'''
function run(n, ms) {
  const free = [...Array(n).keys()], cnt = new Array(n).fill(0); let busy = []; const V = r => [A.arr('free rooms', free, { noIdx: true }), A.arr('busy: room until time', busy.map(b => `${b[1]} until ${b[0]}`), { noIdx: true }), A.arr('meetings per room', cnt, { hl: r === undefined ? {} : { [r]: 'cur' } })];
  A.step(`${n} rooms are free.`, V());
  for (const [s, e] of ms.slice().sort((a, b) => a[0] - b[0])) { const done = busy.filter(b => b[0] <= s); busy = busy.filter(b => b[0] > s); done.forEach(b => free.push(b[1])); free.sort((a, b) => a - b); let r, end = e, say; if (free.length) { r = free.shift(); say = `takes the lowest free room, ${r}`; } else { const b = busy.shift(); r = b[1]; end = b[0] + e - s; say = `waits until ${b[0]} for room ${r} and ends at ${end}`; } cnt[r]++; busy.push([end, r]); busy.sort((a, b) => a[0] - b[0] || a[1] - b[1]); A.step(`Meeting ${s}–${e} ${say}.`, V(r)); }
  const b = cnt.indexOf(Math.max(...cnt)); A.step(`Room ${b} hosted the most: ${cnt[b]}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two rooms', '4 meetings', () => run(2, [[0, 10], [1, 5], [2, 7], [3, 4]]));
A.scenario('Three rooms', '5 meetings', () => run(3, [[1, 20], [2, 10], [3, 5], [4, 9], [6, 8]]));
'''),

P(num=3043, slug="find-the-length-of-the-longest-common-prefix", title="Find the Length of the Longest Common Prefix", diff="Medium", topic="Trie", cls="LongestCommonPrefixOfNumbers",
idea="Put all numbers of the first array in a digit trie, then walk every number of the second as deep as it goes.",
vname="Trie of digits",
variants=[dict(
name="Set of all prefixes",
idea="Store every prefix of the first array in a hash set and shorten each number of the second until it is found.",
approach=r'''
**Chop digits.** Dividing by 10 removes the last digit, so all prefixes of a number are easy to list. Add those of `arr1` to a set. For each number of `arr2`, divide until the
remaining number is in the set; its digit count is a candidate.

* Time: **O((m + n) · D)** — `D` digits per number.
* Space: **O(m · D)** — the set.
''',
tc="n", sc="n",
java=r'''
public class LongestCommonPrefixOfNumbers {

    public int longestCommonPrefix(int[] arr1, int[] arr2) {
        MyHashSet<Integer> prefixes = new MyHashSet<>();
        for (int x : arr1) for (; x > 0; x /= 10) prefixes.add(x);
        int longest = 0;
        for (int y : arr2) {
            while (y > longest && !prefixes.contains(y)) y /= 10;
            longest = Math.max(longest, y > 0 && prefixes.contains(y) ? y : 0);
        }
        return longest == 0 ? 0 : String.valueOf(longest).length();
    }
}
''',
trace=r'''
function run(a, b) {
  const S = new Set(); A.step('Collect every prefix of the first array.', A.arr('arr1', a)); a.forEach((x, i) => { for (let y = x; y; y = Math.floor(y / 10)) S.add(y); A.step(`${x} adds its prefixes.`, A.arr('arr1', a, { hl: { [i]: 'cur' } }), A.hashTable('prefixes', S)); });
  let best = 0; b.forEach((y0, i) => { let y = y0; const tried = []; while (y && !S.has(y)) { tried.push(y); y = Math.floor(y / 10); } const l = y ? String(y).length : 0; best = Math.max(best, l); A.step(`${y0}: ${tried.length ? `${tried.join(', ')} not found; ` : ''}${y ? `${y} is a known prefix` : 'nothing matches'}.`, A.arr('arr2', b, { hl: { [i]: 'cur' } }), A.vars({ best })); });
  A.step(`Longest common prefix: ${best} digits.`, A.text('Result', best, 'ok'));
}
A.scenario('Shared start', '[5655,13] and [56554,1]', () => run([5655, 13], [56554, 1]));
''',
)],
spec=r'''
Return the length of the longest common prefix (in digits) between any number of `arr1` and any number of `arr2`, or 0 if there is none.

**Example**
```
arr1 = [1,10,100], arr2 = [1000]  → 3
arr1 = [1,2,3],    arr2 = [4,4,4] → 0
```

**Constraints**
* up to `5 * 10^4` numbers in each array, values up to `10^8`
''',
approach=r'''
**Share the prefixes.** Every node of the trie is a prefix of some number in `arr1`. Walking a number of `arr2` down the trie stops exactly at the end of its longest prefix found
there; the greatest depth is the answer.

* Time: **O((m + n) · D)** — `D` is at most 9 digits.
* Space: **O(m · D)** — the trie nodes.
''',
tc="n", sc="n",
java=r'''
public class LongestCommonPrefixOfNumbers {

    private static class Node {
        final Node[] next = new Node[10];
    }

    public int longestCommonPrefix(int[] arr1, int[] arr2) {
        Node root = new Node();
        for (int x : arr1) {
            Node at = root;
            for (char c : String.valueOf(x).toCharArray()) {
                if (at.next[c - '0'] == null) at.next[c - '0'] = new Node();
                at = at.next[c - '0'];
            }
        }
        int best = 0;
        for (int y : arr2) {
            Node at = root;
            int depth = 0;
            for (char c : String.valueOf(y).toCharArray()) {
                at = at.next[c - '0'];
                if (at == null) break;
                depth++;
            }
            best = Math.max(best, depth);
        }
        return best;
    }
}
''',
test=r'''
class LongestCommonPrefixOfNumbersTest {

    private final LongestCommonPrefixOfNumbers solution = new LongestCommonPrefixOfNumbers();

    @Test
    void examples() {
        assertEquals(3, solution.longestCommonPrefix(new int[]{1, 10, 100}, new int[]{1000}));
        assertEquals(0, solution.longestCommonPrefix(new int[]{1, 2, 3}, new int[]{4, 4, 4}));
        assertEquals(4, solution.longestCommonPrefix(new int[]{5655359, 13}, new int[]{56554, 1}));
    }
}
''',
trace=r'''
function run(a, b) {
  const nodes = [{ id: 'root', x: 260, y: 30 }], ed = [], kids = {}; const add = p => { if (kids[p]) return; kids[p] = 1; nodes.push({ id: p, label: p.at(-1), x: 0, y: 30 + p.length * 62 }); ed.push([p.slice(0, -1) || 'root', p]); const L = {}; nodes.slice(1).sort((u, v) => u.id < v.id ? -1 : 1).forEach(n => { const l = n.id.length; L[l] = (L[l] || 0) + 1; n.x = L[l] * 80 + 60; }); };
  A.step('Build a tree of digits from the first array.', A.arr('arr1', a), A.arr('arr2', b));
  a.forEach((x, i) => { const s = String(x); for (let k = 1; k <= s.length; k++) add(s.slice(0, k)); A.step(`Insert ${x}.`, A.arr('arr1', a, { hl: { [i]: 'cur' } }), A.graph('trie', nodes, ed, { hl: Object.fromEntries([...s].map((_, k) => [s.slice(0, k + 1), 'cur'])) })); });
  let best = 0; b.forEach((y, i) => { const s = String(y); let d = 0; while (d < s.length && kids[s.slice(0, d + 1)]) d++; best = Math.max(best, d); A.step(`${y} follows the tree for ${d} digit${d === 1 ? '' : 's'}${d ? `: ${s.slice(0, d)}` : ''}.`, A.arr('arr2', b, { hl: { [i]: 'cur' } }), A.graph('trie', nodes, ed, { hl: Object.fromEntries([...s].slice(0, d).map((_, k) => [s.slice(0, k + 1), 'ok'])) }), A.vars({ best })); });
  A.step(`Longest common prefix: ${best} digit${best === 1 ? '' : 's'}.`, A.text('Result', best, 'ok'));
}
A.scenario('Shared start', '[5655,13] and [56554,1]', () => run([5655, 13], [56554, 1]));
A.scenario('Nothing in common', '[1,2,3] and [4]', () => run([1, 2, 3], [4]));
'''),

P(num=983, slug="minimum-cost-for-tickets", title="Minimum Cost For Tickets", diff="Medium", topic="1D DP", cls="MinCostForTickets",
idea="The last pass covers a stretch of days; for each pass length, add its price to the best cost before that stretch.",
vname="DP over travel days",
variants=[dict(
name="Recursion over the next pass",
idea="At the first uncovered day, try all three passes and recurse.",
approach=r'''
**Try every pass.** From travel day `i`, buy each pass, skip the days it covers and solve the rest. Without a cache the same suffix is solved again and again.

* Time: **O(3^n)** — three choices per travel day.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MinCostForTickets {

    private static final int[] LENGTH = {1, 7, 30};

    public int mincostTickets(int[] days, int[] costs) {
        return from(days, costs, 0);
    }

    private int from(int[] days, int[] costs, int i) {
        if (i == days.length) return 0;
        int best = Integer.MAX_VALUE;
        for (int k = 0; k < 3; k++) {
            int j = i;
            while (j < days.length && days[j] < days[i] + LENGTH[k]) j++;
            best = Math.min(best, costs[k] + from(days, costs, j));
        }
        return best;
    }
}
''',
trace=r'''
function run(days, costs) {
  const L = [1, 7, 30]; let calls = 0; A.step('From the first uncovered day, try each pass.', A.arr('travel days', days));
  const f = i => { calls++; if (i === days.length) return 0; const o = L.map((l, k) => { let j = i; while (j < days.length && days[j] < days[i] + l) j++; return costs[k] + f(j); }), r = Math.min(...o); A.step(`From day ${days[i]}: ${o.map((c, k) => `${L[k]}-day ${c}`).join(', ')}. Minimum ${r}.`, A.arr('travel days', days, { range: [i, days.length - 1], hl: { [i]: 'cur' } }), A.vars({ 'calls so far': calls })); return r; };
  const r = f(0); A.step(`Minimum cost ${r}, after ${calls} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Four trips', '[1,4,6,20]', () => run([1, 4, 6, 20], [2, 7, 15]));
''',
)],
spec=r'''
You travel on the given `days` of a year (1 to 365, increasing). A 1-day, 7-day and 30-day pass cost `costs[0]`, `costs[1]` and `costs[2]`. Return the minimum cost to cover all days.

**Example**
```
days = [1,4,6,7,8,20], costs = [2,7,15]                  → 11
days = [1,2,3,4,5,6,7,8,9,10,30,31], costs = [2,7,15]    → 17
```

**Constraints**
* `1 <= days.length <= 365`
''',
approach=r'''
**Which pass covers the last day?** Let `dp[i]` be the cost of the first `i` travel days. If a pass of `d` days ends at day `days[i-1]`, everything after `days[i-1] - d` is covered. Three pointers,
one per pass, track the first covered day; they only move forward.

* Time: **O(n)** — each pointer passes the days once.
* Space: **O(n)** — the table.
''',
tc="n", sc="n",
java=r'''
public class MinCostForTickets {

    public int mincostTickets(int[] days, int[] costs) {
        int[] length = {1, 7, 30}, from = new int[3], dp = new int[days.length + 1];
        for (int i = 1; i <= days.length; i++) {
            dp[i] = Integer.MAX_VALUE;
            for (int k = 0; k < 3; k++) {
                while (days[from[k]] <= days[i - 1] - length[k]) from[k]++;
                dp[i] = Math.min(dp[i], dp[from[k]] + costs[k]);
            }
        }
        return dp[days.length];
    }
}
''',
test=r'''
class MinCostForTicketsTest {

    private final MinCostForTickets solution = new MinCostForTickets();

    @Test
    void examples() {
        assertEquals(11, solution.mincostTickets(new int[]{1, 4, 6, 7, 8, 20}, new int[]{2, 7, 15}));
        assertEquals(17, solution.mincostTickets(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31}, new int[]{2, 7, 15}));
        assertEquals(2, solution.mincostTickets(new int[]{5}, new int[]{2, 7, 15}));
        assertEquals(2, solution.mincostTickets(new int[]{1, 2, 3, 300}, new int[]{9, 2, 1}));
    }
}
''',
trace=r'''
function run(days, costs) {
  const L = [1, 7, 30], dp = [0]; A.step(`Passes: 1 day $${costs[0]}, 7 days $${costs[1]}, 30 days $${costs[2]}.`, A.arr('travel days', days), A.arr('dp', dp));
  days.forEach((d, i) => { const o = L.map((l, k) => { let j = 0; while (days[j] <= d - l) j++; return { j, c: dp[j] + costs[k] }; }), b = o.reduce((x, y, k) => y.c < o[x].c ? k : x, 0); dp.push(o[b].c); A.step(`Day ${d}: ${o.map((x, k) => `${L[k]}-day ${dp[x.j]} + ${costs[k]} = ${x.c}`).join('; ')}. The ${L[b]}-day pass is best.`, A.arr('travel days', days, { range: [o[b].j, i], hl: { [i]: 'cur' } }), A.arr('dp', dp, { hl: { [o[b].j]: 'sel', [i + 1]: 'ok' } })); });
  A.step(`Minimum cost: ${dp.at(-1)}.`, A.text('Result', dp.at(-1), 'ok'));
}
A.scenario('Six trips', '[1,4,6,7,8,20]', () => run([1, 4, 6, 7, 8, 20], [2, 7, 15]));
A.scenario('A busy month', '12 trips', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31], [2, 7, 15]));
'''),

P(num=904, slug="fruit-into-baskets", title="Fruit Into Baskets", diff="Medium", topic="Sliding Window", cls="FruitIntoBaskets",
idea="Two baskets mean two types: find the longest stretch of trees with at most two different fruits.",
vname="Window with two types",
variants=[dict(
name="Start at every tree",
idea="From each tree, walk right until a third type appears.",
approach=r'''
**Brute force.** Remember the two basket types while walking and stop at the first fruit that fits neither.

* Time: **O(n²)** — one walk per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FruitIntoBaskets {

    public int totalFruit(int[] fruits) {
        int best = 0;
        for (int i = 0; i < fruits.length; i++) {
            int a = fruits[i], b = -1, j = i;
            for (; j < fruits.length; j++) {
                if (fruits[j] == a || fruits[j] == b) continue;
                if (b != -1) break;
                b = fruits[j];
            }
            best = Math.max(best, j - i);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let best = 0; A.step('Start at each tree and walk until a third type appears.', A.arr('trees', a));
  a.forEach((_, i) => { const s = new Set(); let j = i; while (j < a.length && (s.has(a[j]) || s.size < 2)) s.add(a[j++]); best = Math.max(best, j - i); A.step(`From tree ${i}: ${j - i} fruits.`, A.arr('trees', a, { range: [i, j - 1], hl: j < a.length ? { [j]: 'bad' } : {} }), A.vars({ best })); });
  A.step(`At most ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Skip the front', '[1,2,3,2,2]', () => run([1, 2, 3, 2, 2]));
''',
)],
spec=r'''
`fruits[i]` is the type of tree `i`. Starting at any tree, you move right and must pick one fruit from every tree, but you have only two baskets, each for a single type. Return the most
fruits you can pick.

**Example**
```
[1,2,1]      → 3
[0,1,2,2]    → 3
[1,2,3,2,2]  → 4
```

**Constraints**
* `1 <= fruits.length <= 10^5`
''',
approach=r'''
**Longest window with at most two types.** Count the types in the window. When a third appears, drop trees from the left until one type is gone. The longest window seen is the answer.

* Time: **O(n)** — both ends only move right.
* Space: **O(1)** — at most three types are in the map at once.
''',
tc="n", sc="1",
java=r'''
public class FruitIntoBaskets {

    public int totalFruit(int[] fruits) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int left = 0, best = 0;
        for (int right = 0; right < fruits.length; right++) {
            count.merge(fruits[right], 1, Integer::sum);
            while (count.size() > 2) {
                int f = fruits[left++];
                if (count.merge(f, -1, Integer::sum) == 0) count.remove(f);
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
test=r'''
class FruitIntoBasketsTest {

    private final FruitIntoBaskets solution = new FruitIntoBaskets();

    @Test
    void examples() {
        assertEquals(3, solution.totalFruit(new int[]{1, 2, 1}));
        assertEquals(3, solution.totalFruit(new int[]{0, 1, 2, 2}));
        assertEquals(4, solution.totalFruit(new int[]{1, 2, 3, 2, 2}));
        assertEquals(5, solution.totalFruit(new int[]{3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4}));
    }
}
''',
trace=r'''
function run(a) {
  const c = new Map(); let l = 0, best = 0; A.step('Extend to the right. With a third type, shrink from the left.', A.arr('trees', a));
  a.forEach((f, r) => { c.set(f, (c.get(f) || 0) + 1); let d = 0; while (c.size > 2) { const x = a[l++]; d++; c.set(x, c.get(x) - 1); if (!c.get(x)) c.delete(x); } best = Math.max(best, r - l + 1); A.step(`Pick type ${f}. ${d ? `A third type: drop ${d} tree${d > 1 ? 's' : ''} on the left. ` : ''}Window length ${r - l + 1}.`, A.arr('trees', a, { range: [l, r], hl: { [r]: 'cur' } }), A.map('baskets', c), A.vars({ best })); });
  A.step(`At most ${best} fruits.`, A.text('Result', best, 'ok'));
}
A.scenario('Skip the front', '[1,2,3,2,2]', () => run([1, 2, 3, 2, 2]));
A.scenario('Longer orchard', '11 trees', () => run([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]));
'''),

P(num=316, slug="remove-duplicate-letters", title="Remove Duplicate Letters", diff="Medium", topic="Monotonic Stack", cls="RemoveDuplicateLetters",
idea="Drop a larger letter from the end of the result if it comes again later.",
vname="Greedy stack",
variants=[dict(
name="Pick the best first letter",
idea="Choose the smallest letter after which every other letter still occurs, then solve the rest.",
approach=r'''
**One letter at a time.** Scan until some letter is about to run out. The smallest letter seen so far can go first without losing anything. Remove it from the remaining text and repeat, at most 26
times.

* Time: **O(26 · n)** — one scan per output letter.
* Space: **O(n)** — the shortened string.
''',
tc="n", sc="1",
java=r'''
public class RemoveDuplicateLetters {

    public String removeDuplicateLetters(String s) {
        StringBuilder out = new StringBuilder();
        while (!s.isEmpty()) {
            int[] left = new int[128];
            for (char c : s.toCharArray()) left[c]++;
            int best = 0;
            for (int i = 0; i < s.length(); i++) {
                if (s.charAt(i) < s.charAt(best)) best = i;
                if (--left[s.charAt(i)] == 0) break;
            }
            char c = s.charAt(best);
            out.append(c);
            s = s.substring(best + 1).replace(String.valueOf(c), "");
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  let out = ''; A.step('Find the smallest letter that can safely go first.', A.chars('remaining', s));
  while (s) { const c = {}; [...s].forEach(x => (c[x] = (c[x] || 0) + 1)); let b = 0, i = 0; for (; i < s.length; i++) { if (s[i] < s[b]) b = i; if (!--c[s[i]]) break; } out += s[b]; A.step(`'${s[i]}' has no later copy, so stop there. The smallest letter up to it is '${s[b]}'.`, A.chars('remaining', s, { range: [0, i], hl: { [b]: 'ok', ...(i !== b ? { [i]: 'bad' } : {}) } }), A.text('result', out)); s = s.slice(b + 1).replaceAll(s[b], ''); }
  A.step(`Result: "${out}".`, A.text('Result', out, 'ok'));
}
A.scenario('A letter must stay', '"cbacdcbc"', () => run('cbacdcbc'));
''',
)],
spec=r'''
Remove duplicate letters from `s` so that every letter appears exactly once and the result is the smallest possible in alphabetical order.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 10^4`, lowercase letters
''',
approach=r'''
**Rising stack with a safety check.** Build the result letter by letter. Skip letters already in it. Before adding a letter, pop the last one while it is larger *and* occurs again later,
because it can be added back after the smaller letter.

* Time: **O(n)** — each letter is pushed and popped at most once.
* Space: **O(1)** — at most 26 letters.
''',
tc="n", sc="1",
java=r'''
public class RemoveDuplicateLetters {

    public String removeDuplicateLetters(String s) {
        int[] last = new int[128];
        for (int i = 0; i < s.length(); i++) last[s.charAt(i)] = i;
        boolean[] used = new boolean[128];
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (used[c]) continue;
            while (!out.isEmpty() && out.charAt(out.length() - 1) > c && last[out.charAt(out.length() - 1)] > i) {
                used[out.charAt(out.length() - 1)] = false;
                out.setLength(out.length() - 1);
            }
            out.append(c);
            used[c] = true;
        }
        return out.toString();
    }
}
''',
test=r'''
class RemoveDuplicateLettersTest {

    private final RemoveDuplicateLetters solution = new RemoveDuplicateLetters();

    @Test
    void examples() {
        assertEquals("abc", solution.removeDuplicateLetters("bcabc"));
        assertEquals("acdb", solution.removeDuplicateLetters("cbacdcbc"));
        assertEquals("a", solution.removeDuplicateLetters("aaa"));
        assertEquals("bac", solution.removeDuplicateLetters("bbcaac"));
    }
}
''',
trace=r'''
function run(s) {
  const last = {}, st = []; [...s].forEach((c, i) => (last[c] = i)); A.step('Note where each letter occurs last.', A.chars('s', s), A.map('last index', last));
  [...s].forEach((c, i) => { if (st.includes(c)) { A.step(`'${c}' is already used: skip.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.stack('result', st)); return; } const p = []; while (st.length && st.at(-1) > c && last[st.at(-1)] > i) p.push(st.pop()); st.push(c); A.step(`${p.length ? `Drop ${p.map(x => `'${x}'`).join(', ')}: larger than '${c}' and coming again. ` : ''}Add '${c}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('result', st)); });
  A.step(`Result: "${st.join('')}".`, A.text('Result', st.join(''), 'ok'));
}
A.scenario('Small first', '"bcabc"', () => run('bcabc'));
A.scenario('A letter must stay', '"cbacdcbc"', () => run('cbacdcbc'));
'''),

P(num=1326, slug="minimum-number-of-taps-to-open-to-water-a-garden", title="Minimum Number of Taps to Open to Water a Garden", diff="Hard", topic="Greedy", cls="MinTapsToWaterGarden",
idea="For each left end remember how far right a tap can reach, then jump greedily like in Jump Game II.",
vname="Greedy reach",
variants=[dict(
name="DP over the covered length",
idea="dp[x] is the fewest taps that water 0 to x; each tap improves every point in its range.",
approach=r'''
**Relax ranges.** Handle taps from left to right. A tap covering `[l, r]` can water up to any `x` in it at the cost `dp[l] + 1`, since everything up to `l` is watered already.

* Time: **O(n · R)** — `R` is the largest range.
* Space: **O(n)** — the table.
''',
tc="n2", sc="n",
java=r'''
public class MinTapsToWaterGarden {

    public int minTaps(int n, int[] ranges) {
        int[] dp = new int[n + 1];
        Arrays.fill(dp, n + 2);
        dp[0] = 0;
        for (int i = 0; i <= n; i++) {
            int l = Math.max(0, i - ranges[i]), r = Math.min(n, i + ranges[i]);
            for (int x = l + 1; x <= r; x++) dp[x] = Math.min(dp[x], dp[l] + 1);
        }
        return dp[n] > n + 1 ? -1 : dp[n];
    }
}
''',
trace=r'''
function run(n, r) {
  const dp = new Array(n + 1).fill('∞'); dp[0] = 0; const v = x => x === '∞' ? 1e9 : x; A.step('dp[x] is the fewest taps that water 0 to x.', A.arr('ranges', r), A.arr('dp', dp));
  r.forEach((x, i) => { const l = Math.max(0, i - x), e = Math.min(n, i + x); for (let k = l + 1; k <= e; k++) if (v(dp[l]) + 1 < v(dp[k])) dp[k] = v(dp[l]) + 1; A.step(`Tap ${i} covers ${l} to ${e}: these points cost at most dp[${l}] + 1.`, A.arr('ranges', r, { hl: { [i]: 'cur' } }), A.arr('dp', dp, { range: [l, e] })); });
  const a = dp[n] === '∞' ? -1 : dp[n]; A.step(`dp[${n}] gives ${a}.`, A.text('Result', a, a < 0 ? 'bad' : 'ok'));
}
A.scenario('Three taps', 'n = 7', () => run(7, [1, 2, 1, 0, 2, 1, 0, 1]));
''',
)],
spec=r'''
A garden runs from 0 to `n` with a tap at every integer point. Tap `i` waters `[i - ranges[i], i + ranges[i]]`. Return the minimum number of taps to open so the whole garden is watered, or
-1.

**Example**
```
n = 5, ranges = [3,4,1,1,0,0] → 1
n = 3, ranges = [0,0,0,0]     → -1
```

**Constraints**
* `1 <= n <= 10^4`, `0 <= ranges[i] <= 100`
''',
approach=r'''
**Jump game in disguise.** `reach[l]` is the farthest right end among taps whose left end is `l`. Move along the garden, tracking the farthest reachable point. When the current tap's coverage
ends, open the tap that got that farthest point. If it does not get past the current point, there is a dry gap.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the reach array.
''',
tc="n", sc="n",
java=r'''
public class MinTapsToWaterGarden {

    public int minTaps(int n, int[] ranges) {
        int[] reach = new int[n + 1];
        for (int i = 0; i <= n; i++) {
            int l = Math.max(0, i - ranges[i]);
            reach[l] = Math.max(reach[l], Math.min(n, i + ranges[i]));
        }
        int taps = 0, end = 0, farthest = 0;
        for (int i = 0; i < n; i++) {
            farthest = Math.max(farthest, reach[i]);
            if (i == end) {
                if (farthest <= i) return -1;
                taps++;
                end = farthest;
            }
        }
        return taps;
    }
}
''',
test=r'''
class MinTapsToWaterGardenTest {

    private final MinTapsToWaterGarden solution = new MinTapsToWaterGarden();

    @Test
    void examples() {
        assertEquals(1, solution.minTaps(5, new int[]{3, 4, 1, 1, 0, 0}));
        assertEquals(-1, solution.minTaps(3, new int[]{0, 0, 0, 0}));
        assertEquals(3, solution.minTaps(7, new int[]{1, 2, 1, 0, 2, 1, 0, 1}));
        assertEquals(2, solution.minTaps(8, new int[]{4, 0, 0, 0, 0, 0, 0, 0, 4}));
    }
}
''',
trace=r'''
function run(n, r) {
  const R = new Array(n + 1).fill(0); r.forEach((x, i) => { const l = Math.max(0, i - x); R[l] = Math.max(R[l], Math.min(n, i + x)); });
  A.step('For every left end, keep the farthest right end of any tap starting there.', A.arr('ranges', r), A.arr('reach', R)); let taps = 0, end = 0, far = 0;
  for (let i = 0; i < n; i++) { far = Math.max(far, R[i]); if (i === end) { if (far <= i) { A.step(`Watered up to ${i} and no tap goes further: a dry gap.`, A.arr('reach', R, { hl: { [i]: 'bad' } }), A.text('Result', -1, 'bad')); return; } taps++; end = far; A.step(`Coverage ends at ${i}. Open the tap that reaches ${far}.`, A.arr('reach', R, { range: [0, i], hl: { [i]: 'cur' } }), A.vars({ taps, 'watered up to': end })); } else A.step(`Point ${i} is already wet. Farthest reach known: ${far}.`, A.arr('reach', R, { hl: { [i]: 'sel' } }), A.vars({ taps, farthest: far })); }
  A.step(`${taps} tap${taps === 1 ? '' : 's'} water everything.`, A.text('Result', taps, 'ok'));
}
A.scenario('One tap is enough', 'n = 5', () => run(5, [3, 4, 1, 1, 0, 0]));
A.scenario('Three taps', 'n = 7', () => run(7, [1, 2, 1, 0, 2, 1, 0, 1]));
A.scenario('Dry gap', 'n = 4, ranges = [1,1,0,0,0]', () => run(4, [1, 1, 0, 0, 0]));
'''),

P(num=468, slug="validate-ip-address", title="Validate IP Address", diff="Medium", topic="Strings", cls="ValidateIPAddress",
idea="The separator decides the type; then every part must pass a short list of rules.",
vname="Split and check each part",
variants=[dict(
name="Regular expressions",
idea="Describe each format with one pattern and match the whole string.",
approach=r'''
**Patterns.** An IPv4 part is `25[0-5]`, `2[0-4]d`, `1dd`, or one or two digits without a leading zero. An IPv6 part is 1 to 4 hex digits. Repeat each with its separator.

* Time: **O(n)** — the patterns need no real backtracking.
* Space: **O(1)** — compiled once.
''',
tc="n", sc="1",
java=r'''
public class ValidateIPAddress {

    private static final String V4 = "(25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)";
    private static final String V6 = "[0-9a-fA-F]{1,4}";

    public String validIPAddress(String queryIP) {
        if (queryIP.matches(V4 + "(\\." + V4 + "){3}")) return "IPv4";
        if (queryIP.matches(V6 + "(:" + V6 + "){7}")) return "IPv6";
        return "Neither";
    }
}
''',
trace=r'''
function run(list) {
  const p = '(25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)', a = new RegExp(`^${p}(\\.${p}){3}$`), b = /^[0-9a-f]{1,4}(:[0-9a-f]{1,4}){7}$/i;
  A.step('One IPv4 part is 250–255, 200–249, 100–199 or 0–99.', A.text('IPv4 part', p)); A.step('One IPv6 part is one to four hexadecimal digits.', A.text('IPv6 part', '[0-9a-fA-F]{1,4}'));
  list.forEach(s => { const r = a.test(s) ? 'IPv4' : b.test(s) ? 'IPv6' : 'Neither'; A.step(`"${s}": ${r}.`, A.text('address', s), A.text('Result', r, r === 'Neither' ? 'bad' : 'ok')); });
}
A.scenario('Four addresses', 'pattern matching', () => run(['172.16.254.1', '2001:0db8:85a3:0:0:8A2E:0370:7334', '256.1.1.1', '192.168.01.1']));
''',
)],
spec=r'''
Return `"IPv4"`, `"IPv6"` or `"Neither"`. IPv4 has four decimal parts from 0 to 255 without leading zeros, separated by dots. IPv6 has eight parts of 1 to 4 hexadecimal digits, separated by colons
(leading zeros allowed).

**Example**
```
"172.16.254.1"                     → "IPv4"
"2001:0db8:85a3:0:0:8A2E:0370:7334" → "IPv6"
"256.256.256.256"                  → "Neither"
```

**Constraints**
* only English letters, digits, `.` and `:`
''',
approach=r'''
**Validate parts.** Split with limit `-1`, so that empty parts at the end are kept. For IPv4 require four parts, each 1 to 3 digits, no leading zero unless it is `0`, and at most 255. For IPv6
require eight parts, each 1 to 4 hex digits.

* Time: **O(n)** — every character is looked at a constant number of times.
* Space: **O(n)** — the parts.
''',
tc="n", sc="n",
java=r'''
public class ValidateIPAddress {

    public String validIPAddress(String queryIP) {
        String[] v4 = queryIP.split("\\.", -1), v6 = queryIP.split(":", -1);
        if (v4.length == 4 && Arrays.stream(v4).allMatch(this::isV4Part)) return "IPv4";
        if (v6.length == 8 && Arrays.stream(v6).allMatch(this::isV6Part)) return "IPv6";
        return "Neither";
    }

    private boolean isV4Part(String p) {
        if (p.isEmpty() || p.length() > 3 || p.length() > 1 && p.charAt(0) == '0') return false;
        int value = 0;
        for (char c : p.toCharArray()) {
            if (c < '0' || c > '9') return false;
            value = value * 10 + c - '0';
        }
        return value <= 255;
    }

    private boolean isV6Part(String p) {
        if (p.isEmpty() || p.length() > 4) return false;
        for (char c : p.toCharArray()) if (Character.digit(c, 16) < 0) return false;
        return true;
    }
}
''',
test=r'''
class ValidateIPAddressTest {

    private final ValidateIPAddress solution = new ValidateIPAddress();

    @Test
    void examples() {
        assertEquals("IPv4", solution.validIPAddress("172.16.254.1"));
        assertEquals("IPv6", solution.validIPAddress("2001:0db8:85a3:0:0:8A2E:0370:7334"));
        assertEquals("Neither", solution.validIPAddress("256.256.256.256"));
        assertEquals("Neither", solution.validIPAddress("192.168.01.1"));
        assertEquals("Neither", solution.validIPAddress("1.1.1.1."));
        assertEquals("Neither", solution.validIPAddress("2001:0db8:85a3::8A2E:037j:7334"));
        assertEquals("Neither", solution.validIPAddress("02001:0db8:85a3:0000:0000:8a2e:0370:7334"));
        assertEquals("IPv4", solution.validIPAddress("0.0.0.0"));
    }
}
''',
trace=r'''
function run(ip) {
  const v4 = ip.includes('.'), p = ip.split(v4 ? '.' : ':'), need = v4 ? 4 : 8; A.step(`${v4 ? 'Dots: try IPv4' : 'Colons: try IPv6'}. Split into ${p.length} parts; ${need} are needed.`, A.arr('parts', p));
  if (p.length !== need) { A.step('The number of parts is wrong.', A.arr('parts', p)); A.step('Neither.', A.text('Result', 'Neither', 'bad')); return; }
  for (let i = 0; i < p.length; i++) { const x = p[i]; let why = ''; if (!x) why = 'is empty'; else if (v4) why = !/^\d+$/.test(x) ? 'is not a number' : x.length > 1 && x[0] === '0' ? 'has a leading zero' : +x > 255 ? 'is above 255' : ''; else why = x.length > 4 ? 'has more than four digits' : !/^[0-9a-f]+$/i.test(x) ? 'has a character that is not hexadecimal' : ''; A.step(`"${x}" ${why || 'is fine'}.`, A.arr('parts', p, { hl: { ...Object.fromEntries(p.slice(0, i).map((_, k) => [k, 'ok'])), [i]: why ? 'bad' : 'ok' } })); if (why) { A.step('One bad part is enough: Neither.', A.text('Result', 'Neither', 'bad')); return; } }
  A.step(`Every part is valid: ${v4 ? 'IPv4' : 'IPv6'}.`, A.text('Result', v4 ? 'IPv4' : 'IPv6', 'ok'));
}
A.scenario('Valid IPv4', '172.16.254.1', () => run('172.16.254.1'));
A.scenario('Valid IPv6', '8 groups', () => run('2001:0db8:85a3:0:0:8A2E:0370:7334'));
A.scenario('Leading zero', '192.168.01.1', () => run('192.168.01.1'));
'''),

P(num=1293, slug="shortest-path-in-a-grid-with-obstacles-elimination", title="Shortest Path in a Grid with Obstacles Elimination", diff="Hard", topic="Shortest Path", cls="ShortestPathObstacles",
idea="A cell is worth visiting again only if you arrive with more removals left than before.",
vname="BFS that remembers spare removals",
variants=[dict(
name="BFS over all states",
idea="Mark every combination of row, column and removals used, and search the three-dimensional state space.",
approach=r'''
**Layered grid.** Treat `(row, col, used)` as a separate node: stepping onto an obstacle moves one layer down. A plain BFS with a visited cube finds the shortest path. It visits cells again even when that
cannot help.

* Time: **O(m · n · k)** — every state at most once.
* Space: **O(m · n · k)** — the visited cube.
''',
tc="exp", sc="exp",
java=r'''
public class ShortestPathObstacles {

    public int shortestPath(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        boolean[][][] seen = new boolean[m][n][k + 1];
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0, 0, 0});
        seen[0][0][0] = true;
        int[] d = {0, 1, 0, -1, 0};
        while (!queue.isEmpty()) {
            int[] s = queue.poll();
            if (s[0] == m - 1 && s[1] == n - 1) return s[3];
            for (int i = 0; i < 4; i++) {
                int r = s[0] + d[i], c = s[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int used = s[2] + grid[r][c];
                if (used > k || seen[r][c][used]) continue;
                seen[r][c][used] = true;
                queue.add(new int[]{r, c, used, s[3] + 1});
            }
        }
        return -1;
    }
}
''',
trace=r'''
function run(g, k) {
  const m = g.length, n = g[0].length, lay = Array.from({ length: k + 1 }, () => g.map(r => r.map(() => ''))); lay[0][0][0] = 0; let L = [[0, 0, 0]]; const V = () => lay.map((x, i) => A.grid(`steps with ${i} removed`, x));
  A.step('One copy of the grid for each number of removed obstacles.', A.grid('grid', g), V());
  for (let s = 0; L.length; s++) { const e = L.find(([r, c]) => r === m - 1 && c === n - 1); if (e) { A.step(`Goal reached in ${s} steps with ${e[2]} removed.`, V(), A.text('Result', s, 'ok')); return; } const N = []; for (const [r, c, u] of L) for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { if (g[a]?.[b] === undefined) continue; const w = u + g[a][b]; if (w > k || lay[w][a][b] !== '') continue; lay[w][a][b] = s + 1; N.push([a, b, w]); } A.step(`${N.length} states are ${s + 1} step${s ? 's' : ''} away.`, V()); L = N; }
  A.step('The goal cannot be reached.', A.text('Result', -1, 'bad'));
}
A.scenario('One removal saves four steps', 'k = 1', () => run([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 1));
''',
)],
spec=r'''
In a grid of 0 (empty) and 1 (obstacle), walk from the top-left to the bottom-right in the four directions. You may remove up to `k` obstacles. Return the fewest steps, or -1.

**Example**
```
[[0,0,0],[1,1,0],[0,0,0],[0,1,1],[0,0,0]], k = 1 → 6
[[0,1,1],[1,1,1],[1,0,0]], k = 1                 → -1
```

**Constraints**
* `1 <= m, n <= 40`, `1 <= k <= m * n`
''',
approach=r'''
**State with a budget.** BFS over `(row, col, removals left)` reaches each state with the fewest steps. For each cell store the most removals left on any visit so far; an arrival with no more than that
is useless, because the earlier visit was at least as good in both respects. If `k` covers the obstacles on a straight path (`k >= m + n - 3`), the answer
is simply `m + n - 2`.

* Time: **O(m · n · k)** — each cell is queued at most `k + 1` times.
* Space: **O(m · n)** — the best budget per cell, plus the queue.
''',
tc="exp", sc="n2",
java=r'''
public class ShortestPathObstacles {

    public int shortestPath(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        if (k >= m + n - 3) return m + n - 2;
        int[][] best = new int[m][n];
        for (int[] row : best) Arrays.fill(row, -1);
        best[0][0] = k;
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0, k});
        int[] d = {0, 1, 0, -1, 0};
        for (int steps = 0; !queue.isEmpty(); steps++) {
            for (int size = queue.size(); size > 0; size--) {
                int[] s = queue.poll();
                if (s[0] == m - 1 && s[1] == n - 1) return steps;
                for (int i = 0; i < 4; i++) {
                    int r = s[0] + d[i], c = s[1] + d[i + 1];
                    if (r < 0 || c < 0 || r == m || c == n) continue;
                    int left = s[2] - grid[r][c];
                    if (left <= best[r][c]) continue;
                    best[r][c] = left;
                    queue.add(new int[]{r, c, left});
                }
            }
        }
        return -1;
    }
}
''',
test=r'''
class ShortestPathObstaclesTest {

    private final ShortestPathObstacles solution = new ShortestPathObstacles();

    @Test
    void examples() {
        assertEquals(6, solution.shortestPath(new int[][]{{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 1));
        assertEquals(-1, solution.shortestPath(new int[][]{{0, 1, 1}, {1, 1, 1}, {1, 0, 0}}, 1));
        assertEquals(0, solution.shortestPath(new int[][]{{0}}, 1));
        assertEquals(10, solution.shortestPath(new int[][]{{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 0));
    }
}
''',
trace=r'''
function run(g, k) {
  const m = g.length, n = g[0].length, best = g.map(r => r.map(() => -1)); best[0][0] = k; let L = [[0, 0, k]]; const V = hl => [A.grid('grid', g, { hl }), A.grid('most removals left', best.map(r => r.map(v => v < 0 ? '' : v)))];
  A.step(`Start with ${k} removal${k === 1 ? '' : 's'}.`, V({ '0,0': 'cur' }));
  for (let s = 0; L.length; s++) { if (L.some(([r, c]) => r === m - 1 && c === n - 1)) { A.step(`The goal is reached after ${s} steps.`, V({ [`${m - 1},${n - 1}`]: 'ok' }), A.text('Result', s, 'ok')); return; } const N = [], hl = {}; for (const [r, c, q] of L) for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { if (g[a]?.[b] === undefined) continue; const l = q - g[a][b]; if (l <= best[a][b]) continue; best[a][b] = l; N.push([a, b, l]); hl[`${a},${b}`] = g[a][b] ? 'alt' : 'cur'; } A.step(N.length ? `Step ${s + 1}: ${N.length} new or better arrivals. Purple cells used a removal.` : 'No better arrivals are left.', V(hl)); L = N; }
  A.step('The goal cannot be reached.', A.text('Result', -1, 'bad'));
}
A.scenario('One removal saves four steps', 'k = 1', () => run([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 1));
A.scenario('Not enough removals', 'k = 1', () => run([[0, 1, 1], [1, 1, 1], [1, 0, 0]], 1));
'''),

P(num=432, slug="all-oone-data-structure", title="All O`one Data Structure", diff="Hard", topic="Design", cls="AllOne",
idea="Counts change by one, so a key only ever moves to a neighbouring bucket in a sorted linked list.",
vname="Linked list of count buckets",
variants=[dict(
name="Hash map with a scan",
idea="Keep only a map of counts and look at all keys to find the largest or smallest.",
approach=r'''
**Count and search.** `inc` and `dec` change one number. The two getters scan every entry.

* Time: **O(n)** — per getter; updates are O(1).
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class AllOne {

    private final MyHashMap<String, Integer> count = new MyHashMap<>();

    public AllOne() {
    }

    public void inc(String key) {
        count.merge(key, 1, Integer::sum);
    }

    public void dec(String key) {
        if (count.merge(key, -1, Integer::sum) == 0) count.remove(key);
    }

    public String getMaxKey() {
        String best = "";
        for (String k : count.keys()) if (best.isEmpty() || count.get(k) > count.get(best)) best = k;
        return best;
    }

    public String getMinKey() {
        String best = "";
        for (String k : count.keys()) if (best.isEmpty() || count.get(k) < count.get(best)) best = k;
        return best;
    }
}
''',
trace=r'''
function run(ops) {
  const c = new Map(); A.step('Only a map from key to count.', A.hashTable('counts', c));
  for (const [op, k] of ops) { if (op === 'inc') { c.set(k, (c.get(k) || 0) + 1); A.step(`inc("${k}").`, A.hashTable('counts', c, { hl: k })); } else if (op === 'dec') { c.set(k, c.get(k) - 1); if (!c.get(k)) c.delete(k); A.step(`dec("${k}").`, A.hashTable('counts', c)); } else { const e = [...c].sort((a, b) => a[1] - b[1]), r = op === 'max' ? e.at(-1)[0] : e[0][0]; A.step(`${op === 'max' ? 'getMaxKey' : 'getMinKey'} compares all ${c.size} key${c.size === 1 ? '' : 's'}: ${r}.`, A.hashTable('counts', c, { hl: r }), A.text('Returned', r, 'ok')); } }
}
A.scenario('LeetCode example', 'hello and leet', () => run([['inc', 'hello'], ['inc', 'hello'], ['max'], ['min'], ['inc', 'leet'], ['max'], ['min']]));
''',
)],
spec=r'''
Keep a count per string with `inc(key)`, `dec(key)` (a key at 0 disappears), `getMaxKey()` and `getMinKey()` (any such key, or `""`), each in O(1) average time.

**Example**
```
inc("hello"), inc("hello"), getMaxKey() → "hello", getMinKey() → "hello"
inc("leet"), getMaxKey() → "hello", getMinKey() → "leet"
```

**Constraints**
* up to `5 * 10^4` calls
''',
approach=r'''
**Buckets in order.** A doubly linked list of buckets is sorted by count; each bucket holds the set of keys with that count, and a map finds the bucket of a key. `inc` moves the key to the next bucket,
creating it if its count is not exactly one higher; `dec` does the same to the left. Empty buckets are unlinked, so the ends of the list always hold
the minimum and the maximum.

* Time: **O(1)** — average, per call.
* Space: **O(n)** — keys and buckets.
''',
tc="1", sc="n",
java=r'''
public class AllOne {

    private static class Bucket {
        final int count;
        final LinkedHashSetLike keys = new LinkedHashSetLike();
        Bucket prev, next;

        Bucket(int count) {
            this.count = count;
        }
    }

    /** A set that can hand out any one element in O(1): a list plus the position of each element. */
    private static class LinkedHashSetLike {
        final List<String> items = new ArrayList<>();
        final MyHashMap<String, Integer> at = new MyHashMap<>();

        void add(String s) {
            at.put(s, items.size());
            items.add(s);
        }

        void remove(String s) {
            int i = at.remove(s);
            String last = items.removeLast();
            if (i < items.size()) {
                items.set(i, last);
                at.put(last, i);
            }
        }
    }

    private final Bucket head = new Bucket(0), tail = new Bucket(Integer.MAX_VALUE);
    private final MyHashMap<String, Bucket> where = new MyHashMap<>();

    public AllOne() {
        head.next = tail;
        tail.prev = head;
    }

    public void inc(String key) {
        Bucket b = where.getOrDefault(key, head);
        move(key, b, b.next.count == b.count + 1 ? b.next : insertAfter(b, b.count + 1));
    }

    public void dec(String key) {
        Bucket b = where.get(key);
        if (b.count == 1) move(key, b, null);
        else move(key, b, b.prev.count == b.count - 1 ? b.prev : insertAfter(b.prev, b.count - 1));
    }

    public String getMaxKey() {
        return tail.prev == head ? "" : tail.prev.keys.items.getFirst();
    }

    public String getMinKey() {
        return head.next == tail ? "" : head.next.keys.items.getFirst();
    }

    private void move(String key, Bucket from, Bucket to) {
        if (to == null) where.remove(key);
        else {
            to.keys.add(key);
            where.put(key, to);
        }
        if (from == head) return;
        from.keys.remove(key);
        if (from.keys.items.isEmpty()) {
            from.prev.next = from.next;
            from.next.prev = from.prev;
        }
    }

    private Bucket insertAfter(Bucket left, int count) {
        Bucket b = new Bucket(count);
        b.prev = left;
        b.next = left.next;
        left.next.prev = b;
        left.next = b;
        return b;
    }
}
''',
test=r'''
class AllOneTest {

    @Test
    void examples() {
        AllOne a = new AllOne();
        assertEquals("", a.getMaxKey());
        a.inc("hello");
        a.inc("hello");
        assertEquals("hello", a.getMaxKey());
        assertEquals("hello", a.getMinKey());
        a.inc("leet");
        assertEquals("hello", a.getMaxKey());
        assertEquals("leet", a.getMinKey());
        a.dec("leet");
        assertEquals("hello", a.getMinKey());
        a.inc("x");
        a.inc("x");
        a.inc("x");
        a.dec("hello");
        assertEquals("x", a.getMaxKey());
        assertEquals("hello", a.getMinKey());
        a.dec("hello");
        a.dec("x");
        assertEquals("x", a.getMinKey());
    }
}
''',
trace=r'''
function run(ops) {
  const c = {}; const V = h => { const g = {}; Object.entries(c).forEach(([k, n]) => (g[n] ||= []).push(k)); const K = Object.keys(g).map(Number).sort((a, b) => a - b); return A.list('buckets (count: keys)', K.map(n => `${n}: ${g[n].join(', ')}`), { hl: h ? { [K.indexOf(c[h])]: 'cur' } : {}, note: 'end' }); };
  A.step('Buckets are linked in order of count.', V());
  for (const [op, k] of ops) { if (op === 'inc') { c[k] = (c[k] || 0) + 1; A.step(`inc("${k}"): it moves to the bucket for ${c[k]}.`, V(k)); } else if (op === 'dec') { if (!--c[k]) delete c[k]; A.step(`dec("${k}"): ${c[k] ? `it moves back to bucket ${c[k]}` : 'its count is 0, so it disappears'}.`, V(c[k] ? k : null)); } else { const e = Object.entries(c).sort((a, b) => a[1] - b[1]), r = e.length ? (op === 'max' ? e.at(-1)[0] : e[0][0]) : '""'; A.step(`${op === 'max' ? 'getMaxKey: read the last bucket' : 'getMinKey: read the first bucket'}: ${r}.`, V(r), A.text('Returned', r, 'ok')); } }
}
A.scenario('LeetCode example', 'hello and leet', () => run([['inc', 'hello'], ['inc', 'hello'], ['max'], ['min'], ['inc', 'leet'], ['max'], ['min']]));
A.scenario('Counts go down again', 'three keys', () => run([['inc', 'a'], ['inc', 'b'], ['inc', 'b'], ['inc', 'c'], ['inc', 'c'], ['inc', 'c'], ['dec', 'c'], ['dec', 'a'], ['min'], ['max']]));
'''),

P(num=2603, slug="collect-coins-in-a-tree", title="Collect Coins in a Tree", diff="Hard", topic="Graph", cls="CollectCoinsInTree",
idea="Cut away useless branches, then the outer two layers; every edge that is left is walked twice.",
vname="Trim leaves twice",
variants=[dict(
name="Try every start",
idea="Root the tree at every node, count the edges that must be walked, and take the cheapest root.",
approach=r'''
**Depth decides.** Root the tree at each start. An edge to a child must be walked exactly if the child's subtree contains a coin at depth 2 or more below the child, because coins closer than that can be
collected from the parent's side. Count those edges twice and take the minimum over all roots.

* Time: **O(n²)** — one traversal per root.
* Space: **O(n)** — recursion and adjacency.
''',
tc="n2", sc="n",
java=r'''
public class CollectCoinsInTree {

    private List<List<Integer>> adj;
    private int[] coins;
    private int walked;

    public int collectTheCoins(int[] coins, int[][] edges) {
        this.coins = coins;
        adj = new ArrayList<>();
        for (int i = 0; i < coins.length; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        int best = Integer.MAX_VALUE;
        for (int root = 0; root < coins.length; root++) {
            walked = 0;
            deepestCoin(root, -1);
            best = Math.min(best, 2 * walked);
        }
        return best;
    }

    /** Depth of the deepest coin below x (0 = x itself), or -1; counts the edges that must be walked. */
    private int deepestCoin(int x, int parent) {
        int deepest = coins[x] == 1 ? 0 : -1;
        for (int y : adj.get(x)) {
            if (y == parent) continue;
            int d = deepestCoin(y, x);
            if (d >= 2) walked++;
            if (d >= 0) deepest = Math.max(deepest, d + 1);
        }
        return deepest;
    }
}
''',
trace=r'''
function run(coins, ed) {
  const nodes = coins.map((c, i) => ({ id: i, label: c ? `${i} ●` : i })); let best = Infinity; A.step('Try each node as the start.', A.graph('tree (● = coin)', nodes, ed));
  coins.forEach((_, r) => { const w = []; (function f(x, p) { let m = coins[x] ? 0 : -1; ed.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y < 0 || y === p) return; const d = f(y, x); if (d >= 2) w.push([x, y]); if (d >= 0) m = Math.max(m, d + 1); }); return m; })(r, -1); best = Math.min(best, 2 * w.length); A.step(`Start at ${r}: ${w.length ? `walk ${w.map(e => e.join('→')).join(', ')}` : 'no walking'}, cost ${2 * w.length}.`, A.graph('tree (● = coin)', nodes, ed, { hl: { ...Object.fromEntries(w.flat().map(x => [x, 'sel'])), [r]: 'cur' } }), A.vars({ best })); });
  A.step(`Cheapest: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('A path', 'coins at both ends', () => run([1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]));
''',
)],
spec=r'''
In a tree, node `i` has a coin if `coins[i] == 1`. Starting at any node, you can collect all coins within distance 2 of where you stand, or move along an edge. Return the fewest edges you must walk
(repeats count) to collect every coin and return to the start.

**Example**
```
coins = [1,0,0,0,0,1], edges = 0-1-2-3-4-5                              → 2
coins = [0,0,0,1,1,0,0,1], edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[5,6],[5,7]] → 2
```

**Constraints**
* `1 <= n <= 3 * 10^4`
''',
approach=r'''
**Peel the tree.** Leaves without a coin never need a visit, so remove them again and again. Now every leaf has a coin, and it can be picked up from two steps away: remove two more layers of
leaves. What remains must be walked completely, there and back, so the answer is twice the number of remaining edges.

* Time: **O(n)** — each node and edge is removed once.
* Space: **O(n)** — adjacency and degrees.
''',
tc="n", sc="n",
java=r'''
public class CollectCoinsInTree {

    public int collectTheCoins(int[] coins, int[][] edges) {
        int n = coins.length, left = n - 1;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] degree = new int[n];
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
            degree[e[0]]++;
            degree[e[1]]++;
        }
        Deque<Integer> leaves = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (degree[i] == 1 && coins[i] == 0) leaves.add(i);
        while (!leaves.isEmpty()) { // branches without coins
            int x = leaves.poll();
            if (degree[x] == 0) continue;
            degree[x] = 0;
            left--;
            for (int y : adj.get(x)) if (degree[y] > 0 && --degree[y] == 1 && coins[y] == 0) leaves.add(y);
        }
        for (int round = 0; round < 2; round++) { // coins can be reached from two steps away
            List<Integer> layer = new ArrayList<>();
            for (int i = 0; i < n; i++) if (degree[i] == 1) layer.add(i);
            for (int x : layer) {
                if (degree[x] == 0) continue;
                degree[x] = 0;
                left--;
                for (int y : adj.get(x)) if (degree[y] > 0) degree[y]--;
            }
        }
        return Math.max(0, left) * 2;
    }
}
''',
test=r'''
class CollectCoinsInTreeTest {

    private final CollectCoinsInTree solution = new CollectCoinsInTree();

    @Test
    void examples() {
        assertEquals(2, solution.collectTheCoins(new int[]{1, 0, 0, 0, 0, 1}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}));
        assertEquals(2, solution.collectTheCoins(new int[]{0, 0, 0, 1, 1, 0, 0, 1}, new int[][]{{0, 1}, {0, 2}, {1, 3}, {1, 4}, {2, 5}, {5, 6}, {5, 7}}));
        assertEquals(0, solution.collectTheCoins(new int[]{0}, new int[][]{}));
        assertEquals(0, solution.collectTheCoins(new int[]{1, 1, 1}, new int[][]{{0, 1}, {1, 2}}));
        assertEquals(0, solution.collectTheCoins(new int[]{0, 0, 0}, new int[][]{{0, 1}, {1, 2}}));
        assertEquals(4, solution.collectTheCoins(new int[]{1, 0, 0, 0, 0, 0, 1}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}}));
    }
}
''',
trace=r'''
function run(coins, ed) {
  const nodes = coins.map((c, i) => ({ id: i, label: c ? `${i} ●` : i })), gone = new Set(); let E = ed.slice(); const deg = x => E.filter(e => e.includes(x)).length, V = hl => A.graph('tree (● = coin)', nodes.filter(n => !gone.has(n.id)), E, { hl });
  A.step('Coins can be collected from two edges away.', V({}));
  for (; ;) { const l = nodes.map(n => n.id).filter(x => !gone.has(x) && !coins[x] && deg(x) <= 1 && gone.size < nodes.length - 1); if (!l.length) break; A.step(`Leaves without a coin (${l.join(', ')}) are never needed. Remove them.`, V(Object.fromEntries(l.map(x => [x, 'bad'])))); l.forEach(x => gone.add(x)); E = E.filter(e => !gone.has(e[0]) && !gone.has(e[1])); }
  for (let r = 1; r <= 2; r++) { const l = nodes.map(n => n.id).filter(x => !gone.has(x) && deg(x) <= 1); A.step(`Trim layer ${r}: ${l.join(', ') || 'nothing left'} can be served from further inside.`, V(Object.fromEntries(l.map(x => [x, 'alt'])))); if (gone.size + l.length >= nodes.length) { E = []; break; } l.forEach(x => gone.add(x)); E = E.filter(e => !gone.has(e[0]) && !gone.has(e[1])); }
  A.step(`${E.length} edge${E.length === 1 ? '' : 's'} left to walk, there and back.`, V(Object.fromEntries(E.flat().map(x => [x, 'ok'])))); A.step(`Answer: ${2 * E.length}.`, A.text('Result', 2 * E.length, 'ok'));
}
A.scenario('A path', 'coins at both ends', () => run([1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]));
A.scenario('Branches', '8 nodes', () => run([0, 0, 0, 1, 1, 0, 0, 1], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [5, 6], [5, 7]]));
'''),

P(num=740, slug="delete-and-earn", title="Delete and Earn", diff="Medium", topic="1D DP", cls="DeleteAndEarn",
idea="Taking a value forbids its two neighbours, so sum equal numbers and solve it like House Robber.",
vname="House robber over values",
variants=[dict(
name="Take or skip each value recursively",
idea="Go through the distinct values; taking one skips the next if it is a neighbour.",
approach=r'''
**Two choices per value.** Sort the distinct values. From position `i`, either skip it, or take all its copies and jump over the following value if it is `+1`.

* Time: **O(2^d)** — `d` distinct values without a cache.
* Space: **O(d)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class DeleteAndEarn {

    public int deleteAndEarn(int[] nums) {
        TreeMap<Integer, Integer> points = new TreeMap<>();
        for (int x : nums) points.merge(x, x, Integer::sum);
        return best(new ArrayList<>(points.keySet()), points, 0);
    }

    private int best(List<Integer> values, TreeMap<Integer, Integer> points, int i) {
        if (i >= values.size()) return 0;
        boolean neighbour = i + 1 < values.size() && values.get(i + 1) == values.get(i) + 1;
        int take = points.get(values.get(i)) + best(values, points, neighbour ? i + 2 : i + 1);
        return Math.max(take, best(values, points, i + 1));
    }
}
''',
trace=r'''
function run(a) {
  const m = {}; a.forEach(x => (m[x] = (m[x] || 0) + x)); const v = Object.keys(m).map(Number); let calls = 0; A.step('Distinct values and what all their copies are worth.', A.arr('values', v), A.arr('points', v.map(x => m[x])));
  const f = i => { calls++; if (i >= v.length) return 0; const t = m[v[i]] + f(v[i + 1] === v[i] + 1 ? i + 2 : i + 1), s = f(i + 1); A.step(`From value ${v[i]}: take ${t}, skip ${s}.`, A.arr('values', v, { range: [i, v.length - 1], hl: { [i]: t >= s ? 'ok' : 'bad' } }), A.vars({ calls })); return Math.max(t, s); };
  const r = f(0); A.step(`Maximum points: ${r}, after ${calls} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Middle value wins', '[2,2,3,3,3,4]', () => run([2, 2, 3, 3, 3, 4]));
''',
)],
spec=r'''
Pick a number `x` from `nums` to earn `x` points; then all numbers equal to `x - 1` and `x + 1` are deleted. Repeat. Return the maximum points.

**Example**
```
[3,4,2]        → 6
[2,2,3,3,3,4]  → 9
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i] <= 10^4`
''',
approach=r'''
**All copies or none.** Once `x` is taken, its neighbours are gone, so all copies of `x` can be taken too: worth `x · count(x)`. Neighbouring values exclude each other, like neighbouring houses. Keep the
best with and without the previous value.

* Time: **O(n + M)** — `M` is the largest value.
* Space: **O(M)** — points per value.
''',
tc="n", sc="n",
java=r'''
public class DeleteAndEarn {

    public int deleteAndEarn(int[] nums) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] points = new int[max + 1];
        for (int x : nums) points[x] += x;
        int skip = 0, best = 0; // best without the previous value, best overall
        for (int p : points) {
            int take = skip + p;
            skip = best;
            best = Math.max(best, take);
        }
        return best;
    }
}
''',
test=r'''
class DeleteAndEarnTest {

    private final DeleteAndEarn solution = new DeleteAndEarn();

    @Test
    void examples() {
        assertEquals(6, solution.deleteAndEarn(new int[]{3, 4, 2}));
        assertEquals(9, solution.deleteAndEarn(new int[]{2, 2, 3, 3, 3, 4}));
        assertEquals(18, solution.deleteAndEarn(new int[]{1, 1, 1, 2, 4, 5, 5, 5, 6}));
        assertEquals(1, solution.deleteAndEarn(new int[]{1}));
    }
}
''',
trace=r'''
function run(a) {
  const M = Math.max(...a), p = new Array(M + 1).fill(0); a.forEach(x => (p[x] += x)); A.step('Add up the points of equal numbers.', A.arr('nums', a), A.arr('points per value', p)); let skip = 0, best = 0;
  for (let v = 1; v <= M; v++) { const t = skip + p[v], o = best; best = Math.max(best, t); A.step(`Value ${v}: take it for ${skip} + ${p[v]} = ${t}, or keep ${o}. Best: ${best}.`, A.arr('points per value', p, { hl: { [v]: t > o ? 'ok' : 'bad', [v - 1]: 'sel' } }), A.vars({ take: t, skip: o, best })); skip = o; }
  A.step(`Maximum points: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Middle value wins', '[2,2,3,3,3,4]', () => run([2, 2, 3, 3, 3, 4]));
A.scenario('Outer values win', '[3,4,2]', () => run([3, 4, 2]));
'''),

P(num=986, slug="interval-list-intersections", title="Interval List Intersections", diff="Medium", topic="Two Pointers", cls="IntervalIntersections",
idea="Intersect the two front intervals, then move past the one that ends first.",
vname="Two pointers",
variants=[dict(
name="Compare all pairs",
idea="Intersect every interval of one list with every interval of the other.",
approach=r'''
**Brute force.** Because both lists are sorted, going through them in order also produces the intersections in order.

* Time: **O(m · n)** — all pairs.
* Space: **O(1)** — besides the output.
''',
tc="n2", sc="1",
java=r'''
public class IntervalIntersections {

    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        List<int[]> out = new ArrayList<>();
        for (int[] a : firstList) {
            for (int[] b : secondList) {
                int start = Math.max(a[0], b[0]), end = Math.min(a[1], b[1]);
                if (start <= end) out.add(new int[]{start, end});
            }
        }
        return out.toArray(new int[0][]);
    }
}
''',
trace=r'''
function run(a, b) {
  const L = x => x.map(v => `${v[0]}–${v[1]}`), out = []; A.step('Check every pair.', A.arr('A', L(a)), A.arr('B', L(b)));
  a.forEach((x, i) => b.forEach((y, j) => { const s = Math.max(x[0], y[0]), e = Math.min(x[1], y[1]), ok = s <= e; if (ok) out.push(`${s}–${e}`); A.step(`${L(a)[i]} with ${L(b)[j]}: ${ok ? `${s}–${e}` : 'nothing'}.`, A.arr('A', L(a), { hl: { [i]: ok ? 'ok' : 'bad' } }), A.arr('B', L(b), { hl: { [j]: ok ? 'ok' : 'bad' } }), A.arr('intersections', out, { noIdx: true })); }));
  A.step(`${out.length} intersections.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('Three and three', 'short lists', () => run([[0, 2], [5, 10], [13, 23]], [[1, 5], [8, 12], [15, 24]]));
''',
)],
spec=r'''
Two lists of closed intervals are each sorted and free of overlaps. Return the intersection of the two lists.

**Example**
```
A = [[0,2],[5,10],[13,23],[24,25]], B = [[1,5],[8,12],[15,24],[25,26]]
→ [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]
```

**Constraints**
* up to `1000` intervals per list
''',
approach=r'''
**Compare the fronts.** Two intervals overlap in `[max(starts), min(ends)]` if that is not empty. The one that ends first cannot meet anything further in the other list, so advance it.

* Time: **O(m + n)** — every step finishes one interval.
* Space: **O(1)** — besides the output.
''',
tc="n", sc="1",
java=r'''
public class IntervalIntersections {

    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        List<int[]> out = new ArrayList<>();
        for (int i = 0, j = 0; i < firstList.length && j < secondList.length; ) {
            int start = Math.max(firstList[i][0], secondList[j][0]), end = Math.min(firstList[i][1], secondList[j][1]);
            if (start <= end) out.add(new int[]{start, end});
            if (firstList[i][1] < secondList[j][1]) i++;
            else j++;
        }
        return out.toArray(new int[0][]);
    }
}
''',
test=r'''
class IntervalIntersectionsTest {

    private final IntervalIntersections solution = new IntervalIntersections();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{1, 2}, {5, 5}, {8, 10}, {15, 23}, {24, 24}, {25, 25}}, solution.intervalIntersection(new int[][]{{0, 2}, {5, 10}, {13, 23}, {24, 25}}, new int[][]{{1, 5}, {8, 12}, {15, 24}, {25, 26}}));
        assertArrayEquals(new int[][]{}, solution.intervalIntersection(new int[][]{{1, 3}, {5, 9}}, new int[][]{}));
        assertArrayEquals(new int[][]{{3, 5}, {9, 10}}, solution.intervalIntersection(new int[][]{{1, 20}}, new int[][]{{3, 5}, {9, 10}}));
    }
}
''',
trace=r'''
function run(a, b) {
  const L = x => x.map(v => `${v[0]}–${v[1]}`), out = []; let i = 0, j = 0; A.step('Compare the first interval of each list.', A.arr('A', L(a)), A.arr('B', L(b)));
  while (i < a.length && j < b.length) { const s = Math.max(a[i][0], b[j][0]), e = Math.min(a[i][1], b[j][1]), ok = s <= e, mv = a[i][1] < b[j][1]; if (ok) out.push(`${s}–${e}`); A.step(`${L(a)[i]} and ${L(b)[j]} ${ok ? `share ${s}–${e}` : 'do not meet'}. ${mv ? 'A' : 'B'} ends first, so advance it.`, A.arr('A', L(a), { hl: { [i]: ok ? 'ok' : 'cur' } }), A.arr('B', L(b), { hl: { [j]: ok ? 'ok' : 'cur' } }), A.arr('intersections', out, { noIdx: true })); if (mv) i++; else j++; }
  A.step(`${out.length} intersections.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('LeetCode example', '4 and 4 intervals', () => run([[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]));
A.scenario('One long interval', '1 and 2 intervals', () => run([[1, 20]], [[3, 5], [9, 10]]));
'''),
]
