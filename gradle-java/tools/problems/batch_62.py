PROBLEMS = [
P(num=857, slug="minimum-cost-to-hire-k-workers", title="Minimum Cost to Hire K Workers", diff="Hard", topic="Greedy", cls="MinCostToHireWorkers",
idea="The worker with the highest wage per quality sets the rate; keep the k smallest qualities below it.",
vname="Sort by wage ratio, heap of qualities",
variants=[dict(
name="Try every worker as the rate",
idea="For each rate, collect the workers who accept it and add up the cheapest ones.",
approach=r'''
**Direct solution.** With the rate of worker `i`, everyone whose minimum wage is reached is available. Sort their qualities and take the `k` smallest.

* Time: **O(n² log n)** — sorting for every rate.
* Space: **O(n)** — the available qualities.
''',
tc="n2", sc="n",
java=r'''
public class MinCostToHireWorkers {

    public double mincostToHireWorkers(int[] quality, int[] wage, int k) {
        double best = Double.MAX_VALUE;
        for (int i = 0; i < quality.length; i++) {
            List<Integer> available = new ArrayList<>();
            for (int j = 0; j < quality.length; j++)
                if ((long) wage[j] * quality[i] <= (long) wage[i] * quality[j]) available.add(quality[j]);
            if (available.size() < k) continue;
            Collections.sort(available);
            int sum = 0;
            for (int j = 0; j < k; j++) sum += available.get(j);
            best = Math.min(best, (double) sum * wage[i] / quality[i]);
        }
        return best;
    }
}
''',
trace=r'''
function run(q, w, k) {
  let b = Infinity; const L = q.map((x, i) => `q ${x}, wage ${w[i]}`); A.step('Let each worker set the rate.', A.arr('workers', L, { noIdx: true })); q.forEach((x, i) => { const ok = q.map((y, j) => w[j] * x <= w[i] * y), a = q.filter((_, j) => ok[j]).sort((m, n) => m - n); let t; if (a.length < k) t = `only ${a.length} accept it`; else { const s = a.slice(0, k).reduce((m, n) => m + n), c = s * w[i] / x; b = Math.min(b, c); t = `the ${k} smallest qualities sum to ${s}, cost ${c.toFixed(2)}`; } A.step(`Rate ${(w[i] / x).toFixed(2)}: ${t}.`, A.arr('workers', L, { noIdx: true, hl: { ...Object.fromEntries(ok.map((o, j) => [j, o ? 'ok' : 'bad'])), [i]: 'cur' } }), A.arr('available qualities', a, { noIdx: true }), A.vars({ best: b === Infinity ? '–' : b.toFixed(2) })); }); A.step(`Smallest cost: ${b.toFixed(5)}.`, A.text('Result', b.toFixed(5), 'ok'));
}
A.scenario('Two of three workers', 'k = 2', () => run([10, 20, 5], [70, 50, 30], 2));
''',
)],
spec=r'''
Hire exactly `k` workers. Everyone must be paid in proportion to their quality within the group and at least the own minimum wage. Return the smallest total cost.

**Example**
```
quality = [10,20,5], wage = [70,50,30], k = 2       → 105.0
quality = [3,1,10,10,1], wage = [4,8,2,2,7], k = 3  → 30.66667
```

**Constraints**
* `1 <= k <= n <= 10^4`
''',
approach=r'''
**One rate for the group.** The rate per unit of quality is the largest `wage / quality` in the group. Sort by this ratio. With worker `i` as the maximum, choose the `k` smallest qualities among those up to `i`: a max-heap drops the largest one. The cost is the sum of qualities times the ratio.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.
''',
tc="nlogn", sc="n",
java=r'''
public class MinCostToHireWorkers {

    public double mincostToHireWorkers(int[] quality, int[] wage, int k) {
        Integer[] order = new Integer[quality.length];
        for (int i = 0; i < order.length; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingDouble(i -> (double) wage[i] / quality[i]));
        PriorityQueue<Integer> largest = new PriorityQueue<>(Comparator.reverseOrder());
        double best = Double.MAX_VALUE;
        int sum = 0;
        for (int i : order) {
            largest.add(quality[i]);
            sum += quality[i];
            if (largest.size() > k) sum -= largest.poll();
            if (largest.size() == k) best = Math.min(best, sum * ((double) wage[i] / quality[i]));
        }
        return best;
    }
}
''',
test=r'''
class MinCostToHireWorkersTest {

    private final MinCostToHireWorkers solution = new MinCostToHireWorkers();

    @Test
    void examples() {
        assertEquals(105.0, solution.mincostToHireWorkers(new int[]{10, 20, 5}, new int[]{70, 50, 30}, 2), 1e-5);
        assertEquals(30.66667, solution.mincostToHireWorkers(new int[]{3, 1, 10, 10, 1}, new int[]{4, 8, 2, 2, 7}, 3), 1e-5);
        assertEquals(7.0, solution.mincostToHireWorkers(new int[]{4}, new int[]{7}, 1), 1e-5);
    }
}
''',
trace=r'''
function run(q, w, k) {
  const o = q.map((_, i) => i).sort((a, b) => w[a] / q[a] - w[b] / q[b]), L = o.map(i => `q ${q[i]}, rate ${(w[i] / q[i]).toFixed(2)}`); let h = [], b = Infinity; A.step('Sort the workers by wage per quality.', A.arr('workers', L, { noIdx: true })); o.forEach((i, p) => { h.push(q[i]); h.sort((x, y) => y - x); const d = h.length > k ? h.shift() : null, s = h.reduce((x, y) => x + y, 0), r = w[i] / q[i]; let t = `Rate ${r.toFixed(2)}: ${d !== null ? `drop the largest quality ${d}. ` : ''}`; if (h.length === k) { const c = s * r, z = c < b - 1e-9; b = Math.min(b, c); t += `${s} × ${r.toFixed(2)} = ${c.toFixed(2)}${z ? ', cheapest so far' : ''}.`; } else t += 'not enough workers yet.'; A.step(t, A.arr('workers', L, { noIdx: true, hl: { [p]: 'cur' } }), A.arr('chosen qualities', h, { noIdx: true }), A.vars({ sum: s, best: b === Infinity ? '–' : b.toFixed(2) })); }); A.step(`Smallest cost: ${b.toFixed(5)}.`, A.text('Result', b.toFixed(5), 'ok'));
}
A.scenario('Two of three workers', 'k = 2', () => run([10, 20, 5], [70, 50, 30], 2));
A.scenario('Three of five workers', 'k = 3', () => run([3, 1, 10, 10, 1], [4, 8, 2, 2, 7], 3));
'''),

P(num=2074, slug="reverse-nodes-in-even-length-groups", title="Reverse Nodes in Even Length Groups", diff="Medium", topic="Linked List", cls="ReverseEvenLengthGroups",
idea="Measure the real length of a group first; the last one may be shorter than planned.",
vname="Count each group, then reverse it", helpers=["ListNode"],
variants=[dict(
name="Swap values in an array",
idea="Copy the values, reverse the even groups there, and write them back.",
approach=r'''
**Array first.** Indices make the group borders easy to compute. The nodes stay where they are; only their values change.

* Time: **O(n)** — copying, reversing and writing back.
* Space: **O(n)** — the array.
''',
tc="n", sc="n",
java=r'''
public class ReverseEvenLengthGroups {

    public ListNode reverseEvenLengthGroups(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode n = head; n != null; n = n.next) values.add(n.val);
        for (int from = 0, size = 1; from < values.size(); from += size++) {
            int to = Math.min(from + size, values.size());
            if ((to - from) % 2 == 0) Collections.reverse(values.subList(from, to));
        }
        int i = 0;
        for (ListNode n = head; n != null; n = n.next) n.val = values.get(i++);
        return head;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); A.step('Copy the values into an array.', A.arr('values', a)); for (let f = 0, s = 1; f < a.length; f += s++) { const t = Math.min(f + s, a.length), ev = (t - f) % 2 === 0; if (ev) a.splice(f, t - f, ...a.slice(f, t).reverse()); A.step(`Positions ${f} to ${t - 1}, length ${t - f}: ${ev ? 'reversed' : 'unchanged'}.`, A.arr('values', a, { range: [f, t - 1], hl: ev ? Object.fromEntries([...Array(t - f).keys()].map(i => [f + i, 'ok'])) : {} })); } A.step('Write the values back into the nodes.', A.list('Result', a));
}
A.scenario('Complete groups', '10 nodes', () => run([5, 2, 6, 3, 9, 1, 7, 3, 8, 4]));
''',
)],
spec=r'''
The nodes are divided into groups of 1, 2, 3, … nodes; the last group may be incomplete. Reverse every group whose real length is even and return the head.

**Example**
```
[5,2,6,3,9,1,7,3,8,4] → [5,6,2,3,9,1,4,8,3,7]
[1,1,0,6]             → [1,0,1,6]
[1,1,0,6,5]           → [1,0,1,5,6]
```

**Constraints**
* up to `10^5` nodes
''',
approach=r'''
**Two steps per group.** From the last node of the previous group, count up to `size` nodes. If the count is odd, walk over them. If it is even, move each node of the group behind the previous group's end, one by one, which reverses the group in place.

* Time: **O(n)** — each node is counted once and moved once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ReverseEvenLengthGroups {

    public ListNode reverseEvenLengthGroups(ListNode head) {
        ListNode end = head; // last node of the finished part
        for (int size = 2; end.next != null; size++) {
            int count = 0;
            ListNode last = end;
            while (count < size && last.next != null) {
                last = last.next;
                count++;
            }
            if (count % 2 == 0) {
                ListNode first = end.next;
                for (int k = 1; k < count; k++) { // move the node after first to the front
                    ListNode moved = first.next;
                    first.next = moved.next;
                    moved.next = end.next;
                    end.next = moved;
                }
                last = first;
            }
            end = last;
        }
        return head;
    }
}
''',
test=r'''
class ReverseEvenLengthGroupsTest {

    private final ReverseEvenLengthGroups solution = new ReverseEvenLengthGroups();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 6, 2, 3, 9, 1, 4, 8, 3, 7}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(5, 2, 6, 3, 9, 1, 7, 3, 8, 4))));
        assertArrayEquals(new int[]{1, 0, 1, 6}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(1, 1, 0, 6))));
        assertArrayEquals(new int[]{1, 0, 1, 5, 6}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(1, 1, 0, 6, 5))));
        assertArrayEquals(new int[]{2, 1}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(2, 1))));
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); let e = 0; A.step('The first group has one node and never changes.', A.list('list', a, { hl: { 0: 'ok' } })); for (let s = 2; e < a.length - 1; s++) { const c = Math.min(s, a.length - 1 - e), H = k => Object.fromEntries([...Array(c).keys()].map(i => [e + 1 + i, k])); A.step(`Group of ${s}: ${c < s ? `only ${c} node${c > 1 ? 's are' : ' is'} left` : `${c} nodes`}. ${c % 2 ? 'Odd: keep the order.' : 'Even: reverse it.'}`, A.list('list', a, { hl: H('cur') })); if (c % 2 === 0) { a.splice(e + 1, c, ...a.slice(e + 1, e + 1 + c).reverse()); A.step('Reversed.', A.list('list', a, { hl: H('ok') })); } e += c; } A.step('All groups are done.', A.list('Result', a));
}
A.scenario('Complete groups', '10 nodes', () => run([5, 2, 6, 3, 9, 1, 7, 3, 8, 4]));
A.scenario('Short last group', '5 nodes', () => run([1, 1, 0, 6, 5]));
'''),

P(num=1665, slug="minimum-initial-energy-to-finish-tasks", title="Minimum Initial Energy to Finish Tasks", diff="Hard", topic="Greedy", cls="MinimumEffort",
idea="Do the tasks with the largest difference between required and used energy first.",
vname="Largest reserve first",
variants=[dict(
name="Backwards from the last task",
idea="Go through the tasks in reverse and compute the energy needed before each.",
approach=r'''
**Need before a task.** If `need` energy is required after a task, then `max(minimum, need + actual)` is required before it. Start with 0 after the last task, which is the one with the smallest reserve.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MinimumEffort {

    public int minimumEffort(int[][] tasks) {
        int[][] order = tasks.clone();
        Arrays.sort(order, Comparator.comparingInt(t -> t[1] - t[0]));
        int need = 0;
        for (int[] t : order) need = Math.max(t[1], need + t[0]);
        return need;
    }
}
''',
trace=r'''
function run(T) {
  const o = T.slice().sort((a, b) => a[1] - a[0] - b[1] + b[0]), L = o.map(t => `uses ${t[0]}, needs ${t[1]}`); let n = 0; A.step('Sort by the reserve, smallest first: this is the reversed order of work.', A.arr('tasks, last one first', L, { noIdx: true })); o.forEach((t, i) => { const p = n; n = Math.max(t[1], n + t[0]); A.step(`Before this task: max(${t[1]}, ${p} + ${t[0]}) = ${n}.`, A.arr('tasks, last one first', L, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ need: n })); }); A.step(`Initial energy ${n}.`, A.text('Result', n, 'ok'));
}
A.scenario('Five tasks', '5 tasks', () => run([[1, 3], [2, 4], [10, 11], [10, 12], [8, 9]]));
''',
)],
spec=r'''
Task `[actual, minimum]` can only be started with at least `minimum` energy and uses `actual` of it. In a freely chosen order, return the smallest initial energy that allows all tasks.

**Example**
```
[[1,2],[2,4],[4,8]]                   → 8
[[1,3],[2,4],[10,11],[10,12],[8,9]]   → 32
```

**Constraints**
* `1 <= tasks.length <= 10^5`, `actual <= minimum <= 10^4`
''',
approach=r'''
**Sort by `minimum - actual`.** What a task requires but does not use is still there for later tasks, so tasks with a large reserve come early. Swapping two neighbours in the wrong order never raises the need. Then go through the tasks: if the current energy is below the minimum, the initial energy had to be higher by the difference.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MinimumEffort {

    public int minimumEffort(int[][] tasks) {
        int[][] order = tasks.clone();
        Arrays.sort(order, Comparator.comparingInt(t -> t[0] - t[1]));
        int initial = 0, energy = 0;
        for (int[] t : order) {
            if (energy < t[1]) {
                initial += t[1] - energy;
                energy = t[1];
            }
            energy -= t[0];
        }
        return initial;
    }
}
''',
test=r'''
class MinimumEffortTest {

    private final MinimumEffort solution = new MinimumEffort();

    @Test
    void examples() {
        assertEquals(8, solution.minimumEffort(new int[][]{{1, 2}, {2, 4}, {4, 8}}));
        assertEquals(32, solution.minimumEffort(new int[][]{{1, 3}, {2, 4}, {10, 11}, {10, 12}, {8, 9}}));
        assertEquals(27, solution.minimumEffort(new int[][]{{1, 7}, {2, 8}, {3, 9}, {4, 10}, {5, 11}, {6, 12}}));
    }
}
''',
trace=r'''
function run(T) {
  const o = T.slice().sort((a, b) => a[0] - a[1] - b[0] + b[1]), L = o.map(t => `uses ${t[0]}, needs ${t[1]}`); let s = 0, e = 0; A.step('Sort by the reserve: needed minus used, largest first.', A.arr('tasks', L, { noIdx: true }), A.arr('reserve', o.map(t => t[1] - t[0]))); o.forEach((t, i) => { const d = Math.max(0, t[1] - e); s += d; e += d - t[0]; A.step(`${d ? `Energy is short by ${d}: start with that much more. ` : 'Enough energy. '}After the task, ${e} is left.`, A.arr('tasks', L, { noIdx: true, hl: { [i]: d ? 'cur' : 'ok' } }), A.vars({ initial: s, energy: e })); }); A.step(`Initial energy ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Growing reserve', '3 tasks', () => run([[1, 2], [2, 4], [4, 8]]));
A.scenario('Five tasks', '5 tasks', () => run([[1, 3], [2, 4], [10, 11], [10, 12], [8, 9]]));
'''),

P(num=788, slug="rotated-digits", title="Rotated Digits", diff="Medium", topic="Dynamic Programming", cls="RotatedDigits",
idea="A number is good if its front part or its last digit changes and neither is invalid.",
vname="Reuse the result without the last digit",
variants=[dict(
name="Check every number",
idea="Look at all digits of each number.",
approach=r'''
**Brute force.** Reject a number with 3, 4 or 7; accept it if it has at least one of 2, 5, 6, 9.

* Time: **O(n log n)** — up to five digits per number.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class RotatedDigits {

    public int rotatedDigits(int n) {
        int good = 0;
        for (int i = 1; i <= n; i++) {
            boolean valid = true, changed = false;
            for (int x = i; x > 0; x /= 10) {
                int d = x % 10;
                if (d == 3 || d == 4 || d == 7) valid = false;
                if (d == 2 || d == 5 || d == 6 || d == 9) changed = true;
            }
            if (valid && changed) good++;
        }
        return good;
    }
}
''',
trace=r'''
function run(a, b) {
  let g = 0; A.step(`Check the digits of each number from ${a} to ${b}.`, A.arr('invalid digits', [3, 4, 7], { noIdx: true }), A.arr('changing digits', [2, 5, 6, 9], { noIdx: true })); for (let i = a; i <= b; i++) { const s = String(i), v = !/[347]/.test(s), c = /[2569]/.test(s); if (v && c) g++; A.step(`${i}: ${v ? (c ? 'good' : 'unchanged') : 'invalid'}.`, A.chars('digits', s, { hl: Object.fromEntries([...s].map((d, k) => [k, /[347]/.test(d) ? 'bad' : /[2569]/.test(d) ? 'ok' : ''])) }), A.vars({ good: g })); } A.step(`${g} good numbers in this range.`, A.text('Result', g, 'ok'));
}
A.scenario('Two-digit numbers', '80 to 90', () => run(80, 90));
''',
)],
spec=r'''
Rotating by 180° keeps 0, 1, 8, swaps 2 with 5 and 6 with 9, and makes 3, 4, 7 invalid. A number is good if all its digits stay valid and the number changes. Return how many numbers from 1 to `n` are good.

**Example**
```
10 → 4   (2, 5, 6, 9)
1  → 0
2  → 1
```

**Constraints**
* `1 <= n <= 10^4`
''',
approach=r'''
**Three states.** 0 = unchanged, 1 = changed, 2 = invalid. The state of `i` is the larger of the state of `i / 10` and the state of the digit `i % 10`: invalid beats changed, and changed beats unchanged. Count the numbers with state 1.

* Time: **O(n)** — constant work per number.
* Space: **O(n)** — the states.
''',
tc="n", sc="n",
java=r'''
public class RotatedDigits {

    public int rotatedDigits(int n) {
        int[] digit = {0, 0, 1, 2, 2, 1, 1, 2, 0, 1}, state = new int[n + 1];
        int good = 0;
        for (int i = 1; i <= n; i++) {
            state[i] = Math.max(state[i / 10], digit[i % 10]);
            if (state[i] == 1) good++;
        }
        return good;
    }
}
''',
test=r'''
class RotatedDigitsTest {

    private final RotatedDigits solution = new RotatedDigits();

    @Test
    void examples() {
        assertEquals(4, solution.rotatedDigits(10));
        assertEquals(0, solution.rotatedDigits(1));
        assertEquals(1, solution.rotatedDigits(2));
        assertEquals(40, solution.rotatedDigits(100));
        assertEquals(247, solution.rotatedDigits(857));
    }
}
''',
trace=r'''
function run(n) {
  const D = [0, 0, 1, 2, 2, 1, 1, 2, 0, 1], N = ['unchanged', 'changed', 'invalid'], s = [0]; let g = 0; A.step('Every digit has a state: 0 unchanged, 1 changed, 2 invalid.', A.arr('digit state', D)); for (let i = 1; i <= n; i++) { s[i] = Math.max(s[Math.floor(i / 10)], D[i % 10]); if (s[i] === 1) g++; A.step(i < 10 ? `${i} is ${N[s[i]]}.` : `${i}: front ${Math.floor(i / 10)} is ${N[s[Math.floor(i / 10)]]}, last digit ${i % 10} is ${N[D[i % 10]]}, so ${N[s[i]]}.`, A.arr('state', s, { hl: { [i]: s[i] === 1 ? 'ok' : s[i] ? 'bad' : 'cur', ...(i > 9 ? { [Math.floor(i / 10)]: 'alt' } : {}) } }), A.vars({ good: g })); } A.step(`${g} good numbers.`, A.text('Result', g, 'ok'));
}
A.scenario('Up to ten', 'n = 10', () => run(10));
A.scenario('Two digits', 'n = 25', () => run(25));
'''),

P(num=1537, slug="get-the-maximum-score", title="Get the Maximum Score", diff="Hard", topic="Two Pointers", cls="MaximumPathScore",
idea="Paths may only switch at common values, so take the larger partial sum between two of them.",
vname="Best of the parts between common values",
variants=[dict(
name="Recursion from each position",
idea="The best score from a position is its value plus the best continuation; at a common value, compare both arrays.",
approach=r'''
**DP from the right.** `best1[i]` is the largest sum starting at `nums1[i]`. If the value also occurs in `nums2`, the path may go on in either array. A map finds the partner position. Processing the values from the largest to the smallest makes all later results available.

* Time: **O(m + n)** — each position once, with a hash lookup.
* Space: **O(m + n)** — two tables and the map.
''',
tc="n", sc="n",
java=r'''
public class MaximumPathScore {

    public int maxSum(int[] nums1, int[] nums2) {
        int m = nums1.length, n = nums2.length;
        MyHashMap<Integer, Integer> place = new MyHashMap<>();
        for (int j = 0; j < n; j++) place.put(nums2[j], j);
        long[] a = new long[m + 1], b = new long[n + 1];
        int j = n - 1;
        for (int i = m - 1; i >= 0; i--) {
            Integer partner = place.get(nums1[i]);
            if (partner == null) {
                a[i] = nums1[i] + a[i + 1];
                continue;
            }
            for (; j > partner; j--) b[j] = nums2[j] + b[j + 1];
            a[i] = b[partner] = nums1[i] + Math.max(a[i + 1], b[partner + 1]);
            j = partner - 1;
        }
        for (; j >= 0; j--) b[j] = nums2[j] + b[j + 1];
        return (int) (Math.max(a[0], b[0]) % 1_000_000_007);
    }
}
''',
trace=r'''
function run(p, q) {
  const a = p.map(() => ''), b = q.map(() => ''), V = (x, y, h1 = {}, h2 = {}) => [A.arr('nums1', p, { hl: h1 }), A.arr('best from here', a, { hl: h1 }), A.arr('nums2', q, { hl: h2 }), A.arr('best from here ', b, { hl: h2 })]; A.step('Fill in the best sums from right to left.', ...V()); let j = q.length - 1; const g = (r, i) => r[i] || 0; for (let i = p.length - 1; i >= 0; i--) { const k = q.indexOf(p[i]); if (k < 0) { a[i] = p[i] + g(a, i + 1); A.step(`${p[i]} is only in nums1: ${a[i]}.`, ...V(0, 0, { [i]: 'cur' })); continue; } for (; j > k; j--) { b[j] = q[j] + g(b, j + 1); A.step(`${q[j]} is only in nums2: ${b[j]}.`, ...V(0, 0, {}, { [j]: 'cur' })); } a[i] = b[k] = p[i] + Math.max(g(a, i + 1), g(b, k + 1)); j = k - 1; A.step(`${p[i]} is in both: continue the better way, ${a[i]}.`, ...V(0, 0, { [i]: 'ok' }, { [k]: 'ok' })); } for (; j >= 0; j--) { b[j] = q[j] + g(b, j + 1); A.step(`${q[j]} is only in nums2: ${b[j]}.`, ...V(0, 0, {}, { [j]: 'cur' })); } A.step(`Largest score: ${Math.max(a[0], b[0])}.`, A.text('Result', Math.max(a[0], b[0]), 'ok'));
}
A.scenario('Two common values', 'switch at 4 and 8', () => run([2, 4, 5, 8, 10], [4, 6, 8, 9]));
''',
)],
spec=r'''
`nums1` and `nums2` are strictly increasing. A path runs through one of them from left to right and may switch to the other array at a value that occurs in both. Return the largest sum of the visited values (common values count once), modulo `10^9 + 7`.

**Example**
```
[2,4,5,8,10], [4,6,8,9]      → 30   (2, 4, 6, 8, 10)
[1,3,5,7,9], [3,5,100]       → 109
[1,2,3,4,5], [6,7,8,9,10]    → 40
```

**Constraints**
* up to `10^5` values each
''',
approach=r'''
**Merge with two sums.** Always advance the pointer with the smaller value and add it to the sum of its array. When both values are equal, both paths can meet: set both sums to `max(sum1, sum2) + value`. At the end, take the larger sum. Reduce only the final result, because comparisons need the true values.

* Time: **O(m + n)** — each value once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximumPathScore {

    public int maxSum(int[] nums1, int[] nums2) {
        long a = 0, b = 0;
        int i = 0, j = 0;
        while (i < nums1.length || j < nums2.length) {
            if (j == nums2.length || i < nums1.length && nums1[i] < nums2[j]) a += nums1[i++];
            else if (i == nums1.length || nums2[j] < nums1[i]) b += nums2[j++];
            else {
                a = b = Math.max(a, b) + nums1[i++];
                j++;
            }
        }
        return (int) (Math.max(a, b) % 1_000_000_007);
    }
}
''',
test=r'''
class MaximumPathScoreTest {

    private final MaximumPathScore solution = new MaximumPathScore();

    @Test
    void examples() {
        assertEquals(30, solution.maxSum(new int[]{2, 4, 5, 8, 10}, new int[]{4, 6, 8, 9}));
        assertEquals(109, solution.maxSum(new int[]{1, 3, 5, 7, 9}, new int[]{3, 5, 100}));
        assertEquals(40, solution.maxSum(new int[]{1, 2, 3, 4, 5}, new int[]{6, 7, 8, 9, 10}));
    }
}
''',
trace=r'''
function run(p, q) {
  let a = 0, b = 0, i = 0, j = 0; A.step('Advance the pointer with the smaller value.', A.arr('nums1', p), A.arr('nums2', q)); while (i < p.length || j < q.length) { const h1 = {}, h2 = {}; let t; if (j === q.length || (i < p.length && p[i] < q[j])) { h1[i] = 'cur'; a += p[i]; t = `Take ${p[i++]} in nums1.`; } else if (i === p.length || q[j] < p[i]) { h2[j] = 'cur'; b += q[j]; t = `Take ${q[j++]} in nums2.`; } else { h1[i] = h2[j] = 'ok'; const m = Math.max(a, b); t = `${p[i]} is in both: max(${a}, ${b}) + ${p[i]} = ${m + p[i]} for both paths.`; a = b = m + p[i]; i++; j++; } A.step(t, A.arr('nums1', p, { hl: h1 }), A.arr('nums2', q, { hl: h2 }), A.vars({ sum1: a, sum2: b })); } A.step(`Largest score: ${Math.max(a, b)}.`, A.text('Result', Math.max(a, b), 'ok'));
}
A.scenario('Two common values', 'switch at 4 and 8', () => run([2, 4, 5, 8, 10], [4, 6, 8, 9]));
A.scenario('Large value at the end', 'switch at 3 and 5', () => run([1, 3, 5, 7, 9], [3, 5, 100]));
'''),

P(num=1664, slug="ways-to-make-a-fair-array", title="Ways to Make a Fair Array", diff="Medium", topic="Prefix Sum", cls="WaysToMakeFair",
idea="Removing an element turns even indices on its right into odd ones and vice versa.",
vname="Sides swap after the removal",
variants=[dict(
name="Remove and add up",
idea="Compute both sums from scratch for every removal.",
approach=r'''
**Brute force.** Elements after the removed one move by one place, so their parity flips.

* Time: **O(n²)** — a full pass per index.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class WaysToMakeFair {

    public int waysToMakeFair(int[] nums) {
        int ways = 0;
        for (int skip = 0; skip < nums.length; skip++) {
            int difference = 0;
            for (int i = 0; i < nums.length; i++) {
                if (i == skip) continue;
                int at = i < skip ? i : i - 1;
                difference += at % 2 == 0 ? nums[i] : -nums[i];
            }
            if (difference == 0) ways++;
        }
        return ways;
    }
}
''',
trace=r'''
function run(a) {
  let w = 0; A.step('Remove each index and add up the rest.', A.arr('nums', a)); a.forEach((_, i) => { const b = a.filter((_, j) => j !== i), e = b.reduce((s, x, k) => s + (k % 2 ? 0 : x), 0), o = b.reduce((s, x, k) => s + (k % 2 ? x : 0), 0); if (e === o) w++; A.step(`Without index ${i}: even ${e}, odd ${o}.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.arr('rest', b, { hl: Object.fromEntries(b.map((_, k) => [k, k % 2 ? 'alt' : 'sel'])) }), A.vars({ ways: w })); }); A.step(`${w} way${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('One way', '[2,1,6,4]', () => run([2, 1, 6, 4]));
''',
)],
spec=r'''
Return the number of indices whose removal leaves an array in which the sum at even indices equals the sum at odd indices.

**Example**
```
[2,1,6,4] → 1   (remove index 1: 2 + 4 = 6)
[1,1,1]   → 3
[1,2,3]   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Four sums.** Keep the even and odd sums on the left and on the right of the current index. After removing it, the even sum is `leftEven + rightOdd` and the odd sum `leftOdd + rightEven`.

* Time: **O(n)** — two passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class WaysToMakeFair {

    public int waysToMakeFair(int[] nums) {
        int[] left = new int[2], right = new int[2];
        for (int i = 0; i < nums.length; i++) right[i % 2] += nums[i];
        int ways = 0;
        for (int i = 0; i < nums.length; i++) {
            right[i % 2] -= nums[i];
            if (left[0] + right[1] == left[1] + right[0]) ways++;
            left[i % 2] += nums[i];
        }
        return ways;
    }
}
''',
test=r'''
class WaysToMakeFairTest {

    private final WaysToMakeFair solution = new WaysToMakeFair();

    @Test
    void examples() {
        assertEquals(1, solution.waysToMakeFair(new int[]{2, 1, 6, 4}));
        assertEquals(3, solution.waysToMakeFair(new int[]{1, 1, 1}));
        assertEquals(0, solution.waysToMakeFair(new int[]{1, 2, 3}));
        assertEquals(1, solution.waysToMakeFair(new int[]{5}));
    }
}
''',
trace=r'''
function run(a) {
  const l = [0, 0], r = [0, 0]; let w = 0; a.forEach((x, i) => (r[i % 2] += x)); A.step('At first everything is on the right side.', A.arr('nums', a), A.vars({ 'right even': r[0], 'right odd': r[1] })); a.forEach((x, i) => { r[i % 2] -= x; const e = l[0] + r[1], o = l[1] + r[0]; if (e === o) w++; A.step(`Remove index ${i}: even ${l[0]} + ${r[1]} = ${e}, odd ${l[1]} + ${r[0]} = ${o}. ${e === o ? 'Fair!' : 'Not fair.'}`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((_, j) => [j, (j < i ? j : j + 1) % 2 ? 'alt' : 'sel'])), [i]: e === o ? 'ok' : 'bad' } }), A.vars({ 'left even': l[0], 'left odd': l[1], 'right even': r[0], 'right odd': r[1], ways: w })); l[i % 2] += x; }); A.step(`${w} way${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('One way', '[2,1,6,4]', () => run([2, 1, 6, 4]));
A.scenario('Every index works', '[1,1,1]', () => run([1, 1, 1]));
'''),

P(num=1760, slug="minimum-limit-of-balls-in-a-bag", title="Minimum Limit of Balls in a Bag", diff="Medium", topic="Binary Search", cls="MinimumBagLimit",
idea="For a limit, the number of splits is easy to count; find the smallest limit that is affordable.",
vname="Search the largest bag size",
variants=[dict(
name="Split the bag with the largest parts",
idea="Give each operation to the bag whose largest part is currently the biggest.",
approach=r'''
**Heap of bags.** Each original bag remembers into how many parts it is divided; its largest part is `⌈size / parts⌉`. Every operation adds one part to the bag at the top. Correct, but the number of operations can be huge.

* Time: **O((n + k) log n)** — `k` operations.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class MinimumBagLimit {

    public int minimumSize(int[] nums, int maxOperations) {
        PriorityQueue<int[]> bags = new PriorityQueue<>((a, b) -> Integer.compare(largest(b), largest(a)));
        for (int x : nums) bags.add(new int[]{x, 1});
        for (int k = 0; k < maxOperations; k++) {
            int[] bag = bags.poll();
            bag[1]++;
            bags.add(bag);
        }
        return largest(bags.peek());
    }

    private int largest(int[] bag) {
        return (bag[0] - 1) / bag[1] + 1;
    }
}
''',
trace=r'''
function run(a, k) {
  const b = a.map(x => [x, 1]), L = x => Math.ceil(x[0] / x[1]); const V = h => [A.arr('bags', a, { hl: h }), A.arr('parts', b.map(x => x[1])), A.arr('largest part', b.map(L), { hl: h })]; A.step('Every bag starts as one part.', V({})); for (let i = 1; i <= k; i++) { const m = b.map(L), j = m.indexOf(Math.max(...m)); b[j][1]++; A.step(`Operation ${i}: divide the bag of ${b[j][0]} into ${b[j][1]} parts, the largest is now ${L(b[j])}.`, V({ [j]: 'ok' })); } const r = Math.max(...b.map(L)); A.step(`Largest bag: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Four bags', 'maxOperations = 4', () => run([2, 4, 8, 2], 4));
''',
)],
spec=r'''
One operation divides a bag of balls into two non-empty bags. With at most `maxOperations`, return the smallest possible size of the largest bag.

**Example**
```
[9], maxOperations = 2       → 3
[2,4,8,2], maxOperations = 4 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, values up to `10^9`
''',
approach=r'''
**Binary search on the answer.** To bring a bag of `x` balls to at most `limit`, it must become `⌈x / limit⌉` bags, which takes `(x - 1) / limit` operations. A larger limit needs no more operations, so the smallest feasible one can be searched.

* Time: **O(n log V)** — `V` is the largest bag.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MinimumBagLimit {

    public int minimumSize(int[] nums, int maxOperations) {
        int lo = 1, hi = 1;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int limit = lo + (hi - lo) / 2;
            long operations = 0;
            for (int x : nums) operations += (x - 1) / limit;
            if (operations <= maxOperations) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
}
''',
test=r'''
class MinimumBagLimitTest {

    private final MinimumBagLimit solution = new MinimumBagLimit();

    @Test
    void examples() {
        assertEquals(3, solution.minimumSize(new int[]{9}, 2));
        assertEquals(2, solution.minimumSize(new int[]{2, 4, 8, 2}, 4));
        assertEquals(7, solution.minimumSize(new int[]{7, 17}, 2));
        assertEquals(500000000, solution.minimumSize(new int[]{1000000000, 1000000000}, 2));
    }
}
''',
trace=r'''
function run(a, k) {
  let l = 1, h = Math.max(...a); A.step(`Search the smallest limit that needs at most ${k} operations.`, A.arr('bags', a), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h) >> 1, o = a.map(x => Math.floor((x - 1) / m)), s = o.reduce((x, y) => x + y), ok = s <= k; A.step(`Limit ${m}: ${s} operations. ${ok ? 'Affordable: try smaller.' : 'Too many: go larger.'}`, A.arr('bags', a, { hl: Object.fromEntries(o.map((x, i) => [i, x ? 'cur' : ''])) }), A.arr('splits', o), A.vars({ low: l, high: h })); if (ok) h = m; else l = m + 1; } A.step(`Smallest limit: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Four bags', 'maxOperations = 4', () => run([2, 4, 8, 2], 4));
A.scenario('One bag', 'maxOperations = 2', () => run([9], 2));
'''),

P(num=980, slug="unique-paths-iii", title="Unique Paths III", diff="Hard", topic="Backtracking", cls="UniquePathsThree",
idea="Mark cells while walking; a path counts if the end is reached when no free cell is left.",
vname="Walk and count the free cells",
variants=[dict(
name="Memoize visited sets",
idea="Different walks can visit the same cells and end at the same place; count their continuations once.",
approach=r'''
**Bit mask DP.** The state is the current cell and the set of visited cells as bits. The number of ways to complete the path depends only on this state.

* Time: **O(4 · N · 2^N)** — `N` cells, all sets in the worst case.
* Space: **O(N · 2^N)** — only reached states are stored.
''',
tc="exp", sc="exp",
java=r'''
public class UniquePathsThree {

    private MyHashMap<Integer, Integer> memo;
    private int[][] grid;
    private int all;

    public int uniquePathsIII(int[][] grid) {
        this.grid = grid;
        memo = new MyHashMap<>();
        all = 0;
        int start = 0;
        for (int i = 0; i < grid.length * grid[0].length; i++) {
            int x = grid[i / grid[0].length][i % grid[0].length];
            if (x >= 0) all |= 1 << i;
            if (x == 1) start = i;
        }
        return ways(start, 1 << start);
    }

    private int ways(int cell, int seen) {
        int m = grid.length, n = grid[0].length, r = cell / n, c = cell % n;
        if (grid[r][c] == 2) return seen == all ? 1 : 0;
        int key = seen << 5 | cell;
        if (memo.containsKey(key)) return memo.get(key);
        int sum = 0;
        int[][] next = {{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}};
        for (int[] p : next) {
            if (p[0] < 0 || p[1] < 0 || p[0] == m || p[1] == n) continue;
            int to = p[0] * n + p[1];
            if ((all >> to & 1) == 1 && (seen >> to & 1) == 0) sum += ways(to, seen | 1 << to);
        }
        memo.put(key, sum);
        return sum;
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, F = G.flat(), all = F.reduce((s, x, i) => s | (x >= 0 ? 1 << i : 0), 0), M = new Map(); let hit = 0, shown = 0; const V = (s, c, k) => A.grid('visited cells', G.map((r, i) => r.map((x, j) => (x === -1 ? '✕' : x === 1 ? 'S' : x === 2 ? 'E' : ''))), { hl: { ...Object.fromEntries(F.map((_, i) => [`${Math.floor(i / n)},${i % n}`, s >> i & 1 ? 'sel' : ''])), [`${Math.floor(c / n)},${c % n}`]: k } }); const st = F.indexOf(1); A.step('A state is the set of visited cells and the current one.', V(1 << st, st, 'cur')); const f = (c, s) => { if (F[c] === 2) return s === all ? 1 : 0; const k = s * 32 + c; if (M.has(k)) { hit++; if (shown++ < 45) A.step(`This state is known: ${M.get(k)} way${M.get(k) === 1 ? '' : 's'}.`, V(s, c, 'alt'), A.vars({ states: M.size })); return M.get(k); } let t = 0; const r = Math.floor(c / n), q = c % n; for (const [a, b] of [[r + 1, q], [r - 1, q], [r, q + 1], [r, q - 1]]) { if (a < 0 || b < 0 || a >= m || b >= n) continue; const z = a * n + b; if (all >> z & 1 && !(s >> z & 1)) t += f(z, s | 1 << z); } M.set(k, t); if (shown++ < 45) A.step(`From here, ${t} way${t === 1 ? '' : 's'} to finish.`, V(s, c, t ? 'ok' : 'bad'), A.vars({ states: M.size })); return t; }; const w = f(st, 1 << st); A.step(`${M.size} states, ${hit} looked up again: ${w} paths.`, A.text('Result', w, 'ok'));
}
A.scenario('No obstacles', '3 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]));
''',
)],
spec=r'''
In the grid, 1 is the start, 2 the end, 0 a free cell and -1 an obstacle. Return the number of paths from start to end (moving in four directions) that visit every cell without an obstacle exactly once.

**Example**
```
[[1,0,0,0],[0,0,0,0],[0,0,2,-1]] → 2
[[1,0,0,0],[0,0,0,0],[0,0,0,2]]  → 4
[[0,1],[2,0]]                    → 0
```

**Constraints**
* at most `20` cells
''',
approach=r'''
**Backtracking.** Block a cell when entering it and free it when leaving. `left` is the number of steps still needed to visit everything. At the end cell, the path is complete exactly if `left` is 0.

* Time: **O(3^(m · n))** — at most three ways on from each cell.
* Space: **O(m · n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class UniquePathsThree {

    public int uniquePathsIII(int[][] grid) {
        int left = 0, r = 0, c = 0;
        for (int i = 0; i < grid.length; i++) {
            for (int j = 0; j < grid[0].length; j++) {
                if (grid[i][j] >= 0) left++;
                if (grid[i][j] == 1) {
                    r = i;
                    c = j;
                }
            }
        }
        return walk(grid, r, c, left - 1);
    }

    private int walk(int[][] g, int r, int c, int left) {
        if (r < 0 || c < 0 || r == g.length || c == g[0].length || g[r][c] < 0) return 0;
        if (g[r][c] == 2) return left == 0 ? 1 : 0;
        int before = g[r][c];
        g[r][c] = -1;
        int paths = walk(g, r + 1, c, left - 1) + walk(g, r - 1, c, left - 1) + walk(g, r, c + 1, left - 1) + walk(g, r, c - 1, left - 1);
        g[r][c] = before;
        return paths;
    }
}
''',
test=r'''
class UniquePathsThreeTest {

    private final UniquePathsThree solution = new UniquePathsThree();

    @Test
    void examples() {
        assertEquals(2, solution.uniquePathsIII(new int[][]{{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 2, -1}}));
        assertEquals(4, solution.uniquePathsIII(new int[][]{{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 2}}));
        assertEquals(0, solution.uniquePathsIII(new int[][]{{0, 1}, {2, 0}}));
    }
}
''',
trace=r'''
function run(G) {
  const R = G.length, C = G[0].length; let s, n = 0, k = 0, dead = 0; G.forEach((r, i) => r.forEach((x, j) => { if (x >= 0) n++; if (x === 1) s = [i, j]; })); const S = G.map(r => r.map(x => (x === -1 ? '✕' : x === 1 ? 'S' : x === 2 ? 'E' : ''))), P = []; const V = c => A.grid('grid', S.map((r, i) => r.map((x, j) => { const p = P.findIndex(q => q[0] === i && q[1] === j); return p > 0 && x !== 'E' ? p : x; })), { hl: Object.fromEntries(P.map((q, i) => [q.join(','), i === P.length - 1 ? c : 'sel'])) }); A.step(`${n} cells must be visited, from S to E.`, V('cur')); (function f(i, j) { if (i < 0 || j < 0 || i >= R || j >= C || G[i][j] < 0 || P.some(p => p[0] === i && p[1] === j)) return false; P.push([i, j]); if (G[i][j] === 2) { const ok = P.length === n; if (ok) k++; else dead++; if (ok || dead <= 12) A.step(ok ? `All ${n} cells visited: path number ${k}.` : `The end is reached too early, after ${P.length} of ${n} cells.`, V(ok ? 'ok' : 'bad'), A.vars({ paths: k })); P.pop(); return true; } let any = false; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) any = f(i + a, j + b) || any; if (!any && ++dead <= 12) A.step(`Dead end after ${P.length} cells: go back.`, V('bad'), A.vars({ paths: k })); P.pop(); return true; })(...s); A.step(`${k} paths.`, A.text('Result', k, 'ok'));
}
A.scenario('One obstacle', '3 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]));
A.scenario('No path possible', '2 × 2', () => run([[0, 1], [2, 0]]));
'''),

P(num=2054, slug="two-best-non-overlapping-events", title="Two Best Non-Overlapping Events", diff="Medium", topic="Heap", cls="TwoBestEvents",
idea="Go through the events by start; the best value among those already finished is the partner.",
vname="Best finished event",
variants=[dict(
name="All pairs",
idea="Compare every event with every other.",
approach=r'''
**Brute force.** Two events fit together if one starts after the other ends. Single events count as well.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class TwoBestEvents {

    public int maxTwoEvents(int[][] events) {
        int best = 0;
        for (int[] a : events) {
            best = Math.max(best, a[2]);
            for (int[] b : events) if (a[1] < b[0]) best = Math.max(best, a[2] + b[2]);
        }
        return best;
    }
}
''',
trace=r'''
function run(E) {
  let b = 0; const L = E.map(v => `${v[0]}–${v[1]}: ${v[2]}`); A.step('Try every event alone and with a later one.', A.arr('events', L, { noIdx: true })); E.forEach((x, i) => { b = Math.max(b, x[2]); const l = E.map((y, j) => j).filter(j => x[1] < E[j][0]), m = l.length ? Math.max(...l.map(j => E[j][2])) : 0; b = Math.max(b, x[2] + m); A.step(l.length ? `${L[i]}: the best later event adds ${m}, sum ${x[2] + m}.` : `${L[i]}: no later event.`, A.arr('events', L, { noIdx: true, hl: { ...Object.fromEntries(l.map(j => [j, 'ok'])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two short events', '[1–3], [4–5], [2–4]', () => run([[1, 3, 2], [4, 5, 2], [2, 4, 3]]));
''',
)],
spec=r'''
`events[i] = [start, end, value]`, both ends included. Choose at most two events that do not overlap (the second starts after the first has ended) and return the largest sum of values.

**Example**
```
[[1,3,2],[4,5,2],[2,4,3]] → 4
[[1,3,2],[4,5,2],[1,5,5]] → 5
[[1,5,3],[1,5,1],[6,6,5]] → 8
```

**Constraints**
* `2 <= events.length <= 10^5`
''',
approach=r'''
**Two sorted orders.** Sort one copy by start and one by end. For each event by start, move the pointer in the second order over all events that ended before and keep their best value. The event together with this value is a candidate; 0 means attending only one.

* Time: **O(n log n)** — sorting; the scan is linear.
* Space: **O(n)** — the two copies.
''',
tc="nlogn", sc="n",
java=r'''
public class TwoBestEvents {

    public int maxTwoEvents(int[][] events) {
        int[][] byStart = events.clone(), byEnd = events.clone();
        Arrays.sort(byStart, Comparator.comparingInt(e -> e[0]));
        Arrays.sort(byEnd, Comparator.comparingInt(e -> e[1]));
        int best = 0, finished = 0, next = 0;
        for (int[] e : byStart) {
            while (byEnd[next][1] < e[0]) finished = Math.max(finished, byEnd[next++][2]);
            best = Math.max(best, finished + e[2]);
        }
        return best;
    }
}
''',
test=r'''
class TwoBestEventsTest {

    private final TwoBestEvents solution = new TwoBestEvents();

    @Test
    void examples() {
        assertEquals(4, solution.maxTwoEvents(new int[][]{{1, 3, 2}, {4, 5, 2}, {2, 4, 3}}));
        assertEquals(5, solution.maxTwoEvents(new int[][]{{1, 3, 2}, {4, 5, 2}, {1, 5, 5}}));
        assertEquals(8, solution.maxTwoEvents(new int[][]{{1, 5, 3}, {1, 5, 1}, {6, 6, 5}}));
    }
}
''',
trace=r'''
function run(E) {
  const s = E.slice().sort((a, b) => a[0] - b[0]), e = E.slice().sort((a, b) => a[1] - b[1]), L = x => x.map(v => `${v[0]}–${v[1]}: ${v[2]}`); let b = 0, f = 0, n = 0; A.step('Sort once by start and once by end.', A.arr('by start', L(s), { noIdx: true }), A.arr('by end', L(e), { noIdx: true })); s.forEach((x, i) => { const o = n; while (e[n][1] < x[0]) f = Math.max(f, e[n++][2]); b = Math.max(b, f + x[2]); A.step(`${n > o ? `${n - o} more event${n - o > 1 ? 's' : ''} ended before day ${x[0]}. ` : ''}${x[2]} + ${f} = ${x[2] + f}.`, A.arr('by start', L(s), { noIdx: true, hl: { [i]: 'cur' } }), A.arr('by end', L(e), { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(k => [k, 'sel'])) }), A.vars({ 'best finished': f, best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two short events', '[1–3], [4–5], [2–4]', () => run([[1, 3, 2], [4, 5, 2], [2, 4, 3]]));
A.scenario('One long event wins', '[1–3], [4–5], [1–5]', () => run([[1, 3, 2], [4, 5, 2], [1, 5, 5]]));
'''),

P(num=920, slug="number-of-music-playlists", title="Number of Music Playlists", diff="Hard", topic="Multidimensional DP", cls="MusicPlaylists",
idea="The next song is either new or one that was not among the last k.",
vname="DP over length and different songs",
variants=[dict(
name="Inclusion and exclusion",
idea="Count lists that may leave out songs, then correct with alternating signs.",
approach=r'''
**Leave out songs.** With only `m` songs available and repeats after `k` others, there are `m! / (m - k)! · (m - k)^(goal - k)` lists, which need not use all songs. Alternating sums over the number of left-out songs remove those that miss some: `Σ (-1)^(n - m) · C(n, m) · lists(m)`. All factorials cancel nicely with modular inverses.

* Time: **O(n log goal)** — one fast power per term.
* Space: **O(n)** — factorials.
''',
tc="nlogn", sc="n",
java=r'''
public class MusicPlaylists {

    private static final long MOD = 1_000_000_007;

    public int numMusicPlaylists(int n, int goal, int k) {
        long[] factorial = new long[n + 1];
        factorial[0] = 1;
        for (int i = 1; i <= n; i++) factorial[i] = factorial[i - 1] * i % MOD;
        long sum = 0;
        for (int m = k + 1; m <= n; m++) {
            long term = power(m - k, goal - k) * power(factorial[n - m] * factorial[m - k] % MOD, MOD - 2) % MOD;
            sum += (n - m) % 2 == 0 ? term : MOD - term;
        }
        return (int) (sum % MOD * factorial[n] % MOD);
    }

    private long power(long base, long exponent) {
        long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
}
''',
trace=r'''
function run(n, g, k) {
  const F = x => (x < 2 ? 1 : x * F(x - 1)); let s = 0; A.step('Count the lists that use only some of the songs, with alternating signs.', A.vars({ n, goal: g, k })); for (let m = n; m > k; m--) { const l = F(m) / F(m - k) * (m - k) ** (g - k), c = F(n) / F(m) / F(n - m), q = (n - m) % 2 ? -1 : 1; s += q * c * l; A.step(`Only ${m} song${m > 1 ? 's' : ''}: ${c} choice${c > 1 ? 's' : ''} of songs × ${l} lists, ${q > 0 ? 'add' : 'subtract'} ${c * l}.`, A.vars({ choices: c, lists: l, sum: s })); } A.step(`With ${k} or fewer songs no list of this length is possible.`, A.vars({ sum: s })); A.step(`${s} playlists.`, A.text('Result', s, 'ok'));
}
A.scenario('One song in between', 'n = 3, goal = 5, k = 1', () => run(3, 5, 1));
''',
)],
spec=r'''
Create a playlist of `goal` songs from `n` different ones so that each song is played at least once, and a song is repeated only after at least `k` other songs. Return the number of playlists modulo `10^9 + 7`.

**Example**
```
n = 3, goal = 3, k = 1 → 6
n = 2, goal = 3, k = 0 → 6
n = 2, goal = 3, k = 1 → 2   ([1,2,1], [2,1,2])
```

**Constraints**
* `0 <= k < n <= goal <= 100`
''',
approach=r'''
**Last song.** `ways[j]` for the current length counts the lists with `j` different songs. Append a new song: `n - (j - 1)` choices from a list with `j - 1`. Or repeat one: the last `k` songs are forbidden and all different, so `j - k` remain.

* Time: **O(goal · n)** — each length and number of songs.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class MusicPlaylists {

    public int numMusicPlaylists(int n, int goal, int k) {
        long mod = 1_000_000_007;
        long[] ways = new long[n + 1];
        ways[0] = 1;
        for (int length = 1; length <= goal; length++) {
            for (int j = n; j > 0; j--)
                ways[j] = (ways[j - 1] * (n - j + 1) + ways[j] * Math.max(0, j - k)) % mod;
            ways[0] = 0;
        }
        return (int) ways[n];
    }
}
''',
test=r'''
class MusicPlaylistsTest {

    private final MusicPlaylists solution = new MusicPlaylists();

    @Test
    void examples() {
        assertEquals(6, solution.numMusicPlaylists(3, 3, 1));
        assertEquals(6, solution.numMusicPlaylists(2, 3, 0));
        assertEquals(2, solution.numMusicPlaylists(2, 3, 1));
        assertEquals(36, solution.numMusicPlaylists(3, 4, 0));
    }
}
''',
trace=r'''
function run(n, g, k) {
  let w = [1, ...new Array(n).fill(0)]; A.step(`${n} songs, length ${g}, at least ${k} other song${k === 1 ? '' : 's'} before a repeat.`, A.arr('lists by number of different songs', w)); for (let l = 1; l <= g; l++) { const o = w.slice(); w = o.map((x, j) => (j ? o[j - 1] * (n - j + 1) + x * Math.max(0, j - k) : 0)); const t = w.map((x, j) => (x ? `${j} different: ${o[j - 1]} × ${n - j + 1} new + ${o[j]} × ${Math.max(0, j - k)} repeated = ${x}` : '')).filter(Boolean); A.step(`Length ${l}. ${t.join('; ')}.`, A.arr('before', o), A.arr('lists by number of different songs', w, { hl: Object.fromEntries(w.map((x, j) => [j, x ? 'ok' : ''])) })); } A.step(`All ${n} songs must occur: ${w[n]}.`, A.text('Result', w[n], 'ok'));
}
A.scenario('Free repeats', 'n = 2, goal = 3, k = 0', () => run(2, 3, 0));
A.scenario('One song in between', 'n = 3, goal = 5, k = 1', () => run(3, 5, 1));
'''),

P(num=1368, slug="minimum-cost-to-make-at-least-one-valid-path-in-a-grid", title="Minimum Cost to Make at Least One Valid Path in a Grid", diff="Hard", topic="Shortest Path", cls="MinCostValidPath",
idea="Following the arrow is free, any other direction costs 1; free moves go to the front of the queue.",
vname="0-1 breadth-first search",
variants=[dict(
name="Dijkstra with a heap",
idea="Use the general shortest path algorithm.",
approach=r'''
**Priority queue.** Take the cell with the smallest cost each time. This works for any weights, but every heap operation costs a logarithm.

* Time: **O(m · n · log(m · n))** — heap operations for up to 4 edges per cell.
* Space: **O(m · n)** — costs and heap.
''',
tc="nlogn", sc="n2",
java=r'''
public class MinCostValidPath {

    public int minCost(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] move = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        boolean[][] done = new boolean[m][n];
        PriorityQueue<int[]> queue = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        queue.add(new int[]{0, 0, 0});
        while (true) {
            int[] p = queue.poll();
            int r = p[1], c = p[2];
            if (r == m - 1 && c == n - 1) return p[0];
            if (done[r][c]) continue;
            done[r][c] = true;
            for (int d = 0; d < 4; d++) {
                int x = r + move[d][0], y = c + move[d][1];
                if (x >= 0 && y >= 0 && x < m && y < n && !done[x][y])
                    queue.add(new int[]{p[0] + (grid[r][c] == d + 1 ? 0 : 1), x, y});
            }
        }
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, D = [[0, 1], [0, -1], [1, 0], [-1, 0]], F = {}, AR = G.map(r => r.map(x => ' →←↓↑'[x])), Q = [[0, 0, 0]]; const T = G.map(r => r.map(() => '')); A.step('Always continue with the cheapest cell.', A.grid('arrows', AR)); while (Q.length) { Q.sort((a, b) => a[0] - b[0]); const [k, r, c] = Q.shift(); if (T[r][c] !== '') continue; T[r][c] = k; const e = r === m - 1 && c === n - 1; A.step(`Finish (${r}, ${c}) with cost ${k}.`, A.grid('arrows', AR, { hl: { [`${r},${c}`]: 'cur' } }), A.grid('final cost', T, { hl: { ...F, [`${r},${c}`]: e ? 'ok' : 'cur' } })); F[`${r},${c}`] = 'sel'; if (e) { A.step(`Smallest cost: ${k}.`, A.text('Result', k, 'ok')); return; } D.forEach(([x, y], d) => { const a = r + x, b = c + y; if (a >= 0 && b >= 0 && a < m && b < n && T[a][b] === '') Q.push([k + (G[r][c] === d + 1 ? 0 : 1), a, b]); }); }
}
A.scenario('Two rows against you', '3 × 3', () => run([[1, 1, 1], [2, 2, 2], [1, 1, 1]]));
''',
)],
spec=r'''
Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. Changing the arrow of a cell costs 1. Return the smallest cost so that following the arrows from the top-left cell leads to the bottom-right one.

**Example**
```
[[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]] → 3
[[1,1,3],[3,2,2],[1,1,4]]                 → 0
[[1,2],[4,3]]                             → 1
```

**Constraints**
* `1 <= m, n <= 100`
''',
approach=r'''
**Weights 0 and 1.** This is a shortest path problem with edges of cost 0 and 1. A deque replaces the heap: neighbours reached for free are added at the front, others at the back, so the cells come out in the order of their cost.

* Time: **O(m · n)** — each cell is finished once, with four edges.
* Space: **O(m · n)** — costs and deque.
''',
tc="n2", sc="n2",
java=r'''
public class MinCostValidPath {

    public int minCost(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] move = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}}, cost = new int[m][n];
        for (int[] row : cost) Arrays.fill(row, Integer.MAX_VALUE);
        cost[0][0] = 0;
        Deque<int[]> queue = new ArrayDeque<>(List.of(new int[]{0, 0}));
        while (!queue.isEmpty()) {
            int[] p = queue.pollFirst();
            for (int d = 0; d < 4; d++) {
                int r = p[0] + move[d][0], c = p[1] + move[d][1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int step = grid[p[0]][p[1]] == d + 1 ? 0 : 1, total = cost[p[0]][p[1]] + step;
                if (total >= cost[r][c]) continue;
                cost[r][c] = total;
                if (step == 0) queue.addFirst(new int[]{r, c});
                else queue.addLast(new int[]{r, c});
            }
        }
        return cost[m - 1][n - 1];
    }
}
''',
test=r'''
class MinCostValidPathTest {

    private final MinCostValidPath solution = new MinCostValidPath();

    @Test
    void examples() {
        assertEquals(3, solution.minCost(new int[][]{{1, 1, 1, 1}, {2, 2, 2, 2}, {1, 1, 1, 1}, {2, 2, 2, 2}}));
        assertEquals(0, solution.minCost(new int[][]{{1, 1, 3}, {3, 2, 2}, {1, 1, 4}}));
        assertEquals(1, solution.minCost(new int[][]{{1, 2}, {4, 3}}));
        assertEquals(0, solution.minCost(new int[][]{{4}}));
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, D = [[0, 1], [0, -1], [1, 0], [-1, 0]], C = G.map(r => r.map(() => Infinity)), AR = G.map(r => r.map(x => ' →←↓↑'[x])); C[0][0] = 0; const Q = [[0, 0]]; const V = (p, h) => [A.grid('arrows', AR, { hl: { [p.join(',')]: 'cur' } }), A.grid('cost', C.map(r => r.map(x => (x === Infinity ? '' : x))), { hl: { ...h, [p.join(',')]: 'cur' } }), A.arr('deque', Q.map(q => `(${q})`), { noIdx: true })]; A.step('The start costs nothing.', V([0, 0], {})); while (Q.length) { const [a, b] = Q.shift(), h = {}; D.forEach(([x, y], d) => { const r = a + x, c = b + y; if (r < 0 || c < 0 || r >= m || c >= n) return; const s = G[a][b] === d + 1 ? 0 : 1; if (C[a][b] + s >= C[r][c]) return; C[r][c] = C[a][b] + s; h[`${r},${c}`] = s ? 'alt' : 'ok'; if (s) Q.push([r, c]); else Q.unshift([r, c]); }); if (Object.keys(h).length) A.step(`From (${a}, ${b}) with cost ${C[a][b]}: ${Object.entries(h).map(([k, v]) => `(${k}) ${v === 'ok' ? 'for free' : 'for 1 more'}`).join(', ')}.`, V([a, b], h)); } A.step(`Smallest cost: ${C[m - 1][n - 1]}.`, A.text('Result', C[m - 1][n - 1], 'ok'));
}
A.scenario('Two rows against you', '3 × 3', () => run([[1, 1, 1], [2, 2, 2], [1, 1, 1]]));
A.scenario('Free path', '3 × 3', () => run([[1, 1, 3], [3, 2, 2], [1, 1, 4]]));
'''),

P(num=2226, slug="maximum-candies-allocated-to-k-children", title="Maximum Candies Allocated to K Children", diff="Medium", topic="Binary Search", cls="MaximumCandies",
idea="A share of s feeds the sum of pile / s children; find the largest share that feeds k.",
vname="Search the share",
variants=[dict(
name="Try every share",
idea="Lower the share by one until enough children can be fed.",
approach=r'''
**Linear search.** Start with the largest pile and go down. The first share that is enough is the answer.

* Time: **O(n · V)** — `V` is the largest pile.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumCandies {

    public int maximumCandies(int[] candies, long k) {
        int share = 0;
        for (int c : candies) share = Math.max(share, c);
        for (; share > 0; share--) {
            long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) break;
        }
        return share;
    }
}
''',
trace=r'''
function run(a, k) {
  A.step(`Start with the largest pile and go down.`, A.arr('candies', a)); for (let m = Math.max(...a); m >= 0; m--) { if (!m) { A.step('Not even one candy each is possible.', A.text('Result', 0, 'bad')); return; } const c = a.map(x => Math.floor(x / m)), s = c.reduce((x, y) => x + y); A.step(`Share ${m}: ${s} child${s === 1 ? '' : 'ren'}${s >= k ? ', enough' : ''}.`, A.arr('candies', a), A.arr('children per pile', c)); if (s >= k) { A.step(`${m} per child.`, A.text('Result', m, 'ok')); return; } }
}
A.scenario('Three children', '[5,8,6]', () => run([5, 8, 6], 3));
''',
)],
spec=r'''
Piles of candies may be divided but not merged. Give each of `k` children the same number of candies, each from a single pile. Return the largest possible number per child.

**Example**
```
[5,8,6], k = 3 → 5
[2,5], k = 11  → 0
```

**Constraints**
* `1 <= candies.length <= 10^5`, `1 <= k <= 10^12`
''',
approach=r'''
**Binary search on the answer.** The larger the share, the fewer children can be fed. Search between 0 (always possible) and the largest pile. The number of children needs `long`.

* Time: **O(n log V)** — `V` is the largest pile.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MaximumCandies {

    public int maximumCandies(int[] candies, long k) {
        int lo = 0, hi = 0;
        for (int c : candies) hi = Math.max(hi, c);
        while (lo < hi) {
            int share = lo + (hi - lo + 1) / 2;
            long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) lo = share;
            else hi = share - 1;
        }
        return lo;
    }
}
''',
test=r'''
class MaximumCandiesTest {

    private final MaximumCandies solution = new MaximumCandies();

    @Test
    void examples() {
        assertEquals(5, solution.maximumCandies(new int[]{5, 8, 6}, 3));
        assertEquals(0, solution.maximumCandies(new int[]{2, 5}, 11));
        assertEquals(4, solution.maximumCandies(new int[]{9, 9}, 4));
        assertEquals(1, solution.maximumCandies(new int[]{3, 4}, 7));
    }
}
''',
trace=r'''
function run(a, k) {
  let l = 0, h = Math.max(...a); A.step(`Search the largest share for ${k} children.`, A.arr('candies', a), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h + 1) >> 1, c = a.map(x => Math.floor(x / m)), s = c.reduce((x, y) => x + y), ok = s >= k; A.step(`Share ${m}: enough for ${s} child${s === 1 ? '' : 'ren'}. ${ok ? 'Try more.' : 'Too few, try less.'}`, A.arr('candies', a), A.arr('children per pile', c, { hl: Object.fromEntries(c.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.vars({ low: l, high: h })); if (ok) l = m; else h = m - 1; } A.step(`${l} per child.`, A.text('Result', l, 'ok'));
}
A.scenario('Three children', '[5,8,6]', () => run([5, 8, 6], 3));
A.scenario('Too many children', '[2,5], k = 11', () => run([2, 5], 11));
'''),

P(num=874, slug="walking-robot-simulation", title="Walking Robot Simulation", diff="Medium", topic="Simulation", cls="WalkingRobot",
idea="Walk step by step and look up the next cell in a hash set.",
vname="Set of obstacles",
variants=[dict(
name="Sorted obstacles per line",
idea="Store the obstacles of each row and column sorted and jump directly to the next one.",
approach=r'''
**No single steps.** For a walk along a column, find the nearest obstacle in the direction of travel with a sorted set, and stop one cell before it. The cost does not depend on the number of steps, which matters if commands can be long.

* Time: **O((c + b) log b)** — one search per walk.
* Space: **O(b)** — the obstacles by row and by column.
''',
tc="nlogn", sc="n",
java=r'''
public class WalkingRobot {

    public int robotSim(int[] commands, int[][] obstacles) {
        MyHashMap<Integer, TreeSet<Integer>> columns = new MyHashMap<>(), rows = new MyHashMap<>();
        for (int[] o : obstacles) {
            columns.computeIfAbsent(o[0], k -> new TreeSet<>()).add(o[1]);
            rows.computeIfAbsent(o[1], k -> new TreeSet<>()).add(o[0]);
        }
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c < 0) {
                d = (d + (c == -1 ? 1 : 3)) % 4;
                continue;
            }
            if (d % 2 == 0) y = walk(columns.get(x), y, d == 0 ? c : -c);
            else x = walk(rows.get(y), x, d == 1 ? c : -c);
            best = Math.max(best, x * x + y * y);
        }
        return best;
    }

    private int walk(TreeSet<Integer> line, int from, int by) {
        if (line == null) return from + by;
        Integer block = by > 0 ? line.higher(from) : line.lower(from);
        if (block == null) return from + by;
        return by > 0 ? Math.min(from + by, block - 1) : Math.max(from + by, block + 1);
    }
}
''',
trace=r'''
function run(C, O) {
  const N = ['north', 'east', 'south', 'west']; let x = 0, y = 0, d = 0, b = 0; A.step('Group the obstacles by column and by row.', A.arr('obstacles', O.map(o => `(${o})`), { noIdx: true })); C.forEach((c, i) => { const v = () => [A.arr('commands', C, { hl: { [i]: 'cur' } }), A.vars({ x, y, best: b })]; if (c < 0) { d = (d + (c === -1 ? 1 : 3)) % 4; A.step(`Turn: now facing ${N[d]}.`, v()); return; } const ver = d % 2 === 0, s = d === 0 || d === 1 ? 1 : -1, p = ver ? y : x, L = O.filter(o => (ver ? o[0] === x : o[1] === y)).map(o => (ver ? o[1] : o[0])).filter(q => (q - p) * s > 0).sort((m, n) => (m - n) * s), t = L.length && Math.abs(L[0] - p) <= c ? L[0] - s : p + c * s; if (ver) y = t; else x = t; b = Math.max(b, x * x + y * y); A.step(`Walk ${c} ${N[d]}: ${L.length ? `the next obstacle in this ${ver ? 'column' : 'row'} is at ${L[0]}` : `no obstacle ahead in this ${ver ? 'column' : 'row'}`}. Now at (${x}, ${y}).`, v()); }); A.step(`Largest squared distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Around an obstacle', 'obstacle at (2, 4)', () => run([4, -1, 4, -2, 4], [[2, 4]]));
''',
)],
spec=r'''
A robot starts at `(0, 0)` facing north. Command -2 turns left, -1 turns right, and 1 to 9 walks that many steps, stopping in front of an obstacle. Return the largest squared distance from the origin ever reached.

**Example**
```
[4,-1,3], no obstacles          → 25
[4,-1,4,-2,4], obstacle (2, 4)  → 65
```

**Constraints**
* up to `10^4` commands and obstacles; an obstacle on the origin only blocks later returns
''',
approach=r'''
**Constant time per step.** Pack both coordinates into one `long` key and store all obstacles. Directions are numbered clockwise, so turning is an addition modulo 4.

* Time: **O(c + b)** — `c` commands with up to 9 steps, `b` obstacles.
* Space: **O(b)** — the set.
''',
tc="n", sc="n",
java=r'''
public class WalkingRobot {

    public int robotSim(int[] commands, int[][] obstacles) {
        MyHashSet<Long> blocked = new MyHashSet<>();
        for (int[] o : obstacles) blocked.add(key(o[0], o[1]));
        int[] dx = {0, 1, 0, -1}, dy = {1, 0, -1, 0};
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c == -1) d = (d + 1) % 4;
            else if (c == -2) d = (d + 3) % 4;
            for (; c > 0 && !blocked.contains(key(x + dx[d], y + dy[d])); c--) {
                x += dx[d];
                y += dy[d];
            }
            best = Math.max(best, x * x + y * y);
        }
        return best;
    }

    private long key(int x, int y) {
        return x * 1_000_003L + y;
    }
}
''',
test=r'''
class WalkingRobotTest {

    private final WalkingRobot solution = new WalkingRobot();

    @Test
    void examples() {
        assertEquals(25, solution.robotSim(new int[]{4, -1, 3}, new int[][]{}));
        assertEquals(65, solution.robotSim(new int[]{4, -1, 4, -2, 4}, new int[][]{{2, 4}}));
        assertEquals(36, solution.robotSim(new int[]{6, -1, -1, 6}, new int[][]{{0, 0}}));
    }
}
''',
trace=r'''
function run(C, O) {
  const D = [[0, 1, 'north', '↑'], [1, 0, 'east', '→'], [0, -1, 'south', '↓'], [-1, 0, 'west', '←']], W = 9; let x = 0, y = 0, d = 0, b = 0; const T = {}; const V = () => A.grid('map (start at the bottom left)', [...Array(W)].map((_, r) => [...Array(W)].map((_, c) => (c === x && W - 1 - r === y ? D[d][3] : O.some(o => o[0] === c && o[1] === W - 1 - r) ? '✕' : ''))), { hl: { ...T, [`${W - 1 - y},${x}`]: 'cur' } }); const m = () => (T[`${W - 1 - y},${x}`] = 'sel'); m(); A.step('Start at (0, 0), facing north. ✕ is an obstacle.', V(), A.arr('commands', C)); C.forEach((c, i) => { let s; if (c < 0) { d = (d + (c === -1 ? 1 : 3)) % 4; s = `Turn ${c === -1 ? 'right' : 'left'}: facing ${D[d][2]}.`; } else { let k = 0; for (; k < c && !O.some(o => o[0] === x + D[d][0] && o[1] === y + D[d][1]); k++) { x += D[d][0]; y += D[d][1]; m(); } s = k < c ? `Walk ${c}: blocked after ${k} step${k === 1 ? '' : 's'}.` : `Walk ${c} steps.`; } b = Math.max(b, x * x + y * y); A.step(s, V(), A.arr('commands', C, { hl: { [i]: 'cur' } }), A.vars({ x, y, best: b })); }); A.step(`Largest squared distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Around an obstacle', 'obstacle at (2, 4)', () => run([4, -1, 4, -2, 4], [[2, 4]]));
A.scenario('No obstacles', '[4,-1,3]', () => run([4, -1, 3], []));
'''),

P(num=1051, slug="height-checker", title="Height Checker", diff="Easy", topic="Sorting", cls="HeightChecker",
idea="Heights go only up to 100, so counters produce the expected order while comparing.",
vname="Counting sort",
variants=[dict(
name="Sort a copy",
idea="Compare the array with its sorted copy.",
approach=r'''
**Direct solution.** Works for any heights.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
''',
tc="nlogn", sc="n",
java=r'''
public class HeightChecker {

    public int heightChecker(int[] heights) {
        int[] expected = heights.clone();
        Arrays.sort(expected);
        int wrong = 0;
        for (int i = 0; i < heights.length; i++) if (heights[i] != expected[i]) wrong++;
        return wrong;
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y); let w = 0; const hl = {}; A.step('Sort a copy.', A.arr('heights', a), A.arr('expected', s)); a.forEach((x, i) => { const b = x !== s[i]; if (b) w++; hl[i] = b ? 'bad' : 'ok'; A.step(`Position ${i}: ${x} and ${s[i]} ${b ? 'differ' : 'are equal'}.`, A.arr('heights', a, { hl }), A.arr('expected', s, { hl }), A.vars({ wrong: w })); }); A.step(`${w} wrong positions.`, A.text('Result', w, 'ok'));
}
A.scenario('Some in place', '[1,1,4,2,1,3]', () => run([1, 1, 4, 2, 1, 3]));
''',
)],
spec=r'''
Return the number of positions where `heights` differs from its sorted order.

**Example**
```
[1,1,4,2,1,3] → 3
[5,1,2,3,4]   → 5
[1,2,3,4,5]   → 0
```

**Constraints**
* `1 <= heights.length, heights[i] <= 100`
''',
approach=r'''
**Walk through the counters.** Count each height. `h` is the smallest height that still has a count; it is the expected value for the next position. Compare and use up one count.

* Time: **O(n + 100)** — one pass plus the counters.
* Space: **O(1)** — 101 counters.
''',
tc="n", sc="1",
java=r'''
public class HeightChecker {

    public int heightChecker(int[] heights) {
        int[] count = new int[101];
        for (int h : heights) count[h]++;
        int wrong = 0, expected = 0;
        for (int h : heights) {
            while (count[expected] == 0) expected++;
            if (h != expected) wrong++;
            count[expected]--;
        }
        return wrong;
    }
}
''',
test=r'''
class HeightCheckerTest {

    private final HeightChecker solution = new HeightChecker();

    @Test
    void examples() {
        assertEquals(3, solution.heightChecker(new int[]{1, 1, 4, 2, 1, 3}));
        assertEquals(5, solution.heightChecker(new int[]{5, 1, 2, 3, 4}));
        assertEquals(0, solution.heightChecker(new int[]{1, 2, 3, 4, 5}));
    }
}
''',
trace=r'''
function run(a) {
  const c = new Array(Math.max(...a) + 1).fill(0); a.forEach(x => c[x]++); let w = 0, e = 0; const hl = {}; A.step('Count each height.', A.arr('heights', a), A.arr('count', c)); a.forEach((x, i) => { while (!c[e]) e++; const b = x !== e; if (b) w++; c[e]--; hl[i] = b ? 'bad' : 'ok'; A.step(`Position ${i}: expected ${e}, found ${x}${b ? ', wrong' : ''}.`, A.arr('heights', a, { hl }), A.arr('count', c, { hl: { [e]: 'cur' } }), A.vars({ wrong: w })); }); A.step(`${w} wrong positions.`, A.text('Result', w, 'ok'));
}
A.scenario('Some in place', '[1,1,4,2,1,3]', () => run([1, 1, 4, 2, 1, 3]));
A.scenario('All shifted', '[5,1,2,3,4]', () => run([5, 1, 2, 3, 4]));
'''),

P(num=896, slug="monotonic-array", title="Monotonic Array", diff="Easy", topic="Array", cls="MonotonicArray",
idea="Remember whether the array ever rises and ever falls; both together are not allowed.",
vname="Rule out both directions",
variants=[dict(
name="Compare with the overall direction",
idea="First and last element tell the only possible direction; check it in one pass.",
approach=r'''
**Direction first.** If the last element is at least as large as the first, the array can only be rising, otherwise only falling. Stop at the first pair that contradicts it.

* Time: **O(n)** — one pass, with an early exit.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MonotonicArray {

    public boolean isMonotonic(int[] nums) {
        int direction = Integer.compare(nums[nums.length - 1], nums[0]);
        for (int i = 1; i < nums.length; i++) {
            int step = Integer.compare(nums[i], nums[i - 1]);
            if (step != 0 && step != direction) return false;
        }
        return true;
    }
}
''',
trace=r'''
function run(a) {
  const d = Math.sign(a.at(-1) - a[0]), N = { 1: 'rising', 0: 'constant', '-1': 'falling' }; A.step(`From ${a[0]} to ${a.at(-1)}: it can only be ${N[d]}.`, A.arr('nums', a, { hl: { 0: 'cur', [a.length - 1]: 'cur' } })); for (let i = 1; i < a.length; i++) { const s = Math.sign(a[i] - a[i - 1]), b = s && s !== d; A.step(`${a[i - 1]} to ${a[i]}: ${b ? 'the wrong direction' : 'fine'}.`, A.arr('nums', a, { hl: { [i - 1]: b ? 'bad' : 'ok', [i]: b ? 'bad' : 'ok' } })); if (b) { A.step('Not monotonic.', A.text('Result', false, 'bad')); return; } } A.step('Monotonic.', A.text('Result', true, 'ok'));
}
A.scenario('Never rises', '[6,5,4,4]', () => run([6, 5, 4, 4]));
A.scenario('Both directions', '[1,3,2,4]', () => run([1, 3, 2, 4]));
''',
)],
spec=r'''
Return whether `nums` never falls or never rises.

**Example**
```
[1,2,2,3] → true
[6,5,4,4] → true
[1,3,2]   → false
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Two flags.** Compare neighbours. One rise excludes a falling array, one fall a rising one. Equal neighbours change nothing.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MonotonicArray {

    public boolean isMonotonic(int[] nums) {
        boolean rises = false, falls = false;
        for (int i = 1; i < nums.length; i++) {
            rises |= nums[i] > nums[i - 1];
            falls |= nums[i] < nums[i - 1];
        }
        return !(rises && falls);
    }
}
''',
test=r'''
class MonotonicArrayTest {

    private final MonotonicArray solution = new MonotonicArray();

    @Test
    void examples() {
        assertTrue(solution.isMonotonic(new int[]{1, 2, 2, 3}));
        assertTrue(solution.isMonotonic(new int[]{6, 5, 4, 4}));
        assertFalse(solution.isMonotonic(new int[]{1, 3, 2}));
        assertTrue(solution.isMonotonic(new int[]{4}));
    }
}
''',
trace=r'''
function run(a) {
  let r = false, f = false; A.step('Compare all neighbours.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { r ||= a[i] > a[i - 1]; f ||= a[i] < a[i - 1]; A.step(`${a[i - 1]} to ${a[i]}: ${a[i] > a[i - 1] ? 'rises' : a[i] < a[i - 1] ? 'falls' : 'equal'}.`, A.arr('nums', a, { hl: { [i - 1]: 'cur', [i]: r && f ? 'bad' : 'ok' } }), A.vars({ rises: r, falls: f })); } const o = !(r && f); A.step(o ? 'Not both directions: monotonic.' : 'It rises and falls: not monotonic.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Never falls', '[1,2,2,3]', () => run([1, 2, 2, 3]));
A.scenario('Both directions', '[1,3,2,4]', () => run([1, 3, 2, 4]));
'''),

P(num=2257, slug="count-unguarded-cells-in-the-grid", title="Count Unguarded Cells in the Grid", diff="Medium", topic="Matrix", cls="CountUnguarded",
idea="Carry the information \"a guard is looking\" along each row and column in both directions.",
vname="Sweep rows and columns",
variants=[dict(
name="Rays from every guard",
idea="Mark the cells each guard sees until something blocks the view.",
approach=r'''
**Simulation.** Walk from each guard in four directions and stop at walls and guards. A cell can be crossed by at most two guards per axis, since guards block each other, so this is linear as well.

* Time: **O(m · n)** — each cell is crossed at most four times.
* Space: **O(m · n)** — the grid.
''',
tc="n2", sc="n2",
java=r'''
public class CountUnguarded {

    public int countUnguarded(int m, int n, int[][] guards, int[][] walls) {
        char[][] grid = new char[m][n];
        for (int[] g : guards) grid[g[0]][g[1]] = 'G';
        for (int[] w : walls) grid[w[0]][w[1]] = 'W';
        int free = m * n - guards.length - walls.length;
        int[][] directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (int[] g : guards) {
            for (int[] d : directions) {
                for (int r = g[0] + d[0], c = g[1] + d[1]; r >= 0 && c >= 0 && r < m && c < n; r += d[0], c += d[1]) {
                    if (grid[r][c] == 'G' || grid[r][c] == 'W') break;
                    if (grid[r][c] == 0) free--;
                    grid[r][c] = 's';
                }
            }
        }
        return free;
    }
}
''',
trace=r'''
function run(m, n, G, W) {
  const g = [...Array(m)].map(() => new Array(n).fill('')); G.forEach(([r, c]) => (g[r][c] = 'G')); W.forEach(([r, c]) => (g[r][c] = '■')); const S = {}; let f = m * n - G.length - W.length; A.step('Follow the view of each guard.', A.grid('grid (G guard, ■ wall)', g), A.vars({ unseen: f })); for (const [a, b] of G) { const h = {}; for (const [x, y] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) for (let r = a + x, c = b + y; r >= 0 && c >= 0 && r < m && c < n && !g[r][c]; r += x, c += y) { if (!S[`${r},${c}`]) f--; S[`${r},${c}`] = 'sel'; h[`${r},${c}`] = 'bad'; } A.step(`The guard at (${a}, ${b}) sees ${Object.keys(h).length} cell${Object.keys(h).length === 1 ? '' : 's'}.`, A.grid('grid (G guard, ■ wall)', g, { hl: { ...S, ...h, [`${a},${b}`]: 'cur' } }), A.vars({ unseen: f })); } A.step(`${f} empty cells are not seen.`, A.text('Result', f, 'ok'));
}
A.scenario('Three guards', '4 × 6', () => run(4, 6, [[0, 0], [1, 1], [2, 3]], [[0, 1], [2, 2], [1, 4]]));
''',
)],
spec=r'''
In an `m × n` grid, guards see in all four directions until a wall or another guard blocks the view. Return how many empty cells no guard can see.

**Example**
```
m = 4, n = 6, guards = [[0,0],[1,1],[2,3]], walls = [[0,1],[2,2],[1,4]] → 7
m = 3, n = 3, guards = [[1,1]], walls = [[0,1],[1,0],[2,1],[1,2]]       → 4
```

**Constraints**
* `2 <= m * n <= 10^5`
''',
approach=r'''
**Four sweeps.** Go through a line and remember the last object: after a guard, the following empty cells are seen; a wall ends this. Doing this from left, right, top and bottom covers all views, and no cell is visited more than four times.

* Time: **O(m · n)** — four passes.
* Space: **O(m · n)** — the grid.
''',
tc="n2", sc="n2",
java=r'''
public class CountUnguarded {

    public int countUnguarded(int m, int n, int[][] guards, int[][] walls) {
        int[][] grid = new int[m][n]; // 0 free, 1 seen, 2 guard, 3 wall
        for (int[] g : guards) grid[g[0]][g[1]] = 2;
        for (int[] w : walls) grid[w[0]][w[1]] = 3;
        for (int r = 0; r < m; r++) {
            sweep(grid, r, 0, 0, 1);
            sweep(grid, r, n - 1, 0, -1);
        }
        for (int c = 0; c < n; c++) {
            sweep(grid, 0, c, 1, 0);
            sweep(grid, m - 1, c, -1, 0);
        }
        int free = 0;
        for (int[] row : grid) for (int x : row) if (x == 0) free++;
        return free;
    }

    private void sweep(int[][] grid, int r, int c, int dr, int dc) {
        boolean seen = false;
        for (; r >= 0 && c >= 0 && r < grid.length && c < grid[0].length; r += dr, c += dc) {
            if (grid[r][c] >= 2) seen = grid[r][c] == 2;
            else if (seen) grid[r][c] = 1;
        }
    }
}
''',
test=r'''
class CountUnguardedTest {

    private final CountUnguarded solution = new CountUnguarded();

    @Test
    void examples() {
        assertEquals(7, solution.countUnguarded(4, 6, new int[][]{{0, 0}, {1, 1}, {2, 3}}, new int[][]{{0, 1}, {2, 2}, {1, 4}}));
        assertEquals(4, solution.countUnguarded(3, 3, new int[][]{{1, 1}}, new int[][]{{0, 1}, {1, 0}, {2, 1}, {1, 2}}));
        assertEquals(0, solution.countUnguarded(1, 3, new int[][]{{0, 1}}, new int[][]{}));
    }
}
''',
trace=r'''
function run(m, n, G, W) {
  const g = [...Array(m)].map(() => new Array(n).fill('')); G.forEach(([r, c]) => (g[r][c] = 'G')); W.forEach(([r, c]) => (g[r][c] = '■')); const S = {}; const V = () => A.grid('grid (G guard, ■ wall)', g, { hl: S }); A.step('Sweep over the grid in four directions.', V()); const sw = (r, c, x, y) => { let s = false; for (; r >= 0 && c >= 0 && r < m && c < n; r += x, c += y) { if (g[r][c]) s = g[r][c] === 'G'; else if (s) S[`${r},${c}`] = 'bad'; } }; for (const [t, x, y] of [['left to right', 0, 1], ['right to left', 0, -1], ['top to bottom', 1, 0], ['bottom to top', -1, 0]]) { if (y) for (let r = 0; r < m; r++) sw(r, y > 0 ? 0 : n - 1, x, y); else for (let c = 0; c < n; c++) sw(x > 0 ? 0 : m - 1, c, x, y); A.step(`Sweep from ${t}: ${Object.keys(S).length} cells are seen so far.`, V()); } let f = 0; g.forEach((r, i) => r.forEach((x, j) => { if (!x && !S[`${i},${j}`]) { S[`${i},${j}`] = 'ok'; f++; } })); A.step(`${f} empty cells are not seen.`, V(), A.text('Result', f, 'ok'));
}
A.scenario('Three guards', '4 × 6', () => run(4, 6, [[0, 0], [1, 1], [2, 3]], [[0, 1], [2, 2], [1, 4]]));
A.scenario('Guard behind walls', '3 × 3', () => run(3, 3, [[1, 1]], [[0, 1], [1, 0], [2, 1], [1, 2]]));
'''),

P(num=324, slug="wiggle-sort-ii", title="Wiggle Sort II", diff="Medium", topic="Sorting", cls="WiggleSortTwo",
idea="Write the values in falling order to the odd places first, then to the even ones.",
vname="Fill from the largest with counters",
variants=[dict(
name="Sort and mix two halves",
idea="Sort a copy and take from the ends of the lower and the upper half in turn.",
approach=r'''
**Backwards from both halves.** The even places get the lower half, the odd places the upper half, each from its largest value down. Going backwards keeps equal values around the median apart.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
''',
tc="nlogn", sc="n",
java=r'''
public class WiggleSortTwo {

    public void wiggleSort(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int low = (nums.length - 1) / 2, high = nums.length - 1;
        for (int i = 0; i < nums.length; i++) nums[i] = i % 2 == 0 ? sorted[low--] : sorted[high--];
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y), n = a.length, o = []; let l = (n - 1) >> 1, h = n - 1; const m = l; A.step('Sort a copy and divide it into a lower and an upper half.', A.arr('sorted', s, { hl: Object.fromEntries(s.map((_, i) => [i, i <= m ? 'sel' : 'alt'])) })); for (let i = 0; i < n; i++) { const p = i % 2 ? h-- : l--; o.push(s[p]); A.step(`Place ${i}: take ${s[p]} from the ${i % 2 ? 'upper' : 'lower'} half.`, A.arr('sorted', s, { hl: { ...Object.fromEntries(s.map((_, j) => [j, j <= m ? 'sel' : 'alt'])), [p]: 'cur' } }), A.arr('result', o, { hl: { [i]: 'ok' } })); } A.step('Done.', A.arr('Result', o));
}
A.scenario('Three equal values', '[1,5,1,1,6,4]', () => run([1, 5, 1, 1, 6, 4]));
''',
)],
spec=r'''
Reorder `nums` in place so that `nums[0] < nums[1] > nums[2] < nums[3] …`. A solution always exists.

**Example**
```
[1,5,1,1,6,4] → [1,6,1,5,1,4]
[1,3,2,2,3,1] → [2,3,1,3,1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, `0 <= nums[i] <= 5000`
''',
approach=r'''
**Keep equal values apart.** In falling order, the larger half goes to the odd places 1, 3, 5 …, the smaller half to 0, 2, 4 …. Copies of the median end up at the last odd and the first even places, which are never neighbours for a solvable input. Since values are at most 5000, counters give the falling order without sorting.

* Time: **O(n + V)** — `V` is the largest value, 5000.
* Space: **O(V)** — the counters.
''',
tc="n", sc="1",
java=r'''
public class WiggleSortTwo {

    public void wiggleSort(int[] nums) {
        int[] count = new int[5001];
        for (int x : nums) count[x]++;
        int value = 5000;
        for (int start = 1; start >= 0; start--) {
            for (int i = start; i < nums.length; i += 2) {
                while (count[value] == 0) value--;
                nums[i] = value;
                count[value]--;
            }
        }
    }
}
''',
test=r'''
class WiggleSortTwoTest {

    private final WiggleSortTwo solution = new WiggleSortTwo();

    private void check(int... nums) {
        int[] a = nums.clone(), b = nums.clone();
        solution.wiggleSort(a);
        for (int i = 1; i < a.length; i++) assertTrue(i % 2 == 1 ? a[i - 1] < a[i] : a[i - 1] > a[i]);
        Arrays.sort(a);
        Arrays.sort(b);
        assertArrayEquals(b, a);
    }

    @Test
    void examples() {
        check(1, 5, 1, 1, 6, 4);
        check(1, 3, 2, 2, 3, 1);
        check(4, 5, 5, 6);
        check(1);
        check(1, 1, 2, 1, 2, 2, 1);
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => y - x), o = a.map(() => ''); let k = 0; A.step('Take the values from the largest to the smallest.', A.arr('nums', a), A.arr('falling order', s)); for (const st of [1, 0]) for (let i = st; i < a.length; i += 2) { o[i] = s[k]; A.step(`${s[k]} goes to ${st ? 'odd' : 'even'} place ${i}.`, A.arr('falling order', s, { hl: { [k]: 'cur' } }), A.arr('result', o, { hl: { [i]: 'ok' } })); k++; } A.step('The values go up and down in turn.', A.arr('Result', o, { hl: Object.fromEntries(o.map((_, i) => [i, i % 2 ? 'ok' : 'sel'])) }));
}
A.scenario('Three equal values', '[1,5,1,1,6,4]', () => run([1, 5, 1, 1, 6, 4]));
A.scenario('Pairs of equal values', '[1,3,2,2,3,1]', () => run([1, 3, 2, 2, 3, 1]));
'''),

P(num=792, slug="number-of-matching-subsequences", title="Number of Matching Subsequences", diff="Medium", topic="Strings", cls="MatchingSubsequences",
idea="Read s once; each word waits in the bucket of its next needed letter.",
vname="Words waiting for a letter",
variants=[dict(
name="Scan s for each word",
idea="Use two pointers for every word.",
approach=r'''
**One word at a time.** Walk through `s` and move on in the word whenever the letters match.

* Time: **O(w · |s|)** — `w` words, one scan each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MatchingSubsequences {

    public int numMatchingSubseq(String s, String[] words) {
        int done = 0;
        for (String word : words) {
            int at = 0;
            for (int i = 0; i < s.length() && at < word.length(); i++) if (s.charAt(i) == word.charAt(at)) at++;
            if (at == word.length()) done++;
        }
        return done;
    }
}
''',
trace=r'''
function run(s, W) {
  let d = 0; A.step('Scan the text for each word.', A.chars('s', s)); for (const w of W) { let p = 0; const h = {}; for (let i = 0; i < s.length && p < w.length; i++) if (s[i] === w[p]) { h[i] = 'ok'; p++; } const o = p === w.length; if (o) d++; A.step(`"${w}": ${o ? 'all letters found in order' : `no '${w[p]}' after "${w.slice(0, p)}"`}.`, A.chars('s', s, { hl: h }), A.vars({ finished: d })); } A.step(`${d} words are subsequences.`, A.text('Result', d, 'ok'));
}
A.scenario('Three of four', '"abcde"', () => run('abcde', ['a', 'bb', 'acd', 'ace']));
''',
), dict(
name="Binary search in letter positions",
idea="Store the positions of each letter and jump to the next one after the current place.",
approach=r'''
**Position lists.** For each letter, the indices in `s` are sorted. For a word, find the first position of the next letter that is larger than the last used one.

* Time: **O(|s| + L log |s|)** — a binary search per letter of the words.
* Space: **O(|s|)** — the positions.
''',
tc="nlogn", sc="n",
java=r'''
public class MatchingSubsequences {

    public int numMatchingSubseq(String s, String[] words) {
        List<List<Integer>> places = new ArrayList<>();
        for (int i = 0; i < 26; i++) places.add(new ArrayList<>());
        for (int i = 0; i < s.length(); i++) places.get(s.charAt(i) - 'a').add(i);
        int done = 0;
        for (String word : words) {
            int last = -1;
            for (int k = 0; k < word.length() && last < s.length(); k++) {
                List<Integer> list = places.get(word.charAt(k) - 'a');
                int lo = 0, hi = list.size();
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (list.get(mid) > last) hi = mid;
                    else lo = mid + 1;
                }
                last = lo == list.size() ? s.length() : list.get(lo);
            }
            if (last < s.length()) done++;
        }
        return done;
    }
}
''',
trace=r'''
function run(s, W) {
  const P = {}; [...s].forEach((c, i) => (P[c] ||= []).push(i)); let d = 0; const M = Object.fromEntries(Object.entries(P).map(([k, v]) => [k, v.join(', ')])); A.step('Store the positions of each letter.', A.chars('s', s), A.map('positions', M)); for (const w of W) { let l = -1; const u = []; for (const c of w) { const n = (P[c] || []).find(i => i > l); if (n === undefined) { l = Infinity; break; } l = n; u.push(n); } const o = l !== Infinity; if (o) d++; A.step(o ? `"${w}": positions ${u.join(' < ')}.` : `"${w}": no '${w[u.length]}' after position ${u.at(-1) ?? 'start'}.`, A.chars('s', s, { hl: Object.fromEntries(u.map(i => [i, o ? 'ok' : 'cur'])) }), A.map('positions', M), A.vars({ finished: d })); } A.step(`${d} words are subsequences.`, A.text('Result', d, 'ok'));
}
A.scenario('Repeated letters', '"aabcb"', () => run('aabcb', ['ab', 'aab', 'cbb', 'bb']));
''',
)],
spec=r'''
Return how many of the `words` are subsequences of `s`.

**Example**
```
"abcde", ["a","bb","acd","ace"]                          → 3
"dsahjpjauf", ["ahjpjau","ja","ahbwzgqnuk","tnmlanowax"] → 2
```

**Constraints**
* `s.length <= 5 * 10^4`, up to `5000` words with up to `50` letters
''',
approach=r'''
**Buckets.** Each word sits in the bucket of the letter it needs next. Reading a letter of `s` empties its bucket: every word there moves on to the bucket of its following letter, or is finished. No word looks at letters it does not need.

* Time: **O(|s| + L)** — `L` is the total length of all words.
* Space: **O(w)** — one entry per word.
''',
tc="n", sc="n",
java=r'''
public class MatchingSubsequences {

    public int numMatchingSubseq(String s, String[] words) {
        List<Deque<int[]>> waiting = new ArrayList<>(); // word and position
        for (int i = 0; i < 26; i++) waiting.add(new ArrayDeque<>());
        for (int w = 0; w < words.length; w++) waiting.get(words[w].charAt(0) - 'a').add(new int[]{w, 0});
        int done = 0;
        for (char c : s.toCharArray()) {
            Deque<int[]> bucket = waiting.get(c - 'a');
            for (int left = bucket.size(); left > 0; left--) {
                int[] e = bucket.poll();
                String word = words[e[0]];
                if (++e[1] == word.length()) done++;
                else waiting.get(word.charAt(e[1]) - 'a').add(e);
            }
        }
        return done;
    }
}
''',
test=r'''
class MatchingSubsequencesTest {

    private final MatchingSubsequences solution = new MatchingSubsequences();

    @Test
    void examples() {
        assertEquals(3, solution.numMatchingSubseq("abcde", new String[]{"a","bb","acd","ace"}));
        assertEquals(2, solution.numMatchingSubseq("dsahjpjauf", new String[]{"ahjpjau","ja","ahbwzgqnuk","tnmlanowax"}));
        assertEquals(1, solution.numMatchingSubseq("aab", new String[]{"aa","aaa"}));
    }
}
''',
trace=r'''
function run(s, W) {
  const p = W.map(() => 0); let d = 0; const B = () => { const b = {}; W.forEach((w, i) => { if (p[i] < w.length) (b[w[p[i]]] ||= []).push(`${w.slice(0, p[i])}·${w.slice(p[i])}`); }); return Object.fromEntries(Object.entries(b).sort().map(([k, v]) => [k, v.join(', ')])); }; A.step('Each word waits for its next letter; the dot shows how far it is.', A.chars('s', s), A.map('waiting for', B())); [...s].forEach((c, i) => { const m = W.map((_, k) => k).filter(k => p[k] < W[k].length && W[k][p[k]] === c), f = []; m.forEach(k => { if (++p[k] === W[k].length) { d++; f.push(W[k]); } }); A.step(m.length ? `Letter ${c}: ${m.map(k => `"${W[k]}"`).join(', ')} move${m.length > 1 ? '' : 's'} on.${f.length ? ` Finished: ${f.map(x => `"${x}"`).join(', ')}.` : ''}` : `Letter ${c}: nobody waits for it.`, A.chars('s', s, { hl: { [i]: f.length ? 'ok' : 'cur' } }), A.map('waiting for', B()), A.vars({ finished: d })); }); A.step(`${d} words are subsequences.`, A.text('Result', d, 'ok'));
}
A.scenario('Three of four', '"abcde"', () => run('abcde', ['a', 'bb', 'acd', 'ace']));
A.scenario('Repeated letters', '"aabcb"', () => run('aabcb', ['ab', 'aab', 'cbb', 'bb']));
'''),

P(num=2127, slug="maximum-employees-to-be-invited-to-a-meeting", title="Maximum Employees to Be Invited to a Meeting", diff="Hard", topic="Graph General", cls="MaximumInvitations",
idea="Either one whole cycle fills the table, or many pairs who like each other, each with a chain on both sides.",
vname="Long cycles or pairs with chains",
variants=[dict(
name="Follow the chain from every person",
idea="Walk along the favourites from everybody until someone repeats.",
approach=r'''
**Simulation of walks.** A walk that returns to its start gives a cycle length. A walk that ends in a mutual pair gives a chain; keep the longest one for each partner. This costs a full walk per person.

* Time: **O(n²)** — `n` walks of up to `n` steps.
* Space: **O(n)** — visit marks and chain lengths.
''',
tc="n2", sc="n",
java=r'''
public class MaximumInvitations {

    public int maximumInvitations(int[] favorite) {
        int n = favorite.length, longest = 0, pairs = 0;
        int[] chain = new int[n], seenBy = new int[n];
        for (int start = 0; start < n; start++) {
            int at = start, steps = 0;
            while (seenBy[at] != start + 1 && favorite[favorite[at]] != at) {
                seenBy[at] = start + 1;
                at = favorite[at];
                steps++;
            }
            if (favorite[favorite[at]] == at) chain[at] = Math.max(chain[at], steps + 1);
            else if (at == start) longest = Math.max(longest, steps);
        }
        for (int length : chain) pairs += length;
        return Math.max(longest, pairs);
    }
}
''',
trace=r'''
function run(F) {
  const n = F.length, N = F.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 145 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = F.map((f, i) => [i, f]), c = F.map(() => 0); let L = 0; A.step('Follow the favourites from each person.', A.graph('arrows to the favourite person', N, E, { directed: true })); for (let s = 0; s < n; s++) { let a = s; const w = []; while (!w.includes(a) && F[F[a]] !== a) { w.push(a); a = F[a]; } let t; if (F[F[a]] === a) { c[a] = Math.max(c[a], w.length + 1); t = `ends in the pair ${a} and ${F[a]}; the row at ${a} has ${c[a]} people`; } else if (a === s) { L = Math.max(L, w.length); t = `returns after ${w.length} steps: a cycle`; } else t = `runs into a cycle at ${a}, but ${s} is not on it`; A.step(`From ${s}: ${t}.`, A.graph('arrows to the favourite person', N, E, { directed: true, hl: { ...Object.fromEntries(w.map(x => [x, 'sel'])), [a]: 'ok', [s]: 'cur' } }), A.arr('row length', c), A.vars({ 'longest cycle': L })); } const P = c.reduce((x, y) => x + y); A.step(`max(${L}, ${P}) = ${Math.max(L, P)}.`, A.text('Result', Math.max(L, P), 'ok'));
}
A.scenario('A pair with chains', '[1,0,0,2,1]', () => run([1, 0, 0, 2, 1]));
A.scenario('Cycle of four', '[3,0,1,4,1]', () => run([3, 0, 1, 4, 1]));
''',
)],
spec=r'''
Employee `i` only comes if seated next to `favorite[i]` at one round table. Return the largest number of employees that can be invited.

**Example**
```
[2,2,1,2]   → 3
[1,2,0]     → 3
[3,0,1,4,1] → 4
```

**Constraints**
* `2 <= n <= 10^5`, `favorite[i] != i`
''',
approach=r'''
**Every component has one cycle.** In a cycle of three or more, everybody's two neighbours are fixed, so nobody else fits and it takes the whole table. In a cycle of two, each partner still has a free side, where the longest chain of admirers can sit; such groups can be placed side by side. First remove the nodes outside cycles in topological order, which computes the chain lengths. The answer is the longer of the longest cycle and the sum of all pairs with chains.

* Time: **O(n)** — each node is removed or visited in a cycle once.
* Space: **O(n)** — in-degrees, chain lengths and queue.
''',
tc="n", sc="n",
java=r'''
public class MaximumInvitations {

    public int maximumInvitations(int[] favorite) {
        int n = favorite.length;
        int[] fans = new int[n], chain = new int[n];
        for (int f : favorite) fans[f]++;
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (fans[i] == 0) queue.add(i);
        while (!queue.isEmpty()) {
            int i = queue.poll(), f = favorite[i];
            fans[i] = -1; // not on a cycle
            chain[f] = Math.max(chain[f], chain[i] + 1);
            if (--fans[f] == 0) queue.add(f);
        }
        int longest = 0, pairs = 0;
        for (int i = 0; i < n; i++) {
            int length = 0;
            for (int j = i; fans[j] > 0; j = favorite[j]) {
                fans[j] = -1;
                length++;
            }
            if (length == 2) pairs += 2 + chain[i] + chain[favorite[i]];
            else longest = Math.max(longest, length);
        }
        return Math.max(longest, pairs);
    }
}
''',
test=r'''
class MaximumInvitationsTest {

    private final MaximumInvitations solution = new MaximumInvitations();

    @Test
    void examples() {
        assertEquals(3, solution.maximumInvitations(new int[]{2, 2, 1, 2}));
        assertEquals(3, solution.maximumInvitations(new int[]{1, 2, 0}));
        assertEquals(4, solution.maximumInvitations(new int[]{3, 0, 1, 4, 1}));
        assertEquals(6, solution.maximumInvitations(new int[]{1, 0, 0, 2, 1, 4, 7, 8, 9, 6, 7, 10, 8}));
        assertEquals(4, solution.maximumInvitations(new int[]{1, 0, 3, 2}));
    }
}
''',
trace=r'''
function run(F) {
  const n = F.length, N = F.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 145 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = F.map((f, i) => [i, f]), d = F.map((_, i) => F.filter(x => x === i).length), c = F.map(() => 0); const V = h => [A.graph('arrows to the favourite person', N, E, { directed: true, hl: { ...Object.fromEntries(d.map((x, i) => [i, x < 0 ? 'sel' : ''])), ...h } }), A.arr('longest chain to', c)]; A.step('Everybody points to their favourite.', V({})); const Q = d.map((_, i) => i).filter(i => !d[i]); while (Q.length) { const i = Q.shift(), f = F[i]; d[i] = -1; c[f] = Math.max(c[f], c[i] + 1); if (!--d[f]) Q.push(f); A.step(`Nobody (left) likes ${i}: remove it. The chain to ${f} now has length ${c[f]}.`, V({ [i]: 'cur', [f]: 'alt' })); } let L = 0, P = 0; for (let i = 0; i < n; i++) { const z = []; for (let j = i; d[j] > 0; j = F[j]) { d[j] = -1; z.push(j); } if (!z.length) continue; const h = Object.fromEntries(z.map(j => [j, 'ok'])); if (z.length === 2) { const s = 2 + c[i] + c[F[i]]; P += s; A.step(`Pair ${z.join(' and ')}: 2 + ${c[i]} + ${c[F[i]]} = ${s} people sit in a row.`, V(h), A.vars({ pairs: P, 'longest cycle': L })); } else { L = Math.max(L, z.length); A.step(`A cycle of ${z.length} would fill the whole table.`, V(h), A.vars({ pairs: P, 'longest cycle': L })); } } A.step(`max(${L}, ${P}) = ${Math.max(L, P)}.`, A.text('Result', Math.max(L, P), 'ok'));
}
A.scenario('Cycle of four', '[3,0,1,4,1]', () => run([3, 0, 1, 4, 1]));
A.scenario('A pair with chains', '[1,0,0,2,1]', () => run([1, 0, 0, 2, 1]));
A.scenario('Pair beats cycle', '7 people', () => run([1, 0, 0, 1, 5, 6, 4]));
'''),

P(num=864, slug="shortest-path-to-get-all-keys", title="Shortest Path to Get All Keys", diff="Hard", topic="Shortest Path", cls="ShortestPathAllKeys",
idea="The state is the cell together with the set of collected keys, written as bits.",
vname="BFS over position and keys",
variants=[dict(
name="Orders of the keys",
idea="Compute the distances for every order in which the keys can be collected.",
approach=r'''
**Backtracking over orders.** From the current place, a breadth-first search with the present keys gives the distance to every other key. Try each reachable one next and keep the shortest total. With `k` keys there are up to `k!` orders.

* Time: **O(k! · m · n)** — a search for each partial order.
* Space: **O(m · n)** — one search at each of the `k` levels.
''',
tc="exp", sc="n2",
java=r'''
public class ShortestPathAllKeys {

    private String[] grid;
    private int all, best;

    public int shortestPathAllKeys(String[] grid) {
        this.grid = grid;
        all = 0;
        best = Integer.MAX_VALUE;
        int start = 0, n = grid[0].length();
        for (int i = 0; i < grid.length * n; i++) {
            char x = grid[i / n].charAt(i % n);
            if (x == '@') start = i;
            if (Character.isLowerCase(x)) all |= 1 << x - 'a';
        }
        collect(start, 0, 0);
        return best == Integer.MAX_VALUE ? -1 : best;
    }

    private void collect(int from, int keys, int steps) {
        if (keys == all) best = Math.min(best, steps);
        if (keys == all || steps >= best) return;
        int m = grid.length, n = grid[0].length();
        int[] distance = new int[m * n];
        Arrays.fill(distance, -1);
        distance[from] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(from));
        while (!queue.isEmpty()) {
            int at = queue.poll();
            char here = grid[at / n].charAt(at % n);
            if (Character.isLowerCase(here) && (keys >> here - 'a' & 1) == 0) {
                collect(at, keys | 1 << here - 'a', steps + distance[at]);
                continue; // passing a new key means collecting it
            }
            for (int d = 0; d < 4; d++) {
                int r = at / n + (d - 1) % 2, c = at % n + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || distance[r * n + c] >= 0) continue;
                char x = grid[r].charAt(c);
                if (x == '#' || Character.isUpperCase(x) && (keys >> x - 'A' & 1) == 0) continue;
                distance[r * n + c] = distance[at] + 1;
                queue.add(r * n + c);
            }
        }
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, F = G.join(''), all = new Set([...F].filter(x => /[a-z]/.test(x))); let b = Infinity; const V = h => A.grid('grid', G.map(r => [...r].map(x => (x === '#' ? '■' : x === '.' ? '' : x))), { hl: h }), K = i => `${Math.floor(i / n)},${i % n}`; A.step(`Try the keys ${[...all].join(', ')} in every order.`, V({ [K(F.indexOf('@'))]: 'cur' })); (function f(s, k, t) { if (k.length === all.size) { b = Math.min(b, t); A.step(`Order ${k.join(', ')}: ${t} steps in total.`, V(Object.fromEntries(k.map(x => [K(F.indexOf(x)), 'ok']))), A.vars({ best: b })); return; } const D = { [s]: 0 }, Q = [s], r = []; while (Q.length) { const a = Q.shift(), h = F[a]; if (/[a-z]/.test(h) && !k.includes(h)) { r.push([h, a, D[a]]); continue; } const y = Math.floor(a / n), x = a % n; for (const [p, q] of [[y, x + 1], [y, x - 1], [y + 1, x], [y - 1, x]]) { const z = p * n + q; if (p < 0 || q < 0 || p >= m || q >= n || D[z] !== undefined || F[z] === '#' || (/[A-Z]/.test(F[z]) && !k.includes(F[z].toLowerCase()))) continue; D[z] = D[a] + 1; Q.push(z); } } A.step(`${k.length ? `After ${k.join(', ')} with ${t} steps` : 'From the start'}: ${r.length ? `reachable ${r.map(x => `${x[0]} (${x[2]} steps)`).join(', ')}` : 'no new key is reachable'}.`, V({ ...Object.fromEntries(Object.keys(D).map(i => [K(+i), 'sel'])), ...Object.fromEntries(r.map(x => [K(x[1]), 'ok'])), [K(s)]: 'cur' })); r.forEach(x => f(x[1], [...k, x[0]], t + x[2])); })(F.indexOf('@'), [], 0); const o = b < Infinity; A.step(o ? `${b} steps.` : 'Not all keys can be reached.', A.text('Result', o ? b : -1, o ? 'ok' : 'bad'));
}
A.scenario('Two orders', '3 × 5', () => run(['@..aA', '..B#.', '....b']));
A.scenario('Back and through the lock', '3 × 5', () => run(['@.a..', '###.#', 'b.A.B']));
''',
)],
spec=r'''
`@` is the start, `#` a wall, small letters are keys and capital letters their locks. A lock can only be entered with its key. Return the fewest steps to collect all keys, or -1.

**Example**
```
["@.a..","###.#","b.A.B"] → 8
["@..aA","..B#.","....b"] → 6
["@Aa"]                   → -1
```

**Constraints**
* `1 <= m, n <= 30`, 1 to 6 keys
''',
approach=r'''
**More states, plain search.** Coming back to a cell can make sense, but only with more keys. So mark `(row, column, keys)` as visited. All steps cost 1, so the breadth-first search finds the shortest way; stop as soon as all bits are set.

* Time: **O(m · n · 2^k)** — `k` keys, at most 64 key sets.
* Space: **O(m · n · 2^k)** — visited states.
''',
tc="n2", sc="n2",
java=r'''
public class ShortestPathAllKeys {

    public int shortestPathAllKeys(String[] grid) {
        int m = grid.length, n = grid[0].length(), all = 0;
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char x = grid[r].charAt(c);
                if (x == '@') queue.add(new int[]{r, c, 0});
                if (Character.isLowerCase(x)) all |= 1 << x - 'a';
            }
        }
        boolean[][][] seen = new boolean[m][n][all + 1];
        int[][] directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (int steps = 1; !queue.isEmpty(); steps++) {
            for (int left = queue.size(); left > 0; left--) {
                int[] s = queue.poll();
                for (int[] d : directions) {
                    int r = s[0] + d[0], c = s[1] + d[1], keys = s[2];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r].charAt(c) == '#') continue;
                    char x = grid[r].charAt(c);
                    if (Character.isUpperCase(x) && (keys >> x - 'A' & 1) == 0) continue;
                    if (Character.isLowerCase(x)) keys |= 1 << x - 'a';
                    if (keys == all) return steps;
                    if (seen[r][c][keys]) continue;
                    seen[r][c][keys] = true;
                    queue.add(new int[]{r, c, keys});
                }
            }
        }
        return -1;
    }
}
''',
test=r'''
class ShortestPathAllKeysTest {

    private final ShortestPathAllKeys solution = new ShortestPathAllKeys();

    @Test
    void examples() {
        assertEquals(8, solution.shortestPathAllKeys(new String[]{"@.a..","###.#","b.A.B"}));
        assertEquals(6, solution.shortestPathAllKeys(new String[]{"@..aA","..B#.","....b"}));
        assertEquals(-1, solution.shortestPathAllKeys(new String[]{"@Aa"}));
        assertEquals(1, solution.shortestPathAllKeys(new String[]{"@a"}));
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, F = G.join(''), all = [...F].reduce((s, x) => s | (/[a-z]/.test(x) ? 1 << x.charCodeAt(0) - 97 : 0), 0), nm = k => [...'abcdef'].filter((_, i) => k >> i & 1).join(', ') || 'none'; let L = []; G.forEach((r, i) => [...r].forEach((x, j) => { if (x === '@') L.push([i, j, 0]); })); const S = new Set([L[0].join()]); A.step(`Collect the keys ${nm(all)}.`, A.grid('grid', G.map(r => [...r].map(x => (x === '#' ? '■' : x === '.' ? '' : x))), { hl: { [`${L[0][0]},${L[0][1]}`]: 'cur' } })); const V = h => A.grid('grid', G.map(r => [...r].map(x => (x === '#' ? '■' : x === '.' ? '' : x))), { hl: h }); for (let st = 1; L.length; st++) { const N = [], got = []; let end = null; for (const [a, b, k0] of L) for (const [x, y] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) { const r = a + x, c = b + y; let k = k0; if (end || r < 0 || c < 0 || r >= m || c >= n || G[r][c] === '#') continue; const q = G[r][c]; if (/[A-Z]/.test(q) && !(k >> q.charCodeAt(0) - 65 & 1)) continue; if (/[a-z]/.test(q) && !(k >> q.charCodeAt(0) - 97 & 1)) { k |= 1 << q.charCodeAt(0) - 97; got.push(q); } if (k === all) { end = [r, c]; continue; } const z = `${r},${c},${k}`; if (S.has(z)) continue; S.add(z); N.push([r, c, k]); } const h = Object.fromEntries(N.map(s => [`${s[0]},${s[1]}`, s[2] ? 'alt' : 'cur'])); if (end) { A.step(`Step ${st}: the last key is found.`, V({ ...h, [end.join(',')]: 'ok' })); A.step(`${st} steps.`, A.text('Result', st, 'ok')); return; } L = N; A.step(N.length ? `Step ${st}: ${N.length} new state${N.length > 1 ? 's' : ''}.${got.length ? ` Key ${[...new Set(got)].join(', ')} is picked up.` : ''}` : `Step ${st}: nothing new can be reached.`, V(h), A.arr('key sets at the front', [...new Set(N.map(s => nm(s[2])))], { noIdx: true })); } A.step('Not all keys can be reached.', A.text('Result', -1, 'bad'));
}
A.scenario('Back and through the lock', '3 × 5', () => run(['@.a..', '###.#', 'b.A.B']));
A.scenario('Key behind its own lock', '1 × 5', () => run(['..@Aa']));
'''),
]
