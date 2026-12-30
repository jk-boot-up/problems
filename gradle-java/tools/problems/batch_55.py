PROBLEMS = [
P(num=2948, slug="make-lexicographically-smallest-array-by-swapping-elements", title="Make Lexicographically Smallest Array by Swapping Elements", diff="Medium", topic="Sorting", cls="SmallestArrayBySwapping",
idea="In sorted order, values belong to one group as long as neighbours differ by at most the limit; each group can be arranged freely.",
vname="Sort and cut into groups",
variants=[dict(
name="Repeated allowed swaps",
idea="Swap a pair whenever that moves a smaller value to the left, until nothing changes.",
approach=r'''
**Bubble towards the best.** Compare all pairs `i < j`; if `nums[i] > nums[j]` and the swap is allowed, do it. When a full round changes nothing, every group is sorted within its positions.

* Time: **O(n³)** — up to n rounds over all pairs.
* Space: **O(1)** — besides the copy that is returned.
''',
tc="exp", sc="1",
java=r'''
public class SmallestArrayBySwapping {

    public int[] lexicographicallySmallestArray(int[] nums, int limit) {
        int[] a = nums.clone();
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int i = 0; i < a.length; i++) {
                for (int j = i + 1; j < a.length; j++) {
                    if (a[i] <= a[j] || a[i] - a[j] > limit) continue;
                    int t = a[i];
                    a[i] = a[j];
                    a[j] = t;
                    changed = true;
                }
            }
        }
        return a;
    }
}
''',
trace=r'''
function run(a, L) {
  a = a.slice(); A.step(`Swap larger values to the right when they differ by at most ${L}.`, A.arr('nums', a)); for (let ch = true, r = 1; ch; r++) { ch = false; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] > a[j] && a[i] - a[j] <= L) { [a[i], a[j]] = [a[j], a[i]]; ch = true; A.step(`Round ${r}: swap ${a[j]} and ${a[i]}.`, A.arr('nums', a, { hl: { [i]: 'ok', [j]: 'cur' } })); } A.step(ch ? `Round ${r} changed something: go again.` : `Round ${r} changed nothing.`, A.arr('nums', a)); } A.step('Done.', A.arr('Result', a));
}
A.scenario('Mixed positions', '[1,7,6,18,2,1], limit = 3', () => run([1, 7, 6, 18, 2, 1], 3));
''',
)],
spec=r'''
You may swap `nums[i]` and `nums[j]` if they differ by at most `limit`, any number of times. Return the smallest array (compared from the left) you can reach.

**Example**
```
[1,5,3,9,8], limit = 2       → [1,3,5,8,9]
[1,7,6,18,2,1], limit = 3    → [1,6,7,18,1,2]
[1,7,28,19,10], limit = 3    → [1,7,28,19,10]
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i], limit <= 10^9`
''',
approach=r'''
**Groups of exchangeable values.** Chains of allowed swaps connect all values of a group, so inside its positions any order is possible. Sort the indices by value and cut where the gap exceeds the limit. For each group, sort its positions and give them the values in
ascending order.

* Time: **O(n log n)** — sorting values, and positions within groups.
* Space: **O(n)** — the index order.
''',
tc="nlogn", sc="n",
java=r'''
public class SmallestArrayBySwapping {

    public int[] lexicographicallySmallestArray(int[] nums, int limit) {
        int n = nums.length;
        Integer[] byValue = new Integer[n];
        for (int i = 0; i < n; i++) byValue[i] = i;
        Arrays.sort(byValue, Comparator.comparingInt(i -> nums[i]));
        int[] out = new int[n];
        for (int from = 0, to; from < n; from = to) {
            to = from + 1;
            while (to < n && nums[byValue[to]] - nums[byValue[to - 1]] <= limit) to++;
            Integer[] places = Arrays.copyOfRange(byValue, from, to);
            Arrays.sort(places);
            for (int k = from; k < to; k++) out[places[k - from]] = nums[byValue[k]];
        }
        return out;
    }
}
''',
test=r'''
class SmallestArrayBySwappingTest {

    private final SmallestArrayBySwapping solution = new SmallestArrayBySwapping();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 3, 5, 8, 9}, solution.lexicographicallySmallestArray(new int[]{1, 5, 3, 9, 8}, 2));
        assertArrayEquals(new int[]{1, 6, 7, 18, 1, 2}, solution.lexicographicallySmallestArray(new int[]{1, 7, 6, 18, 2, 1}, 3));
        assertArrayEquals(new int[]{1, 7, 28, 19, 10}, solution.lexicographicallySmallestArray(new int[]{1, 7, 28, 19, 10}, 3));
        assertArrayEquals(new int[]{5}, solution.lexicographicallySmallestArray(new int[]{5}, 1));
    }
}
''',
trace=r'''
function run(a, L) {
  const ix = a.map((_, i) => i).sort((x, y) => a[x] - a[y] || x - y), out = a.map(() => ''); A.step('Sort the values and remember where each came from.', A.arr('nums', a), A.arr('sorted values', ix.map(i => a[i])), A.arr('their positions', ix));
  for (let f = 0, t; f < a.length; f = t) { t = f + 1; while (t < a.length && a[ix[t]] - a[ix[t - 1]] <= L) t++; const P = ix.slice(f, t).sort((x, y) => x - y); A.step(`{${ix.slice(f, t).map(i => a[i])}} is one group${t < a.length ? `: the next value, ${a[ix[t]]}, is more than ${L} away` : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(P.map(p => [p, 'cur'])) }), A.arr('sorted values', ix.map(i => a[i]), { range: [f, t - 1] })); P.forEach((p, k) => (out[p] = a[ix[f + k]])); A.step(`Put them in ascending order into positions ${P.join(', ')}.`, A.arr('nums', a), A.arr('result', out, { hl: Object.fromEntries(P.map(p => [p, 'ok'])) })); }
  A.step('Every group is in its best order.', A.arr('Result', out));
}
A.scenario('Two groups', '[1,5,3,9,8], limit = 2', () => run([1, 5, 3, 9, 8], 2));
A.scenario('Mixed positions', '[1,7,6,18,2,1], limit = 3', () => run([1, 7, 6, 18, 2, 1], 3));
'''),

P(num=871, slug="minimum-number-of-refueling-stops", title="Minimum Number of Refueling Stops", diff="Hard", topic="Heap", cls="RefuelingStops",
idea="Drive on until the tank is empty, then use the biggest station already passed.",
vname="Refuel in hindsight",
variants=[dict(
name="DP over the number of stops",
idea="far[k] is the farthest mile that can be reached with k stops.",
approach=r'''
**Farthest reach.** Handle stations from left to right. If `far[k]` reaches the station, one more stop gives `far[k + 1] = max(far[k + 1], far[k] + fuel)`. Go through `k` downwards so each station is used once. The smallest `k` with `far[k] >= target` is the answer.

* Time: **O(n²)** — each station with each number of stops.
* Space: **O(n)** — the table.
''',
tc="n2", sc="n",
java=r'''
public class RefuelingStops {

    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        int n = stations.length;
        long[] far = new long[n + 1];
        far[0] = startFuel;
        for (int i = 0; i < n; i++)
            for (int k = i; k >= 0; k--)
                if (far[k] >= stations[i][0]) far[k + 1] = Math.max(far[k + 1], far[k] + stations[i][1]);
        for (int k = 0; k <= n; k++) if (far[k] >= target) return k;
        return -1;
    }
}
''',
trace=r'''
function run(T, f, S) {
  const d = [f, ...S.map(() => 0)]; A.step('far[k] is the farthest mile with k stops.', A.arr('far', d)); S.forEach(([p, x], i) => { const hl = {}; for (let k = i; k >= 0; k--) if (d[k] >= p && d[k] + x > d[k + 1]) { d[k + 1] = d[k] + x; hl[k + 1] = 'ok'; } A.step(`Station at ${p} with ${x} litres${Object.keys(hl).length ? ' improves the green entries' : ' improves nothing'}.`, A.arr('stations (mile: fuel)', S.map(s => `${s[0]}: ${s[1]}`), { hl: { [i]: 'cur' } }), A.arr('far', d, { hl })); });
  const r = d.findIndex(x => x >= T); A.step(r < 0 ? `No entry reaches ${T}.` : `far[${r}] = ${d[r]} is the first to reach ${T}.`, A.arr('far', d, { hl: { [r]: 'ok' } }), A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Two stops', 'target 100, 10 litres', () => run(100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]));
''',
)],
spec=r'''
A car starts with `startFuel` litres and uses one per mile. Station `[position, fuel]` lies on the way; a stop takes all its fuel. Return the fewest stops needed to reach `target` miles, or -1.

**Example**
```
target = 100, startFuel = 10, [[10,60],[20,30],[30,30],[60,40]] → 2
target = 100, startFuel = 1,  [[10,100]]                        → -1
target = 1,   startFuel = 1,  []                                → 0
```

**Constraints**
* up to 500 stations, sorted by position
''',
approach=r'''
**Decide later.** Put the fuel of every station passed into a max-heap without counting a stop. When the fuel does not reach the next station (or the target), take the largest amount from the heap: that is one stop. If the heap is empty, the car is
stranded.

* Time: **O(n log n)** — each station enters and leaves the heap once.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class RefuelingStops {

    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        PriorityQueue<Integer> passed = new PriorityQueue<>(Comparator.reverseOrder());
        long reach = startFuel;
        int stops = 0, i = 0;
        while (reach < target) {
            while (i < stations.length && stations[i][0] <= reach) passed.add(stations[i++][1]);
            if (passed.isEmpty()) return -1;
            reach += passed.poll();
            stops++;
        }
        return stops;
    }
}
''',
test=r'''
class RefuelingStopsTest {

    private final RefuelingStops solution = new RefuelingStops();

    @Test
    void examples() {
        assertEquals(0, solution.minRefuelStops(1, 1, new int[][]{}));
        assertEquals(-1, solution.minRefuelStops(100, 1, new int[][]{{10, 100}}));
        assertEquals(2, solution.minRefuelStops(100, 10, new int[][]{{10, 60}, {20, 30}, {30, 30}, {60, 40}}));
        assertEquals(-1, solution.minRefuelStops(1000, 83, new int[][]{{25, 27}, {36, 187}, {140, 186}, {378, 6}, {492, 202}, {517, 89}, {579, 234}, {673, 86}, {808, 53}, {954, 49}}));
    }
}
''',
trace=r'''
function run(T, f, S) {
  const L = S.map(s => `${s[0]}: ${s[1]}`), h = []; let r = f, i = 0, n = 0; A.step(`With ${f} litres the car gets to mile ${f}.`, A.arr('stations (mile: fuel)', L), A.vars({ reach: r, target: T, stops: n }));
  while (r < T) { const o = i; while (i < S.length && S[i][0] <= r) h.push(S[i++][1]); h.sort((a, b) => b - a); A.step(i > o ? `Stations up to mile ${r} can be used later: ${h.join(', ')}.` : `No new station within ${r} miles.`, A.arr('stations (mile: fuel)', L, { hl: Object.fromEntries(S.map((_, k) => [k, k < i ? 'sel' : ''])) }), A.arr('usable fuel', h, { noIdx: true })); if (!h.length) { A.step('Nothing to refuel with: stranded.', A.text('Result', -1, 'bad')); return; } const x = h.shift(); r += x; n++; A.step(`Stop where there were ${x} litres. The reach grows to ${r}.`, A.arr('usable fuel', h, { noIdx: true }), A.vars({ reach: r, target: T, stops: n })); }
  A.step(`The target is reached with ${n} stops.`, A.text('Result', n, 'ok'));
}
A.scenario('Two stops', 'target 100, 10 litres', () => run(100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]));
A.scenario('Stranded', 'target 100, 20 litres', () => run(100, 20, [[10, 15], [20, 10], [70, 90]]));
'''),

P(num=2768, slug="number-of-black-blocks", title="Number of Black Blocks", diff="Medium", topic="Hash Map", cls="CountBlackBlocks",
idea="Each black cell belongs to at most four blocks; all other blocks have none.",
vname="Count only touched blocks",
variants=[dict(
name="Look at every block",
idea="Visit all top-left corners and count black cells in the square.",
approach=r'''
**Direct count.** Put the black cells in a set, then test the four cells of each of the `(m - 1)(n - 1)` blocks. Only suitable for small grids.

* Time: **O(m · n)** — every block.
* Space: **O(c)** — the set of black cells.
''',
tc="n2", sc="n",
java=r'''
public class CountBlackBlocks {

    public long[] countBlackBlocks(int m, int n, int[][] coordinates) {
        MyHashSet<Long> black = new MyHashSet<>();
        for (int[] c : coordinates) black.add((long) c[0] * n + c[1]);
        long[] blocks = new long[5];
        for (int x = 0; x < m - 1; x++) {
            for (int y = 0; y < n - 1; y++) {
                int count = 0;
                for (int k = 0; k < 4; k++) if (black.contains((long) (x + k / 2) * n + y + k % 2)) count++;
                blocks[count]++;
            }
        }
        return blocks;
    }
}
''',
trace=r'''
function run(m, n, C) {
  const G = Array.from({ length: m }, (_, r) => Array.from({ length: n }, (_, c) => C.some(p => p[0] === r && p[1] === c) ? '■' : '')), r = [0, 0, 0, 0, 0]; A.step('Visit every 2 × 2 block.', A.grid('grid', G)); for (let i = 0; i < m - 1; i++) for (let j = 0; j < n - 1; j++) { const q = [[i, j], [i, j + 1], [i + 1, j], [i + 1, j + 1]], k = q.filter(([a, b]) => G[a][b]).length; r[k]++; A.step(`Block at (${i}, ${j}): ${k} black.`, A.grid('grid', G, { hl: Object.fromEntries(q.map(p => [p, 'cur'])) }), A.arr('blocks with 0, 1, 2, 3, 4 black cells', r, { hl: { [k]: 'ok' } })); } A.step(`Answer: [${r}].`, A.arr('Result', r));
}
A.scenario('Three black cells', '3 × 3', () => run(3, 3, [[0, 0], [1, 1], [0, 2]]));
''',
)],
spec=r'''
Some cells of an `m x n` grid are black. A block is a 2 × 2 square. Return an array of size 5 whose entry `i` is the number of blocks with exactly `i` black cells.

**Example**
```
m = 3, n = 3, [[0,0]]             → [3,1,0,0,0]
m = 3, n = 3, [[0,0],[1,1],[0,2]] → [0,2,2,0,0]
```

**Constraints**
* `2 <= m, n <= 10^5`, up to `10^4` black cells
''',
approach=r'''
**Sparse counting.** The grid is far too large to scan. Name a block by its top-left corner. A black cell `(x, y)` lies in the blocks with corners `(x-1..x, y-1..y)` that fit in the grid; add 1 for each in a map. Blocks that never appear have 0: `(m-1)(n-1)` minus the size of the map.

* Time: **O(c)** — `c` black cells, four updates each.
* Space: **O(c)** — the map.
''',
tc="n", sc="n",
java=r'''
public class CountBlackBlocks {

    public long[] countBlackBlocks(int m, int n, int[][] coordinates) {
        MyHashMap<Long, Integer> black = new MyHashMap<>();
        for (int[] c : coordinates)
            for (int x = Math.max(0, c[0] - 1); x <= Math.min(c[0], m - 2); x++)
                for (int y = Math.max(0, c[1] - 1); y <= Math.min(c[1], n - 2); y++) black.merge((long) x * n + y, 1, Integer::sum);
        long[] blocks = new long[5];
        blocks[0] = (m - 1L) * (n - 1) - black.size();
        for (int count : black.values()) blocks[count]++;
        return blocks;
    }
}
''',
test=r'''
class CountBlackBlocksTest {

    private final CountBlackBlocks solution = new CountBlackBlocks();

    @Test
    void examples() {
        assertArrayEquals(new long[]{3, 1, 0, 0, 0}, solution.countBlackBlocks(3, 3, new int[][]{{0, 0}}));
        assertArrayEquals(new long[]{0, 2, 2, 0, 0}, solution.countBlackBlocks(3, 3, new int[][]{{0, 0}, {1, 1}, {0, 2}}));
        assertArrayEquals(new long[]{0, 0, 0, 0, 1}, solution.countBlackBlocks(2, 2, new int[][]{{0, 0}, {1, 1}, {0, 1}, {1, 0}}));
        assertArrayEquals(new long[]{12, 0, 0, 0, 0}, solution.countBlackBlocks(4, 5, new int[][]{}));
    }
}
''',
trace=r'''
function run(m, n, C) {
  const G = Array.from({ length: m }, (_, r) => Array.from({ length: n }, (_, c) => C.some(p => p[0] === r && p[1] === c) ? '■' : '')), M = {}; A.step(`There are ${(m - 1) * (n - 1)} blocks. Look only at those that contain a black cell.`, A.grid('grid', G));
  for (const [x, y] of C) { const t = []; for (let i = Math.max(0, x - 1); i <= Math.min(x, m - 2); i++) for (let j = Math.max(0, y - 1); j <= Math.min(y, n - 2); j++) { M[`${i},${j}`] = (M[`${i},${j}`] || 0) + 1; t.push(`${i},${j}`); } A.step(`Cell (${x}, ${y}) is in ${t.length} block${t.length > 1 ? 's' : ''}, with corner${t.length > 1 ? 's' : ''} ${t.map(k => `(${k})`).join(', ')}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(t.map(k => [k, 'sel'])), [`${x},${y}`]: 'cur' } }), A.map('black cells per block', M)); }
  const r = [(m - 1) * (n - 1) - Object.keys(M).length, 0, 0, 0, 0]; Object.values(M).forEach(v => r[v]++); A.step(`${r[0]} block${r[0] === 1 ? ' was' : 's were'} never touched. Count the others by value.`, A.arr('blocks with 0, 1, 2, 3, 4 black cells', r)); A.step(`Answer: [${r}].`, A.arr('Result', r));
}
A.scenario('Three black cells', '3 × 3', () => run(3, 3, [[0, 0], [1, 1], [0, 2]]));
A.scenario('Neighbours', '3 × 4', () => run(3, 4, [[1, 1], [1, 2], [2, 2]]));
'''),

P(num=1248, slug="count-number-of-nice-subarrays", title="Count Number of Nice Subarrays", diff="Medium", topic="Sliding Window", cls="NiceSubarrays",
idea="Whenever the window holds k odd numbers, the even numbers before its first odd one give the number of possible starts.",
vname="Window with a count of starts",
variants=[dict(
name="Extend every start",
idea="Count odd numbers from each start.",
approach=r'''
**Brute force.** Extend each start to the right; every end with exactly `k` odd numbers counts, and more than `k` ends the search.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class NiceSubarrays {

    public int numberOfSubarrays(int[] nums, int k) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            int odd = 0;
            for (int j = i; j < nums.length && odd <= k; j++) {
                odd += nums[j] % 2;
                if (odd == k) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(a, k) {
  let t = 0; A.step('Extend each start.', A.arr('nums', a)); a.forEach((_, i) => { let o = 0, n = 0, j = i; for (; j < a.length; j++) { o += a[j] % 2; if (o > k) break; if (o === k) n++; } t += n; A.step(`Start ${i}: ${n} nice subarray${n === 1 ? '' : 's'}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: n ? 'ok' : 'cur' } }), A.vars({ total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[1,1,2,1,1], k = 3', () => run([1, 1, 2, 1, 1], 3));
''',
), dict(
name="Prefix counts of odd numbers",
idea="Two prefixes whose odd counts differ by k enclose a nice subarray.",
approach=r'''
**Prefix sum.** `seen[c]` is how many prefixes contain `c` odd numbers. For a prefix with `odd` of them, every earlier prefix with `odd - k` gives one subarray.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the counts.
''',
tc="n", sc="n",
java=r'''
public class NiceSubarrays {

    public int numberOfSubarrays(int[] nums, int k) {
        int[] seen = new int[nums.length + 1];
        seen[0] = 1;
        int odd = 0, total = 0;
        for (int x : nums) {
            odd += x % 2;
            if (odd >= k) total += seen[odd - k];
            seen[odd]++;
        }
        return total;
    }
}
''',
trace=r'''
function run(a, k) {
  const s = new Array(a.length + 1).fill(0); s[0] = 1; let o = 0, t = 0; A.step('Count prefixes by how many odd numbers they contain. The empty prefix has 0.', A.arr('nums', a), A.arr('seen', s)); a.forEach((x, i) => { o += x % 2; const n = o >= k ? s[o - k] : 0; t += n; s[o]++; A.step(`Prefix up to ${i} has ${o} odd. ${o >= k ? `Prefixes with ${o - k}: ${n}.` : `Fewer than ${k}.`}`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('seen', s, { hl: { [o]: 'cur', ...(o >= k ? { [o - k]: 'ok' } : {}) } }), A.vars({ total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Even numbers around', '[2,2,1,2,1,2], k = 2', () => run([2, 2, 1, 2, 1, 2], 2));
''',
)],
spec=r'''
Return the number of contiguous subarrays with exactly `k` odd numbers.

**Example**
```
[1,1,2,1,1], k = 3           → 2
[2,4,6], k = 1               → 0
[2,2,2,1,2,2,1,2,2,2], k = 2 → 16
```

**Constraints**
* `1 <= nums.length <= 50000`, `1 <= k <= nums.length`
''',
approach=r'''
**Remember the starts.** When the `k`-th odd number enters, move the left end past the first odd one, counting the steps: these are all valid starts. Until the next odd number arrives, every further end has the same number of starts.

* Time: **O(n)** — both ends move right only.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class NiceSubarrays {

    public int numberOfSubarrays(int[] nums, int k) {
        int left = 0, odd = 0, starts = 0, total = 0;
        for (int x : nums) {
            if (x % 2 == 1) {
                odd++;
                starts = 0;
            }
            while (odd == k) {
                starts++;
                if (nums[left++] % 2 == 1) odd--;
            }
            total += starts;
        }
        return total;
    }
}
''',
test=r'''
class NiceSubarraysTest {

    private final NiceSubarrays solution = new NiceSubarrays();

    @Test
    void examples() {
        assertEquals(2, solution.numberOfSubarrays(new int[]{1, 1, 2, 1, 1}, 3));
        assertEquals(0, solution.numberOfSubarrays(new int[]{2, 4, 6}, 1));
        assertEquals(16, solution.numberOfSubarrays(new int[]{2, 2, 2, 1, 2, 2, 1, 2, 2, 2}, 2));
        assertEquals(3, solution.numberOfSubarrays(new int[]{1, 3, 5}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  let l = 0, o = 0, s = 0, t = 0; A.step(`Look for windows with ${k} odd numbers.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, x % 2 ? 'alt' : ''])) })); a.forEach((x, i) => { if (x % 2) { o++; s = 0; } const b = l; while (o === k) { s++; if (a[l++] % 2) o--; } t += s; A.step(`${x} is ${x % 2 ? 'odd' : 'even'}. ${l > b ? `The ${k}th odd number is in: ${s} possible start${s > 1 ? 's' : ''} from ${b} to ${l - 1}.` : s ? `Same ${s} start${s > 1 ? 's' : ''} as before.` : 'Not enough odd numbers yet.'}`, A.arr('nums', a, { hl: { ...(s ? Object.fromEntries([...Array(s).keys()].map(d => [l - 1 - d, 'ok'])) : {}), [i]: 'cur' } }), A.vars({ starts: s, total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Even numbers around', '[2,2,1,2,1,2], k = 2', () => run([2, 2, 1, 2, 1, 2], 2));
A.scenario('LeetCode example', '[1,1,2,1,1], k = 3', () => run([1, 1, 2, 1, 1], 3));
'''),

P(num=1366, slug="rank-teams-by-votes", title="Rank Teams by Votes", diff="Medium", topic="Sorting", cls="RankTeams",
idea="Count for each team how often it was put in each place, and compare teams by these rows.",
vname="Sort by vote counts",
variants=[dict(
name="Stable sort from the last place",
idea="Sort alphabetically, then by the last place, and so on up to the first.",
approach=r'''
**Radix idea.** A stable sort keeps earlier results on ties. Sorting by the least important key first and by first places last gives the right order without a complicated comparator.

* Time: **O(v · n + n² log n)** — one sort for each of the `n` places.
* Space: **O(n²)** — the counts.
''',
tc="nlogn", sc="n",
java=r'''
public class RankTeams {

    public String rankTeams(String[] votes) {
        int n = votes[0].length();
        int[][] count = new int[26][n];
        for (String v : votes) for (int p = 0; p < n; p++) count[v.charAt(p) - 'A'][p]++;
        List<Character> teams = new ArrayList<>();
        for (char c : votes[0].toCharArray()) teams.add(c);
        Collections.sort(teams);
        for (int p = n - 1; p >= 0; p--) {
            int place = p;
            teams.sort(Comparator.comparingInt(t -> -count[t - 'A'][place]));
        }
        StringBuilder out = new StringBuilder();
        for (char c : teams) out.append(c);
        return out.toString();
    }
}
''',
trace=r'''
function run(V) {
  let T = [...V[0]].sort(); const n = T.length, c = Object.fromEntries(T.map(t => [t, T.map((_, p) => V.filter(v => v[p] === t).length)])); A.step('Start in alphabetical order.', A.arr('votes', V), A.grid('team and its places', T.map(t => [t, ...c[t]]))); for (let p = n - 1; p >= 0; p--) { T = T.slice().sort((a, b) => c[b][p] - c[a][p]); A.step(`Stable sort by place ${p + 1}.`, A.grid('team and its places', T.map(t => [t, ...c[t]]), { hl: Object.fromEntries(T.map((_, i) => [`${i},${p + 1}`, 'cur'])) })); } A.step(`Ranking: ${T.join('')}.`, A.text('Result', T.join(''), 'ok'));
}
A.scenario('Tie on first places', '["ABC","ACB","ABC","ACB","ACB"]', () => run(['ABC', 'ACB', 'ABC', 'ACB', 'ACB']));
''',
)],
spec=r'''
Each vote ranks all teams from best to worst. The team with the most first places wins; ties are broken by second places, and so on; if everything ties, alphabetically. Return the teams in order.

**Example**
```
["ABC","ACB","ABC","ACB","ACB"] → "ACB"
["WXYZ","XYZW"]                 → "XWYZ"
```

**Constraints**
* up to `1000` votes with up to 26 teams
''',
approach=r'''
**One row per team.** `count[t][p]` is how many voters put team `t` in place `p`. A comparator goes through the places and returns the first difference, larger count first; without a difference the letter decides.

* Time: **O(v · n + n² log n)** — counting `v` votes, then sorting `n` teams with rows of length `n`; with at most 26 teams this is linear in the votes.
* Space: **O(n²)** — the counts, at most 26 × 26.
''',
tc="n", sc="n",
java=r'''
public class RankTeams {

    public String rankTeams(String[] votes) {
        int[][] count = new int[26][26];
        for (String v : votes) for (int p = 0; p < v.length(); p++) count[v.charAt(p) - 'A'][p]++;
        List<Character> teams = new ArrayList<>();
        for (char c : votes[0].toCharArray()) teams.add(c);
        teams.sort((a, b) -> {
            int[] x = count[a - 'A'], y = count[b - 'A'];
            for (int p = 0; p < 26; p++) if (x[p] != y[p]) return y[p] - x[p];
            return a - b;
        });
        StringBuilder out = new StringBuilder();
        for (char c : teams) out.append(c);
        return out.toString();
    }
}
''',
test=r'''
class RankTeamsTest {

    private final RankTeams solution = new RankTeams();

    @Test
    void examples() {
        assertEquals("ACB", solution.rankTeams(new String[]{"ABC","ACB","ABC","ACB","ACB"}));
        assertEquals("XWYZ", solution.rankTeams(new String[]{"WXYZ","XYZW"}));
        assertEquals("ZMNAGUEDSJYLBOPHRQICWFXTVK", solution.rankTeams(new String[]{"ZMNAGUEDSJYLBOPHRQICWFXTVK"}));
        assertEquals("ABC", solution.rankTeams(new String[]{"BCA","CAB","CBA","ABC","ACB","BAC"}));
    }
}
''',
trace=r'''
function run(V) {
  const T = [...V[0]], n = T.length, c = Object.fromEntries(T.map(t => [t, new Array(n).fill(0)])), G = (o, hl) => A.grid('team: 1st place, 2nd place, …', o.map(t => [t, ...c[t]]), { hl }); A.step('Count the places of every team.', A.arr('votes', V)); V.forEach((v, i) => { [...v].forEach((t, p) => c[t][p]++); A.step(`Vote ${v}.`, A.arr('votes', V, { hl: { [i]: 'cur' } }), G(T, Object.fromEntries([...v].map((t, p) => [`${T.indexOf(t)},${p + 1}`, 'cur'])))); });
  const o = T.slice().sort((a, b) => { for (let p = 0; p < n; p++) if (c[a][p] !== c[b][p]) return c[b][p] - c[a][p]; return a < b ? -1 : 1; }); for (let i = 1; i < n; i++) { const a = o[i - 1], b = o[i], p = c[a].findIndex((x, k) => x !== c[b][k]); A.step(p < 0 ? `${a} and ${b} tie everywhere: alphabetical order.` : `${a} is ahead of ${b}: ${c[a][p]} to ${c[b][p]} in place ${p + 1}.`, G(o, { [`${i - 1},${p < 0 ? 0 : p + 1}`]: 'ok', [`${i},${p < 0 ? 0 : p + 1}`]: 'sel' })); }
  A.step(`Ranking: ${o.join('')}.`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Tie on first places', '["ABC","ACB","ABC","ACB","ACB"]', () => run(['ABC', 'ACB', 'ABC', 'ACB', 'ACB']));
A.scenario('Alphabetical tie', '["ABC","BCA","CAB"]', () => run(['ABC', 'BCA', 'CAB']));
'''),

P(num=862, slug="shortest-subarray-with-sum-at-least-k", title="Shortest Subarray with Sum at Least K", diff="Hard", topic="Queue", cls="ShortestSubarrayAtLeastK",
idea="A start is useless once a later start has an equal or smaller prefix sum, and finished once it has matched.",
vname="Monotonic deque of prefix sums",
variants=[dict(
name="Sum from every start",
idea="Extend each start until the sum is large enough.",
approach=r'''
**Brute force.** With negative numbers a simple sliding window fails, but for a fixed start the first end that reaches `k` is the best one.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ShortestSubarrayAtLeastK {

    public int shortestSubarray(int[] nums, int k) {
        int best = nums.length + 1;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum < k) continue;
                best = Math.min(best, j - i + 1);
                break;
            }
        }
        return best > nums.length ? -1 : best;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = Infinity; A.step(`Extend each start until the sum is at least ${k}.`, A.arr('nums', a)); a.forEach((_, i) => { let s = 0, j = i; for (; j < a.length; j++) { s += a[j]; if (s >= k) break; } const ok = j < a.length; if (ok) b = Math.min(b, j - i + 1); A.step(ok ? `From ${i}: sum ${s} after ${j - i + 1} number${j > i ? 's' : ''}.` : `From ${i}: ${k} is never reached.`, A.arr('nums', a, { range: [i, Math.min(j, a.length - 1)], hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ best: b === Infinity ? '–' : b })); }); A.step(`Shortest length: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Later start wins', '[4,-3,3,4,1], k = 7', () => run([4, -3, 3, 4, 1], 7));
''',
)],
spec=r'''
`nums` may contain negative numbers. Return the length of the shortest non-empty contiguous subarray with a sum of at least `k`, or -1.

**Example**
```
[1], k = 1      → 1
[1,2], k = 4    → -1
[2,-1,2], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^9`
''',
approach=r'''
**Two reasons to drop a start.** The sum of `i..j-1` is `p[j] - p[i]`. The deque holds possible starts with rising prefix sums. If the front already gives at least `k`, record the length and drop it, since later ends are only longer. At the back, drop starts whose prefix is at least `p[j]`: `j`
is a later and better start.

* Time: **O(n)** — each index enters and leaves the deque once.
* Space: **O(n)** — prefix sums and deque.
''',
tc="n", sc="n",
java=r'''
public class ShortestSubarrayAtLeastK {

    public int shortestSubarray(int[] nums, int k) {
        int n = nums.length, best = n + 1;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        Deque<Integer> starts = new ArrayDeque<>();
        for (int j = 0; j <= n; j++) {
            while (!starts.isEmpty() && prefix[j] - prefix[starts.peekFirst()] >= k) best = Math.min(best, j - starts.pollFirst());
            while (!starts.isEmpty() && prefix[starts.peekLast()] >= prefix[j]) starts.pollLast();
            starts.addLast(j);
        }
        return best > n ? -1 : best;
    }
}
''',
test=r'''
class ShortestSubarrayAtLeastKTest {

    private final ShortestSubarrayAtLeastK solution = new ShortestSubarrayAtLeastK();

    @Test
    void examples() {
        assertEquals(1, solution.shortestSubarray(new int[]{1}, 1));
        assertEquals(-1, solution.shortestSubarray(new int[]{1, 2}, 4));
        assertEquals(3, solution.shortestSubarray(new int[]{2, -1, 2}, 3));
        assertEquals(2, solution.shortestSubarray(new int[]{84, -37, 32, 40, 95}, 135));
        assertEquals(3, solution.shortestSubarray(new int[]{84, -37, 32, 40, 95}, 167));
    }
}
''',
trace=r'''
function run(a, k) {
  const p = [0]; a.forEach(x => p.push(p.at(-1) + x)); const q = []; let b = Infinity; A.step('Build prefix sums. A subarray sum is the difference of two of them.', A.arr('nums', a), A.arr('prefix', p));
  p.forEach((x, j) => { const f = [], w = []; while (q.length && x - p[q[0]] >= k) { const i = q.shift(); f.push(i); b = Math.min(b, j - i); } while (q.length && p[q.at(-1)] >= x) w.push(q.pop()); q.push(j); A.step(`Prefix ${x} at ${j}. ${f.length ? `Start${f.length > 1 ? 's' : ''} ${f.join(', ')} reach${f.length > 1 ? '' : 'es'} ${k}: length ${j - f.at(-1)}. ` : ''}${w.length ? `Drop start${w.length > 1 ? 's' : ''} ${w.join(', ')}: ${j} is later and not larger.` : f.length ? '' : `No start reaches ${k} yet.`}`, A.arr('prefix', p, { hl: { ...Object.fromEntries(q.map(i => [i, 'sel'])), ...Object.fromEntries(w.map(i => [i, 'bad'])), ...Object.fromEntries(f.map(i => [i, 'ok'])), [j]: 'cur' } }), A.arr('deque of starts', q, { noIdx: true }), A.vars({ best: b === Infinity ? '–' : b })); });
  A.step(b === Infinity ? 'No subarray is large enough.' : `Shortest length: ${b}.`, A.text('Result', b === Infinity ? -1 : b, b === Infinity ? 'bad' : 'ok'));
}
A.scenario('A negative number inside', '[2,-1,2], k = 3', () => run([2, -1, 2], 3));
A.scenario('Later start wins', '[4,-3,3,4,1], k = 7', () => run([4, -3, 3, 4, 1], 7));
'''),

P(num=974, slug="subarray-sums-divisible-by-k", title="Subarray Sums Divisible by K", diff="Medium", topic="Prefix Sum", cls="SubarraysDivisibleByK",
idea="Two prefix sums with the same remainder enclose a sum divisible by k.",
vname="Prefix remainders",
variants=[dict(
name="All subarrays",
idea="Add up from every start and test each sum.",
approach=r'''
**Brute force.** Keep a running sum for each start and count the ends where it is divisible.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SubarraysDivisibleByK {

    public int subarraysDivByK(int[] nums, int k) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum % k == 0) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(a, k) {
  let t = 0; A.step('Running sums from every start.', A.arr('nums', a)); a.forEach((_, i) => { let s = 0; const S = [], g = []; for (let j = i; j < a.length; j++) { s += a[j]; S.push(s); if (s % k === 0) g.push(j - i); } t += g.length; A.step(`From ${i}: ${g.length} sum${g.length === 1 ? '' : 's'} divisible by ${k}.`, A.arr('nums', a, { range: [i, a.length - 1] }), A.arr('running sums', S, { hl: Object.fromEntries(g.map(x => [x, 'ok'])) }), A.vars({ total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[4,5,0,-2,-3,1], k = 5', () => run([4, 5, 0, -2, -3, 1], 5));
''',
)],
spec=r'''
Return the number of non-empty contiguous subarrays whose sum is divisible by `k`.

**Example**
```
[4,5,0,-2,-3,1], k = 5 → 7
[5], k = 9             → 0
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`, `2 <= k <= 10^4`
''',
approach=r'''
**Equal remainders.** `(p[j] - p[i]) % k == 0` exactly if both prefixes have the same remainder. Count remainders while scanning; each earlier prefix with the current remainder adds one subarray. Java's `%` can be negative, so use `floorMod`.

* Time: **O(n)** — one pass.
* Space: **O(k)** — a counter per remainder.
''',
tc="n", sc="n",
java=r'''
public class SubarraysDivisibleByK {

    public int subarraysDivByK(int[] nums, int k) {
        int[] seen = new int[k];
        seen[0] = 1;
        int remainder = 0, total = 0;
        for (int x : nums) {
            remainder = Math.floorMod(remainder + x, k);
            total += seen[remainder]++;
        }
        return total;
    }
}
''',
test=r'''
class SubarraysDivisibleByKTest {

    private final SubarraysDivisibleByK solution = new SubarraysDivisibleByK();

    @Test
    void examples() {
        assertEquals(7, solution.subarraysDivByK(new int[]{4, 5, 0, -2, -3, 1}, 5));
        assertEquals(0, solution.subarraysDivByK(new int[]{5}, 9));
        assertEquals(2, solution.subarraysDivByK(new int[]{-1, 2, 9}, 2));
        assertEquals(6, solution.subarraysDivByK(new int[]{0, 0, 0}, 3));
    }
}
''',
trace=r'''
function run(a, k) {
  const s = new Array(k).fill(0); s[0] = 1; let r = 0, t = 0; A.step('The empty prefix has remainder 0.', A.arr('nums', a), A.arr('prefixes per remainder', s)); a.forEach((x, i) => { const o = r; r = (((r + x) % k) + k) % k; const n = s[r]; t += n; s[r]++; A.step(`Remainder ${o} + (${x}) becomes ${r}. ${n} earlier prefix${n === 1 ? ' has' : 'es have'} the same: add ${n}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('prefixes per remainder', s, { hl: { [r]: n ? 'ok' : 'cur' } }), A.vars({ total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[4,5,0,-2,-3,1], k = 5', () => run([4, 5, 0, -2, -3, 1], 5));
A.scenario('Zeros', '[0,0,0], k = 3', () => run([0, 0, 0], 3));
'''),

P(num=1861, slug="rotating-the-box", title="Rotating the Box", diff="Medium", topic="Matrix", cls="RotatingTheBox",
idea="Go through every row from the right with a pointer to the next free place.",
vname="Write each stone where it lands",
variants=[dict(
name="Rotate, then let stones fall",
idea="Turn the grid first and simulate gravity cell by cell.",
approach=r'''
**Two separate steps.** Copy every cell to its rotated place. Then go from the bottom row up and move each stone down while the cell below is empty.

* Time: **O(m · n²)** — a stone may fall through all n rows.
* Space: **O(1)** — besides the output.
''',
tc="n3", sc="1",
java=r'''
public class RotatingTheBox {

    public char[][] rotateTheBox(char[][] boxGrid) {
        int m = boxGrid.length, n = boxGrid[0].length;
        char[][] out = new char[n][m];
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) out[c][m - 1 - r] = boxGrid[r][c];
        for (int r = n - 2; r >= 0; r--) {
            for (int c = 0; c < m; c++) {
                for (int at = r; at + 1 < n && out[at][c] == '#' && out[at + 1][c] == '.'; at++) {
                    out[at][c] = '.';
                    out[at + 1][c] = '#';
                }
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(B) {
  const m = B.length, n = B[0].length, O = Array.from({ length: n }, (_, c) => Array.from({ length: m }, (_, k) => B[m - 1 - k][c])); A.step('The box before the turn.', A.grid('box', B.map(r => [...r]))); A.step('Turn it without gravity.', A.grid('turned', O)); for (let r = n - 2; r >= 0; r--) for (let c = 0; c < m; c++) { if (O[r][c] !== '#') continue; let a = r; while (a + 1 < n && O[a + 1][c] === '.') a++; if (a > r) { O[r][c] = '.'; O[a][c] = '#'; } A.step(a > r ? `The stone in row ${r} falls ${a - r} row${a - r > 1 ? 's' : ''}.` : `The stone in row ${r} cannot fall.`, A.grid('turned', O, { hl: { [`${a},${c}`]: 'ok', ...(a > r ? { [`${r},${c}`]: 'sel' } : {}) } })); } A.step('Everything has settled.', A.grid('Result', O));
}
A.scenario('Obstacles in both rows', '2 × 4', () => run(['#.*.', '##*.']));
''',
)],
spec=r'''
A box is a grid of stones `#`, fixed obstacles `*` and empty cells `.`. It is turned 90° clockwise and the stones fall until they hit an obstacle, another stone or the bottom. Return the new `n x m` grid.

**Example**
```
[["#",".","#"]]                      → [["."],["#"],["#"]]
[["#",".","*","."],["#","#","*","."]] → [["#","."],["#","#"],["*","*"],[".","."]]
```

**Constraints**
* `1 <= m, n <= 500`
''',
approach=r'''
**The right side becomes the bottom.** In the original row, stones fall to the right. Scan from the right with `free`, the next place a stone can land. A stone goes to `free` and `free` moves left; an obstacle sets `free` just to its left. Row `r`, column `c` ends up at row `c`, column `m - 1 - r`.

* Time: **O(m · n)** — each cell once.
* Space: **O(1)** — besides the output.
''',
tc="n2", sc="1",
java=r'''
public class RotatingTheBox {

    public char[][] rotateTheBox(char[][] boxGrid) {
        int m = boxGrid.length, n = boxGrid[0].length;
        char[][] out = new char[n][m];
        for (char[] row : out) Arrays.fill(row, '.');
        for (int r = 0; r < m; r++) {
            int free = n - 1;
            for (int c = n - 1; c >= 0; c--) {
                if (boxGrid[r][c] == '#') out[free--][m - 1 - r] = '#';
                if (boxGrid[r][c] == '*') {
                    out[c][m - 1 - r] = '*';
                    free = c - 1;
                }
            }
        }
        return out;
    }
}
''',
test=r'''
class RotatingTheBoxTest {

    private final RotatingTheBox solution = new RotatingTheBox();

    private void check(String expected, String... rows) {
        char[][] in = new char[rows.length][];
        for (int i = 0; i < rows.length; i++) in[i] = rows[i].toCharArray();
        StringBuilder got = new StringBuilder();
        for (char[] r : solution.rotateTheBox(in)) got.append(r).append('/');
        assertEquals(expected + "/", got.toString());
    }

    @Test
    void examples() {
        check("./#/#", "#.#");
        check("#./##/**/..", "#.*.", "##*.");
        check(".##/.##/##*/#*./#.*/#..", "##*.*.", "###*..", "###.#.");
    }
}
''',
trace=r'''
function run(B) {
  const m = B.length, n = B[0].length, O = Array.from({ length: n }, () => new Array(m).fill('.')); A.step('After the turn, the right side is at the bottom.', A.grid('box', B.map(r => [...r]))); B.forEach((R, r) => { let f = n - 1; for (let c = n - 1; c >= 0; c--) { if (R[c] === '.') continue; if (R[c] === '#') { O[f][m - 1 - r] = '#'; A.step(`Row ${r}: the stone in column ${c} ${f === c ? 'stays there' : `falls to column ${f}`}.`, A.grid('box', B.map(x => [...x]), { hl: { [`${r},${c}`]: 'cur' } }), A.grid('turned box', O, { hl: { [`${f},${m - 1 - r}`]: 'ok' } })); f--; } else { O[c][m - 1 - r] = '*'; f = c - 1; A.step(`Row ${r}: the obstacle in column ${c} stays; stones to its left stop before it.`, A.grid('box', B.map(x => [...x]), { hl: { [`${r},${c}`]: 'bad' } }), A.grid('turned box', O, { hl: { [`${c},${m - 1 - r}`]: 'bad' } })); } } });
  A.step('All stones have landed.', A.grid('Result', O));
}
A.scenario('Obstacles in both rows', '2 × 4', () => run(['#.*.', '##*.']));
A.scenario('Stones pile up', '1 × 5', () => run(['#.#..']));
'''),

P(num=895, slug="maximum-frequency-stack", title="Maximum Frequency Stack", diff="Hard", topic="Design", cls="FreqStack",
idea="The n-th copy of a value goes on stack n; pop from the highest stack that is not empty.",
vname="A stack for every frequency",
variants=[dict(
name="Heap of (frequency, time)",
idea="Order all copies by frequency, then by time of insertion.",
approach=r'''
**Priority queue.** Every push adds `(copy number, time, value)` to a max-heap. The largest entry is what must be popped.

* Time: **O(log n)** — per call.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class FreqStack {

    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();
    private final PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(b[1], a[1]));
    private int time;

    public FreqStack() {
    }

    public void push(int val) {
        heap.add(new int[]{count.merge(val, 1, Integer::sum), time++, val});
    }

    public int pop() {
        int val = heap.poll()[2];
        count.merge(val, -1, Integer::sum);
        return val;
    }
}
''',
trace=r'''
function run(ops) {
  const c = {}; let h = [], t = 0; const V = () => A.grid('heap in order: copy number, time, value', h.length ? h.map(x => x.slice()) : [['empty']], { hl: h.length ? { '0,2': 'cur' } : {} }); A.step('Entries are ordered by copy number, then by time.', V()); for (const x of ops) { if (x !== 'pop') { c[x] = (c[x] || 0) + 1; h.push([c[x], t++, x]); h.sort((a, b) => b[0] - a[0] || b[1] - a[1]); A.step(`push(${x}) as copy ${c[x]}.`, V()); } else { const v = h.shift()[2]; c[v]--; A.step(`pop(): ${v}.`, V(), A.text('Returned', v, 'ok')); } }
}
A.scenario('LeetCode example', '6 pushes, 4 pops', () => run([5, 7, 5, 7, 4, 5, 'pop', 'pop', 'pop', 'pop']));
''',
)],
spec=r'''
Design a stack with `push(val)` and `pop()`, which removes and returns the most frequent value; among equally frequent ones, the one closest to the top.

**Example**
```
push 5, 7, 5, 7, 4, 5; pop → 5, pop → 7, pop → 5, pop → 4
```

**Constraints**
* up to `2 * 10^4` calls; `pop` is never called on an empty stack
''',
approach=r'''
**Layers of copies.** Count each value. The first copy of a value goes on stack 1, the second on stack 2, and so on. Every value stays on all lower stacks too. The top of the highest stack is the most frequent and, among those, the latest value. When that stack becomes empty the
highest frequency drops by exactly one.

* Time: **O(1)** — per call.
* Space: **O(n)** — one entry per pushed value.
''',
tc="1", sc="n",
java=r'''
public class FreqStack {

    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();
    private final List<Deque<Integer>> layers = new ArrayList<>();

    public FreqStack() {
    }

    public void push(int val) {
        int f = count.merge(val, 1, Integer::sum);
        if (f > layers.size()) layers.add(new ArrayDeque<>());
        layers.get(f - 1).push(val);
    }

    public int pop() {
        int val = layers.getLast().pop();
        if (layers.getLast().isEmpty()) layers.removeLast();
        count.merge(val, -1, Integer::sum);
        return val;
    }
}
''',
test=r'''
class FreqStackTest {

    @Test
    void examples() {
        FreqStack s = new FreqStack();
        for (int x : new int[]{5, 7, 5, 7, 4, 5}) s.push(x);
        assertEquals(5, s.pop());
        assertEquals(7, s.pop());
        assertEquals(5, s.pop());
        assertEquals(4, s.pop());
        s.push(7);
        assertEquals(7, s.pop());
        assertEquals(7, s.pop());
        assertEquals(5, s.pop());
    }
}
''',
trace=r'''
function run(ops) {
  const c = {}, L = []; const V = h => [A.grid('stacks by frequency (top on the right)', L.length ? L.map((l, i) => [`×${i + 1}`, ...l]) : [['×1']], { hl: h ? { [h]: 'ok' } : {} }), A.map('count', c)]; A.step('One stack for each number of copies.', V()); for (const x of ops) { if (x !== 'pop') { c[x] = (c[x] || 0) + 1; (L[c[x] - 1] ||= []).push(x); A.step(`push(${x}): copy number ${c[x]} goes on stack ×${c[x]}.`, V(`${c[x] - 1},${L[c[x] - 1].length}`)); } else { const f = L.length, v = L.at(-1).pop(); if (!L.at(-1).length) L.pop(); c[v]--; A.step(`pop(): the highest stack, ×${f}, gives ${v}.`, V(), A.text('Returned', v, 'ok')); } }
}
A.scenario('LeetCode example', '6 pushes, 4 pops', () => run([5, 7, 5, 7, 4, 5, 'pop', 'pop', 'pop', 'pop']));
A.scenario('Push after pop', 'two values', () => run([1, 1, 2, 'pop', 2, 'pop', 'pop']));
'''),

P(num=529, slug="minesweeper", title="Minesweeper", diff="Medium", topic="Graph DFS", cls="Minesweeper",
idea="Reveal a cell; only if there is no mine around it, go on to its eight neighbours.",
vname="DFS from the click",
variants=[dict(
name="BFS with a queue",
idea="Reveal in rings around the click, without recursion.",
approach=r'''
**Queue instead of recursion.** Mark neighbours as `B` when they are queued so that none is added twice. When a cell is taken out, count its mines: with mines it becomes a digit, without mines its hidden neighbours are queued.

* Time: **O(m · n)** — each cell once.
* Space: **O(m · n)** — the queue in the worst case.
''',
tc="n2", sc="n",
java=r'''
public class Minesweeper {

    public char[][] updateBoard(char[][] board, int[] click) {
        if (board[click[0]][click[1]] == 'M') {
            board[click[0]][click[1]] = 'X';
            return board;
        }
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(click);
        board[click[0]][click[1]] = 'B';
        while (!queue.isEmpty()) {
            int[] q = queue.poll();
            int mines = 0;
            List<int[]> hidden = new ArrayList<>();
            for (int r = Math.max(0, q[0] - 1); r <= Math.min(q[0] + 1, board.length - 1); r++) {
                for (int c = Math.max(0, q[1] - 1); c <= Math.min(q[1] + 1, board[0].length - 1); c++) {
                    if (board[r][c] == 'M') mines++;
                    if (board[r][c] == 'E') hidden.add(new int[]{r, c});
                }
            }
            if (mines > 0) board[q[0]][q[1]] = (char) ('0' + mines);
            else for (int[] h : hidden) {
                board[h[0]][h[1]] = 'B';
                queue.add(h);
            }
        }
        return board;
    }
}
''',
trace=r'''
function run(B, s) {
  const b = B.map(r => [...r]); let L = [s]; b[s[0]][s[1]] = 'B'; A.step(`Click on (${s.join(', ')}).`, A.grid('board', B.map(r => [...r]), { hl: { [s]: 'cur' } })); for (let d = 0; L.length; d++) { const N = [], hl = {}; for (const [r, c] of L) { let m = 0; const h = []; for (let i = r - 1; i <= r + 1; i++) for (let j = c - 1; j <= c + 1; j++) { if (b[i]?.[j] === 'M') m++; if (b[i]?.[j] === 'E') h.push([i, j]); } hl[`${r},${c}`] = m ? 'alt' : 'ok'; if (m) b[r][c] = String(m); else h.forEach(q => { b[q[0]][q[1]] = 'B'; N.push(q); }); } A.step(`Distance ${d}: ${L.length} cell${L.length > 1 ? 's' : ''} handled, ${N.length} queued.`, A.grid('board', b.map((r, i) => r.map((x, j) => (N.some(q => q[0] === i && q[1] === j) ? '?' : x))), { hl })); L = N; } A.step('The queue is empty.', A.grid('Result', b));
}
A.scenario('Open an area', '4 × 5', () => run(['EEEEE', 'EEMEE', 'EEEEE', 'EEEEE'], [3, 0]));
''',
)],
spec=r'''
`M` is a hidden mine, `E` a hidden empty cell. Clicking a mine turns it into `X`. Clicking an empty cell shows the number of mines around it (`1`–`8`), or `B` if there are none; in that case all hidden neighbours are revealed in the same way. Return the board after one click.

**Example**
```
EEEEE         B1E1B
EEMEE  click  B1M1B
EEEEE  (3,0)  B111B
EEEEE   →     BBBBB
```

**Constraints**
* `1 <= m, n <= 50`
''',
approach=r'''
**Flood fill with a stop rule.** Count the mines in the eight neighbours. If there are any, write the digit and stop there. Otherwise write `B` and continue with every hidden neighbour. Revealed cells are no longer `E`, so nothing is visited twice.

* Time: **O(m · n)** — each cell once, eight neighbours each.
* Space: **O(m · n)** — recursion depth in the worst case.
''',
tc="n2", sc="n2",
java=r'''
public class Minesweeper {

    public char[][] updateBoard(char[][] board, int[] click) {
        int r = click[0], c = click[1];
        if (board[r][c] == 'M') board[r][c] = 'X';
        else reveal(board, r, c);
        return board;
    }

    private void reveal(char[][] b, int r, int c) {
        if (r < 0 || c < 0 || r == b.length || c == b[0].length || b[r][c] != 'E') return;
        int mines = 0;
        for (int i = Math.max(0, r - 1); i <= Math.min(r + 1, b.length - 1); i++)
            for (int j = Math.max(0, c - 1); j <= Math.min(c + 1, b[0].length - 1); j++) if (b[i][j] == 'M') mines++;
        if (mines > 0) {
            b[r][c] = (char) ('0' + mines);
            return;
        }
        b[r][c] = 'B';
        for (int i = r - 1; i <= r + 1; i++) for (int j = c - 1; j <= c + 1; j++) reveal(b, i, j);
    }
}
''',
test=r'''
class MinesweeperTest {

    private final Minesweeper solution = new Minesweeper();

    private void check(String expected, int r, int c, String... rows) {
        char[][] b = new char[rows.length][];
        for (int i = 0; i < b.length; i++) b[i] = rows[i].toCharArray();
        StringBuilder got = new StringBuilder();
        for (char[] row : solution.updateBoard(b, new int[]{r, c})) got.append(row).append('/');
        assertEquals(expected, got.toString());
    }

    @Test
    void examples() {
        check("B1E1B/B1M1B/B111B/BBBBB/", 3, 0, "EEEEE", "EEMEE", "EEEEE", "EEEEE");
        check("B1E1B/B1X1B/B111B/BBBBB/", 1, 2, "B1E1B", "B1M1B", "B111B", "BBBBB");
        check("2M/ME/", 0, 0, "EM", "ME");
    }
}
''',
trace=r'''
function run(B, [r0, c0]) {
  const b = B.map(r => [...r]); A.step(`Click on (${r0}, ${c0}).`, A.grid('board', b, { hl: { [`${r0},${c0}`]: 'cur' } })); if (b[r0][c0] === 'M') { b[r0][c0] = 'X'; A.step('It is a mine.', A.grid('board', b, { hl: { [`${r0},${c0}`]: 'bad' } })); A.step('Nothing else is revealed.', A.grid('board', b)); A.step('Game over.', A.grid('Result', b)); return; }
  const f = (r, c) => { if (b[r]?.[c] !== 'E') return; let m = 0; for (let i = r - 1; i <= r + 1; i++) for (let j = c - 1; j <= c + 1; j++) if (b[i]?.[j] === 'M') m++; b[r][c] = m ? String(m) : 'B'; A.step(m ? `(${r}, ${c}): ${m} mine${m > 1 ? 's' : ''} nearby. Show the number and stop here.` : `(${r}, ${c}): no mine nearby. Continue with its neighbours.`, A.grid('board', b, { hl: { [`${r},${c}`]: m ? 'alt' : 'ok' } })); if (!m) for (let i = r - 1; i <= r + 1; i++) for (let j = c - 1; j <= c + 1; j++) f(i, j); }; f(r0, c0); A.step('No more cells can be revealed.', A.grid('Result', b));
}
A.scenario('Open an area', '4 × 4', () => run(['EEEE', 'EEME', 'EEEE', 'EEEE'], [3, 0]));
A.scenario('Hit a mine', '3 × 3', () => run(['EEE', 'EME', 'EEE'], [1, 1]));
'''),

P(num=1472, slug="design-browser-history", title="Design Browser History", diff="Medium", topic="Design", cls="BrowserHistory",
idea="Keep the pages in a list; visiting overwrites the next slot and cuts off everything after it.",
vname="Array with two bounds",
variants=[dict(
name="Two stacks",
idea="Pages behind and pages ahead are two stacks; steps move pages between them.",
approach=r'''
**Move page by page.** `back` pushes the current page on the forward stack and pops the previous one; `forward` does the reverse. `visit` clears the forward stack.

* Time: **O(steps)** — per move; clearing is paid for by earlier visits.
* Space: **O(n)** — both stacks.
''',
tc="n", sc="n",
java=r'''
public class BrowserHistory {

    private final Deque<String> behind = new ArrayDeque<>(), ahead = new ArrayDeque<>();
    private String current;

    public BrowserHistory(String homepage) {
        current = homepage;
    }

    public void visit(String url) {
        behind.push(current);
        current = url;
        ahead.clear();
    }

    public String back(int steps) {
        for (; steps > 0 && !behind.isEmpty(); steps--) {
            ahead.push(current);
            current = behind.pop();
        }
        return current;
    }

    public String forward(int steps) {
        for (; steps > 0 && !ahead.isEmpty(); steps--) {
            behind.push(current);
            current = ahead.pop();
        }
        return current;
    }
}
''',
trace=r'''
function run(home, ops) {
  const b = [], f = []; let c = home; const V = () => [A.arr('behind (top on the right)', b, { noIdx: true }), A.text('current', c, 'ok'), A.arr('ahead (top on the left)', f, { noIdx: true })]; A.step('Two stacks around the current page.', V()); for (const [o, x] of ops) { if (o === 'visit') { b.push(c); c = x; f.length = 0; A.step(`visit ${x}: the old page goes behind, the pages ahead are cleared.`, V()); } else { let n = 0; for (; n < x && (o === 'back' ? b : f).length; n++) { if (o === 'back') { f.unshift(c); c = b.pop(); } else { b.push(c); c = f.shift(); } } A.step(`${o}(${x}): moved ${n} page${n === 1 ? '' : 's'}.`, V()); } }
}
A.scenario('LeetCode example', '10 calls', () => run('leetcode', [['visit', 'google'], ['visit', 'facebook'], ['visit', 'youtube'], ['back', 1], ['back', 1], ['forward', 1], ['visit', 'linkedin'], ['forward', 2], ['back', 2], ['back', 7]]));
''',
)],
spec=r'''
A browser starts on `homepage`. `visit(url)` opens a page and clears the forward history. `back(steps)` and `forward(steps)` move as far as possible up to `steps` and return the current page.

**Example**
```
visit google, facebook, youtube; back(1) → facebook, back(1) → google
forward(1) → facebook; visit linkedin; forward(2) → linkedin
back(2) → google, back(7) → leetcode
```

**Constraints**
* up to `5000` calls, `1 <= steps <= 100`
''',
approach=r'''
**An index and an end.** `at` is the current page and `last` the final valid one. Moving is arithmetic with a limit. A visit writes to `at + 1` and sets `last` there, so older pages behind it are simply ignored.

* Time: **O(1)** — per call.
* Space: **O(n)** — the visited pages.
''',
tc="1", sc="n",
java=r'''
public class BrowserHistory {

    private final List<String> pages = new ArrayList<>();
    private int at, last;

    public BrowserHistory(String homepage) {
        pages.add(homepage);
    }

    public void visit(String url) {
        last = ++at;
        if (at < pages.size()) pages.set(at, url);
        else pages.add(url);
    }

    public String back(int steps) {
        at = Math.max(0, at - steps);
        return pages.get(at);
    }

    public String forward(int steps) {
        at = Math.min(last, at + steps);
        return pages.get(at);
    }
}
''',
test=r'''
class BrowserHistoryTest {

    @Test
    void examples() {
        BrowserHistory b = new BrowserHistory("leetcode.com");
        b.visit("google.com");
        b.visit("facebook.com");
        b.visit("youtube.com");
        assertEquals("facebook.com", b.back(1));
        assertEquals("google.com", b.back(1));
        assertEquals("facebook.com", b.forward(1));
        b.visit("linkedin.com");
        assertEquals("linkedin.com", b.forward(2));
        assertEquals("google.com", b.back(2));
        assertEquals("leetcode.com", b.back(7));
    }
}
''',
trace=r'''
function run(home, ops) {
  const p = [home]; let a = 0, l = 0; const V = c => A.arr('pages', p, { range: [0, l], hl: { ...Object.fromEntries(p.map((_, i) => [i, i > l ? 'bad' : ''])), [a]: c } }); A.step(`Start on ${home}.`, V('ok')); for (const [o, x] of ops) { if (o === 'visit') { l = ++a; p[a] = x; A.step(`visit ${x}: write it at ${a}; nothing after it is valid.`, V('ok')); } else { a = o === 'back' ? Math.max(0, a - x) : Math.min(l, a + x); A.step(`${o}(${x}): now on ${p[a]}.`, V('cur')); } }
}
A.scenario('LeetCode example', '10 calls', () => run('leetcode', [['visit', 'google'], ['visit', 'facebook'], ['visit', 'youtube'], ['back', 1], ['back', 1], ['forward', 1], ['visit', 'linkedin'], ['forward', 2], ['back', 2], ['back', 7]]));
A.scenario('Old pages are cut off', 'visit after going back', () => run('home', [['visit', 'a'], ['visit', 'b'], ['visit', 'c'], ['back', 3], ['visit', 'd'], ['forward', 5]]));
'''),

P(num=2551, slug="put-marbles-in-bags", title="Put Marbles in Bags", diff="Hard", topic="Greedy", cls="PutMarblesInBags",
idea="Each cut between two bags costs the sum of its two neighbours, whatever the other cuts are.",
vname="Sort the cut costs",
variants=[dict(
name="DP over bags",
idea="Compute the smallest and largest score for every prefix and number of bags.",
approach=r'''
**Try the last bag.** The best score for the first `j` marbles in `b` bags is the best over the start `i` of the last bag. Do this once for the minimum and once for the maximum.

* Time: **O(k · n²)** — each bag count, end and start.
* Space: **O(n)** — one row for each bag count, replaced as it grows.
''',
tc="n3", sc="n",
java=r'''
public class PutMarblesInBags {

    public long putMarbles(int[] weights, int k) {
        return best(weights, k, 1) + best(weights, k, -1);
    }

    /** The largest score, with every weight multiplied by sign. */
    private long best(int[] w, int k, int sign) {
        int n = w.length;
        long none = Long.MIN_VALUE / 2;
        long[] prev = new long[n + 1];
        Arrays.fill(prev, none);
        prev[0] = 0;
        for (int b = 1; b <= k; b++) {
            long[] next = new long[n + 1];
            Arrays.fill(next, none);
            for (int j = b; j <= n; j++)
                for (int i = b - 1; i < j; i++) next[j] = Math.max(next[j], prev[i] + (long) sign * (w[i] + w[j - 1]));
            prev = next;
        }
        return prev[n];
    }
}
''',
trace=r'''
function run(w, k) {
  const n = w.length; const go = (nm, f, z) => { let p = [0, ...w.map(() => z)]; for (let b = 1; b <= k; b++) { const q = new Array(n + 1).fill(z); for (let j = b; j <= n; j++) for (let i = b - 1; i < j; i++) q[j] = f(q[j], p[i] + w[i] + w[j - 1]); p = q; A.step(`${nm} score with ${b} bag${b > 1 ? 's' : ''} for the first j marbles.`, A.arr('weights', w), A.arr(`${nm.toLowerCase()} by prefix length`, p.map(x => (Math.abs(x) === Infinity ? '–' : x)), { hl: { [n]: 'cur' } })); } return p[n]; }; A.step('Try every start for the last bag.', A.arr('weights', w)); const a = go('Smallest', Math.min, Infinity), b = go('Largest', Math.max, -Infinity); A.step(`${b} − ${a} = ${b - a}.`, A.text('Result', b - a, 'ok'));
}
A.scenario('One cut', '[1,3,5,1], k = 2', () => run([1, 3, 5, 1], 2));
''',
)],
spec=r'''
Split `weights` into `k` non-empty contiguous bags. A bag from `i` to `j` costs `weights[i] + weights[j]`; the score is the sum of all costs. Return the difference between the largest and the smallest possible score.

**Example**
```
[1,3,5,1], k = 2 → 4
[1,3], k = 2     → 0
```

**Constraints**
* `1 <= k <= weights.length <= 10^5`
''',
approach=r'''
**Independent cuts.** The first and last marble count in every split. A cut between `i` and `i + 1` adds `weights[i] + weights[i + 1]`. Choose `k - 1` cuts: the largest ones for the maximum, the smallest for the minimum.

* Time: **O(n log n)** — sorting the cut costs.
* Space: **O(n)** — the cut costs.
''',
tc="nlogn", sc="n",
java=r'''
public class PutMarblesInBags {

    public long putMarbles(int[] weights, int k) {
        int cuts = weights.length - 1;
        int[] cost = new int[cuts];
        for (int i = 0; i < cuts; i++) cost[i] = weights[i] + weights[i + 1];
        Arrays.sort(cost);
        long difference = 0;
        for (int i = 0; i < k - 1; i++) difference += cost[cuts - 1 - i] - cost[i];
        return difference;
    }
}
''',
test=r'''
class PutMarblesInBagsTest {

    private final PutMarblesInBags solution = new PutMarblesInBags();

    @Test
    void examples() {
        assertEquals(4L, solution.putMarbles(new int[]{1, 3, 5, 1}, 2));
        assertEquals(0L, solution.putMarbles(new int[]{1, 3}, 2));
        assertEquals(0L, solution.putMarbles(new int[]{5, 6, 7}, 1));
        assertEquals(3L, solution.putMarbles(new int[]{1, 4, 2, 5, 2}, 3));
    }
}
''',
trace=r'''
function run(w, k) {
  const c = w.slice(1).map((x, i) => w[i] + x); A.step(`${k} bags need ${k - 1} cut${k === 2 ? '' : 's'}.`, A.arr('weights', w)); c.forEach((x, i) => A.step(`A cut between ${w[i]} and ${w[i + 1]} costs ${x}.`, A.arr('weights', w, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.arr('cut costs', c.slice(0, i + 1)))); c.sort((a, b) => a - b); const lo = c.slice(0, k - 1).reduce((a, b) => a + b, 0), hi = c.slice(c.length - k + 1).reduce((a, b) => a + b, 0); A.step(`Sorted: the smallest cut${k === 2 ? '' : 's'} cost ${lo}, the largest ${hi}.`, A.arr('sorted cut costs', c, { hl: { ...Object.fromEntries([...Array(k - 1).keys()].map(i => [i, 'ok'])), ...Object.fromEntries([...Array(k - 1).keys()].map(i => [c.length - 1 - i, 'alt'])) } })); A.step(`Difference: ${hi - lo}.`, A.text('Result', hi - lo, 'ok'));
}
A.scenario('One cut', '[1,3,5,1], k = 2', () => run([1, 3, 5, 1], 2));
A.scenario('Two cuts', '[1,4,2,8,2,3], k = 3', () => run([1, 4, 2, 8, 2, 3], 3));
'''),

P(num=1552, slug="magnetic-force-between-two-balls", title="Magnetic Force Between Two Balls", diff="Medium", topic="Binary Search", cls="MagneticForce",
idea="If the balls fit with distance d, they fit with any smaller distance too.",
vname="Binary search on the distance",
variants=[dict(
name="Try every distance downwards",
idea="Start from the largest possible distance and go down until the balls fit.",
approach=r'''
**Linear search.** The same greedy check, for one distance after another.

* Time: **O(n · R)** — up to `R` distances.
* Space: **O(1)** — besides sorting.
''',
tc="exp", sc="1",
java=r'''
public class MagneticForce {

    public int maxDistance(int[] position, int m) {
        Arrays.sort(position);
        for (int d = (position[position.length - 1] - position[0]) / (m - 1); ; d--) {
            int placed = 1, last = position[0];
            for (int p : position) {
                if (p - last >= d) {
                    placed++;
                    last = p;
                }
            }
            if (placed >= m) return d;
        }
    }
}
''',
trace=r'''
function run(p, m) {
  p = p.slice().sort((a, b) => a - b); A.step('Sort the baskets.', A.arr('position', p)); for (let d = Math.floor((p.at(-1) - p[0]) / (m - 1)); ; d--) { const u = [0]; p.forEach((x, i) => { if (x - p[u.at(-1)] >= d) u.push(i); }); const ok = u.length >= m; A.step(`Distance ${d}: ${u.length} of ${m} balls fit.`, A.arr('position', p, { hl: Object.fromEntries(u.map(i => [i, ok ? 'ok' : 'bad'])) })); if (ok) { A.step(`${d} is the largest that works.`, A.text('Result', d, 'ok')); return; } }
}
A.scenario('Four balls', '[2,5,9,14,20,31], m = 4', () => run([2, 5, 9, 14, 20, 31], 4));
''',
)],
spec=r'''
Put `m` balls into baskets at different `position`s so that the smallest distance between any two balls is as large as possible. Return that distance.

**Example**
```
[1,2,3,4,7], m = 3              → 3
[5,4,3,2,1,1000000000], m = 2   → 999999999
```

**Constraints**
* `2 <= m <= position.length <= 10^5`
''',
approach=r'''
**Greedy check.** Sort the baskets. For a distance `d`, put the first ball in the first basket and every next one in the first basket at least `d` further. If `m` balls fit, try a larger distance.

* Time: **O(n log n + n log R)** — sorting, then a check per probe of the range `R`.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MagneticForce {

    public int maxDistance(int[] position, int m) {
        Arrays.sort(position);
        int lo = 1, hi = (position[position.length - 1] - position[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (fits(position, m, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean fits(int[] position, int m, int distance) {
        int placed = 1, last = position[0];
        for (int p : position) {
            if (p - last < distance) continue;
            placed++;
            last = p;
        }
        return placed >= m;
    }
}
''',
test=r'''
class MagneticForceTest {

    private final MagneticForce solution = new MagneticForce();

    @Test
    void examples() {
        assertEquals(3, solution.maxDistance(new int[]{1, 2, 3, 4, 7}, 3));
        assertEquals(999999999, solution.maxDistance(new int[]{5, 4, 3, 2, 1, 1000000000}, 2));
        assertEquals(1, solution.maxDistance(new int[]{1, 2, 3}, 3));
        assertEquals(5, solution.maxDistance(new int[]{79, 74, 57, 22}, 4));
    }
}
''',
trace=r'''
function run(p, m) {
  p = p.slice().sort((a, b) => a - b); let lo = 1, hi = Math.floor((p.at(-1) - p[0]) / (m - 1)); A.step(`Sort the baskets. ${m} balls can be at most ${hi} apart.`, A.arr('position', p), A.vars({ low: lo, high: hi })); while (lo < hi) { const d = (lo + hi + 1) >> 1; const u = [0]; p.forEach((x, i) => { if (x - p[u.at(-1)] >= d) u.push(i); }); const ok = u.length >= m; A.step(`Distance ${d}: ${u.length} ball${u.length > 1 ? 's' : ''} fit. ${ok ? 'Try more.' : 'Too few: try less.'}`, A.arr('position', p, { hl: Object.fromEntries(u.map(i => [i, ok ? 'ok' : 'bad'])) }), A.vars({ low: lo, high: hi })); if (ok) lo = d; else hi = d - 1; } A.step(`Only ${lo} is left.`, A.vars({ low: lo, high: hi })); A.step(`Largest smallest distance: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Three balls', '[1,2,3,4,7], m = 3', () => run([1, 2, 3, 4, 7], 3));
A.scenario('Four balls', '[2,5,9,14,20,31], m = 4', () => run([2, 5, 9, 14, 20, 31], 4));
'''),

P(num=1963, slug="minimum-number-of-swaps-to-make-the-string-balanced", title="Minimum Number of Swaps to Make the String Balanced", diff="Medium", topic="Greedy", cls="MinSwapsBalanced",
idea="After removing all matched pairs only ]]]…[[[ is left, and one swap repairs two pairs.",
vname="Count unmatched brackets",
variants=[dict(
name="Perform the swaps",
idea="Whenever the balance falls below zero, swap that bracket with the last opening one.",
approach=r'''
**Two pointers.** Scan with a balance. If a `]` makes it negative, search from the right for the last `[` and swap. The right pointer only moves left.

* Time: **O(n)** — both pointers together pass the string once.
* Space: **O(n)** — an array of characters.
''',
tc="n", sc="n",
java=r'''
public class MinSwapsBalanced {

    public int minSwaps(String s) {
        char[] c = s.toCharArray();
        int swaps = 0, balance = 0, right = c.length - 1;
        for (int i = 0; i < c.length; i++) {
            balance += c[i] == '[' ? 1 : -1;
            if (balance >= 0) continue;
            while (c[right] != '[') right--;
            c[i] = '[';
            c[right] = ']';
            swaps++;
            balance = 1;
        }
        return swaps;
    }
}
''',
trace=r'''
function run(s) {
  const c = [...s]; let b = 0, r = c.length - 1, n = 0; A.step('Keep a balance; it must never go below zero.', A.chars('s', c.join(''))); for (let i = 0; i < c.length; i++) { b += c[i] === '[' ? 1 : -1; if (b < 0) { while (c[r] !== '[') r--; [c[i], c[r]] = ['[', ']']; n++; b = 1; A.step(`Below zero at ${i}: swap with the last '[' at ${r}.`, A.chars('s', c.join(''), { hl: { [i]: 'ok', [r]: 'ok' } }), A.vars({ balance: b, swaps: n })); } else A.step(`Balance ${b}.`, A.chars('s', c.join(''), { hl: { [i]: 'cur' } }), A.vars({ balance: b, swaps: n })); } A.step(`${n} swaps.`, A.text('Result', n, 'ok'));
}
A.scenario('Three unmatched', '"]]][[["', () => run(']]][[['));
''',
)],
spec=r'''
`s` has as many `[` as `]`. You may swap any two characters. Return the minimum number of swaps to make it balanced.

**Example**
```
"][]["   → 1
"]]][[[" → 2
"[]"     → 0
```

**Constraints**
* `2 <= n <= 10^6`
''',
approach=r'''
**What is left over.** Count open brackets; a `]` without an open one is unmatched. With `u` unmatched closing brackets the rest looks like `]…][…[`. Swapping the first `]` with the last `[` fixes two of them, so `(u + 1) / 2` swaps are needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinSwapsBalanced {

    public int minSwaps(String s) {
        int open = 0, unmatched = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '[') open++;
            else if (open > 0) open--;
            else unmatched++;
        }
        return (unmatched + 1) / 2;
    }
}
''',
test=r'''
class MinSwapsBalancedTest {

    private final MinSwapsBalanced solution = new MinSwapsBalanced();

    @Test
    void examples() {
        assertEquals(1, solution.minSwaps("][]["));
        assertEquals(2, solution.minSwaps("]]][[["));
        assertEquals(0, solution.minSwaps("[]"));
        assertEquals(1, solution.minSwaps("]]][[[".substring(1, 5)));
    }
}
''',
trace=r'''
function run(s) {
  let o = 0, u = 0; const hl = {}; A.step('Match closing brackets with open ones.', A.chars('s', s)); [...s].forEach((c, i) => { let say; if (c === '[') { o++; say = `Open: ${o} waiting.`; } else if (o) { o--; say = 'Closes an open bracket.'; } else { u++; hl[i] = 'bad'; say = 'Nothing to close: unmatched.'; } A.step(say, A.chars('s', s, { hl: { ...hl, ...(hl[i] ? {} : { [i]: 'cur' }) } }), A.vars({ open: o, unmatched: u })); }); A.step(`${u} unmatched; each swap fixes two: ${Math.ceil(u / 2)} swap${Math.ceil(u / 2) === 1 ? '' : 's'}.`, A.text('Result', Math.ceil(u / 2), 'ok'));
}
A.scenario('Three unmatched', '"]]][[["', () => run(']]][[['));
A.scenario('One swap', '"][]["', () => run('][]['));
'''),

P(num=698, slug="partition-to-k-equal-sum-subsets", title="Partition to K Equal Sum Subsets", diff="Medium", topic="Backtracking", cls="PartitionKSubsets",
idea="Fill the subsets one after another; the numbers used so far already tell how full the current one is.",
vname="Bitmask DP",
variants=[dict(
name="Backtracking into k buckets",
idea="Place the numbers from the largest to the smallest into any bucket with room.",
approach=r'''
**Put each number somewhere.** Large numbers first fail early. If a bucket with the same content was already tried, skip it.

* Time: **O(k^n)** — up to `k` buckets for each number.
* Space: **O(n + k)** — recursion and buckets.
''',
tc="exp", sc="n",
java=r'''
public class PartitionKSubsets {

    public boolean canPartitionKSubsets(int[] nums, int k) {
        int sum = 0;
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        return place(sorted, sorted.length - 1, new int[k], sum / k);
    }

    private boolean place(int[] nums, int i, int[] bucket, int target) {
        if (i < 0) return true;
        for (int b = 0; b < bucket.length; b++) {
            if (bucket[b] + nums[i] > target || b > 0 && bucket[b] == bucket[b - 1]) continue;
            bucket[b] += nums[i];
            if (place(nums, i - 1, bucket, target)) return true;
            bucket[b] -= nums[i];
        }
        return false;
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice().sort((x, y) => y - x); const T = a.reduce((x, y) => x + y) / k, B = Array.from({ length: k }, () => []), sm = b => b.reduce((x, y) => x + y, 0); const V = (i, hl) => [A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map(`buckets of ${T}`, Object.fromEntries(B.map((b, j) => [`bucket ${j + 1}`, b.slice()])))]; A.step(`Fill ${k} buckets up to ${T}, largest numbers first.`, V(-1)); const f = i => { if (i === a.length) return true; for (let b = 0; b < k; b++) { if (sm(B[b]) + a[i] > T || (b && sm(B[b]) === sm(B[b - 1]))) continue; B[b].push(a[i]); A.step(`${a[i]} goes into bucket ${b + 1}, now ${sm(B[b])}.`, V(i)); if (f(i + 1)) return true; B[b].pop(); } A.step(`${a[i]} fits nowhere: go back.`, V(i)); return false; }; const r = f(0); A.step(r ? 'Every bucket is full.' : 'No arrangement works.', V(-1), A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Four buckets', '[4,3,2,3,5,2,1], k = 4', () => run([4, 3, 2, 3, 5, 2, 1], 4));
A.scenario('Impossible', '[6,1,1,1], k = 3', () => run([6, 1, 1, 1], 3));
''',
)],
spec=r'''
Return whether `nums` can be divided into `k` non-empty subsets with equal sums.

**Example**
```
[4,3,2,3,5,2,1], k = 4 → true
[1,2,3,4], k = 3       → false
```

**Constraints**
* `1 <= k <= nums.length <= 16`
''',
approach=r'''
**A set of used numbers is enough.** If a set of numbers can be placed by filling subsets in turn, the current subset holds `sum % target`. `fill[mask]` stores that value, or -1 if the mask cannot be reached. Add any unused number that does not overflow the current subset.

* Time: **O(n · 2^n)** — each mask with each number.
* Space: **O(2^n)** — one entry per mask.
''',
tc="exp", sc="exp",
java=r'''
public class PartitionKSubsets {

    public boolean canPartitionKSubsets(int[] nums, int k) {
        int sum = 0, n = nums.length;
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        int target = sum / k;
        int[] fill = new int[1 << n];
        Arrays.fill(fill, -1);
        fill[0] = 0;
        for (int mask = 0; mask < 1 << n; mask++) {
            if (fill[mask] < 0) continue;
            for (int i = 0; i < n; i++)
                if ((mask >> i & 1) == 0 && fill[mask] + nums[i] <= target) fill[mask | 1 << i] = (fill[mask] + nums[i]) % target;
        }
        return fill[(1 << n) - 1] == 0;
    }
}
''',
test=r'''
class PartitionKSubsetsTest {

    private final PartitionKSubsets solution = new PartitionKSubsets();

    @Test
    void examples() {
        assertTrue(solution.canPartitionKSubsets(new int[]{4, 3, 2, 3, 5, 2, 1}, 4));
        assertFalse(solution.canPartitionKSubsets(new int[]{1, 2, 3, 4}, 3));
        assertTrue(solution.canPartitionKSubsets(new int[]{2, 2, 2, 2}, 2));
        assertFalse(solution.canPartitionKSubsets(new int[]{1, 1, 1, 6}, 3));
        assertTrue(solution.canPartitionKSubsets(new int[]{5}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, S = a.reduce((x, y) => x + y), T = S / k; A.step(`Sum ${S} in ${k} parts: ${Number.isInteger(T) ? `each must have ${T}` : 'not divisible'}.`, A.arr('nums', a)); if (S % k) { A.step('No equal parts are possible.', A.vars({ sum: S, k })); A.step('No search is needed.', A.vars({ remainder: S % k })); A.step('Impossible.', A.text('Result', 'false', 'bad')); return; } const f = new Array(1 << n).fill(-1); f[0] = 0; const set = m => `{${a.filter((_, i) => m >> i & 1)}}`; for (let m = 0; m < 1 << n; m++) { if (f[m] < 0) continue; const nx = []; for (let i = 0; i < n; i++) if (!(m >> i & 1) && f[m] + a[i] <= T) { f[m | 1 << i] = (f[m] + a[i]) % T; nx.push(a[i]); } if (m < (1 << n) - 1) A.step(`Used ${set(m)}: the current part holds ${f[m]}. ${nx.length ? `Can add ${nx.join(', ')}.` : 'Nothing fits: dead end.'}`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, m >> i & 1 ? 'sel' : f[m] + x <= T ? 'ok' : 'bad'])) }), A.vars({ mask: m.toString(2).padStart(n, '0'), 'in current part': f[m] })); } const r = f.at(-1) === 0; A.step(r ? 'All numbers can be used.' : 'The full set is never reached.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two equal parts', '[2,1,3,4], k = 2', () => run([2, 1, 3, 4], 2));
A.scenario('Sum fits, numbers do not', '[1,1,1,6], k = 3', () => run([1, 1, 1, 6], 3));
'''),

P(num=670, slug="maximum-swap", title="Maximum Swap", diff="Medium", topic="Greedy", cls="MaximumSwap",
idea="For the first digit that has a larger one after it, swap with the last occurrence of the largest.",
vname="Last position of each digit",
variants=[dict(
name="Try all swaps",
idea="Swap each pair of digits and keep the largest number.",
approach=r'''
**Brute force.** At most nine digits, so at most 36 pairs. Swap, compare, swap back.

* Time: **O(n³)** — n² pairs, each building a number of n digits.
* Space: **O(n)** — the digits.
''',
tc="n2", sc="n",
java=r'''
public class MaximumSwap {

    public int maximumSwap(int num) {
        char[] d = String.valueOf(num).toCharArray();
        int best = num;
        for (int i = 0; i < d.length; i++) {
            for (int j = i + 1; j < d.length; j++) {
                swap(d, i, j);
                best = Math.max(best, Integer.parseInt(new String(d)));
                swap(d, i, j);
            }
        }
        return best;
    }

    private void swap(char[] d, int i, int j) {
        char t = d[i];
        d[i] = d[j];
        d[j] = t;
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n); let b = n; A.step('Try every pair of positions.', A.chars('digits', s)); for (let i = 0; i < s.length; i++) for (let j = i + 1; j < s.length; j++) { const d = [...s]; [d[i], d[j]] = [d[j], d[i]]; const v = +d.join(''), w = v > b; if (w) b = v; A.step(`Swap positions ${i} and ${j}: ${d.join('')}${w ? ', new best' : ''}.`, A.chars('digits', d.join(''), { hl: { [i]: w ? 'ok' : 'cur', [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Largest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Swap to the front', '2736', () => run(2736));
''',
)],
spec=r'''
Swap two digits of `num` at most once to get the largest possible number.

**Example**
```
2736 → 7236
9973 → 9973
```

**Constraints**
* `0 <= num <= 10^8`
''',
approach=r'''
**Leftmost improvement.** Record the last position of every digit 0–9. Go from left to right; for each digit check from 9 downwards whether a larger digit still follows. The first hit is the best swap, and its last occurrence is best because the small digit then moves furthest right.

* Time: **O(n)** — up to nine checks for each of the `n` digits.
* Space: **O(n)** — the digits, at most nine.
''',
tc="n", sc="1",
java=r'''
public class MaximumSwap {

    public int maximumSwap(int num) {
        char[] d = String.valueOf(num).toCharArray();
        int[] last = new int[10];
        for (int i = 0; i < d.length; i++) last[d[i] - '0'] = i;
        for (int i = 0; i < d.length; i++) {
            for (int big = 9; big > d[i] - '0'; big--) {
                if (last[big] <= i) continue;
                d[last[big]] = d[i];
                d[i] = (char) ('0' + big);
                return Integer.parseInt(new String(d));
            }
        }
        return num;
    }
}
''',
test=r'''
class MaximumSwapTest {

    private final MaximumSwap solution = new MaximumSwap();

    @Test
    void examples() {
        assertEquals(7236, solution.maximumSwap(2736));
        assertEquals(9973, solution.maximumSwap(9973));
        assertEquals(9913, solution.maximumSwap(1993));
        assertEquals(98863, solution.maximumSwap(98368));
        assertEquals(0, solution.maximumSwap(0));
    }
}
''',
trace=r'''
function run(num) {
  const d = [...String(num)], l = {}; d.forEach((x, i) => (l[x] = i)); A.step('Note the last position of each digit.', A.chars('digits', d.join('')), A.map('last', l)); for (let i = 0; i < d.length; i++) for (let b = 9; b >= +d[i]; b--) { if (b === +d[i]) { A.step(`No digit after position ${i} is larger than ${d[i]}.`, A.chars('digits', d.join(''), { hl: { [i]: 'sel' } }), A.map('last', l)); break; } if (l[b] > i) { A.step(`${d[i]} at ${i}: the largest later digit is ${b}, last at ${l[b]}.`, A.chars('digits', d.join(''), { hl: { [i]: 'cur', [l[b]]: 'ok' } }), A.map('last', l)); d[l[b]] = d[i]; d[i] = String(b); A.step('Swap them.', A.chars('digits', d.join(''), { hl: { [i]: 'ok', [l[b]]: 'cur' } })); A.step(`Result: ${d.join('')}.`, A.text('Result', d.join(''), 'ok')); return; } } A.step('The digits never rise: nothing to gain.', A.text('Result', num, 'ok'));
}
A.scenario('Swap with the last 9', '1993', () => run(1993));
A.scenario('Already the largest', '9973', () => run(9973));
A.scenario('Improve inside', '98368', () => run(98368));
'''),

P(num=2050, slug="parallel-courses-iii", title="Parallel Courses III", diff="Hard", topic="Graph BFS", cls="ParallelCoursesIII",
idea="A course can start when its slowest prerequisite is finished.",
vname="Topological order with finish times",
variants=[dict(
name="Memoized DFS",
idea="The finish time of a course is its own time plus the latest finish of its prerequisites.",
approach=r'''
**Ask backwards.** `finish(c)` recursively asks all prerequisites and stores the result. The answer is the largest value over all courses.

* Time: **O(n + e)** — each course is computed once.
* Space: **O(n + e)** — lists, memo and recursion.
''',
tc="n", sc="n",
java=r'''
public class ParallelCoursesIII {

    private List<List<Integer>> needs;
    private int[] time, finish;

    public int minimumTime(int n, int[][] relations, int[] time) {
        this.time = time;
        needs = new ArrayList<>();
        for (int i = 0; i < n; i++) needs.add(new ArrayList<>());
        for (int[] r : relations) needs.get(r[1] - 1).add(r[0] - 1);
        finish = new int[n];
        int months = 0;
        for (int i = 0; i < n; i++) months = Math.max(months, finish(i));
        return months;
    }

    private int finish(int c) {
        if (finish[c] > 0) return finish[c];
        int start = 0;
        for (int p : needs.get(c)) start = Math.max(start, finish(p));
        return finish[c] = start + time[c];
    }
}
''',
trace=r'''
function run(n, R, T, pos) {
  const N = pos.map(([x, y], i) => ({ id: i + 1, x, y })), m = {}, V = hl => [A.graph('courses', N, R, { directed: true, hl: { ...Object.fromEntries(Object.keys(m).map(k => [k, 'sel'])), ...hl } }), A.map('finished at', m)]; A.step('Ask the last course when it can finish.', V({})); const f = c => { if (m[c]) return m[c]; const p = R.filter(r => r[1] === c).map(r => r[0]); if (p.length) A.step(`Course ${c} needs ${p.join(', ')} first.`, V({ [c]: 'cur' })); const s = Math.max(0, ...p.map(f)); m[c] = s + T[c - 1]; A.step(`Course ${c}: starts at ${s}, takes ${T[c - 1]}, ends at ${m[c]}.`, V({ [c]: 'ok' })); return m[c]; }; const r = Math.max(...N.map(x => x.id).reverse().map(f)); A.step(`Everything is finished after ${r} months.`, A.text('Result', r, 'ok'));
}
A.scenario('The slow way counts', '5 courses', () => run(5, [[1, 5], [2, 5], [3, 5], [3, 4], [4, 5]], [1, 2, 3, 4, 5], [[60, 40], [60, 130], [60, 220], [210, 220], [360, 130]]));
''',
)],
spec=r'''
Course `i` takes `time[i - 1]` months. `relations[j] = [a, b]` means `a` must be finished before `b` starts. Any number of courses can run at once. Return the fewest months to finish all.

**Example**
```
n = 3, [[1,3],[2,3]], time = [3,2,5]                         → 8
n = 5, [[1,5],[2,5],[3,5],[3,4],[4,5]], time = [1,2,3,4,5]   → 12
```

**Constraints**
* `1 <= n <= 5 * 10^4`, no cycles
''',
approach=r'''
**Longest path in a DAG.** Process courses in topological order. When a course is finished at `end`, each following course cannot start before `end`; keep the maximum. A course whose last prerequisite is done goes into the queue. The latest end is the answer.

* Time: **O(n + e)** — each course and relation once.
* Space: **O(n + e)** — neighbour lists and queue.
''',
tc="n", sc="n",
java=r'''
public class ParallelCoursesIII {

    public int minimumTime(int n, int[][] relations, int[] time) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        int[] waiting = new int[n], start = new int[n];
        for (int[] r : relations) {
            next.get(r[0] - 1).add(r[1] - 1);
            waiting[r[1] - 1]++;
        }
        Deque<Integer> ready = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (waiting[i] == 0) ready.add(i);
        int months = 0;
        while (!ready.isEmpty()) {
            int c = ready.poll(), end = start[c] + time[c];
            months = Math.max(months, end);
            for (int d : next.get(c)) {
                start[d] = Math.max(start[d], end);
                if (--waiting[d] == 0) ready.add(d);
            }
        }
        return months;
    }
}
''',
test=r'''
class ParallelCoursesIIITest {

    private final ParallelCoursesIII solution = new ParallelCoursesIII();

    @Test
    void examples() {
        assertEquals(8, solution.minimumTime(3, new int[][]{{1, 3}, {2, 3}}, new int[]{3, 2, 5}));
        assertEquals(12, solution.minimumTime(5, new int[][]{{1, 5}, {2, 5}, {3, 5}, {3, 4}, {4, 5}}, new int[]{1, 2, 3, 4, 5}));
        assertEquals(7, solution.minimumTime(1, new int[][]{}, new int[]{7}));
    }
}
''',
trace=r'''
function run(n, R, T, pos) {
  const N = pos.map(([x, y], i) => ({ id: i + 1, x, y })), w = {}, s = {}, end = {}; for (let i = 1; i <= n; i++) { w[i] = R.filter(r => r[1] === i).length; s[i] = 0; } const V = hl => [A.graph('courses', N, R, { directed: true, hl: { ...Object.fromEntries(Object.keys(end).map(k => [k, 'sel'])), ...hl } }), A.map('months needed', Object.fromEntries(T.map((t, i) => [i + 1, t]))), A.map('finished at', end)]; const q = N.map(x => x.id).filter(i => !w[i]); A.step(`Courses without prerequisites can start now: ${q.join(', ')}.`, V(Object.fromEntries(q.map(i => [i, 'cur'])))); while (q.length) { const c = q.shift(); end[c] = s[c] + T[c - 1]; const o = []; R.filter(r => r[0] === c).forEach(([, d]) => { s[d] = Math.max(s[d], end[c]); if (!--w[d]) { q.push(d); o.push(d); } }); A.step(`Course ${c} runs from month ${s[c]} to ${end[c]}.${o.length ? ` Now ${o.join(', ')} can start, at month ${o.map(d => s[d]).join(', ')}.` : ''}`, V({ [c]: 'ok' })); } const r = Math.max(...Object.values(end)); A.step(`The last course ends in month ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two prerequisites', '3 courses', () => run(3, [[1, 3], [2, 3]], [3, 2, 5], [[60, 50], [60, 180], [240, 115]]));
A.scenario('The slow way counts', '5 courses', () => run(5, [[1, 5], [2, 5], [3, 5], [3, 4], [4, 5]], [1, 2, 3, 4, 5], [[60, 40], [60, 130], [60, 220], [210, 220], [360, 130]]));
'''),

P(num=1202, slug="smallest-string-with-swaps", title="Smallest String With Swaps", diff="Medium", topic="Union Find", cls="SmallestStringWithSwaps",
idea="Positions connected by swaps can hold their letters in any order, so sort them.",
vname="Union positions, sort each group",
variants=[dict(
name="DFS groups and sorting",
idea="Find each connected group with a graph search, then sort its positions and letters.",
approach=r'''
**Graph view.** Positions are nodes and pairs are edges. Collect a component, sort its indices and its letters, and match them in order.

* Time: **O(n log n + p)** — sorting all groups.
* Space: **O(n + p)** — neighbour lists.
''',
tc="nlogn", sc="n",
java=r'''
public class SmallestStringWithSwaps {

    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> p : pairs) {
            adj.get(p.get(0)).add(p.get(1));
            adj.get(p.get(1)).add(p.get(0));
        }
        char[] out = new char[n];
        boolean[] seen = new boolean[n];
        for (int i = 0; i < n; i++) {
            if (seen[i]) continue;
            List<Integer> group = new ArrayList<>(List.of(i));
            seen[i] = true;
            for (int k = 0; k < group.size(); k++) {
                for (int j : adj.get(group.get(k))) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    group.add(j);
                }
            }
            List<Character> letters = new ArrayList<>();
            for (int j : group) letters.add(s.charAt(j));
            Collections.sort(group);
            Collections.sort(letters);
            for (int k = 0; k < group.size(); k++) out[group.get(k)] = letters.get(k);
        }
        return new String(out);
    }
}
''',
trace=r'''
function run(s, P) {
  const n = s.length, N = [...s].map((c, i) => ({ id: i, label: `${i}:${c}` })), seen = new Set(), out = new Array(n).fill('·'); A.step('Positions are nodes, allowed swaps are edges.', A.graph('swaps', N, P)); for (let i = 0; i < n; i++) { if (seen.has(i)) continue; const g = [i]; seen.add(i); for (let k = 0; k < g.length; k++) P.forEach(([a, b]) => { const y = a === g[k] ? b : b === g[k] ? a : -1; if (y >= 0 && !seen.has(y)) { seen.add(y); g.push(y); } }); A.step(`Component of ${i}: {${g}}.`, A.graph('swaps', N, P, { hl: Object.fromEntries(g.map(x => [x, 'cur'])) }), A.arr('result', out)); g.sort((a, b) => a - b); const L = g.map(j => s[j]).sort(); g.forEach((j, k) => (out[j] = L[k])); A.step(`Letters in order: ${L.join(', ')}.`, A.graph('swaps', N, P, { hl: Object.fromEntries(g.map(x => [x, 'ok'])) }), A.arr('result', out, { hl: Object.fromEntries(g.map(x => [x, 'ok'])) })); } A.step(`Result: "${out.join('')}".`, A.text('Result', out.join(''), 'ok'));
}
A.scenario('Two groups', '"dcab", pairs 0–3 and 1–2', () => run('dcab', [[0, 3], [1, 2]]));
''',
)],
spec=r'''
`pairs[i] = [a, b]` allows swapping the characters at positions `a` and `b`, any number of times. Return the smallest string (alphabetically) that can be reached.

**Example**
```
"dcab", [[0,3],[1,2]]       → "bacd"
"dcab", [[0,3],[1,2],[0,2]] → "abcd"
"cba",  [[0,1],[1,2]]       → "abc"
```

**Constraints**
* up to `10^5` characters and pairs
''',
approach=r'''
**Groups of positions.** Union the two positions of every pair. Inside a group every order is possible, so give the smallest letter to the first position. One min-heap of letters per group is enough: walk over the string and take the next letter from the group of each position.

* Time: **O(n log n + p · α(n))** — heaps of letters and `p` unions.
* Space: **O(n)** — parents and heaps.
''',
tc="nlogn", sc="n",
java=r'''
public class SmallestStringWithSwaps {

    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (List<Integer> p : pairs) parent[find(parent, p.get(0))] = find(parent, p.get(1));
        List<PriorityQueue<Character>> letters = new ArrayList<>();
        for (int i = 0; i < n; i++) letters.add(null);
        for (int i = 0; i < n; i++) {
            int g = find(parent, i);
            if (letters.get(g) == null) letters.set(g, new PriorityQueue<>());
            letters.get(g).add(s.charAt(i));
        }
        StringBuilder out = new StringBuilder(n);
        for (int i = 0; i < n; i++) out.append(letters.get(find(parent, i)).poll());
        return out.toString();
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class SmallestStringWithSwapsTest {

    private final SmallestStringWithSwaps solution = new SmallestStringWithSwaps();

    @Test
    void examples() {
        assertEquals("bacd", solution.smallestStringWithSwaps("dcab", List.of(List.of(0, 3), List.of(1, 2))));
        assertEquals("abcd", solution.smallestStringWithSwaps("dcab", List.of(List.of(0, 3), List.of(1, 2), List.of(0, 2))));
        assertEquals("abc", solution.smallestStringWithSwaps("cba", List.of(List.of(0, 1), List.of(1, 2))));
        assertEquals("zyx", solution.smallestStringWithSwaps("zyx", List.of()));
    }
}
''',
trace=r'''
function run(s, P) {
  const n = s.length, p = [...Array(n).keys()], f = x => { while (p[x] !== x) x = p[x]; return x; }, C = ['sel', 'alt', 'ok', 'cur']; const cl = () => { const r = [...new Set(p.map((_, i) => f(i)))]; return Object.fromEntries(p.map((_, i) => [i, C[r.indexOf(f(i)) % 4]])); }; A.step('Every position starts as its own group.', A.chars('s', s)); P.forEach(([a, b]) => { p[f(a)] = f(b); A.step(`Positions ${a} and ${b} can be swapped: join their groups.`, A.chars('s', s, { hl: cl() })); }); const out = new Array(n).fill('·'); for (const g of [...new Set(p.map((_, i) => f(i)))]) { const ix = p.map((_, i) => i).filter(i => f(i) === g), L = ix.map(i => s[i]).sort(); ix.forEach((i, k) => (out[i] = L[k])); A.step(`Group {${ix}} has the letters ${L.join(', ')}: fill them in in order.`, A.chars('s', s, { hl: Object.fromEntries(ix.map(i => [i, 'cur'])) }), A.arr('result', out, { hl: Object.fromEntries(ix.map(i => [i, 'ok'])) })); } A.step(`Result: "${out.join('')}".`, A.text('Result', out.join(''), 'ok'));
}
A.scenario('Two groups', '"dcab", pairs 0–3 and 1–2', () => run('dcab', [[0, 3], [1, 2]]));
A.scenario('Everything connected', '"dcab", three pairs', () => run('dcab', [[0, 3], [1, 2], [0, 2]]));
'''),

P(num=1404, slug="number-of-steps-to-reduce-a-number-in-binary-representation-to-one", title="Number of Steps to Reduce a Number in Binary Representation to One", diff="Medium", topic="Bit Manipulation", cls="StepsToOne",
idea="Read the bits from the right: a bit that becomes 1 with the carry costs two steps, otherwise one.",
vname="Count with a carry",
variants=[dict(
name="Simulate on the digits",
idea="Apply both rules directly to the binary string.",
approach=r'''
**Do what the task says.** An even number loses its last character. For an odd one, add 1 with the usual carry through the trailing ones.

* Time: **O(n²)** — each addition may touch all digits.
* Space: **O(n)** — the changing number.
''',
tc="n2", sc="n",
java=r'''
public class StepsToOne {

    public int numSteps(String s) {
        StringBuilder b = new StringBuilder(s);
        int steps = 0;
        for (; b.length() > 1; steps++) {
            if (b.charAt(b.length() - 1) == '0') {
                b.setLength(b.length() - 1);
                continue;
            }
            int i = b.length() - 1;
            while (i >= 0 && b.charAt(i) == '1') b.setCharAt(i--, '0');
            if (i >= 0) b.setCharAt(i, '1');
            else b.insert(0, '1');
        }
        return steps;
    }
}
''',
trace=r'''
function run(s) {
  let v = parseInt(s, 2), n = 0; A.step(`Start with ${v}.`, A.chars('binary', s)); while (v > 1) { const e = v % 2 === 0; v = e ? v / 2 : v + 1; n++; A.step(e ? `Even: drop the last bit, giving ${v}.` : `Odd: add 1, giving ${v}.`, A.chars('binary', v.toString(2), { hl: { [v.toString(2).length - 1]: e ? 'ok' : 'cur' } }), A.vars({ value: v, steps: n })); } A.step(`${n} steps.`, A.text('Result', n, 'ok'));
}
A.scenario('Thirteen', '"1101"', () => run('1101'));
''',
)],
spec=r'''
`s` is a number in binary. If it is even, divide it by 2; if it is odd, add 1. Return the number of steps until it is 1.

**Example**
```
"1101" → 6   (13, 14, 7, 8, 4, 2, 1)
"10"   → 1
"1"    → 0
```

**Constraints**
* `1 <= s.length <= 500`
''',
approach=r'''
**No big arithmetic.** Dividing removes the last bit. Adding 1 to an odd number creates a carry that stays from then on. Look at `bit + carry`: if it is 1, the number is odd: add and divide, two steps, and the carry is 1. If it is 0 or 2, only divide. At the first bit, a carry turns `1` into `10`,
which costs one more division.

* Time: **O(n)** — one pass over the bits.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class StepsToOne {

    public int numSteps(String s) {
        int steps = 0, carry = 0;
        for (int i = s.length() - 1; i > 0; i--) {
            if (s.charAt(i) - '0' + carry == 1) {
                steps += 2;
                carry = 1;
            } else steps++;
        }
        return steps + carry;
    }
}
''',
test=r'''
class StepsToOneTest {

    private final StepsToOne solution = new StepsToOne();

    @Test
    void examples() {
        assertEquals(6, solution.numSteps("1101"));
        assertEquals(1, solution.numSteps("10"));
        assertEquals(0, solution.numSteps("1"));
        assertEquals(9, solution.numSteps("11111111"));
    }
}
''',
trace=r'''
function run(s) {
  let c = 0, n = 0; A.step('Read the bits from the right with a carry.', A.chars('s', s), A.vars({ carry: 0, steps: 0 })); for (let i = s.length - 1; i > 0; i--) { const v = +s[i] + c; if (v === 1) { n += 2; const o = c; c = 1; A.step(`${s[i]} with carry ${o} is odd: add 1 and divide, two steps. The carry is 1.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.vars({ carry: c, steps: n })); } else { n++; A.step(`${s[i]} with carry ${c} is even: divide, one step.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.vars({ carry: c, steps: n })); } } A.step(c ? 'The first bit with the carry is 10: one more division.' : 'The first bit is 1: done.', A.chars('s', s, { hl: { 0: 'cur' } }), A.vars({ carry: c, steps: n + c })); A.step(`${n + c} steps.`, A.text('Result', n + c, 'ok'));
}
A.scenario('Thirteen', '"1101"', () => run('1101'));
A.scenario('Even number', '"10100"', () => run('10100'));
'''),

P(num=493, slug="reverse-pairs", title="Reverse Pairs", diff="Hard", topic="Divide & Conquer", cls="ReversePairs",
idea="When both halves are sorted, one pointer counts for each left number how many right ones are less than half of it.",
vname="Merge sort with counting",
variants=[dict(
name="All pairs",
idea="Test the condition for every pair.",
approach=r'''
**Brute force.** Two nested loops over `i < j`, with `long` arithmetic.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ReversePairs {

    public int reversePairs(int[] nums) {
        int pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) if (nums[i] > 2L * nums[j]) pairs++;
        return pairs;
    }
}
''',
trace=r'''
function run(a) {
  let t = 0; A.step('Test all pairs.', A.arr('nums', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const ok = x > 2 * y; if (ok) t++; A.step(`${x} ${ok ? '>' : '≤'} 2 × ${y}.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: ok ? 'ok' : 'bad' } }), A.vars({ pairs: t })); })); A.step(`${t} reverse pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[2,4,3,5,1]', () => run([2, 4, 3, 5, 1]));
''',
), dict(
name="Fenwick tree over sorted values",
idea="Scan from the left and ask how many earlier numbers are larger than twice the current one.",
approach=r'''
**Rank the values.** Sort a copy to get ranks. For each number, find the first rank whose value exceeds `2 * nums[j]`; the tree tells how many of the earlier numbers have at least this rank. Then add the number itself.

* Time: **O(n log n)** — a binary search and tree operations per number.
* Space: **O(n)** — sorted copy and tree.
''',
tc="nlogn", sc="n",
java=r'''
public class ReversePairs {

    public int reversePairs(int[] nums) {
        int n = nums.length, pairs = 0;
        int[] sorted = nums.clone(), tree = new int[n + 1];
        Arrays.sort(sorted);
        for (int j = 0; j < n; j++) {
            pairs += j - sum(tree, firstAbove(sorted, 2L * nums[j]));
            for (int i = firstAbove(sorted, nums[j] - 1L) + 1; i <= n; i += i & -i) tree[i]++;
        }
        return pairs;
    }

    /** The number of values that are at most x. */
    private int firstAbove(int[] sorted, long x) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (sorted[mid] > x) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int sum(int[] tree, int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += tree[i];
        return s;
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y), c = s.map(() => 0); let t = 0; A.step('Sorted values are the slots; the tree counts numbers seen so far.', A.arr('nums', a), A.arr('values', s), A.arr('seen', c)); a.forEach((x, j) => { const k = s.findIndex(v => v > 2 * x), n = k < 0 ? 0 : c.slice(k).reduce((p, q) => p + q, 0); t += n; A.step(`${x}: earlier numbers above ${2 * x}: ${n}.`, A.arr('nums', a, { hl: { [j]: 'cur' } }), A.arr('values', s, k < 0 ? {} : { range: [k, s.length - 1] }), A.arr('seen', c, k < 0 ? {} : { range: [k, s.length - 1] }), A.vars({ pairs: t })); c[s.indexOf(x)]++; }); A.step(`${t} reverse pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[2,4,3,5,1]', () => run([2, 4, 3, 5, 1]));
''',
)],
spec=r'''
Return the number of pairs `i < j` with `nums[i] > 2 * nums[j]`.

**Example**
```
[1,3,2,3,1] → 2
[2,4,3,5,1] → 3
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, values fit in `int`
''',
approach=r'''
**Count before merging.** Pairs lie within the left half, within the right half, or across. For the cross pairs, both halves are already sorted: as the left number grows, the pointer into the right half only moves forward. Then merge as usual. `2 * nums[j]` needs `long`.

* Time: **O(n log n)** — log n levels with linear work.
* Space: **O(n)** — the buffer for merging.
''',
tc="nlogn", sc="n",
java=r'''
public class ReversePairs {

    public int reversePairs(int[] nums) {
        return sort(nums.clone(), new int[nums.length], 0, nums.length);
    }

    private int sort(int[] a, int[] buffer, int from, int to) {
        if (to - from < 2) return 0;
        int mid = (from + to) >>> 1;
        int pairs = sort(a, buffer, from, mid) + sort(a, buffer, mid, to);
        for (int i = from, j = mid; i < mid; i++) {
            while (j < to && a[i] > 2L * a[j]) j++;
            pairs += j - mid;
        }
        for (int k = from, i = from, j = mid; k < to; k++) buffer[k] = j == to || i < mid && a[i] <= a[j] ? a[i++] : a[j++];
        System.arraycopy(buffer, from, a, from, to - from);
        return pairs;
    }
}
''',
test=r'''
class ReversePairsTest {

    private final ReversePairs solution = new ReversePairs();

    @Test
    void examples() {
        assertEquals(2, solution.reversePairs(new int[]{1, 3, 2, 3, 1}));
        assertEquals(3, solution.reversePairs(new int[]{2, 4, 3, 5, 1}));
        assertEquals(0, solution.reversePairs(new int[]{2147483647, 2147483647, 2147483647}));
        assertEquals(1, solution.reversePairs(new int[]{-5, -5}));
        assertEquals(0, solution.reversePairs(new int[]{7}));
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); let t = 0; A.step('Split, sort both halves, and count cross pairs before merging.', A.arr('nums', a)); const f = (l, r) => { if (r - l < 2) return; const m = (l + r) >> 1; f(l, m); f(m, r); let j = m, c = 0; const s = []; for (let i = l; i < m; i++) { while (j < r && a[i] > 2 * a[j]) j++; c += j - m; s.push(`${a[i]}: ${j - m}`); } t += c; A.step(`Left [${a.slice(l, m)}], right [${a.slice(m, r)}]. Partners less than half: ${s.join(', ')}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, i >= l && i < m ? 'cur' : i >= m && i < r ? 'alt' : ''])) }), A.vars({ pairs: t })); a.splice(l, r - l, ...a.slice(l, r).sort((x, y) => x - y)); A.step('Merge the halves.', A.arr('nums', a, { range: [l, r - 1] }), A.vars({ pairs: t })); }; f(0, a.length); A.step(`${t} reverse pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[2,4,3,5,1]', () => run([2, 4, 3, 5, 1]));
A.scenario('Negative numbers', '[-1,-3,4,1]', () => run([-1, -3, 4, 1]));
'''),
]
