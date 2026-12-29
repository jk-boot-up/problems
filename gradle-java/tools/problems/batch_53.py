PROBLEMS = [
P(num=697, slug="degree-of-an-array", title="Degree of an Array", diff="Easy", topic="Hashmap", cls="DegreeOfArray",
idea="The shortest subarray with the full degree runs from the first to the last copy of a most frequent value.",
vname="First index and count per value",
variants=[dict(
name="Measure every subarray",
idea="Count values from every start and stop when the degree of the whole array is reached.",
approach=r'''
**Brute force.** First find the degree. Then extend from each start, counting values, until some count equals the degree.

* Time: **O(n²)** — every start and end.
* Space: **O(n)** — the counts.
''',
tc="n2", sc="n",
java=r'''
public class DegreeOfArray {

    public int findShortestSubArray(int[] nums) {
        int degree = 0, best = nums.length;
        MyHashMap<Integer, Integer> all = new MyHashMap<>();
        for (int x : nums) degree = Math.max(degree, all.merge(x, 1, Integer::sum));
        for (int i = 0; i < nums.length; i++) {
            MyHashMap<Integer, Integer> count = new MyHashMap<>();
            for (int j = i; j < nums.length; j++) {
                if (count.merge(nums[j], 1, Integer::sum) == degree) {
                    best = Math.min(best, j - i + 1);
                    break;
                }
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const all = {}; a.forEach(x => (all[x] = (all[x] || 0) + 1)); const d = Math.max(...Object.values(all)); let best = a.length; A.step(`The degree of the array is ${d}.`, A.arr('nums', a), A.map('count', all));
  a.forEach((_, i) => { const c = {}; let j = i; for (; j < a.length; j++) if ((c[a[j]] = (c[a[j]] || 0) + 1) === d) break; const ok = j < a.length; if (ok) best = Math.min(best, j - i + 1); A.step(ok ? `From ${i}, degree ${d} is reached at ${j}: length ${j - i + 1}.` : `From ${i}, degree ${d} is never reached.`, A.arr('nums', a, { range: [i, Math.min(j, a.length - 1)], hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ best })); });
  A.step(`Shortest: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1]', () => run([1, 2, 2, 3, 1]));
''',
)],
spec=r'''
The degree of an array is the highest number of times any value occurs. Return the length of the shortest contiguous subarray of `nums` with the same degree as `nums`.

**Example**
```
[1,2,2,3,1]      → 2
[1,2,2,3,1,4,2]  → 6
```

**Constraints**
* `1 <= nums.length <= 50000`, `0 <= nums[i] < 50000`
''',
approach=r'''
**First to last copy.** A subarray with the same degree must hold every copy of one of the most frequent values, so its shortest form starts at the first copy and ends at the last. Record the first index and count while
scanning; whenever a value sets a new highest count, or ties it with a shorter span, update the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — two maps.
''',
tc="n", sc="n",
java=r'''
public class DegreeOfArray {

    public int findShortestSubArray(int[] nums) {
        MyHashMap<Integer, Integer> first = new MyHashMap<>(), count = new MyHashMap<>();
        int degree = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            first.putIfAbsent(nums[i], i);
            int c = count.merge(nums[i], 1, Integer::sum), length = i - first.get(nums[i]) + 1;
            if (c > degree || c == degree && length < best) {
                degree = c;
                best = length;
            }
        }
        return best;
    }
}
''',
test=r'''
class DegreeOfArrayTest {

    private final DegreeOfArray solution = new DegreeOfArray();

    @Test
    void examples() {
        assertEquals(2, solution.findShortestSubArray(new int[]{1, 2, 2, 3, 1}));
        assertEquals(6, solution.findShortestSubArray(new int[]{1, 2, 2, 3, 1, 4, 2}));
        assertEquals(1, solution.findShortestSubArray(new int[]{7}));
        assertEquals(1, solution.findShortestSubArray(new int[]{1, 2, 3}));
    }
}
''',
trace=r'''
function run(a) {
  const f = {}, c = {}; let d = 0, best = 0; A.step('Remember where each value first appears and how often it has been seen.', A.arr('nums', a));
  a.forEach((x, i) => { f[x] ??= i; c[x] = (c[x] || 0) + 1; const l = i - f[x] + 1, w = c[x] > d || (c[x] === d && l < best); if (w) { d = c[x]; best = l; } A.step(`${x} seen ${c[x]} time${c[x] > 1 ? 's' : ''}, spanning ${l}. ${w ? 'New best.' : 'No improvement.'}`, A.arr('nums', a, { range: [f[x], i], hl: { [i]: w ? 'ok' : 'cur' } }), A.map('count', c), A.vars({ degree: d, best })); });
  A.step(`Shortest subarray with degree ${d}: length ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1]', () => run([1, 2, 2, 3, 1]));
A.scenario('One clear winner', '[1,2,2,3,1,4,2]', () => run([1, 2, 2, 3, 1, 4, 2]));
'''),

P(num=761, slug="special-binary-string", title="Special Binary String", diff="Hard", topic="Recursion", cls="SpecialBinaryString",
idea="Read 1 as an opening and 0 as a closing bracket: sort the outer blocks in descending order, after doing the same inside each.",
vname="Recursively sort the blocks",
variants=[dict(
name="Explore all swaps",
idea="Search every string that can be reached by swaps and keep the largest.",
approach=r'''
**State search.** Starting from `s`, swap every pair of neighbouring special substrings, collect new strings in a set and continue from them. The largest string found is the answer.

* Time: **O(C(n) · n⁴)** — `C(n)` reachable strings, which grows like 2^n, with all pairs of neighbouring substrings tried in each.
* Space: **O(C(n) · n)** — the set of strings, also growing like 2^n.
''',
tc="exp", sc="exp",
java=r'''
public class SpecialBinaryString {

    public String makeLargestSpecial(String s) {
        MyHashSet<String> seen = new MyHashSet<>();
        Deque<String> todo = new ArrayDeque<>(List.of(s));
        seen.add(s);
        String best = s;
        while (!todo.isEmpty()) {
            String t = todo.poll();
            if (t.compareTo(best) > 0) best = t;
            for (int i = 0; i < t.length(); i++) {
                for (int j = i + 2; j < t.length(); j += 2) {
                    if (!special(t, i, j)) continue;
                    for (int k = j + 2; k <= t.length(); k += 2) {
                        if (!special(t, j, k)) continue;
                        String next = t.substring(0, i) + t.substring(j, k) + t.substring(i, j) + t.substring(k);
                        if (seen.add(next)) todo.add(next);
                    }
                }
            }
        }
        return best;
    }

    private boolean special(String t, int from, int to) {
        int open = 0;
        for (int i = from; i < to; i++) {
            open += t.charAt(i) == '1' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
}
''',
trace=r'''
function run(s) {
  const sp = t => { let o = 0; for (const c of t) { o += c === '1' ? 1 : -1; if (o < 0) return false; } return o === 0 && t.length > 0; }; const seen = [s], q = [s]; let best = s; A.step('Collect every string that can be reached.', A.chars('s', s));
  while (q.length) { const t = q.shift(); if (t > best) best = t; const nw = []; for (let i = 0; i < t.length; i++) for (let j = i + 2; j < t.length; j++) for (let k = j + 2; k <= t.length; k++) if (sp(t.slice(i, j)) && sp(t.slice(j, k))) { const n = t.slice(0, i) + t.slice(j, k) + t.slice(i, j) + t.slice(k); if (!seen.includes(n)) { seen.push(n); q.push(n); nw.push(n); } } A.step(`From "${t}": ${nw.length ? `new ${nw.join(', ')}` : 'nothing new'}.`, A.chars('current', t), A.arr('seen', seen, { noIdx: true }), A.vars({ best })); }
  A.step(`Largest: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Swap inside a block', '"11011000"', () => run('11011000'));
A.scenario('Three outer blocks', '"10110010"', () => run('10110010'));
''',
)],
spec=r'''
A binary string is **special** if it has as many 0s as 1s and every prefix has at least as many 1s as 0s. In one move you may swap two neighbouring non-empty special substrings. Return the largest string
(alphabetically) you can reach.

**Example**
```
"11011000" → "11100100"
"10"       → "10"
```

**Constraints**
* `1 <= s.length <= 50`, `s` is special
''',
approach=r'''
**Balanced brackets.** Cut the string into blocks that cannot be divided further: each starts with 1 and ends with the 0 that balances it. Improve the inside of each block recursively. Neighbouring blocks can be swapped, so they can be put in any order;
descending order gives the largest string.

* Time: **O(n²)** — up to n/2 nesting levels, each copying and comparing O(n) characters.
* Space: **O(n²)** — substrings held along the recursion.
''',
tc="n2", sc="n",
java=r'''
public class SpecialBinaryString {

    public String makeLargestSpecial(String s) {
        List<String> blocks = new ArrayList<>();
        for (int i = 0, start = 0, open = 0; i < s.length(); i++) {
            open += s.charAt(i) == '1' ? 1 : -1;
            if (open == 0) {
                blocks.add("1" + makeLargestSpecial(s.substring(start + 1, i)) + "0");
                start = i + 1;
            }
        }
        blocks.sort(Comparator.reverseOrder());
        return String.join("", blocks);
    }
}
''',
test=r'''
class SpecialBinaryStringTest {

    private final SpecialBinaryString solution = new SpecialBinaryString();

    @Test
    void examples() {
        assertEquals("11100100", solution.makeLargestSpecial("11011000"));
        assertEquals("10", solution.makeLargestSpecial("10"));
        assertEquals("110010", solution.makeLargestSpecial("101100"));
        assertEquals("1110010010", solution.makeLargestSpecial("1011011000"));
    }
}
''',
trace=r'''
function run(s0) {
  A.step('Read 1 as "(" and 0 as ")". The string is a balanced bracket expression.', A.chars('s', s0), A.text('as brackets', s0.replaceAll('1', '(').replaceAll('0', ')')));
  const f = (s, d) => { if (!s) return ''; const b = []; let o = 0, st = 0; const raw = []; for (let i = 0; i < s.length; i++) { o += s[i] === '1' ? 1 : -1; if (!o) { raw.push(s.slice(st, i + 1)); st = i + 1; } } A.step(`Level ${d}: "${s}" splits into ${raw.length} block${raw.length > 1 ? 's' : ''}.`, A.chars('part', s), A.arr('blocks', raw)); raw.forEach(r => b.push('1' + f(r.slice(1, -1), d + 1) + '0')); b.sort().reverse(); A.step(`Level ${d}: with the insides improved, sort the blocks in descending order.`, A.arr('blocks', b), A.text('joined', b.join(''))); return b.join(''); };
  const r = f(s0, 1); A.step(`Largest string: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Swap inside a block', '"11011000"', () => run('11011000'));
A.scenario('Swap outside and inside', '"1011011000"', () => run('1011011000'));
'''),

P(num=498, slug="diagonal-traverse", title="Diagonal Traverse", diff="Medium", topic="Matrix", cls="DiagonalTraverse",
idea="All cells of a diagonal share r + c; even diagonals go up, odd ones go down.",
vname="Walk diagonal by diagonal",
variants=[dict(
name="Group cells by r + c",
idea="Read the matrix row by row into one list per diagonal, then reverse every second list.",
approach=r'''
**Buckets.** Row by row reading fills each bucket from top to bottom. That is right for the downward diagonals; the even ones are reversed.

* Time: **O(m · n)** — each cell twice.
* Space: **O(m · n)** — the buckets.
''',
tc="n2", sc="n2",
java=r'''
public class DiagonalTraverse {

    public int[] findDiagonalOrder(int[][] mat) {
        List<List<Integer>> diagonals = new ArrayList<>();
        for (int d = 0; d < mat.length + mat[0].length - 1; d++) diagonals.add(new ArrayList<>());
        for (int r = 0; r < mat.length; r++)
            for (int c = 0; c < mat[0].length; c++) diagonals.get(r + c).add(mat[r][c]);
        int[] out = new int[mat.length * mat[0].length];
        int k = 0;
        for (int d = 0; d < diagonals.size(); d++)
            for (int x : d % 2 == 0 ? diagonals.get(d).reversed() : diagonals.get(d)) out[k++] = x;
        return out;
    }
}
''',
trace=r'''
function run(g) {
  const b = Array.from({ length: g.length + g[0].length - 1 }, () => []); const V = () => A.map('diagonal → cells', Object.fromEntries(b.map((x, i) => [i, x.slice()]))); A.step('One bucket per diagonal.', A.grid('mat', g), V());
  g.forEach((row, r) => { row.forEach((x, c) => b[r + c].push(x)); A.step(`Row ${r}: put each cell in bucket row + column.`, A.grid('mat', g, { hl: Object.fromEntries(row.map((_, c) => [`${r},${c}`, 'cur'])) }), V()); });
  b.forEach((x, i) => i % 2 || x.reverse()); A.step('Reverse the even buckets, which are read upwards.', V()); A.step('Join them.', A.arr('Result', b.flat()));
}
A.scenario('Square matrix', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
''',
)],
spec=r'''
Return all elements of an `m x n` matrix in diagonal order: start at the top-left, go up-right along the first diagonal, down-left along the next, and so on.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [1,2,4,7,5,3,6,8,9]
[[1,2],[3,4]]             → [1,2,3,4]
```

**Constraints**
* `1 <= m * n <= 10^4`
''',
approach=r'''
**Compute each diagonal's start.** On diagonal `d = r + c`, going up starts at the lowest possible row `min(d, m - 1)`; going down starts at the highest possible row `max(0, d - n + 1)`. Walk until the border is crossed.

* Time: **O(m · n)** — each cell once.
* Space: **O(1)** — besides the output.
''',
tc="n2", sc="1",
java=r'''
public class DiagonalTraverse {

    public int[] findDiagonalOrder(int[][] mat) {
        int m = mat.length, n = mat[0].length, k = 0;
        int[] out = new int[m * n];
        for (int d = 0; d < m + n - 1; d++) {
            boolean up = d % 2 == 0;
            int r = up ? Math.min(d, m - 1) : Math.max(0, d - n + 1);
            for (int c = d - r; r >= 0 && c >= 0 && r < m && c < n; r += up ? -1 : 1, c = d - r) out[k++] = mat[r][c];
        }
        return out;
    }
}
''',
test=r'''
class DiagonalTraverseTest {

    private final DiagonalTraverse solution = new DiagonalTraverse();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2, 4, 7, 5, 3, 6, 8, 9}, solution.findDiagonalOrder(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
        assertArrayEquals(new int[]{1, 2, 3, 4}, solution.findDiagonalOrder(new int[][]{{1, 2}, {3, 4}}));
        assertArrayEquals(new int[]{1, 2, 3}, solution.findDiagonalOrder(new int[][]{{1, 2, 3}}));
        assertArrayEquals(new int[]{1, 2, 3}, solution.findDiagonalOrder(new int[][]{{1}, {2}, {3}}));
    }
}
''',
trace=r'''
function run(g) {
  const m = g.length, n = g[0].length, out = []; A.step('Cells with the same row + column form a diagonal.', A.grid('mat', g));
  for (let d = 0; d < m + n - 1; d++) { const up = d % 2 === 0, hl = {}, got = []; for (let r = up ? Math.min(d, m - 1) : Math.max(0, d - n + 1); r >= 0 && r < m && d - r >= 0 && d - r < n; r += up ? -1 : 1) { hl[`${r},${d - r}`] = up ? 'cur' : 'alt'; got.push(g[r][d - r]); } out.push(...got); A.step(`Diagonal ${d} goes ${up ? 'up' : 'down'}: ${got.join(', ')}.`, A.grid('mat', g, { hl }), A.arr('output', out)); }
  A.step('Every cell has been read once.', A.arr('Result', out));
}
A.scenario('Square matrix', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Wide matrix', '2 × 4', () => run([[1, 2, 3, 4], [5, 6, 7, 8]]));
'''),

P(num=1642, slug="furthest-building-you-can-reach", title="Furthest Building You Can Reach", diff="Medium", topic="Heap", cls="FurthestBuilding",
idea="Use ladders first; when they run out, turn the smallest ladder climb into bricks.",
vname="Ladders for the largest climbs",
variants=[dict(
name="Binary search on the distance",
idea="For a target building, sort the climbs on the way and check whether bricks cover all but the largest.",
approach=r'''
**Check a target.** Reaching building `x` is possible if the climbs up to it, without the `L` largest, sum to at most `bricks`. If `x` is reachable, so is everything before it, so binary search works.

* Time: **O(n log² n)** — a sort per probe.
* Space: **O(n)** — the climbs.
''',
tc="nlogn", sc="n",
java=r'''
public class FurthestBuilding {

    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        int lo = 0, hi = heights.length - 1;
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            if (reachable(heights, mid, bricks, ladders)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean reachable(int[] h, int target, int bricks, int ladders) {
        int[] climbs = new int[target];
        for (int i = 0; i < target; i++) climbs[i] = Math.max(0, h[i + 1] - h[i]);
        Arrays.sort(climbs);
        long need = 0;
        for (int i = 0; i < target - ladders; i++) need += climbs[i];
        return need <= bricks;
    }
}
''',
trace=r'''
function run(h, b, l) {
  let lo = 0, hi = h.length - 1; A.step('Binary search for the furthest reachable building.', A.arr('heights', h, { range: [lo, hi] }));
  while (lo < hi) { const m = (lo + hi + 1) >> 1, c = h.slice(1, m + 1).map((x, i) => Math.max(0, x - h[i])).sort((x, y) => x - y), need = c.slice(0, Math.max(0, m - l)).reduce((x, y) => x + y, 0), ok = need <= b; A.step(`Building ${m}: without the ${l} largest climb${l === 1 ? '' : 's'}, ${need} bricks are needed, ${b} available: ${ok ? 'reachable' : 'too far'}.`, A.arr('heights', h, { range: [lo, hi], hl: { [m]: ok ? 'ok' : 'bad' } }), A.arr('sorted climbs', c, { hl: Object.fromEntries(c.map((_, i) => [i, i >= m - l ? 'alt' : ''])) })); if (ok) lo = m; else hi = m - 1; }
  A.step(`Furthest building: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Two ladders', 'bricks = 10, ladders = 2', () => run([4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2));
''',
)],
spec=r'''
Going from building `i` to a taller building `i + 1` takes either one ladder or as many bricks as the height difference. Going down or level is free. Return the furthest building index you can reach from building 0.

**Example**
```
heights = [4,2,7,6,9,14,12], bricks = 5, ladders = 1              → 4
heights = [4,12,2,7,3,18,20,3,19], bricks = 10, ladders = 2       → 7
heights = [14,3,19,3], bricks = 17, ladders = 0                   → 3
```

**Constraints**
* `1 <= heights.length <= 10^5`
''',
approach=r'''
**Change your mind later.** A min-heap holds the climbs that currently use ladders. Add every climb; once there are more climbs than ladders, take out the smallest and pay for it with bricks. So the ladders always cover the largest
climbs so far. When the bricks go negative, the walk ends.

* Time: **O(n log L)** — `L` ladders in the heap.
* Space: **O(L)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class FurthestBuilding {

    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        PriorityQueue<Integer> onLadders = new PriorityQueue<>();
        for (int i = 0; i + 1 < heights.length; i++) {
            int climb = heights[i + 1] - heights[i];
            if (climb <= 0) continue;
            onLadders.add(climb);
            if (onLadders.size() > ladders) bricks -= onLadders.poll();
            if (bricks < 0) return i;
        }
        return heights.length - 1;
    }
}
''',
test=r'''
class FurthestBuildingTest {

    private final FurthestBuilding solution = new FurthestBuilding();

    @Test
    void examples() {
        assertEquals(4, solution.furthestBuilding(new int[]{4, 2, 7, 6, 9, 14, 12}, 5, 1));
        assertEquals(7, solution.furthestBuilding(new int[]{4, 12, 2, 7, 3, 18, 20, 3, 19}, 10, 2));
        assertEquals(3, solution.furthestBuilding(new int[]{14, 3, 19, 3}, 17, 0));
        assertEquals(0, solution.furthestBuilding(new int[]{5}, 0, 0));
    }
}
''',
trace=r'''
function run(h, b, l) {
  const H = []; A.step(`${b} bricks and ${l} ladder${l === 1 ? '' : 's'}.`, A.arr('heights', h));
  for (let i = 0; i + 1 < h.length; i++) { const c = h[i + 1] - h[i]; const V = cl => [A.arr('heights', h, { hl: { [i]: 'sel', [i + 1]: cl } }), A.arr('climbs on ladders', H, { noIdx: true }), A.vars({ bricks: b })]; if (c <= 0) { A.step(`${h[i]} → ${h[i + 1]} is free.`, V('ok')); continue; } H.push(c); H.sort((x, y) => x - y); let say = 'use a ladder'; if (H.length > l) { const s = H.shift(); b -= s; say = `out of ladders, so the smallest climb, ${s}, is paid with bricks`; } if (b < 0) { A.step(`Climb ${c}: ${say}, but there are not enough.`, V('bad')); A.step(`Furthest building: ${i}.`, A.text('Result', i, 'ok')); return; } A.step(`Climb ${c}: ${say}.`, V('cur')); }
  A.step('The last building is reached.', A.text('Result', h.length - 1, 'ok'));
}
A.scenario('One ladder', 'bricks = 5, ladders = 1', () => run([4, 2, 7, 6, 9, 14, 12], 5, 1));
A.scenario('Two ladders', 'bricks = 10, ladders = 2', () => run([4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2));
'''),

P(num=1344, slug="angle-between-hands-of-a-clock", title="Angle Between Hands of a Clock", diff="Medium", topic="Math", cls="ClockAngle",
idea="Compute both angles from 12 o'clock and take the smaller way around.",
vname="Position of each hand",
variants=[dict(
name="Move the clock minute by minute",
idea="Start both hands at 12 and turn them until the time is reached.",
approach=r'''
**Simulation in half degrees.** Per minute, the minute hand moves 12 half degrees and the hour hand 1 half degree; a full turn has 720. Using whole numbers avoids rounding. After `60 · hour + minutes` steps, compare both positions.

* Time: **O(1)** — at most 779 steps.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ClockAngle {

    public double angleClock(int hour, int minutes) {
        int minuteHand = 0, hourHand = 0; // in half degrees
        for (int i = 0; i < 60 * hour + minutes; i++) {
            minuteHand = (minuteHand + 12) % 720;
            hourHand = (hourHand + 1) % 720;
        }
        int diff = Math.abs(hourHand - minuteHand);
        return Math.min(diff, 720 - diff) / 2.0;
    }
}
''',
trace=r'''
function run(h, m) {
  const P = (d, r) => ({ x: 150 + r * Math.sin(d * Math.PI / 180), y: 130 - r * Math.cos(d * Math.PI / 180) }), V = t => A.graph('clock', [{ id: 'c', label: '·', x: 150, y: 130 }, { id: 'M', ...P(t * 6 % 360, 95) }, { id: 'H', ...P(t / 2 % 360, 55) }], [['c', 'M'], ['c', 'H']], { hl: { M: 'cur', H: 'alt' } }), W = t => A.vars({ minutes: t, 'minute hand': t * 12 % 720, 'hour hand': t % 720 }); A.step('Both hands begin at 12. Positions are counted in half degrees.', V(0), W(0)); for (let k = 1; k <= h; k++) A.step(`After ${k} hour${k > 1 ? 's' : ''}: the minute hand is back at 12.`, V(60 * k), W(60 * k)); const T = 60 * h + m; for (let q = 15; q < m; q += 15) A.step(`${q} minutes later.`, V(60 * h + q), W(60 * h + q)); A.step(`The time ${h}:${String(m).padStart(2, '0')} is reached.`, V(T), W(T)); const d = Math.abs(T % 720 - T * 12 % 720), r = Math.min(d, 720 - d); A.step(`${d} or ${720 - d} half degrees: the smaller one is ${r}.`, A.vars({ difference: d, 'other way': 720 - d })); A.step(`${r / 2} degrees.`, A.text('Result', r / 2, 'ok'));
}
A.scenario('Quarter past three', '3:15', () => run(3, 15));
A.scenario('Half past twelve', '12:30', () => run(12, 30));
''',
)],
spec=r'''
Given `hour` (1–12) and `minutes` (0–59), return the smaller angle in degrees between the hour and minute hands.

**Example**
```
hour = 12, minutes = 30 → 165
hour = 3,  minutes = 30 → 75
hour = 3,  minutes = 15 → 7.5
```

**Constraints**
* answers within `10^-5` are accepted
''',
approach=r'''
**Degrees per minute.** The minute hand moves 6° per minute. The hour hand moves 30° per hour plus 0.5° per minute. The difference `d` and `360 - d` are the two angles between the hands; return the smaller one.

* Time: **O(1)** — a few operations.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ClockAngle {

    public double angleClock(int hour, int minutes) {
        double minuteHand = minutes * 6, hourHand = hour % 12 * 30 + minutes * 0.5;
        double diff = Math.abs(hourHand - minuteHand);
        return Math.min(diff, 360 - diff);
    }
}
''',
test=r'''
class ClockAngleTest {

    private final ClockAngle solution = new ClockAngle();

    @Test
    void examples() {
        assertEquals(165.0, solution.angleClock(12, 30), 1e-5);
        assertEquals(75.0, solution.angleClock(3, 30), 1e-5);
        assertEquals(7.5, solution.angleClock(3, 15), 1e-5);
        assertEquals(0.0, solution.angleClock(12, 0), 1e-5);
        assertEquals(76.5, solution.angleClock(1, 57), 1e-5);
    }
}
''',
trace=r'''
function run(h, m) {
  const P = (d, r) => ({ x: 150 + r * Math.sin(d * Math.PI / 180), y: 130 - r * Math.cos(d * Math.PI / 180) }), hh = h % 12 * 30 + m / 2, mm = m * 6; const nodes = [{ id: 'c', label: '·', x: 150, y: 130 }], E = [];
  A.step(`The time is ${h}:${String(m).padStart(2, '0')}. Measure both hands from 12 o'clock.`, A.graph('clock', nodes.concat({ id: '12', x: 150, y: 20 }), []));
  nodes.push({ id: 'M', ...P(mm, 95) }); E.push(['c', 'M']); A.step(`Minute hand: ${m} × 6 = ${mm} degrees.`, A.graph('clock', nodes, E, { hl: { M: 'cur' } }), A.vars({ 'minute hand': mm }));
  nodes.push({ id: 'H', ...P(hh, 58) }); E.push(['c', 'H']); A.step(`Hour hand: ${h % 12} × 30 + ${m} × 0.5 = ${hh} degrees.`, A.graph('clock', nodes, E, { hl: { H: 'alt' } }), A.vars({ 'minute hand': mm, 'hour hand': hh }));
  const d = Math.abs(hh - mm); A.step(`The difference is ${d}; the other way around is ${360 - d}.`, A.graph('clock', nodes, E, { hl: { H: 'alt', M: 'cur' } }), A.vars({ difference: d, 'other way': 360 - d })); A.step(`The smaller angle is ${Math.min(d, 360 - d)} degrees.`, A.text('Result', Math.min(d, 360 - d), 'ok'));
}
A.scenario('Half past twelve', '12:30', () => run(12, 30));
A.scenario('Not zero at quarter past three', '3:15', () => run(3, 15));
A.scenario('The other way is shorter', '11:05', () => run(11, 5));
'''),

P(num=407, slug="trapping-rain-water-ii", title="Trapping Rain Water II", diff="Hard", topic="Heap", cls="TrappingRainWaterII",
idea="Water can only escape over the border, so close in from the outside, always from the lowest wall.",
vname="Flood from the lowest border",
variants=[dict(
name="Lower the level until stable",
idea="Fill everything to the top, then let water run off until nothing changes.",
approach=r'''
**Relaxation.** Start inner cells at an unlimited level and border cells at their height. A cell's level is `max(height, lowest neighbouring level)`. Repeat sweeps until no level drops.

* Time: **O((m · n)²)** — up to m · n sweeps in the worst case.
* Space: **O(m · n)** — the levels.
''',
tc="exp", sc="n2",
java=r'''
public class TrappingRainWaterII {

    public int trapRainWater(int[][] heightMap) {
        int m = heightMap.length, n = heightMap[0].length, water = 0;
        int[][] level = new int[m][n];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                level[r][c] = r == 0 || c == 0 || r == m - 1 || c == n - 1 ? heightMap[r][c] : Integer.MAX_VALUE;
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int r = 1; r < m - 1; r++) {
                for (int c = 1; c < n - 1; c++) {
                    int low = Math.min(Math.min(level[r - 1][c], level[r + 1][c]), Math.min(level[r][c - 1], level[r][c + 1]));
                    int next = Math.max(heightMap[r][c], low);
                    if (next < level[r][c]) {
                        level[r][c] = next;
                        changed = true;
                    }
                }
            }
        }
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) water += level[r][c] - heightMap[r][c];
        return water;
    }
}
''',
trace=r'''
function run(g) {
  const m = g.length, n = g[0].length, L = g.map((r, i) => r.map((x, j) => (i && j && i < m - 1 && j < n - 1 ? Infinity : x))), V = hl => A.grid('water level', L.map(r => r.map(x => x === Infinity ? '∞' : x)), { hl }); A.step('Heights of the ground.', A.grid('height', g)); A.step('Fill the inside without limit. Only border levels are fixed.', V({}));
  for (let s = 1, ch = true; ch; s++) { ch = false; const hl = {}; for (let r = 1; r < m - 1; r++) for (let c = 1; c < n - 1; c++) { const x = Math.max(g[r][c], Math.min(L[r - 1][c], L[r + 1][c], L[r][c - 1], L[r][c + 1])); if (x < L[r][c]) { L[r][c] = x; ch = true; hl[`${r},${c}`] = 'cur'; } } A.step(ch ? `Sweep ${s}: the marked levels drop to their lowest outlet.` : `Sweep ${s}: nothing changes, so the water is still.`, A.grid('height', g), V(hl)); }
  const w = L.flat().reduce((a, x, i) => a + x - g.flat()[i], 0); A.step(`Trapped water: ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Two small pools', '3 × 6', () => run([[1, 4, 3, 1, 3, 2], [3, 2, 1, 3, 2, 4], [2, 3, 3, 2, 3, 1]]));
''',
)],
spec=r'''
`heightMap[r][c]` is the height of a cell in a grid. Return how much water it can hold after rain.

**Example**
```
[[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]                        → 4
[[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]      → 10
```

**Constraints**
* `1 <= m, n <= 200`
''',
approach=r'''
**Shrinking wall.** Put all border cells into a min-heap. Take the lowest wall `h`; everything outside it is at least as high. For each unvisited neighbour, water rises to `h`, so it holds `max(0, h - height)`.
The neighbour joins the wall with level `max(h, height)`.

* Time: **O(m · n · log(m · n))** — each cell enters the heap once.
* Space: **O(m · n)** — heap and visited marks.
''',
tc="nlogn", sc="n2",
java=r'''
public class TrappingRainWaterII {

    public int trapRainWater(int[][] heightMap) {
        int m = heightMap.length, n = heightMap[0].length, water = 0;
        boolean[][] seen = new boolean[m][n];
        PriorityQueue<int[]> wall = new PriorityQueue<>(Comparator.comparingInt(a -> a[2]));
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (r > 0 && c > 0 && r < m - 1 && c < n - 1) continue;
                seen[r][c] = true;
                wall.add(new int[]{r, c, heightMap[r][c]});
            }
        }
        int[] d = {0, 1, 0, -1, 0};
        while (!wall.isEmpty()) {
            int[] w = wall.poll();
            for (int i = 0; i < 4; i++) {
                int r = w[0] + d[i], c = w[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                water += Math.max(0, w[2] - heightMap[r][c]);
                wall.add(new int[]{r, c, Math.max(w[2], heightMap[r][c])});
            }
        }
        return water;
    }
}
''',
test=r'''
class TrappingRainWaterIITest {

    private final TrappingRainWaterII solution = new TrappingRainWaterII();

    @Test
    void examples() {
        assertEquals(4, solution.trapRainWater(new int[][]{{1, 4, 3, 1, 3, 2}, {3, 2, 1, 3, 2, 4}, {2, 3, 3, 2, 3, 1}}));
        assertEquals(10, solution.trapRainWater(new int[][]{{3, 3, 3, 3, 3}, {3, 2, 2, 2, 3}, {3, 2, 1, 2, 3}, {3, 2, 2, 2, 3}, {3, 3, 3, 3, 3}}));
        assertEquals(0, solution.trapRainWater(new int[][]{{1, 2}, {3, 4}}));
        assertEquals(14, solution.trapRainWater(new int[][]{{12, 13, 1, 12}, {13, 4, 13, 12}, {13, 8, 10, 12}, {12, 13, 12, 12}, {13, 13, 13, 13}}));
    }
}
''',
trace=r'''
function run(g) {
  const m = g.length, n = g[0].length, lev = g.map((r, i) => r.map((x, j) => (i && j && i < m - 1 && j < n - 1 ? '' : x))); let W = [], w = 0; g.forEach((r, i) => r.forEach((x, j) => { if (lev[i][j] !== '') W.push([i, j, x]); }));
  A.step('The border cells form the first wall.', A.grid('height', g, { hl: Object.fromEntries(W.map(q => [`${q[0]},${q[1]}`, 'sel'])) }), A.vars({ water: 0 }));
  while (W.length) { W.sort((a, b) => a[2] - b[2]); const [i, j, h] = W.shift(), hl = { [`${i},${j}`]: 'cur' }, say = []; for (const [a, b] of [[i, j + 1], [i + 1, j], [i, j - 1], [i - 1, j]]) if (lev[a]?.[b] === '') { const q = Math.max(0, h - g[a][b]); w += q; lev[a][b] = Math.max(h, g[a][b]); W.push([a, b, lev[a][b]]); hl[`${a},${b}`] = q ? 'ok' : 'alt'; say.push(`${g[a][b]} ${q ? `holds ${q}` : 'stays dry'}`); } if (say.length) A.step(`Lowest wall that still touches something: ${h}. Inside neighbour${say.length > 1 ? 's' : ''}: ${say.join(', ')}.`, A.grid('height', g, { hl }), A.grid('water level', lev), A.vars({ water: w })); }
  A.step(`Trapped water: ${w}.`, A.grid('water level', lev), A.text('Result', w, 'ok'));
}
A.scenario('Two small pools', '3 × 6', () => run([[1, 4, 3, 1, 3, 2], [3, 2, 1, 3, 2, 4], [2, 3, 3, 2, 3, 1]]));
A.scenario('One bowl', '5 × 5', () => run([[3, 3, 3, 3, 3], [3, 2, 2, 2, 3], [3, 2, 1, 2, 3], [3, 2, 2, 2, 3], [3, 3, 3, 3, 3]]));
'''),

P(num=475, slug="heaters", title="Heaters", diff="Medium", topic="Two Pointers", cls="Heaters",
idea="Each house needs its nearest heater; in sorted order that heater only moves to the right.",
vname="Sort and move together",
variants=[dict(
name="Check every heater for every house",
idea="Compute the distance to all heaters and keep the smallest.",
approach=r'''
**Direct definition.** The answer is the maximum over houses of the minimum over heaters of the distance.

* Time: **O(m · n)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class Heaters {

    public int findRadius(int[] houses, int[] heaters) {
        int radius = 0;
        for (int h : houses) {
            int nearest = Integer.MAX_VALUE;
            for (int x : heaters) nearest = Math.min(nearest, Math.abs(x - h));
            radius = Math.max(radius, nearest);
        }
        return radius;
    }
}
''',
trace=r'''
function run(a, b) {
  let R = 0; A.step('Measure from every house to every heater.', A.arr('houses', a), A.arr('heaters', b));
  a.forEach((h, i) => { const d = b.map(x => Math.abs(x - h)), m = Math.min(...d); R = Math.max(R, m); A.step(`House ${h}: distances ${d.join(', ')}; nearest ${m}.`, A.arr('houses', a, { hl: { [i]: 'cur' } }), A.arr('distances', d, { hl: { [d.indexOf(m)]: 'ok' } }), A.vars({ radius: R })); });
  A.step(`Radius: ${R}.`, A.text('Result', R, 'ok'));
}
A.scenario('Uneven spacing', 'houses 1, 5, 9, 12', () => run([1, 5, 9, 12], [2, 10]));
''',
), dict(
name="Binary search per house",
idea="Sort only the heaters and look up the neighbours of each house.",
approach=r'''
**Closest neighbours.** `Arrays.binarySearch` gives the position where the house would be inserted among the sorted heaters. Only the heaters just before and after it matter.

* Time: **O((m + n) log n)** — sorting the heaters and one search per house.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class Heaters {

    public int findRadius(int[] houses, int[] heaters) {
        Arrays.sort(heaters);
        int radius = 0;
        for (int h : houses) {
            int i = Arrays.binarySearch(heaters, h);
            if (i >= 0) continue;
            i = -i - 1;
            int left = i > 0 ? h - heaters[i - 1] : Integer.MAX_VALUE;
            int right = i < heaters.length ? heaters[i] - h : Integer.MAX_VALUE;
            radius = Math.max(radius, Math.min(left, right));
        }
        return radius;
    }
}
''',
trace=r'''
function run(a, b) {
  b.sort((x, y) => x - y); let R = 0; A.step('Sort the heaters.', A.arr('houses', a), A.arr('heaters', b));
  a.forEach((h, i) => { let k = b.findIndex(x => x >= h); if (k < 0) k = b.length; const l = k ? h - b[k - 1] : Infinity, r = k < b.length ? b[k] - h : Infinity, m = Math.min(l, r); R = Math.max(R, m); A.step(`House ${h}: ${l < Infinity ? `left heater ${l} away` : 'no heater on the left'}, ${r < Infinity ? `right one ${r} away` : 'none on the right'}. Take ${m}.`, A.arr('houses', a, { hl: { [i]: 'cur' } }), A.arr('heaters', b, { hl: { ...(k ? { [k - 1]: 'sel' } : {}), ...(k < b.length ? { [k]: 'sel' } : {}) } }), A.vars({ radius: R })); });
  A.step(`Radius: ${R}.`, A.text('Result', R, 'ok'));
}
A.scenario('Uneven spacing', 'houses 1, 5, 9, 12', () => run([1, 5, 9, 12], [2, 10]));
''',
)],
spec=r'''
All heaters share one warming radius. Given the positions of `houses` and `heaters` on a line, return the smallest radius that warms every house.

**Example**
```
houses = [1,2,3],   heaters = [2]    → 1
houses = [1,2,3,4], heaters = [1,4]  → 1
houses = [1,5],     heaters = [2]    → 3
```

**Constraints**
* up to `3 * 10^4` houses and heaters
''',
approach=r'''
**Nearest heater per house.** Sort both arrays. For each house, move to the next heater while it is at least as close as the current one. The largest of the smallest distances is the radius.

* Time: **O(m log m + n log n)** — sorting; the walk is linear.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class Heaters {

    public int findRadius(int[] houses, int[] heaters) {
        Arrays.sort(houses);
        Arrays.sort(heaters);
        int radius = 0, j = 0;
        for (int h : houses) {
            while (j + 1 < heaters.length && Math.abs(heaters[j + 1] - h) <= Math.abs(heaters[j] - h)) j++;
            radius = Math.max(radius, Math.abs(heaters[j] - h));
        }
        return radius;
    }
}
''',
test=r'''
class HeatersTest {

    private final Heaters solution = new Heaters();

    @Test
    void examples() {
        assertEquals(1, solution.findRadius(new int[]{1, 2, 3}, new int[]{2}));
        assertEquals(1, solution.findRadius(new int[]{1, 2, 3, 4}, new int[]{1, 4}));
        assertEquals(3, solution.findRadius(new int[]{1, 5}, new int[]{2}));
        assertEquals(0, solution.findRadius(new int[]{1, 2, 3}, new int[]{3, 2, 1}));
        assertEquals(9, solution.findRadius(new int[]{1, 10}, new int[]{10}));
    }
}
''',
trace=r'''
function run(a, b) {
  a.sort((x, y) => x - y); b.sort((x, y) => x - y); let j = 0, R = 0; A.step('Sort houses and heaters.', A.arr('houses', a), A.arr('heaters', b));
  a.forEach((h, i) => { let mv = 0; while (j + 1 < b.length && Math.abs(b[j + 1] - h) <= Math.abs(b[j] - h)) { j++; mv++; } const d = Math.abs(b[j] - h); R = Math.max(R, d); A.step(`House ${h}: ${mv ? 'a later heater is closer. ' : ''}Nearest heater ${b[j]}, distance ${d}.`, A.arr('houses', a, { hl: { [i]: 'cur' } }), A.arr('heaters', b, { hl: { [j]: 'ok' } }), A.vars({ radius: R })); });
  A.step(`Radius ${R} warms every house.`, A.text('Result', R, 'ok'));
}
A.scenario('Two heaters', 'houses 1–4', () => run([1, 2, 3, 4], [1, 4]));
A.scenario('Uneven spacing', 'houses 1, 5, 9, 12', () => run([1, 5, 9, 12], [2, 10]));
'''),

P(num=636, slug="exclusive-time-of-functions", title="Exclusive Time of Functions", diff="Medium", topic="Stack", cls="ExclusiveTime",
idea="Between two log lines exactly one function runs: the one on top of the stack.",
vname="Stack with the time of the last event",
variants=[dict(
name="Subtract the time of the children",
idea="Give every call its full duration, and take that duration away from its caller.",
approach=r'''
**Full time minus inner calls.** Push `(id, start)`. At an end, the call lasted `t - start + 1`. Add this to its function and subtract it from the function now on top, which was only waiting.

* Time: **O(m)** — `m` log lines.
* Space: **O(m)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class ExclusiveTime {

    public int[] exclusiveTime(int n, List<String> logs) {
        int[] time = new int[n];
        Deque<int[]> calls = new ArrayDeque<>();
        for (String line : logs) {
            String[] p = line.split(":");
            int id = Integer.parseInt(p[0]), t = Integer.parseInt(p[2]);
            if (p[1].equals("start")) calls.push(new int[]{id, t});
            else {
                int duration = t - calls.pop()[1] + 1;
                time[id] += duration;
                if (!calls.isEmpty()) time[calls.peek()[0]] -= duration;
            }
        }
        return time;
    }
}
''',
trace=r'''
function run(n, L) {
  const T = new Array(n).fill(0), st = []; A.step('Remember the start time of each open call.', A.arr('logs', L));
  L.forEach((s, i) => { const [a, k, b] = s.split(':'), t = +b; let say; if (k === 'start') { st.push([a, t]); say = `Function ${a} starts at ${t}.`; } else { const d = t - st.pop()[1] + 1; T[a] += d; say = `Function ${a} lasted ${d}.`; if (st.length) { T[st.at(-1)[0]] -= d; say += ` Its caller, function ${st.at(-1)[0]}, was waiting: subtract ${d}.`; } } A.step(say, A.arr('logs', L, { hl: { [i]: 'cur' } }), A.stack('open calls', st.map(x => `${x[0]} from ${x[1]}`)), A.arr('time', T)); });
  A.step(`Exclusive times: [${T}].`, A.arr('Result', T));
}
A.scenario('One nested call', 'two functions', () => run(2, ['0:start:0', '1:start:2', '1:end:5', '0:end:6']));
''',
)],
spec=r'''
A single-threaded CPU runs `n` functions. A log line `"id:start:t"` means function `id` starts at the beginning of time `t`; `"id:end:t"` means it ends at the end of time `t`. Calls may nest and recurse. Return the exclusive time of each function,
without the calls it makes.

**Example**
```
n = 2, ["0:start:0","1:start:2","1:end:5","0:end:6"] → [3,4]
n = 1, ["0:start:0","0:start:2","0:end:5","0:start:6","0:end:6","0:end:7"] → [8]
```

**Constraints**
* `1 <= n <= 100`, `2 <= logs.length <= 500`
''',
approach=r'''
**Charge each gap to the top.** Keep the time from which the running function has not been charged yet. At a start, charge the function on top up to `t`, then push the new one. At an end, charge the top up to and
including `t`, pop it, and continue from `t + 1`.

* Time: **O(m)** — `m` log lines.
* Space: **O(m)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class ExclusiveTime {

    public int[] exclusiveTime(int n, List<String> logs) {
        int[] time = new int[n];
        Deque<Integer> stack = new ArrayDeque<>();
        int from = 0;
        for (String line : logs) {
            String[] p = line.split(":");
            int id = Integer.parseInt(p[0]), t = Integer.parseInt(p[2]);
            if (p[1].equals("start")) {
                if (!stack.isEmpty()) time[stack.peek()] += t - from;
                stack.push(id);
                from = t;
            } else {
                time[stack.pop()] += t - from + 1;
                from = t + 1;
            }
        }
        return time;
    }
}
''',
test=r'''
class ExclusiveTimeTest {

    private final ExclusiveTime solution = new ExclusiveTime();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 4}, solution.exclusiveTime(2, List.of("0:start:0", "1:start:2", "1:end:5", "0:end:6")));
        assertArrayEquals(new int[]{8}, solution.exclusiveTime(1, List.of("0:start:0", "0:start:2", "0:end:5", "0:start:6", "0:end:6", "0:end:7")));
        assertArrayEquals(new int[]{7, 1}, solution.exclusiveTime(2, List.of("0:start:0", "0:start:2", "0:end:5", "1:start:6", "1:end:6", "0:end:7")));
    }
}
''',
trace=r'''
function run(n, L) {
  const T = new Array(n).fill(0), st = []; let f = 0; A.step('The function on top of the stack is running.', A.arr('logs', L), A.arr('exclusive time', T));
  L.forEach((s, i) => { const [a, k, b] = s.split(':'), id = +a, t = +b; let say; if (k === 'start') { if (st.length) { T[st.at(-1)] += t - f; say = `Function ${st.at(-1)} ran for ${t - f} and is paused. Function ${id} starts.`; } else say = `Function ${id} starts.`; st.push(id); f = t; } else { const x = st.pop(); T[x] += t - f + 1; say = `Function ${x} ran from ${f} to ${t}, that is ${t - f + 1}, and ends.`; f = t + 1; } A.step(say, A.arr('logs', L, { hl: { [i]: 'cur' } }), A.stack('call stack', st), A.arr('exclusive time', T, { hl: { [id]: 'ok' } })); });
  A.step(`Exclusive times: [${T}].`, A.arr('Result', T));
}
A.scenario('One nested call', 'two functions', () => run(2, ['0:start:0', '1:start:2', '1:end:5', '0:end:6']));
A.scenario('Recursion', 'one function', () => run(1, ['0:start:0', '0:start:2', '0:end:5', '0:start:6', '0:end:6', '0:end:7']));
'''),

P(num=2062, slug="count-vowel-substrings-of-a-string", title="Count Vowel Substrings of a String", diff="Easy", topic="Sliding Window", cls="CountVowelSubstrings",
idea="A vowel stretch ending here is complete for every start up to the oldest of the five last positions.",
vname="Last position of each vowel",
variants=[dict(
name="Extend from every start",
idea="From each start, move right while the letters are vowels and count once all five are present.",
approach=r'''
**Brute force.** A five-bit mask records the vowels seen since the start. Every end with a full mask counts.

* Time: **O(n²)** — every start and end.
* Space: **O(1)** — the mask.
''',
tc="n2", sc="1",
java=r'''
public class CountVowelSubstrings {

    public int countVowelSubstrings(String word) {
        int total = 0;
        for (int i = 0; i < word.length(); i++) {
            int mask = 0;
            for (int j = i; j < word.length(); j++) {
                int v = "aeiou".indexOf(word.charAt(j));
                if (v < 0) break;
                mask |= 1 << v;
                if (mask == 31) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(w) {
  let t = 0; A.step('Extend every start while there are only vowels.', A.chars('word', w));
  for (let i = 0; i < w.length; i++) { const s = new Set(); let j = i, n = 0; for (; j < w.length && 'aeiou'.includes(w[j]); j++) { s.add(w[j]); if (s.size === 5) n++; } t += n; A.step(j === i ? `'${w[i]}' is not a vowel.` : `From ${i}: vowels ${[...s].join(', ')}; ${n} complete substring${n === 1 ? '' : 's'}.`, A.chars('word', w, j > i ? { range: [i, j - 1], hl: { [i]: n ? 'ok' : 'cur' } } : { hl: { [i]: 'bad' } }), A.vars({ total: t })); }
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Consonants at the ends', '"cuaieuouac"', () => run('cuaieuouac'));
''',
)],
spec=r'''
Count the substrings of `word` that consist only of vowels and contain all five vowels.

**Example**
```
"aeiouu"        → 2
"unicornarihan" → 0
"cuaieuouac"    → 7
```

**Constraints**
* `1 <= word.length <= 100`
''',
approach=r'''
**The oldest last position.** Remember where the current run of vowels began and the last index of each vowel. For the end `i`, a start `s` works if it is inside the run and not after the smallest of the five last positions. That gives
`oldest - runStart + 1` substrings, if positive.

* Time: **O(n)** — five lookups per character.
* Space: **O(1)** — five positions.
''',
tc="n", sc="1",
java=r'''
public class CountVowelSubstrings {

    public int countVowelSubstrings(String word) {
        int[] last = new int[5];
        Arrays.fill(last, -1);
        int runStart = 0, total = 0;
        for (int i = 0; i < word.length(); i++) {
            int v = "aeiou".indexOf(word.charAt(i));
            if (v < 0) {
                runStart = i + 1;
                continue;
            }
            last[v] = i;
            int oldest = i;
            for (int p : last) oldest = Math.min(oldest, p);
            total += Math.max(0, oldest - runStart + 1);
        }
        return total;
    }
}
''',
test=r'''
class CountVowelSubstringsTest {

    private final CountVowelSubstrings solution = new CountVowelSubstrings();

    @Test
    void examples() {
        assertEquals(2, solution.countVowelSubstrings("aeiouu"));
        assertEquals(0, solution.countVowelSubstrings("unicornarihan"));
        assertEquals(7, solution.countVowelSubstrings("cuaieuouac"));
        assertEquals(0, solution.countVowelSubstrings("aeio"));
    }
}
''',
trace=r'''
function run(w) {
  const L = { a: -1, e: -1, i: -1, o: -1, u: -1 }; let s = 0, t = 0; A.step('Track the last index of every vowel.', A.chars('word', w), A.map('last', L));
  [...w].forEach((c, i) => { if (!(c in L)) { s = i + 1; A.step(`'${c}' is a consonant: a new run can start at ${i + 1}.`, A.chars('word', w, { hl: { [i]: 'bad' } }), A.map('last', L), A.vars({ 'run start': s, total: t })); return; } L[c] = i; const o = Math.min(...Object.values(L)), n = Math.max(0, o - s + 1); t += n; A.step(n ? `'${c}': the oldest last position is ${o}, so ${n} start${n > 1 ? 's' : ''} from ${s} to ${o} work.` : `'${c}': not all five vowels are in this run yet.`, A.chars('word', w, { range: [s, i], hl: { [i]: n ? 'ok' : 'cur' } }), A.map('last', L), A.vars({ 'run start': s, total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One extra u', '"aeiouu"', () => run('aeiouu'));
A.scenario('Consonants at the ends', '"cuaieuouac"', () => run('cuaieuouac'));
'''),

P(num=2434, slug="using-a-robot-to-print-the-lexicographically-smallest-string", title="Using a Robot to Print the Lexicographically Smallest String", diff="Medium", topic="Stack", cls="RobotWithString",
idea="Print the top of the robot's string as soon as nothing smaller is still to come.",
vname="Stack and smallest letter ahead",
variants=[dict(
name="Rescan the rest every time",
idea="Same greedy choice, but look through the remaining string to find its smallest letter.",
approach=r'''
**Plain greedy.** After each push, scan the rest of `s` for its minimum and pop while the top is not larger.

* Time: **O(n²)** — one scan per character.
* Space: **O(n)** — the stack.
''',
tc="n2", sc="n",
java=r'''
public class RobotWithString {

    public String robotWithString(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        StringBuilder paper = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            stack.push(s.charAt(i));
            char min = '{'; // just after 'z'
            for (int j = i + 1; j < s.length(); j++) min = (char) Math.min(min, s.charAt(j));
            while (!stack.isEmpty() && stack.peek() <= min) paper.append(stack.pop());
        }
        return paper.toString();
    }
}
''',
trace=r'''
function run(s) {
  const st = []; let p = ''; A.step('After every letter, scan everything that is left.', A.chars('s', s));
  [...s].forEach((c, i) => { st.push(c); let m = -1; for (let j = i + 1; j < s.length; j++) if (m < 0 || s[j] < s[m]) m = j; let w = ''; while (st.length && (m < 0 || st.at(-1) <= s[m])) w += st.pop(); p += w; A.step(`Take '${c}'. ${m < 0 ? 'Nothing is left' : `Scan finds '${s[m]}'`}, so ${w ? `write "${w}"` : 'wait'}.`, A.chars('s', s, { ...(i + 1 < s.length ? { range: [i + 1, s.length - 1] } : {}), hl: { [i]: 'cur', ...(m >= 0 ? { [m]: 'alt' } : {}) } }), A.stack('robot', st), A.text('paper', p)); });
  A.step(`Written: "${p}".`, A.text('Result', p, 'ok'));
}
A.scenario('Print in between', '"bacdb"', () => run('bacdb'));
''',
)],
spec=r'''
A robot holds an empty string `t`. It can take the first character of `s` and append it to `t`, or take the last character of `t` and write it on paper. Continue until both are empty. Return the smallest string (alphabetically) that can be written.

**Example**
```
"zza"  → "azz"
"bac"  → "abc"
"bdda" → "addb"
```

**Constraints**
* `1 <= s.length <= 10^5`
''',
approach=r'''
**Look ahead.** `t` is a stack. Push the next character. Then, while the top is not larger than the smallest character still in `s`, writing it now is the best choice. Counts of the remaining letters give that
smallest character; it only moves up the alphabet.

* Time: **O(n + 26)** — each character is pushed and popped once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class RobotWithString {

    public String robotWithString(String s) {
        int[] left = new int[27];
        for (char c : s.toCharArray()) left[c - 'a']++;
        left[26] = 1;
        StringBuilder stack = new StringBuilder(), paper = new StringBuilder();
        int min = 0;
        for (char c : s.toCharArray()) {
            stack.append(c);
            left[c - 'a']--;
            while (left[min] == 0) min++;
            while (!stack.isEmpty() && stack.charAt(stack.length() - 1) - 'a' <= min) {
                paper.append(stack.charAt(stack.length() - 1));
                stack.setLength(stack.length() - 1);
            }
        }
        return paper.toString();
    }
}
''',
test=r'''
class RobotWithStringTest {

    private final RobotWithString solution = new RobotWithString();

    @Test
    void examples() {
        assertEquals("azz", solution.robotWithString("zza"));
        assertEquals("abc", solution.robotWithString("bac"));
        assertEquals("addb", solution.robotWithString("bdda"));
        assertEquals("a", solution.robotWithString("a"));
    }
}
''',
trace=r'''
function run(s) {
  const st = []; let p = ''; A.step('Push letters. Write the top when nothing smaller is still ahead.', A.chars('s', s), A.stack('robot', st));
  [...s].forEach((c, i) => { st.push(c); const r = [...s.slice(i + 1)].sort()[0]; A.step(`Take '${c}'. Smallest letter ahead: ${r ? `'${r}'` : 'none'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('robot', st), A.text('paper', p)); let w = ''; while (st.length && (!r || st.at(-1) <= r)) w += st.pop(); if (w) { p += w; A.step(`Write "${w}"${r ? ': nothing smaller will come' : ': nothing is left to wait for'}.`, A.chars('s', s, { hl: { [i]: 'sel' } }), A.stack('robot', st), A.text('paper', p)); } });
  A.step(`Written: "${p}".`, A.text('Result', p, 'ok'));
}
A.scenario('Wait for the a', '"bdda"', () => run('bdda'));
A.scenario('Print in between', '"bacdb"', () => run('bacdb'));
'''),

P(num=796, slug="rotate-string", title="Rotate String", diff="Easy", topic="String Matching", cls="RotateString",
idea="Every rotation of s is a substring of s + s.",
vname="KMP in the doubled string",
variants=[dict(
name="Try every shift",
idea="Compare goal with s starting at every possible offset.",
approach=r'''
**Compare with an offset.** For each shift `k`, check that `s[(k + i) % n] == goal[i]` for all `i`.

* Time: **O(n²)** — `n` shifts, up to `n` comparisons each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class RotateString {

    public boolean rotateString(String s, String goal) {
        int n = s.length();
        if (n != goal.length()) return false;
        for (int shift = 0; shift < n; shift++) {
            int i = 0;
            while (i < n && s.charAt((shift + i) % n) == goal.charAt(i)) i++;
            if (i == n) return true;
        }
        return false;
    }
}
''',
trace=r'''
function run(s, g) {
  const n = s.length; A.step('Try each shift.', A.chars('s', s), A.chars('goal', g));
  for (let k = 0; k < n; k++) { const r = s.slice(k) + s.slice(0, k); let i = 0; while (i < n && r[i] === g[i]) i++; A.step(i === n ? `Shift ${k} gives "${r}": equal.` : `Shift ${k} gives "${r}": differs at position ${i}.`, A.chars('shifted s', r, { hl: i < n ? { [i]: 'bad' } : Object.fromEntries([...r].map((_, j) => [j, 'ok'])) }), A.chars('goal', g, { hl: i < n ? { [i]: 'bad' } : {} })); if (i === n) { A.step('It is a rotation.', A.text('Result', 'true', 'ok')); return; } }
  A.step('No shift works.', A.text('Result', 'false', 'bad'));
}
A.scenario('Shift by two', 'abcde → cdeab', () => run('abcde', 'cdeab'));
A.scenario('Not a rotation', 'abcde → abced', () => run('abcde', 'abced'));
''',
)],
spec=r'''
A shift moves the first character of `s` to its end. Return `true` if `s` can become `goal` after some number of shifts.

**Example**
```
s = "abcde", goal = "cdeab" → true
s = "abcde", goal = "abced" → false
```

**Constraints**
* `1 <= s.length, goal.length <= 100`
''',
approach=r'''
**Search s + s.** If the lengths match, `goal` is a rotation exactly if it occurs in `s + s`. KMP finds it without going back in the text: the failure table tells how much of the pattern is still matched after a mismatch.

* Time: **O(n)** — table and search are linear.
* Space: **O(n)** — the failure table.
''',
tc="n", sc="n",
java=r'''
public class RotateString {

    public boolean rotateString(String s, String goal) {
        int n = s.length();
        if (n != goal.length()) return false;
        int[] fail = new int[n];
        for (int i = 1, k = 0; i < n; i++) {
            while (k > 0 && goal.charAt(i) != goal.charAt(k)) k = fail[k - 1];
            if (goal.charAt(i) == goal.charAt(k)) k++;
            fail[i] = k;
        }
        for (int i = 0, k = 0; i < 2 * n; i++) {
            char c = s.charAt(i % n);
            while (k > 0 && c != goal.charAt(k)) k = fail[k - 1];
            if (c == goal.charAt(k)) k++;
            if (k == n) return true;
        }
        return false;
    }
}
''',
test=r'''
class RotateStringTest {

    private final RotateString solution = new RotateString();

    @Test
    void examples() {
        assertTrue(solution.rotateString("abcde", "cdeab"));
        assertFalse(solution.rotateString("abcde", "abced"));
        assertFalse(solution.rotateString("aa", "a"));
        assertTrue(solution.rotateString("aab", "aba"));
        assertTrue(solution.rotateString("x", "x"));
    }
}
''',
trace=r'''
function run(s, g) {
  const n = s.length, f = [0], D = s + s; for (let i = 1, k = 0; i < n; i++) { while (k && g[i] !== g[k]) k = f[k - 1]; if (g[i] === g[k]) k++; f[i] = k; }
  A.step(`Write s twice and look for "${g}" in it.`, A.chars('s + s', D), A.chars('goal', g), A.arr('fail', f)); let k = 0;
  for (let i = 0; i < 2 * n; i++) { const o = k; while (k && D[i] !== g[k]) k = f[k - 1]; if (D[i] === g[k]) k++; A.step(k > o ? `'${D[i]}' matches: ${k} of ${n}.` : `'${D[i]}' does not continue the match; ${k} character${k === 1 ? '' : 's'} still fit.`, A.chars('s + s', D, { ...(k ? { range: [i - k + 1, i] } : {}), hl: { [i]: k > o ? 'ok' : 'bad' } }), A.chars('goal', g, { hl: k ? { [k - 1]: 'cur' } : {} })); if (k === n) { A.step('The whole goal was found: it is a rotation.', A.text('Result', 'true', 'ok')); return; } }
  A.step('Not found: it is no rotation.', A.text('Result', 'false', 'bad'));
}
A.scenario('Shift by two', 'abcde → cdeab', () => run('abcde', 'cdeab'));
A.scenario('Not a rotation', 'abcde → abced', () => run('abcde', 'abced'));
'''),

P(num=381, slug="insert-delete-getrandom-o1-duplicates-allowed", title="Insert Delete GetRandom O(1) - Duplicates allowed", diff="Hard", topic="Design", cls="RandomizedCollection",
idea="Fill the hole of a removed value with the last element, and keep a set of positions for each value.",
vname="List plus sets of positions",
variants=[dict(
name="Plain list",
idea="Append to a list and search it when removing.",
approach=r'''
**Linear search.** `insert` and `remove` search the list for the value. `getRandom` is already fast.

* Time: **O(n)** — per insert or remove; `getRandom` is O(1).
* Space: **O(n)** — the list.
''',
tc="n", sc="n",
java=r'''
public class RandomizedCollection {

    private final List<Integer> values = new ArrayList<>();
    private final Random random = new Random();

    public RandomizedCollection() {
    }

    public boolean insert(int val) {
        boolean isNew = !values.contains(val);
        values.add(val);
        return isNew;
    }

    public boolean remove(int val) {
        return values.remove((Integer) val);
    }

    public int getRandom() {
        return values.get(random.nextInt(values.size()));
    }
}
''',
trace=r'''
function run(ops) {
  const a = []; A.step('Only a list.', A.arr('values', a));
  for (const [op, v] of ops) { if (op === 'insert') { const n = !a.includes(v); a.push(v); A.step(`insert(${v}): search all, then append. Returns ${n}.`, A.arr('values', a, { hl: { [a.length - 1]: 'ok' } })); } else if (op === 'remove') { const i = a.indexOf(v); A.step(`remove(${v}): search from the left${i < 0 ? ', not found' : `, found at ${i}`}.`, A.arr('values', a, i < 0 ? {} : { range: [0, i], hl: { [i]: 'bad' } })); if (i >= 0) { a.splice(i, 1); A.step('Everything after it moves one place to the left.', A.arr('values', a)); } } else A.step(`getRandom(): any of ${a.length} positions.`, A.arr('values', a)); }
}
A.scenario('Remove from the middle', '4, 3, 4, 2', () => run([['insert', 4], ['insert', 3], ['insert', 4], ['insert', 2], ['remove', 3], ['remove', 4], ['random']]));
''',
)],
spec=r'''
Design a collection that may hold duplicates, with average O(1) `insert(val)` (true if `val` was not present), `remove(val)` (removes one copy; true if it was present) and `getRandom()` (each element equally likely, so more copies mean a higher chance).

**Example**
```
insert(1) → true, insert(1) → false, insert(2) → true
getRandom() → 1 with probability 2/3, remove(1) → true, getRandom() → 1 or 2
```

**Constraints**
* up to `2 * 10^5` calls
''',
approach=r'''
**Swap with the last.** A list allows random access. For every value, a set stores all its positions. To remove, take any position of the value, move the last element there, and update that element's position set; then drop the list's end.

* Time: **O(1)** — average, per call.
* Space: **O(n)** — list and positions.
''',
tc="1", sc="n",
java=r'''
public class RandomizedCollection {

    private final List<Integer> values = new ArrayList<>();
    private final MyHashMap<Integer, MyHashSet<Integer>> positions = new MyHashMap<>();
    private final Random random = new Random();

    public RandomizedCollection() {
    }

    public boolean insert(int val) {
        MyHashSet<Integer> at = positions.computeIfAbsent(val, k -> new MyHashSet<>());
        at.add(values.size());
        values.add(val);
        return at.size() == 1;
    }

    public boolean remove(int val) {
        MyHashSet<Integer> at = positions.get(val);
        if (at == null || at.isEmpty()) return false;
        int hole = at.iterator().next(), end = values.size() - 1, last = values.get(end);
        at.remove(hole);
        if (hole != end) {
            values.set(hole, last);
            positions.get(last).remove(end);
            positions.get(last).add(hole);
        }
        values.removeLast();
        if (at.isEmpty()) positions.remove(val);
        return true;
    }

    public int getRandom() {
        return values.get(random.nextInt(values.size()));
    }
}
''',
test=r'''
class RandomizedCollectionTest {

    @Test
    void examples() {
        RandomizedCollection c = new RandomizedCollection();
        assertTrue(c.insert(1));
        assertFalse(c.insert(1));
        assertTrue(c.insert(2));
        int ones = 0;
        for (int i = 0; i < 3000; i++) if (c.getRandom() == 1) ones++;
        assertTrue(ones > 1700 && ones < 2300);
        assertTrue(c.remove(1));
        assertTrue(c.remove(1));
        assertFalse(c.remove(1));
        assertEquals(2, c.getRandom());
        assertTrue(c.insert(1));
        assertTrue(c.remove(2));
        assertEquals(1, c.getRandom());
    }
}
''',
trace=r'''
function run(ops) {
  const a = [], P = {}; const V = hl => [A.arr('values', a, { hl }), A.map('positions', Object.fromEntries(Object.entries(P).map(([k, s]) => [k, [...s]])))]; A.step('A list for random access, and the positions of every value.', V({}));
  for (const [op, v] of ops) {
    if (op === 'insert') { (P[v] ||= new Set()).add(a.length); a.push(v); A.step(`insert(${v}): append it at position ${a.length - 1}. Returns ${P[v].size === 1}.`, V({ [a.length - 1]: 'ok' })); }
    else if (op === 'remove') { if (!P[v]) { A.step(`remove(${v}): not present, returns false.`, V({})); continue; } const h = [...P[v]][0], e = a.length - 1; A.step(`remove(${v}): one copy is at position ${h}.`, V({ [h]: 'bad', ...(h === e ? {} : { [e]: 'cur' }) })); P[v].delete(h); if (h !== e) { a[h] = a[e]; P[a[h]].delete(e); P[a[h]].add(h); } a.pop(); if (!P[v].size) delete P[v]; A.step(h === e ? 'It is the last element: just drop it.' : `Move the last element, ${a[h]}, into the hole and drop the end.`, V(h < a.length ? { [h]: 'ok' } : {})); }
    else A.step(`getRandom(): choose any of the ${a.length} positions; each has chance 1/${a.length}.`, V(Object.fromEntries(a.map((_, i) => [i, 'alt']))));
  }
}
A.scenario('Duplicates', '1, 1, 2', () => run([['insert', 1], ['insert', 1], ['insert', 2], ['random'], ['remove', 1], ['random']]));
A.scenario('Remove from the middle', '4, 3, 4, 2', () => run([['insert', 4], ['insert', 3], ['insert', 4], ['insert', 2], ['remove', 3], ['remove', 4], ['remove', 9]]));
'''),

P(num=403, slug="frog-jump", title="Frog Jump", diff="Hard", topic="Dynamic Programming", cls="FrogJump",
idea="At each stone collect the jump lengths that can arrive there, and pass on k − 1, k and k + 1.",
vname="Set of jump lengths per stone",
variants=[dict(
name="Plain recursion",
idea="Try the three next jumps from each stone, depth first.",
approach=r'''
**Backtracking.** `cross(position, k)` succeeds if it is the last stone or one of the three next jumps leads to success. The same `(stone, k)` can be tried many times.

* Time: **O(3^n)** — three choices per stone.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class FrogJump {

    public boolean canCross(int[] stones) {
        return cross(stones, 0, 0);
    }

    private boolean cross(int[] stones, int i, int k) {
        if (i == stones.length - 1) return true;
        for (int next = Math.max(1, k - 1); next <= k + 1; next++) {
            int j = Arrays.binarySearch(stones, i + 1, stones.length, stones[i] + next);
            if (j > 0 && cross(stones, j, next)) return true;
        }
        return false;
    }
}
''',
trace=r'''
function run(s) {
  const path = [0]; let calls = 0; A.step('Try jumps from the shortest to the longest and go back when stuck.', A.arr('stones', s, { hl: { 0: 'cur' } }));
  const f = (i, k) => { calls++; if (i === s.length - 1) return true; let any = false; for (let n = Math.max(1, k - 1); n <= k + 1; n++) { const j = s.indexOf(s[i] + n); if (j <= i) continue; any = true; path.push(j); A.step(`Jump ${n} from ${s[i]} to ${s[j]}.`, A.arr('stones', s, { hl: { ...Object.fromEntries(path.map(p => [p, 'sel'])), [j]: 'cur' } }), A.vars({ calls })); if (f(j, n)) return true; path.pop(); } A.step(any ? `Every jump from ${s[i]} failed: go back.` : `After a jump of ${k}, no stone can be reached from ${s[i]}: go back.`, A.arr('stones', s, { hl: { ...Object.fromEntries(path.map(p => [p, 'sel'])), [i]: 'bad' } }), A.vars({ calls })); return false; };
  const r = f(0, 0); A.step(r ? 'Reached the last stone.' : 'All ways fail.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('It works', '[0,1,3,5,6,8,12,17]', () => run([0, 1, 3, 5, 6, 8, 12, 17]));
''',
)],
spec=r'''
Stones lie at increasing positions, the first at 0. The first jump must be 1 unit. After a jump of `k` units, the next one must be `k - 1`, `k` or `k + 1` units forward, landing on a stone. Return whether the frog can reach the last stone.

**Example**
```
[0,1,3,5,6,8,12,17]  → true
[0,1,2,3,4,8,9,11]   → false
```

**Constraints**
* `2 <= stones.length <= 2000`
''',
approach=r'''
**Reachable (stone, jump) pairs.** `jumps[i]` holds the lengths of jumps that can land on stone `i`. From each, try the three next lengths and look up whether a stone lies at the landing position. A map from position to index makes this O(1). The
jump into stone `i` is at most `i`, so there are at most n² pairs.

* Time: **O(n²)** — all pairs, three options each.
* Space: **O(n²)** — the sets.
''',
tc="n2", sc="n2",
java=r'''
public class FrogJump {

    public boolean canCross(int[] stones) {
        int n = stones.length;
        MyHashMap<Integer, Integer> index = new MyHashMap<>();
        for (int i = 0; i < n; i++) index.put(stones[i], i);
        boolean[][] lands = new boolean[n][n + 1]; // lands[i][k]: a jump of k can land on stone i
        lands[0][0] = true;
        for (int i = 0; i < n; i++) {
            for (int k = 0; k <= i; k++) {
                if (!lands[i][k]) continue;
                for (int next = Math.max(1, k - 1); next <= k + 1; next++) {
                    Integer j = index.get(stones[i] + next);
                    if (j != null) lands[j][next] = true;
                }
            }
        }
        for (boolean b : lands[n - 1]) if (b) return true;
        return false;
    }
}
''',
test=r'''
class FrogJumpTest {

    private final FrogJump solution = new FrogJump();

    @Test
    void examples() {
        assertTrue(solution.canCross(new int[]{0, 1, 3, 5, 6, 8, 12, 17}));
        assertFalse(solution.canCross(new int[]{0, 1, 2, 3, 4, 8, 9, 11}));
        assertFalse(solution.canCross(new int[]{0, 2}));
        assertTrue(solution.canCross(new int[]{0, 1}));
        assertFalse(solution.canCross(new int[]{0, 1, 3, 6, 10, 13, 15, 18, 2000000000}));
    }
}
''',
trace=r'''
function run(s) {
  const J = s.map(() => new Set()); J[0].add(0); const V = hl => [A.arr('stones', s, { hl }), A.map('jumps that land here', Object.fromEntries(s.map((x, i) => [`stone ${x}`, [...J[i]]])))]; A.step('Start on stone 0; the first jump is 1.', V({ 0: 'cur' }));
  s.forEach((x, i) => { if (!J[i].size) { if (i) A.step(`Stone ${x} cannot be reached.`, V({ [i]: 'bad' })); return; } if (i === s.length - 1) return; const hl = { [i]: 'cur' }, to = []; for (const k of J[i]) for (let n = Math.max(1, k - 1); n <= k + 1; n++) { const j = s.indexOf(x + n); if (j > 0) { J[j].add(n); hl[j] = 'ok'; if (!to.includes(`${s[j]} (jump ${n})`)) to.push(`${s[j]} (jump ${n})`); } } A.step(`From stone ${x} the frog can reach ${to.join(', ') || 'nothing'}.`, V(hl)); });
  const ok = J.at(-1).size > 0; A.step(ok ? 'The last stone can be reached.' : 'The last stone cannot be reached.', A.text('Result', ok, ok ? 'ok' : 'bad'));
}
A.scenario('It works', '[0,1,3,5,6,8,12,17]', () => run([0, 1, 3, 5, 6, 8, 12, 17]));
A.scenario('Gap too wide', '[0,1,2,3,4,8,9,11]', () => run([0, 1, 2, 3, 4, 8, 9, 11]));
'''),

P(num=2296, slug="design-a-text-editor", title="Design a Text Editor", diff="Hard", topic="Design", cls="TextEditor",
idea="Text left of the cursor in one stack, text right of it in another; moving the cursor moves characters between them.",
vname="Two stacks around the cursor",
variants=[dict(
name="One string and an index",
idea="Keep the text in one builder and the cursor as a number.",
approach=r'''
**Edit in place.** Inserting and deleting at the cursor shift everything to its right. Moving the cursor is only a change of the number.

* Time: **O(n)** — per insert or delete; cursor moves are O(1).
* Space: **O(n)** — the text.
''',
tc="n", sc="n",
java=r'''
public class TextEditor {

    private final StringBuilder text = new StringBuilder();
    private int cursor;

    public TextEditor() {
    }

    public void addText(String s) {
        text.insert(cursor, s);
        cursor += s.length();
    }

    public int deleteText(int k) {
        int from = Math.max(0, cursor - k), deleted = cursor - from;
        text.delete(from, cursor);
        cursor = from;
        return deleted;
    }

    public String cursorLeft(int k) {
        cursor = Math.max(0, cursor - k);
        return text.substring(Math.max(0, cursor - 10), cursor);
    }

    public String cursorRight(int k) {
        cursor = Math.min(text.length(), cursor + k);
        return text.substring(Math.max(0, cursor - 10), cursor);
    }
}
''',
trace=r'''
function run(ops) {
  let t = '', c = 0; const V = hl => [A.chars('text', t || ' ', { hl }), A.vars({ cursor: c })]; A.step('One string, and the cursor is an index.', V({}));
  for (const [op, x] of ops) { if (op === 'add') { const sh = t.length - c; t = t.slice(0, c) + x + t.slice(c); const o = c; c += x.length; A.step(`addText("${x}"): ${sh} character${sh === 1 ? '' : 's'} after the cursor must move.`, V(Object.fromEntries([...x].map((_, i) => [o + i, 'ok'])))); } else if (op === 'del') { const f = Math.max(0, c - x), n = c - f; t = t.slice(0, f) + t.slice(c); c = f; A.step(`deleteText(${x}): removes ${n}.`, V({})); } else { c = op === 'left' ? Math.max(0, c - x) : Math.min(t.length, c + x); A.step(`cursor${op === 'left' ? 'Left' : 'Right'}(${x}): the cursor is now ${c}. Returns "${t.slice(Math.max(0, c - 10), c)}".`, V(c ? { [c - 1]: 'cur' } : {})); } }
}
A.scenario('Insert in the middle', 'fix a typo', () => run([['add', 'helo'], ['left', 1], ['add', 'l'], ['right', 5], ['add', '!'], ['del', 2]]));
''',
)],
spec=r'''
Design a text editor with a cursor: `addText(text)` inserts at the cursor; `deleteText(k)` deletes up to `k` characters to its left and returns how many; `cursorLeft(k)` and `cursorRight(k)` move the cursor by up to `k` and return the last `min(10, len)` characters
to its left.

**Example**
```
addText("leetcode"), deleteText(4) → 4, addText("practice")
cursorRight(3) → "etpractice", cursorLeft(8) → "leet", deleteText(10) → 4
cursorLeft(2) → "", cursorRight(6) → "practi"
```

**Constraints**
* `1 <= text.length, k <= 40`, up to `2 * 10^4` calls
''',
approach=r'''
**Cursor between two stacks.** All work happens at the cursor, which is the top of both stacks. Adding pushes to the left stack, deleting pops from it, and moving pops from one and pushes to the other. The text itself is never shifted.

* Time: **O(k)** — per call, independent of the length of the text.
* Space: **O(n)** — the text.
''',
tc="1", sc="n",
java=r'''
public class TextEditor {

    private final StringBuilder left = new StringBuilder(), right = new StringBuilder(); // right is reversed

    public TextEditor() {
    }

    public void addText(String text) {
        left.append(text);
    }

    public int deleteText(int k) {
        int n = Math.min(k, left.length());
        left.setLength(left.length() - n);
        return n;
    }

    public String cursorLeft(int k) {
        move(left, right, k);
        return tail();
    }

    public String cursorRight(int k) {
        move(right, left, k);
        return tail();
    }

    private void move(StringBuilder from, StringBuilder to, int k) {
        for (; k > 0 && !from.isEmpty(); k--) {
            to.append(from.charAt(from.length() - 1));
            from.setLength(from.length() - 1);
        }
    }

    private String tail() {
        return left.substring(Math.max(0, left.length() - 10));
    }
}
''',
test=r'''
class TextEditorTest {

    @Test
    void examples() {
        TextEditor e = new TextEditor();
        e.addText("leetcode");
        assertEquals(4, e.deleteText(4));
        e.addText("practice");
        assertEquals("etpractice", e.cursorRight(3));
        assertEquals("leet", e.cursorLeft(8));
        assertEquals(4, e.deleteText(10));
        assertEquals("", e.cursorLeft(2));
        assertEquals("practi", e.cursorRight(6));
    }
}
''',
trace=r'''
function run(ops) {
  let l = '', r = ''; const V = () => [A.text('text', `${l}|${r}`), A.arr('left stack (top on the right)', [...l], { noIdx: true }), A.arr('right stack (top on the left)', [...r], { noIdx: true })]; A.step('The cursor sits between two stacks.', V());
  for (const [op, x] of ops) { if (op === 'add') { l += x; A.step(`addText("${x}"): push it on the left stack.`, V()); } else if (op === 'del') { const n = Math.min(x, l.length); l = l.slice(0, l.length - n); A.step(`deleteText(${x}): pop ${n} from the left stack. Returns ${n}.`, V()); } else { const n = Math.min(x, op === 'left' ? l.length : r.length); if (op === 'left') { r = l.slice(l.length - n) + r; l = l.slice(0, l.length - n); } else { l += r.slice(0, n); r = r.slice(n); } A.step(`cursor${op === 'left' ? 'Left' : 'Right'}(${x}): move ${n} character${n === 1 ? '' : 's'} across. Returns "${l.slice(-10)}".`, V()); } }
}
A.scenario('LeetCode example', '8 calls', () => run([['add', 'leetcode'], ['del', 4], ['add', 'practice'], ['right', 3], ['left', 8], ['del', 10], ['left', 2], ['right', 6]]));
A.scenario('Insert in the middle', 'fix a typo', () => run([['add', 'helo'], ['left', 1], ['add', 'l'], ['right', 5], ['add', '!']]));
'''),

P(num=1823, slug="find-the-winner-of-the-circular-game", title="Find the Winner of the Circular Game", diff="Medium", topic="Recursion", cls="CircularGameWinner",
idea="Work backwards from the last survivor: with each friend added, the winner's index shifts by k.",
vname="Josephus formula",
variants=[dict(
name="Simulate with a queue",
idea="Move k − 1 friends to the back of a queue, then remove the next one.",
approach=r'''
**Play the game.** The front of the queue is where counting starts. Friends who are counted but stay go to the back.

* Time: **O(n · k)** — `k` moves for each friend who leaves.
* Space: **O(n)** — the queue.
''',
tc="n2", sc="n",
java=r'''
public class CircularGameWinner {

    public int findTheWinner(int n, int k) {
        Deque<Integer> circle = new ArrayDeque<>();
        for (int i = 1; i <= n; i++) circle.add(i);
        while (circle.size() > 1) {
            for (int i = 1; i < k; i++) circle.add(circle.poll());
            circle.poll();
        }
        return circle.peek();
    }
}
''',
trace=r'''
function run(n, k) {
  const q = Array.from({ length: n }, (_, i) => i + 1); A.step('The front of the queue is counted first.', A.arr('queue', q));
  while (q.length > 1) { for (let i = 1; i < k; i++) q.push(q.shift()); A.step(`Count ${k}: friend ${q[0]} must leave.`, A.arr('queue', q, { hl: { 0: 'bad' } })); q.shift(); }
  A.step(`Friend ${q[0]} wins.`, A.arr('queue', q, { hl: { 0: 'ok' } }), A.text('Result', q[0], 'ok'));
}
A.scenario('Every second friend leaves', 'n = 5, k = 2', () => run(5, 2));
''',
)],
spec=r'''
Friends 1 to `n` sit in a circle. Starting at friend 1, count `k` friends clockwise including the start; the last one counted leaves. Continue from the next friend until one is left. Return the winner.

**Example**
```
n = 5, k = 2 → 3
n = 6, k = 5 → 1
```

**Constraints**
* `1 <= k <= n <= 500`
''',
approach=r'''
**Undo the renumbering.** With one friend, the winner has index 0. If the winner among `m - 1` friends has index `w`, then in the circle of `m` friends, where the count started `k` places earlier, the index is `(w + k) % m`. Build up from 1 to `n`.

* Time: **O(n)** — one step per friend.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CircularGameWinner {

    public int findTheWinner(int n, int k) {
        int winner = 0;
        for (int m = 2; m <= n; m++) winner = (winner + k) % m;
        return winner + 1;
    }
}
''',
test=r'''
class CircularGameWinnerTest {

    private final CircularGameWinner solution = new CircularGameWinner();

    @Test
    void examples() {
        assertEquals(3, solution.findTheWinner(5, 2));
        assertEquals(1, solution.findTheWinner(6, 5));
        assertEquals(1, solution.findTheWinner(1, 1));
        assertEquals(7, solution.findTheWinner(7, 1));
    }
}
''',
trace=r'''
function run(n, k) {
  let w = 0; A.step('With one friend, index 0 wins.', A.arr('circle', [0], { hl: { 0: 'ok' } }));
  for (let m = 2; m <= n; m++) { const o = w; w = (w + k) % m; A.step(`With ${m} friends: (${o} + ${k}) mod ${m} = ${w}.`, A.arr('circle', [...Array(m).keys()], { hl: { [w]: 'ok' } }), A.vars({ m, winner: w })); }
  A.step(`Index ${w} is friend ${w + 1}.`, A.text('Result', w + 1, 'ok'));
}
A.scenario('Every second friend leaves', 'n = 5, k = 2', () => run(5, 2));
A.scenario('Large step', 'n = 6, k = 5', () => run(6, 5));
'''),

P(num=886, slug="possible-bipartition", title="Possible Bipartition", diff="Medium", topic="Union Find", cls="PossibleBipartition",
idea="Everyone a person dislikes must be together in the other group.",
vname="Union the enemies of a person",
variants=[dict(
name="Colour the graph with BFS",
idea="Give neighbours opposite colours; a conflict means it is impossible.",
approach=r'''
**Two colours.** Start each uncoloured person with colour 1 and give all disliked people the opposite colour, layer by layer. If two connected people get the same colour, there is an odd cycle and no split.

* Time: **O(n + e)** — every person and pair once.
* Space: **O(n + e)** — adjacency lists and queue.
''',
tc="n", sc="n",
java=r'''
public class PossibleBipartition {

    public boolean possibleBipartition(int n, int[][] dislikes) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());
        for (int[] d : dislikes) {
            adj.get(d[0]).add(d[1]);
            adj.get(d[1]).add(d[0]);
        }
        int[] color = new int[n + 1];
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 1; i <= n; i++) {
            if (color[i] != 0) continue;
            color[i] = 1;
            queue.add(i);
            while (!queue.isEmpty()) {
                int x = queue.poll();
                for (int y : adj.get(x)) {
                    if (color[y] == color[x]) return false;
                    if (color[y] == 0) {
                        color[y] = -color[x];
                        queue.add(y);
                    }
                }
            }
        }
        return true;
    }
}
''',
trace=r'''
function run(n, D) {
  const N = [...Array(n).keys()].map(i => ({ id: i + 1 })), c = {}, V = x => A.graph('dislikes', N, D, { hl: { ...Object.fromEntries(Object.entries(c).map(([k, v]) => [k, v > 0 ? 'sel' : 'alt'])), ...x } }); A.step('Give people who dislike each other different colours.', V({}));
  for (let i = 1; i <= n; i++) { if (c[i]) continue; c[i] = 1; const q = [i]; A.step(`Person ${i} starts group A.`, V({})); while (q.length) { const x = q.shift(), nw = []; for (const [a, b] of D) { const y = a === x ? b : b === x ? a : 0; if (!y) continue; if (c[y] === c[x]) { A.step(`${x} and ${y} would be in the same group: conflict.`, V({ [x]: 'bad', [y]: 'bad' })); A.step('Impossible.', A.text('Result', 'false', 'bad')); return; } if (!c[y]) { c[y] = -c[x]; q.push(y); nw.push(y); } } if (nw.length) A.step(`${nw.join(', ')} must be in the other group than ${x}.`, V({ [x]: 'cur' })); } }
  A.step('Everyone has a group without conflict.', V({}), A.text('Result', 'true', 'ok'));
}
A.scenario('Two groups work', '4 people', () => run(4, [[1, 2], [1, 3], [2, 4]]));
A.scenario('A triangle of dislikes', '3 people', () => run(3, [[1, 2], [1, 3], [2, 3]]));
''',
)],
spec=r'''
Split people 1 to `n` into two groups so that no pair in `dislikes` is in the same group. Return whether this is possible.

**Example**
```
n = 4, dislikes = [[1,2],[1,3],[2,4]] → true
n = 3, dislikes = [[1,2],[1,3],[2,3]] → false
```

**Constraints**
* `1 <= n <= 2000`, up to `10^4` pairs
''',
approach=r'''
**Enemies of my enemy.** For each pair `(a, b)`: if both are already in the same set, it is impossible. Otherwise `b` belongs with the other people disliked by `a`, and `a` with those disliked by `b`. Remembering one enemy per person is enough, because all
enemies are in one set.

* Time: **O(n + e · α(n))** — nearly linear in the number of pairs `e`.
* Space: **O(n)** — parents and one enemy each.
''',
tc="n", sc="n",
java=r'''
public class PossibleBipartition {

    public boolean possibleBipartition(int n, int[][] dislikes) {
        int[] parent = new int[n + 1], enemy = new int[n + 1];
        for (int i = 0; i <= n; i++) parent[i] = i;
        for (int[] d : dislikes) {
            int a = d[0], b = d[1];
            if (find(parent, a) == find(parent, b)) return false;
            if (enemy[a] == 0) enemy[a] = b;
            else parent[find(parent, b)] = find(parent, enemy[a]);
            if (enemy[b] == 0) enemy[b] = a;
            else parent[find(parent, a)] = find(parent, enemy[b]);
        }
        return true;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class PossibleBipartitionTest {

    private final PossibleBipartition solution = new PossibleBipartition();

    @Test
    void examples() {
        assertTrue(solution.possibleBipartition(4, new int[][]{{1, 2}, {1, 3}, {2, 4}}));
        assertFalse(solution.possibleBipartition(3, new int[][]{{1, 2}, {1, 3}, {2, 3}}));
        assertFalse(solution.possibleBipartition(5, new int[][]{{1, 2}, {2, 3}, {3, 4}, {4, 5}, {1, 5}}));
        assertTrue(solution.possibleBipartition(1, new int[][]{}));
        assertTrue(solution.possibleBipartition(6, new int[][]{{1, 2}, {3, 4}, {5, 6}, {1, 4}, {3, 6}}));
    }
}
''',
trace=r'''
function run(n, D) {
  const p = [...Array(n + 1).keys()], en = {}, f = x => { while (p[x] !== x) x = p[x]; return x; }, N = [...Array(n).keys()].map(i => ({ id: i + 1 })); const sets = () => { const g = {}; for (let i = 1; i <= n; i++) (g[f(i)] ||= []).push(i); return A.map('must be together', Object.fromEntries(Object.values(g).map((s, i) => [`set ${i + 1}`, s]))); };
  A.step('Lines connect people who dislike each other.', A.graph('dislikes', N, D), sets());
  for (const [a, b] of D) { if (f(a) === f(b)) { A.step(`${a} and ${b} must be together, but they dislike each other.`, A.graph('dislikes', N, D, { hl: { [a]: 'bad', [b]: 'bad' } }), sets()); A.step('Impossible.', A.text('Result', 'false', 'bad')); return; } const s = []; if (en[a]) { p[f(b)] = f(en[a]); s.push(`${b} joins ${en[a]}, both disliked by ${a}`); } else en[a] = b; if (en[b]) { p[f(a)] = f(en[b]); s.push(`${a} joins ${en[b]}, both disliked by ${b}`); } else en[b] = a; A.step(`${a} dislikes ${b}: ${s.join('; ') || 'remember them as enemies'}.`, A.graph('dislikes', N, D, { hl: { [a]: 'cur', [b]: 'alt' } }), sets()); }
  A.step('No conflict: two groups are possible.', A.text('Result', 'true', 'ok'));
}
A.scenario('Two groups work', '4 people', () => run(4, [[1, 2], [1, 3], [2, 4]]));
A.scenario('A triangle of dislikes', '3 people', () => run(3, [[1, 2], [1, 3], [2, 3]]));
'''),

P(num=2484, slug="count-palindromic-subsequences", title="Count Palindromic Subsequences", diff="Hard", topic="Multidimensional DP", cls="CountPalindromicSubsequences",
idea="A palindrome of length 5 is a pair, any middle digit, and the same pair mirrored; count the pairs on both sides.",
vname="Pairs before and after the middle",
variants=[dict(
name="Range DP by palindrome length",
idea="Count palindromes of length 1, 3 and 5 inside every range.",
approach=r'''
**Ends must match.** For a target length, `f(len, i, j)` counts palindromic subsequences of that length in `s[i..j]`. Leave out one end or the other, subtract what was counted twice, and if the ends are equal, add those of length `len - 2` in between.

* Time: **O(n²)** — with the fixed number of lengths; every range once for each.
* Space: **O(n²)** — the tables.
''',
tc="n2", sc="n2",
java=r'''
public class CountPalindromicSubsequences {

    public int countPalindromes(String s) {
        int n = s.length();
        long mod = 1_000_000_007;
        long[][] inner = new long[n + 2][n + 2]; // palindromes of the previous length in s[i..j], 1-based
        for (int i = 1; i <= n; i++) for (int j = i; j <= n; j++) inner[i][j] = j - i + 1;
        for (int length = 3; length <= 5; length += 2) {
            long[][] next = new long[n + 2][n + 2];
            for (int i = n; i >= 1; i--) {
                for (int j = i + 1; j <= n; j++) {
                    next[i][j] = next[i + 1][j] + next[i][j - 1] - next[i + 1][j - 1];
                    if (s.charAt(i - 1) == s.charAt(j - 1)) next[i][j] += inner[i + 1][j - 1];
                    next[i][j] = (next[i][j] % mod + mod) % mod;
                }
            }
            inner = next;
        }
        return (int) inner[1][n];
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length; let f = s.split('').map((_, i) => s.split('').map((_, j) => (j >= i ? j - i + 1 : 0))); A.step('Length 1: a range of m characters has m of them.', A.chars('s', s), A.grid('length 1 in i..j', f));
  for (const L of [3, 5]) { const g = f.map(r => r.map(() => 0)), G = (a, i, j) => (i <= j && a[i] ? a[i][j] || 0 : 0); for (let i = n - 1; i >= 0; i--) { const hl = {}; for (let j = i + 1; j < n; j++) { g[i][j] = G(g, i + 1, j) + G(g, i, j - 1) - G(g, i + 1, j - 1); if (s[i] === s[j]) { const x = G(f, i + 1, j - 1); g[i][j] += x; if (x) hl[`${i},${j}`] = 'ok'; } } if (Object.keys(hl).length || i === 0) A.step(`Length ${L}, ranges starting at ${i} ('${s[i]}'): ${Object.keys(hl).length ? 'green cells have equal ends and add the inner count' : 'no new equal ends'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid(`length ${L} in i..j`, g, { hl })); } f = g; }
  A.step(`Whole string: ${f[0][n - 1]}.`, A.text('Result', f[0][n - 1], 'ok'));
}
A.scenario('Two palindromes', '"103301"', () => run('103301'));
''',
)],
spec=r'''
Given a string of digits `s`, return the number of its palindromic subsequences of length 5, modulo `10^9 + 7`. Different positions count separately.

**Example**
```
"103301"      → 2
"0000000"     → 21
"9999900000"  → 2
```

**Constraints**
* `1 <= s.length <= 10^4`
''',
approach=r'''
**Fix the middle.** `before[a][b]` counts subsequences `a, b` left of the middle, and `after[b][a]` counts `b, a` right of it. The palindrome `a b x b a` with this middle contributes `before[a][b] * after[b][a]`. Moving the middle by one character
updates both tables with ten steps each.

* Time: **O(100 · n)** — 100 pairs per position.
* Space: **O(100)** — two 10 × 10 tables.
''',
tc="n", sc="1",
java=r'''
public class CountPalindromicSubsequences {

    public int countPalindromes(String s) {
        long mod = 1_000_000_007, total = 0;
        long[][] before = new long[10][10], after = new long[10][10];
        long[] left = new long[10], right = new long[10];
        for (int i = s.length() - 1; i >= 0; i--) {
            int d = s.charAt(i) - '0';
            for (int e = 0; e < 10; e++) after[d][e] += right[e];
            right[d]++;
        }
        for (char ch : s.toCharArray()) {
            int d = ch - '0';
            right[d]--;
            for (int e = 0; e < 10; e++) after[d][e] -= right[e];
            for (int a = 0; a < 10; a++)
                for (int b = 0; b < 10; b++) total = (total + before[a][b] * after[b][a] % mod) % mod;
            for (int e = 0; e < 10; e++) before[e][d] += left[e];
            left[d]++;
        }
        return (int) total;
    }
}
''',
test=r'''
class CountPalindromicSubsequencesTest {

    private final CountPalindromicSubsequences solution = new CountPalindromicSubsequences();

    @Test
    void examples() {
        assertEquals(2, solution.countPalindromes("103301"));
        assertEquals(21, solution.countPalindromes("0000000"));
        assertEquals(2, solution.countPalindromes("9999900000"));
        assertEquals(0, solution.countPalindromes("1234"));
        assertEquals(1, solution.countPalindromes("12321"));
    }
}
''',
trace=r'''
function run(s) {
  let t = 0; const pairs = u => { const m = {}; for (let i = 0; i < u.length; i++) for (let j = i + 1; j < u.length; j++) m[u[i] + u[j]] = (m[u[i] + u[j]] || 0) + 1; return m; }; A.step('Choose each position as the middle. Count pairs before it and mirrored pairs after it.', A.chars('s', s));
  for (let i = 0; i < s.length; i++) { const b = pairs(s.slice(0, i)), a = pairs(s.slice(i + 1)), g = []; let add = 0; for (const p in b) { const q = p[1] + p[0]; if (a[q]) { add += b[p] * a[q]; g.push(`${p}…${q}: ${b[p]} × ${a[q]}`); } } t += add; A.step(`Middle '${s[i]}': ${g.length ? g.join(', ') : 'no matching pairs'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('pairs before', b), A.map('pairs after', a), A.vars({ total: t })); }
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two palindromes', '"103301"', () => run('103301'));
A.scenario('Only zeros', '"0000000"', () => run('0000000'));
'''),

P(num=1743, slug="restore-the-array-from-adjacent-pairs", title="Restore the Array From Adjacent Pairs", diff="Medium", topic="Hashmap", cls="RestoreArrayFromPairs",
idea="The numbers form a chain; the two ends appear in only one pair, so start there and follow neighbours.",
vname="Walk from an end",
variants=[dict(
name="Grow the chain from the middle",
idea="Start with any pair and keep searching for a pair that continues one of the two ends.",
approach=r'''
**Join pairs.** Put the first pair in a deque. Again and again look through the unused pairs for one that shares a number with either end and attach the other number there.

* Time: **O(n²)** — each round may scan all pairs to attach a few.
* Space: **O(n)** — the deque.
''',
tc="n2", sc="n",
java=r'''
public class RestoreArrayFromPairs {

    public int[] restoreArray(int[][] adjacentPairs) {
        Deque<Integer> chain = new ArrayDeque<>();
        boolean[] used = new boolean[adjacentPairs.length];
        chain.add(adjacentPairs[0][0]);
        chain.add(adjacentPairs[0][1]);
        used[0] = true;
        while (chain.size() <= adjacentPairs.length) {
            for (int i = 1; i < adjacentPairs.length; i++) {
                if (used[i]) continue;
                int a = adjacentPairs[i][0], b = adjacentPairs[i][1];
                used[i] = true;
                if (chain.getFirst() == a) chain.addFirst(b);
                else if (chain.getFirst() == b) chain.addFirst(a);
                else if (chain.getLast() == a) chain.addLast(b);
                else if (chain.getLast() == b) chain.addLast(a);
                else used[i] = false;
            }
        }
        return chain.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
trace=r'''
function run(P) {
  const L = P.map(p => p.join(',')), u = new Set([0]); let c = [...P[0]]; A.step('Start with the first pair.', A.arr('pairs', L, { hl: { 0: 'sel' } }), A.arr('chain', c));
  while (c.length <= P.length) for (let i = 1; i < P.length; i++) { if (u.has(i)) continue; const [a, b] = P[i]; let w = 'ok'; if (c[0] === a) c.unshift(b); else if (c[0] === b) c.unshift(a); else if (c.at(-1) === a) c.push(b); else if (c.at(-1) === b) c.push(a); else w = 'bad'; if (w === 'ok') u.add(i); A.step(w === 'ok' ? `Pair ${L[i]} continues the chain.` : `Pair ${L[i]} touches neither end yet.`, A.arr('pairs', L, { hl: { ...Object.fromEntries([...u].map(x => [x, 'sel'])), [i]: w } }), A.arr('chain', c)); }
  A.step('All pairs are used.', A.arr('Result', c));
}
A.scenario('Two rounds needed', '4 pairs', () => run([[2, 1], [4, 5], [3, 4], [3, 2]]));
''',
)],
spec=r'''
Every pair of neighbours of a forgotten array of `n` unique numbers is given in `adjacentPairs`, in any order and direction. Return the array (either direction is accepted).

**Example**
```
[[2,1],[3,4],[3,2]]     → [1,2,3,4]
[[4,-2],[1,4],[-3,1]]   → [-2,4,1,-3]
```

**Constraints**
* `2 <= n <= 10^5`
''',
approach=r'''
**Follow the chain.** Map each number to its neighbours. A number with a single neighbour is an end. From there, the next number is always the neighbour that is not the one we came from.

* Time: **O(n)** — build the map and walk once.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class RestoreArrayFromPairs {

    public int[] restoreArray(int[][] adjacentPairs) {
        MyHashMap<Integer, List<Integer>> next = new MyHashMap<>();
        for (int[] p : adjacentPairs) {
            next.computeIfAbsent(p[0], k -> new ArrayList<>(2)).add(p[1]);
            next.computeIfAbsent(p[1], k -> new ArrayList<>(2)).add(p[0]);
        }
        int[] out = new int[adjacentPairs.length + 1];
        for (int[] p : adjacentPairs) {
            if (next.get(p[0]).size() == 1) out[0] = p[0];
            if (next.get(p[1]).size() == 1) out[0] = p[1];
        }
        out[1] = next.get(out[0]).getFirst();
        for (int i = 2; i < out.length; i++) {
            List<Integer> both = next.get(out[i - 1]);
            out[i] = both.getFirst() == out[i - 2] ? both.getLast() : both.getFirst();
        }
        return out;
    }
}
''',
test=r'''
class RestoreArrayFromPairsTest {

    private final RestoreArrayFromPairs solution = new RestoreArrayFromPairs();

    private void check(int... expected) {
        List<int[]> pairs = new ArrayList<>();
        for (int i = 1; i < expected.length; i++) pairs.add(i % 2 == 0 ? new int[]{expected[i], expected[i - 1]} : new int[]{expected[i - 1], expected[i]});
        Collections.shuffle(pairs, new Random(7));
        int[] got = solution.restoreArray(pairs.toArray(new int[0][]));
        if (got[0] != expected[0]) for (int i = 0, j = got.length - 1; i < j; i++, j--) {
            int t = got[i];
            got[i] = got[j];
            got[j] = t;
        }
        assertArrayEquals(expected, got);
    }

    @Test
    void examples() {
        check(1, 2, 3, 4);
        check(-2, 4, 1, -3);
        check(100000, -100000);
        check(5, 9, -1, 0, 7, 3, 12);
    }
}
''',
trace=r'''
function run(P) {
  const m = {}; const show = () => A.map('neighbours', Object.fromEntries(Object.entries(m).map(([k, v]) => [k, v.slice()]))); A.step('Collect the neighbours of each number.', A.arr('pairs', P.map(p => p.join(','))));
  P.forEach(([a, b], i) => { (m[a] ||= []).push(b); (m[b] ||= []).push(a); A.step(`${a} and ${b} are neighbours.`, A.arr('pairs', P.map(p => p.join(',')), { hl: { [i]: 'cur' } }), show()); });
  let cur = P.flat().find(x => m[x].length === 1), prev = null; const out = [cur]; A.step(`${cur} has only one neighbour, so it is an end.`, show(), A.arr('array', out, { hl: { 0: 'ok' } }));
  while (out.length <= P.length) { const n = m[cur].find(x => x !== prev); A.step(`After ${cur} comes ${n}${prev === null ? '' : `, because we came from ${prev}`}.`, show(), A.arr('array', [...out, n], { hl: { [out.length]: 'cur' } })); out.push(n); prev = cur; cur = n; }
  A.step('The array is restored.', A.arr('Result', out));
}
A.scenario('Four numbers', '[[2,1],[3,4],[3,2]]', () => run([[2, 1], [3, 4], [3, 2]]));
A.scenario('Negative numbers', '[[4,-2],[1,4],[-3,1]]', () => run([[4, -2], [1, 4], [-3, 1]]));
'''),

P(num=780, slug="reaching-points", title="Reaching Points", diff="Hard", topic="Math", cls="ReachingPoints",
idea="Backwards there is only one possible step: subtract the smaller coordinate from the larger, many times at once.",
vname="Go backwards with modulo",
variants=[dict(
name="Search forwards",
idea="Try both moves from the start and stop when a coordinate gets too large.",
approach=r'''
**Depth-first search.** Each point has two successors. Branches end once a coordinate passes the target.

* Time: **O(2^(tx + ty))** — two choices per move in the worst case.
* Space: **O(tx + ty)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class ReachingPoints {

    public boolean reachingPoints(int sx, int sy, int tx, int ty) {
        if (sx > tx || sy > ty) return false;
        if (sx == tx && sy == ty) return true;
        return reachingPoints(sx + sy, sy, tx, ty) || reachingPoints(sx, sx + sy, tx, ty);
    }
}
''',
trace=r'''
function run(sx, sy, tx, ty) {
  let n = 0; A.step(`Try both moves from (${sx}, ${sy}) until (${tx}, ${ty}) is found or passed.`, A.vars({ tx, ty })); const path = [];
  const f = (x, y) => { n++; path.push(`(${x},${y})`); const out = x > tx || y > ty, hit = x === tx && y === ty; A.step(hit ? `(${x}, ${y}) is the target.` : out ? `(${x}, ${y}) is too far: go back.` : `(${x}, ${y}): try both moves.`, A.arr('path', path, { noIdx: true, hl: { [path.length - 1]: hit ? 'ok' : out ? 'bad' : 'cur' } }), A.vars({ 'points tried': n })); const r = hit || (!out && (f(x + y, y) || f(x, x + y))); path.pop(); return r; };
  const r = f(sx, sy); A.step(r ? 'Reachable.' : 'Not reachable.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Reachable', '(1,1) to (3,5)', () => run(1, 1, 3, 5));
''',
), dict(
name="Subtract one step at a time",
idea="Go back with single subtractions.",
approach=r'''
**Undo one addition.** From `(tx, ty)`, subtract the smaller from the larger until the start is reached or passed.

* Time: **O(max(tx, ty))** — for example when one coordinate is 1.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ReachingPoints {

    public boolean reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx >= sx && ty >= sy) {
            if (tx == sx && ty == sy) return true;
            if (tx > ty) tx -= ty;
            else ty -= tx;
        }
        return false;
    }
}
''',
trace=r'''
function run(sx, sy, x, y) {
  A.step(`Go back from (${x}, ${y}).`, A.vars({ x, y })); const p = [`(${x},${y})`];
  while (x >= sx && y >= sy) { if (x === sx && y === sy) { A.step('This is the start point.', A.arr('points', p, { hl: { [p.length - 1]: 'ok' } }), A.text('Result', 'true', 'ok')); return; } if (x > y) x -= y; else y -= x; p.push(`(${x},${y})`); A.step(`Subtract the smaller coordinate: (${x}, ${y}).`, A.arr('points', p, { hl: { [p.length - 1]: 'cur' } }), A.vars({ x, y })); }
  A.step('Below the start: it cannot be reached.', A.text('Result', 'false', 'bad'));
}
A.scenario('Reachable', '(1,1) to (3,5)', () => run(1, 1, 3, 5));
A.scenario('Many equal steps', '(1,2) to (13,2)', () => run(1, 2, 13, 2));
''',
)],
spec=r'''
From `(x, y)` you may go to `(x + y, y)` or `(x, x + y)`. Return whether `(tx, ty)` can be reached from `(sx, sy)`.

**Example**
```
(1,1) → (3,5): true
(1,1) → (2,2): false
(1,1) → (1,1): true
```

**Constraints**
* `1 <= sx, sy, tx, ty <= 10^9`
''',
approach=r'''
**Reverse with remainders.** The larger coordinate of a reachable point was just made by an addition, so the previous point is unique. Subtracting repeatedly is a modulo, as in Euclid's algorithm. Stop when a coordinate drops to its start value; then the
other must exceed its start by a multiple of the fixed coordinate.

* Time: **O(log max(tx, ty))** — like Euclid's algorithm.
* Space: **O(1)**
''',
tc="log", sc="1",
java=r'''
public class ReachingPoints {

    public boolean reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx > sx && ty > sy) {
            if (tx > ty) tx %= ty;
            else ty %= tx;
        }
        if (tx == sx) return ty >= sy && (ty - sy) % sx == 0;
        if (ty == sy) return tx >= sx && (tx - sx) % sy == 0;
        return false;
    }
}
''',
test=r'''
class ReachingPointsTest {

    private final ReachingPoints solution = new ReachingPoints();

    @Test
    void examples() {
        assertTrue(solution.reachingPoints(1, 1, 3, 5));
        assertFalse(solution.reachingPoints(1, 1, 2, 2));
        assertTrue(solution.reachingPoints(1, 1, 1, 1));
        assertTrue(solution.reachingPoints(3, 3, 12, 9));
        assertFalse(solution.reachingPoints(9, 5, 12, 8));
        assertTrue(solution.reachingPoints(1, 2, 999, 2));
    }
}
''',
trace=r'''
function run(sx, sy, x, y) {
  A.step(`Start from the target (${x}, ${y}) and go back towards (${sx}, ${sy}).`, A.vars({ x, y, sx, sy }));
  while (x > sx && y > sy) { if (x > y) { const o = x; x %= y; A.step(`x is larger: ${o} mod ${y} = ${x}. This undoes ${(o - x) / y} addition${(o - x) / y > 1 ? 's' : ''} of y.`, A.vars({ x, y, sx, sy })); } else { const o = y; y %= x; A.step(`y is ${o === x ? 'not smaller' : 'larger'}: ${o} mod ${x} = ${y}. This undoes ${(o - y) / x} addition${(o - y) / x > 1 ? 's' : ''} of x.`, A.vars({ x, y, sx, sy })); } }
  let r = false; if (x === sx) { r = y >= sy && (y - sy) % sx === 0; A.step(`x has its start value. ${y < sy ? `y = ${y} is already below ${sy}.` : `Is ${y} − ${sy} = ${y - sy} a multiple of ${sx}? ${r ? 'Yes' : 'No'}.`}`, A.vars({ x, y, sx, sy })); } else if (y === sy) { r = x >= sx && (x - sx) % sy === 0; A.step(`y has its start value. ${x < sx ? `x = ${x} is already below ${sx}.` : `Is ${x} − ${sx} = ${x - sx} a multiple of ${sy}? ${r ? 'Yes' : 'No'}.`}`, A.vars({ x, y, sx, sy })); } else A.step('A coordinate fell below its start value.', A.vars({ x, y, sx, sy }));
  A.step(r ? 'The target can be reached.' : 'The target cannot be reached.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Reachable', '(1,1) to (3,5)', () => run(1, 1, 3, 5));
A.scenario('Large jumps back', '(3,7) to (1003,437)', () => run(3, 7, 3 + 20 * 50, 437));
A.scenario('Equal coordinates', '(1,1) to (2,2)', () => run(1, 1, 2, 2));
'''),

P(num=849, slug="maximize-distance-to-closest-person", title="Maximize Distance to Closest Person", diff="Medium", topic="Two Pointers", cls="MaximizeDistance",
idea="Inside a gap sit in the middle; at either end of the row sit at the very edge.",
vname="Measure the gaps",
variants=[dict(
name="Distance from both sides",
idea="Fill the distance to the nearest person on the left and on the right for every seat.",
approach=r'''
**Two arrays.** One pass from the left and one from the right compute the distance to the nearest person on each side. For an empty seat the smaller one counts; the answer is the largest of these.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
''',
tc="n", sc="n",
java=r'''
public class MaximizeDistance {

    public int maxDistToClosest(int[] seats) {
        int n = seats.length, best = 0;
        int[] left = new int[n], right = new int[n];
        for (int i = 0; i < n; i++) left[i] = seats[i] == 1 ? 0 : i == 0 ? n : left[i - 1] + 1;
        for (int i = n - 1; i >= 0; i--) right[i] = seats[i] == 1 ? 0 : i == n - 1 ? n : right[i + 1] + 1;
        for (int i = 0; i < n; i++) best = Math.max(best, Math.min(left[i], right[i]));
        return best;
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, L = [], R = new Array(n); A.step('How far is the nearest person on each side?', A.arr('seats', s)); s.forEach((x, i) => (L[i] = x ? 0 : i ? L[i - 1] + 1 : n)); A.step(`From the left. ${n} or more means nobody is on that side.`, A.arr('seats', s), A.arr('left', L)); for (let i = n - 1; i >= 0; i--) R[i] = s[i] ? 0 : i < n - 1 ? R[i + 1] + 1 : n; A.step('From the right.', A.arr('seats', s), A.arr('left', L), A.arr('right', R));
  const m = L.map((x, i) => Math.min(x, R[i])), b = Math.max(...m); A.step('The closer side counts.', A.arr('left', L), A.arr('right', R), A.arr('closest', m)); A.step(`Best seat: ${m.indexOf(b)} with distance ${b}.`, A.arr('closest', m, { hl: { [m.indexOf(b)]: 'ok' } }), A.text('Result', b, 'ok'));
}
A.scenario('Middle of a gap', '[1,0,0,0,1,0,1]', () => run([1, 0, 0, 0, 1, 0, 1]));
''',
)],
spec=r'''
`seats[i]` is 1 if taken, 0 if empty. At least one seat is taken and one is empty. Choose an empty seat with the largest distance to the closest person and return that distance.

**Example**
```
[1,0,0,0,1,0,1] → 2
[1,0,0,0]       → 3
[0,1]           → 1
```

**Constraints**
* `2 <= seats.length <= 2 * 10^4`
''',
approach=r'''
**Three kinds of gap.** Between two people at `a` and `b`, the middle seat has distance `(b - a) / 2`. Before the first person the distance is their index, and after the last person it is the number of seats to the end. Take the largest.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaximizeDistance {

    public int maxDistToClosest(int[] seats) {
        int last = -1, best = 0;
        for (int i = 0; i < seats.length; i++) {
            if (seats[i] == 0) continue;
            best = last < 0 ? i : Math.max(best, (i - last) / 2);
            last = i;
        }
        return Math.max(best, seats.length - 1 - last);
    }
}
''',
test=r'''
class MaximizeDistanceTest {

    private final MaximizeDistance solution = new MaximizeDistance();

    @Test
    void examples() {
        assertEquals(2, solution.maxDistToClosest(new int[]{1, 0, 0, 0, 1, 0, 1}));
        assertEquals(3, solution.maxDistToClosest(new int[]{1, 0, 0, 0}));
        assertEquals(1, solution.maxDistToClosest(new int[]{0, 1}));
        assertEquals(3, solution.maxDistToClosest(new int[]{0, 0, 0, 1, 0, 0, 1}));
    }
}
''',
trace=r'''
function run(s) {
  let l = -1, b = 0; const P = Object.fromEntries(s.flatMap((x, i) => (x ? [[i, 'sel']] : []))); A.step('Find the taken seats and measure the gaps between them.', A.arr('seats', s, { hl: P }));
  s.forEach((x, i) => { if (!x) return; const d = l < 0 ? i : (i - l) >> 1; b = Math.max(b, d); A.step(l < 0 ? `First person at ${i}: sitting at the left edge gives distance ${d}.` : `Gap from ${l} to ${i}: the middle has distance ${d}.`, A.arr('seats', s, { range: [Math.max(l, 0), i], hl: { ...P, [l < 0 ? 0 : l + d]: l < 0 && !i ? 'sel' : d ? 'ok' : 'sel' } }), A.vars({ best: b })); l = i; });
  const d = s.length - 1 - l; b = Math.max(b, d); A.step(`After the last person: distance ${d} at the right edge.`, A.arr('seats', s, { range: [l, s.length - 1], hl: P }), A.vars({ best: b })); A.step(`Best distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Middle of a gap', '[1,0,0,0,1,0,1]', () => run([1, 0, 0, 0, 1, 0, 1]));
A.scenario('Right edge', '[1,0,0,1,0,0,0]', () => run([1, 0, 0, 1, 0, 0, 0]));
'''),
]
