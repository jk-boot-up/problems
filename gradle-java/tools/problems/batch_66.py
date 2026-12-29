PROBLEMS = [
P(num=2751, slug="robot-collisions", title="Robot Collisions", diff="Hard", topic="Stack", cls="RobotCollisions",
idea="In the order of positions, a robot moving left only meets the robots moving right before it.",
vname="Stack of robots moving right",
variants=[dict(
name="Resolve neighbours again and again",
idea="Search the line for a robot moving right next to one moving left and let them fight.",
approach=r'''
**Simulation without a stack.** The order in which independent pairs fight does not change the result. After each fight, start searching from the beginning.

* Time: **O(n²)** — up to `n` fights with a search each.
* Space: **O(n)** — the list of robots.
''',
tc="n2", sc="n",
java=r'''
public class RobotCollisions {

    public List<Integer> survivedRobotsHealths(int[] positions, int[] healths, String directions) {
        List<Integer> line = new ArrayList<>();
        for (int i = 0; i < positions.length; i++) line.add(i);
        line.sort(Comparator.comparingInt(i -> positions[i]));
        int[] health = healths.clone();
        for (int k = 0; k + 1 < line.size(); ) {
            int a = line.get(k), b = line.get(k + 1);
            if (directions.charAt(a) != 'R' || directions.charAt(b) != 'L') {
                k++;
                continue;
            }
            if (health[a] == health[b]) {
                line.remove(k + 1);
                line.remove(k);
            } else {
                int winner = health[a] > health[b] ? a : b;
                health[winner]--;
                line.remove(winner == a ? k + 1 : k);
            }
            k = 0;
        }
        Collections.sort(line);
        List<Integer> out = new ArrayList<>();
        for (int i : line) out.add(health[i]);
        return out;
    }
}
''',
trace=r'''
function run(P, H, D) {
  const l = P.map((_, i) => i).sort((a, b) => P[a] - P[b]), h = H.slice(); const V = x => A.arr('line', l.map(i => `${D[i] === 'R' ? '→' : '←'} ${h[i]}`), { noIdx: true, hl: x }); A.step('Sort the robots by position.', V({})); for (;;) { const k = l.findIndex((i, q) => q + 1 < l.length && D[i] === 'R' && D[l[q + 1]] === 'L'); if (k < 0) break; const a = l[k], b = l[k + 1]; A.step(`${h[a]} and ${h[b]} move towards each other.`, V({ [k]: 'cur', [k + 1]: 'cur' })); if (h[a] === h[b]) { l.splice(k, 2); A.step('Equally strong: both are removed.', V({})); } else { const w = h[a] > h[b] ? a : b; h[w]--; l.splice(w === a ? k + 1 : k, 1); A.step(`The stronger one goes on with ${h[w]}.`, V({ [k]: 'ok' })); } } A.step('No two robots will meet any more.', A.arr('Result', l.sort((a, b) => a - b).map(i => h[i]), { noIdx: true }));
}
A.scenario('Several fights', '5 robots', () => run([1, 2, 3, 4, 5], [9, 3, 4, 7, 5], 'RRRLL'));
''',
)],
spec=r'''
Robots stand at different positions with a health value and a direction `L` or `R`; all move at the same speed. When two meet, the weaker one is removed and the other loses 1 health; equally strong ones are both removed. Return the health of the survivors in the original order.

**Example**
```
positions = [3,5,2,6], healths = [10,10,15,12], directions = "RLRL"  → [14]
positions = [1,2,5,6], healths = [10,10,11,11], directions = "RLRL" → []
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Like matching brackets.** Sort the robots by position. A robot moving right goes on the stack. A robot moving left fights with the top of the stack, the nearest one coming towards it, until it is removed or the stack is empty. The start positions decide only the order.

* Time: **O(n log n)** — sorting; each fight removes a robot.
* Space: **O(n)** — order, stack and health values.
''',
tc="nlogn", sc="n",
java=r'''
public class RobotCollisions {

    public List<Integer> survivedRobotsHealths(int[] positions, int[] healths, String directions) {
        int n = positions.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> positions[i]));
        int[] health = healths.clone();
        Deque<Integer> right = new ArrayDeque<>();
        for (int i : order) {
            if (directions.charAt(i) == 'R') {
                right.push(i);
                continue;
            }
            while (health[i] > 0 && !right.isEmpty()) {
                int j = right.peek(), a = health[i], b = health[j];
                health[i] = a > b ? a - 1 : 0;
                health[j] = b > a ? b - 1 : 0;
                if (health[j] == 0) right.pop();
            }
        }
        List<Integer> out = new ArrayList<>();
        for (int h : health) if (h > 0) out.add(h);
        return out;
    }
}
''',
test=r'''
class RobotCollisionsTest {

    private final RobotCollisions solution = new RobotCollisions();

    @Test
    void examples() {
        assertEquals(List.of(2, 17, 9, 15, 10), solution.survivedRobotsHealths(new int[]{5, 4, 3, 2, 1}, new int[]{2, 17, 9, 15, 10}, "RRRRR"));
        assertEquals(List.of(14), solution.survivedRobotsHealths(new int[]{3, 5, 2, 6}, new int[]{10, 10, 15, 12}, "RLRL"));
        assertEquals(List.of(), solution.survivedRobotsHealths(new int[]{1, 2, 5, 6}, new int[]{10, 10, 11, 11}, "RLRL"));
        assertEquals(List.of(3), solution.survivedRobotsHealths(new int[]{1, 2, 3}, new int[]{1, 2, 5}, "RRL"));
    }
}
''',
trace=r'''
function run(P, H, D) {
  const o = P.map((_, i) => i).sort((a, b) => P[a] - P[b]), h = H.slice(), s = []; const V = x => [A.arr('robots by position', o.map(i => (h[i] > 0 ? `${D[i] === 'R' ? '→' : '←'} ${h[i]}` : '✕')), { noIdx: true, hl: Object.fromEntries(Object.entries(x).map(([i, c]) => [o.indexOf(+i), c])) }), A.stack('moving right (health)', s.map(i => h[i]))]; A.step('Sort the robots by position. The numbers are the health values.', V({})); for (const i of o) { if (D[i] === 'R') { s.push(i); A.step(`The robot with health ${h[i]} moves right: push it.`, V({ [i]: 'cur' })); continue; } if (!s.length) { A.step(`The robot with health ${h[i]} moves left and meets nobody.`, V({ [i]: 'ok' })); continue; } while (h[i] > 0 && s.length) { const j = s.at(-1), a = h[i], b = h[j]; h[i] = a > b ? a - 1 : 0; h[j] = b > a ? b - 1 : 0; if (!h[j]) s.pop(); A.step(a === b ? `${b} meets ${a}: both are removed.` : `${b} meets ${a}: ${Math.max(a, b)} wins and drops to ${Math.max(a, b) - 1}.`, V({ [i]: h[i] ? 'ok' : 'bad', [j]: h[j] ? 'ok' : 'bad' })); } } A.step('The survivors in the original order.', A.arr('Result', h.filter(x => x > 0), { noIdx: true }));
}
A.scenario('One survivor', '4 robots', () => run([3, 5, 2, 6], [10, 10, 15, 12], 'RLRL'));
A.scenario('Several fights', '5 robots', () => run([1, 2, 3, 4, 5], [9, 3, 4, 7, 5], 'RRRLL'));
'''),

P(num=1049, slug="last-stone-weight-ii", title="Last Stone Weight II", diff="Medium", topic="Dynamic Programming", cls="LastStoneWeight",
idea="Every order of smashing gives each stone a plus or a minus, so divide the stones into two groups as equal as possible.",
vname="Subset sums up to half",
variants=[dict(
name="Try all signs",
idea="Put each stone into the first or the second group.",
approach=r'''
**Recursion over the difference.** For each stone, add it to or subtract it from the difference so far. By symmetry, one can work with absolute values.

* Time: **O(2^n)** — two choices per stone.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class LastStoneWeight {

    public int lastStoneWeightII(int[] stones) {
        return smallest(stones, 0, 0);
    }

    private int smallest(int[] stones, int i, int difference) {
        if (i == stones.length) return difference;
        return Math.min(smallest(stones, i + 1, difference + stones[i]), smallest(stones, i + 1, Math.abs(difference - stones[i])));
    }
}
''',
trace=r'''
function run(a) {
  let b = Infinity; const S = []; A.step('Give every stone a plus or a minus.', A.arr('stones', a)); (function f(i, d) { if (i === a.length) { const w = d < b; b = Math.min(b, d); A.step(`${S.map((s, k) => `${s} ${a[k]}`).join(' ').replace(/^\+ /, '')} gives ${d}${w ? ', best so far' : ''}.`, A.arr('stones', a, { hl: Object.fromEntries(S.map((s, k) => [k, s === '+' ? 'ok' : 'alt'])) }), A.vars({ best: b })); return; } S.push('+'); f(i + 1, d + a[i]); S.pop(); if (i) { S.push('−'); f(i + 1, Math.abs(d - a[i])); S.pop(); } })(0, 0); A.step(`Last stone: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('No perfect division', '[9,5,3,2]', () => run([9, 5, 3, 2]));
''',
)],
spec=r'''
Smash two stones: equal ones vanish, otherwise a stone with the difference remains. Return the smallest possible weight of the last stone (0 if none is left).

**Example**
```
[2,7,4,1,8,1]    → 1
[31,26,33,21,40] → 5
```

**Constraints**
* `1 <= stones.length <= 30`, `1 <= stones[i] <= 100`
''',
approach=r'''
**Partition problem.** The last weight is the difference of two groups of stones, and any division can be reached. Find the largest subset sum `s` that is at most half of the total; the answer is `total - 2s`. The table marks reachable sums and is updated from high to low, so that each stone is used once.

* Time: **O(n · W)** — `W` is half of the total weight.
* Space: **O(W)** — the reachable sums.
''',
tc="n2", sc="n",
java=r'''
public class LastStoneWeight {

    public int lastStoneWeightII(int[] stones) {
        int total = 0;
        for (int s : stones) total += s;
        boolean[] reachable = new boolean[total / 2 + 1];
        reachable[0] = true;
        for (int s : stones)
            for (int sum = total / 2; sum >= s; sum--) reachable[sum] |= reachable[sum - s];
        int half = total / 2;
        while (!reachable[half]) half--;
        return total - 2 * half;
    }
}
''',
test=r'''
class LastStoneWeightTest {

    private final LastStoneWeight solution = new LastStoneWeight();

    @Test
    void examples() {
        assertEquals(1, solution.lastStoneWeightII(new int[]{2, 7, 4, 1, 8, 1}));
        assertEquals(5, solution.lastStoneWeightII(new int[]{31, 26, 33, 21, 40}));
        assertEquals(3, solution.lastStoneWeightII(new int[]{3}));
        assertEquals(0, solution.lastStoneWeightII(new int[]{4, 4}));
    }
}
''',
trace=r'''
function run(a) {
  const t = a.reduce((x, y) => x + y), H = t >> 1, r = new Array(H + 1).fill(0); r[0] = 1; const V = h => A.arr('reachable sums', r.map((x, i) => (x ? i : '')), { hl: h }); A.step(`Total ${t}. Look for a group with a sum close to ${t / 2}.`, A.arr('stones', a), V({ 0: 'ok' })); a.forEach((s, k) => { const h = {}; for (let x = H; x >= s; x--) if (r[x - s] && !r[x]) { r[x] = 1; h[x] = 'ok'; } A.step(`Add stone ${s}: ${Object.keys(h).length} new sum${Object.keys(h).length === 1 ? '' : 's'}.`, A.arr('stones', a, { hl: { [k]: 'cur' } }), V(h)); }); let b = H; while (!r[b]) b--; A.step(`The best group weighs ${b}, the other one ${t - b}.`, V({ [b]: 'ok' })); A.step(`Last stone: ${t} − 2 × ${b} = ${t - 2 * b}.`, A.text('Result', t - 2 * b, 'ok'));
}
A.scenario('Six stones', '[2,7,4,1,8,1]', () => run([2, 7, 4, 1, 8, 1]));
A.scenario('No perfect division', '[5,9,3,2]', () => run([5, 9, 3, 2]));
'''),

P(num=1840, slug="maximum-building-height", title="Maximum Building Height", diff="Hard", topic="Sorting", cls="MaximumBuildingHeight",
idea="Tighten each limit by its neighbours from both sides; the peak lies between two limits.",
vname="Two passes over the limits",
variants=[dict(
name="Compare all limits with each other",
idea="The real limit of a building is the smallest value of any limit plus the distance to it.",
approach=r'''
**Direct formula.** For every restricted building, take the minimum of `height + distance` over all restrictions. Then compute the peaks between neighbours in the sorted order.

* Time: **O(r²)** — all pairs of the `r` restrictions.
* Space: **O(r)** — the real limits.
''',
tc="n2", sc="n",
java=r'''
public class MaximumBuildingHeight {

    public int maxBuilding(int n, int[][] restrictions) {
        List<int[]> limits = new ArrayList<>(List.of(restrictions));
        limits.add(new int[]{1, 0});
        limits.sort(Comparator.comparingInt(x -> x[0]));
        int best = 0, lastId = 1, lastHeight = 0;
        for (int[] a : limits) {
            int height = a[1];
            for (int[] b : limits) height = Math.min(height, b[1] + Math.abs(a[0] - b[0]));
            best = Math.max(best, (height + lastHeight + a[0] - lastId) / 2);
            lastId = a[0];
            lastHeight = height;
        }
        return Math.max(best, lastHeight + n - lastId);
    }
}
''',
trace=r'''
function run(n, R) {
  const l = [[1, 0], ...R].sort((a, b) => a[0] - b[0]), L = l.map(x => `${x[0]}: ${x[1]}`), H = []; let b = 0; A.step('Compute the real limit of each building from all others.', A.arr('building: limit', L, { noIdx: true })); l.forEach((a, i) => { const c = l.map(x => x[1] + Math.abs(x[0] - a[0])), h = Math.min(...c); H.push(h); const p = i ? Math.floor((h + H[i - 1] + a[0] - l[i - 1][0]) / 2) : 0; b = Math.max(b, p); A.step(`Building ${a[0]}: min(${c.join(', ')}) = ${h}.${i ? ` Peak before it: ${p}.` : ''}`, A.arr('building: limit', L, { noIdx: true, hl: { [i]: 'cur', [c.indexOf(h)]: 'ok' } }), A.arr('real limit', H, { noIdx: true }), A.vars({ best: b })); }); const e = H.at(-1) + n - l.at(-1)[0]; b = Math.max(b, e); A.step(`Behind the last limit: up to ${e}.`, A.vars({ best: b })); A.step(`Tallest building: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four limits', 'n = 10', () => run(10, [[5, 3], [2, 5], [7, 4], [10, 3]]));
''',
)],
spec=r'''
Buildings `1 … n` stand in a row. Building 1 has height 0, neighbouring heights differ by at most 1, and `restrictions[i] = [id, maxHeight]` limits single buildings. Return the largest possible height of the tallest building.

**Example**
```
n = 5, restrictions = [[2,1],[4,1]]                 → 2
n = 6, restrictions = []                            → 5
n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]   → 5
```

**Constraints**
* `2 <= n <= 10^9`, up to `10^5` restrictions
''',
approach=r'''
**Only restricted buildings matter.** Add `[1, 0]`, sort by id. From left to right, a limit is at most the previous one plus the distance; then the same from right to left. Now all limits can be reached at the same time. Between two of them with distance `d`, heights rise from both sides and meet at `(h1 + h2 + d) / 2`. Behind the last limit, the height rises until building `n`.

* Time: **O(r log r)** — sorting `r` restrictions.
* Space: **O(r)** — the sorted list.
''',
tc="nlogn", sc="n",
java=r'''
public class MaximumBuildingHeight {

    public int maxBuilding(int n, int[][] restrictions) {
        int r = restrictions.length + 1;
        int[][] limit = new int[r][];
        limit[0] = new int[]{1, 0};
        for (int i = 1; i < r; i++) limit[i] = restrictions[i - 1].clone();
        Arrays.sort(limit, Comparator.comparingInt(x -> x[0]));
        for (int i = 1; i < r; i++) limit[i][1] = Math.min(limit[i][1], limit[i - 1][1] + limit[i][0] - limit[i - 1][0]);
        int best = limit[r - 1][1] + n - limit[r - 1][0];
        for (int i = r - 2; i >= 0; i--) {
            int distance = limit[i + 1][0] - limit[i][0];
            limit[i][1] = Math.min(limit[i][1], limit[i + 1][1] + distance);
            best = Math.max(best, (limit[i][1] + limit[i + 1][1] + distance) / 2);
        }
        return best;
    }
}
''',
test=r'''
class MaximumBuildingHeightTest {

    private final MaximumBuildingHeight solution = new MaximumBuildingHeight();

    @Test
    void examples() {
        assertEquals(2, solution.maxBuilding(5, new int[][]{{2, 1}, {4, 1}}));
        assertEquals(5, solution.maxBuilding(6, new int[][]{}));
        assertEquals(5, solution.maxBuilding(10, new int[][]{{5, 3}, {2, 5}, {7, 4}, {10, 3}}));
        assertEquals(999999999, solution.maxBuilding(1000000000, new int[][]{}));
    }
}
''',
trace=r'''
function run(n, R) {
  const l = [[1, 0], ...R.map(x => x.slice())].sort((a, b) => a[0] - b[0]), V = h => A.arr('building: limit', l.map(x => `${x[0]}: ${x[1]}`), { noIdx: true, hl: h }); A.step('Sort the limits. Building 1 has height 0.', V({ 0: 'ok' }), A.vars({ n })); for (let i = 1; i < l.length; i++) { const m = l[i - 1][1] + l[i][0] - l[i - 1][0], c = m < l[i][1]; if (c) l[i][1] = m; A.step(`From the left, building ${l[i][0]} can reach ${m}: ${c ? 'lower the limit' : 'the limit stays'}.`, V({ [i - 1]: 'alt', [i]: c ? 'cur' : 'ok' })); } const e = l.at(-1); let b = e[1] + n - e[0]; A.step(`Behind the last limit, the height can rise to ${b}.`, V({ [l.length - 1]: 'cur' }), A.vars({ best: b })); for (let i = l.length - 2; i >= 0; i--) { const d = l[i + 1][0] - l[i][0], m = l[i + 1][1] + d, c = m < l[i][1]; if (c) l[i][1] = m; const p = Math.floor((l[i][1] + l[i + 1][1] + d) / 2); b = Math.max(b, p); A.step(`From the right, building ${l[i][0]} can have ${l[i][1]}. Peak up to building ${l[i + 1][0]}: (${l[i][1]} + ${l[i + 1][1]} + ${d}) / 2 = ${p}.`, V({ [i]: 'cur', [i + 1]: 'alt' }), A.vars({ best: b })); } A.step(`Tallest building: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four limits', 'n = 10', () => run(10, [[5, 3], [2, 5], [7, 4], [10, 3]]));
A.scenario('Low limits', 'n = 5', () => run(5, [[2, 1], [4, 1]]));
'''),

P(num=1266, slug="minimum-time-visiting-all-points", title="Minimum Time Visiting All Points", diff="Easy", topic="Math", cls="VisitAllPoints",
idea="Diagonal steps cover both directions at once, so only the larger difference counts.",
vname="Larger of the two distances",
variants=[dict(
name="Walk step by step",
idea="Move one unit in the right direction until the point is reached.",
approach=r'''
**Simulation.** In each second, both coordinates move towards the target by the sign of their difference.

* Time: **O(n · d)** — `d` is the largest distance between two points.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class VisitAllPoints {

    public int minTimeToVisitAllPoints(int[][] points) {
        int x = points[0][0], y = points[0][1], time = 0;
        for (int[] p : points) {
            while (x != p[0] || y != p[1]) {
                x += Integer.compare(p[0], x);
                y += Integer.compare(p[1], y);
                time++;
            }
        }
        return time;
    }
}
''',
trace=r'''
function run(P) {
  let [x, y] = P[0], t = 0; const T = {}; const V = q => A.grid('map (origin at the bottom left)', [...Array(6)].map((_, r) => [...Array(6)].map((_, c) => { const k = P.findIndex(p => p[0] === c && p[1] === 5 - r); return k >= 0 ? 'ABCD'[k] : ''; })), { hl: { ...T, [`${5 - y},${x}`]: 'cur' } }); A.step('Start at A.', V()); P.slice(1).forEach((p, i) => { while (x !== p[0] || y !== p[1]) { T[`${5 - y},${x}`] = 'sel'; const a = Math.sign(p[0] - x), b = Math.sign(p[1] - y); x += a; y += b; t++; A.step(`Towards ${'ABCD'[i + 1]}: a ${a && b ? 'diagonal' : 'straight'} step.`, V(), A.vars({ time: t })); } }); A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Three points', 'A, B, C', () => run([[0, 0], [2, 5], [5, 4]]));
''',
)],
spec=r'''
In one second you can move one unit horizontally, vertically or diagonally. Return the time to visit all points in the given order.

**Example**
```
[[1,1],[3,4],[-1,0]] → 7
[[3,2],[-2,2]]       → 5
```

**Constraints**
* `1 <= n <= 100`
''',
approach=r'''
**Chebyshev distance.** Between two points, go diagonally until one coordinate fits, then straight. This takes `max(|dx|, |dy|)` seconds. Add this up for all neighbours in the list.

* Time: **O(n)** — one calculation per pair of neighbours.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class VisitAllPoints {

    public int minTimeToVisitAllPoints(int[][] points) {
        int time = 0;
        for (int i = 1; i < points.length; i++) {
            int dx = Math.abs(points[i][0] - points[i - 1][0]), dy = Math.abs(points[i][1] - points[i - 1][1]);
            time += Math.max(dx, dy);
        }
        return time;
    }
}
''',
test=r'''
class VisitAllPointsTest {

    private final VisitAllPoints solution = new VisitAllPoints();

    @Test
    void examples() {
        assertEquals(7, solution.minTimeToVisitAllPoints(new int[][]{{1, 1}, {3, 4}, {-1, 0}}));
        assertEquals(5, solution.minTimeToVisitAllPoints(new int[][]{{3, 2}, {-2, 2}}));
        assertEquals(0, solution.minTimeToVisitAllPoints(new int[][]{{4, 4}}));
    }
}
''',
trace=r'''
function run(P) {
  let t = 0; const L = P.map(p => `(${p.join(', ')})`); A.step('Go from point to point.', A.arr('points', L, { noIdx: true })); for (let i = 1; i < P.length; i++) { const x = Math.abs(P[i][0] - P[i - 1][0]), y = Math.abs(P[i][1] - P[i - 1][1]); A.step(`From ${L[i - 1]} to ${L[i]}: ${x} horizontally, ${y} vertically.`, A.arr('points', L, { noIdx: true, hl: { [i - 1]: 'alt', [i]: 'cur' } }), A.vars({ time: t })); t += Math.max(x, y); A.step(`${Math.min(x, y)} diagonal and ${Math.abs(x - y)} straight steps: ${Math.max(x, y)} seconds.`, A.arr('points', L, { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ time: t })); } A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Three points', '7 seconds', () => run([[1, 1], [3, 4], [-1, 0]]));
A.scenario('Four points', 'different directions', () => run([[0, 0], [2, 5], [6, 5], [3, 1]]));
'''),

P(num=1758, slug="minimum-changes-to-make-alternating-binary-string", title="Minimum Changes To Make Alternating Binary String", diff="Easy", topic="Strings", cls="AlternatingBinaryString",
idea="A position that is wrong for one pattern is right for the other.",
vname="Count differences to one pattern",
variants=[dict(
name="DP over the last digit",
idea="Keep the cost of a valid prefix for each possible last digit.",
approach=r'''
**General method.** `zero` is the lowest cost so far if the last digit is 0, `one` if it is 1. For the next digit, 0 can only follow 1 and vice versa. This also works when the changes have different costs.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.
''',
tc="n", sc="1",
java=r'''
public class AlternatingBinaryString {

    public int minOperations(String s) {
        int zero = 0, one = 0;
        for (char c : s.toCharArray()) {
            int nextZero = one + (c == '0' ? 0 : 1), nextOne = zero + (c == '1' ? 0 : 1);
            zero = nextZero;
            one = nextOne;
        }
        return Math.min(zero, one);
    }
}
''',
trace=r'''
function run(s) {
  let z = 0, o = 0; const Z = [], O = []; A.step('Cost of an alternating prefix by its last digit.', A.chars('s', s)); [...s].forEach((c, i) => { const a = o + (c === '0' ? 0 : 1), b = z + (c === '1' ? 0 : 1), t = `Ends with 0: ${o} + ${c === '0' ? 0 : 1} = ${a}. Ends with 1: ${z} + ${c === '1' ? 0 : 1} = ${b}.`; z = a; o = b; Z.push(z); O.push(o); A.step(t, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('last digit 0', Z, { hl: { [i]: 'ok' } }), A.arr('last digit 1', O, { hl: { [i]: 'ok' } })); }); A.step(`min(${z}, ${o}) = ${Math.min(z, o)}.`, A.text('Result', Math.min(z, o), 'ok'));
}
A.scenario('Second pattern is closer', '"110010"', () => run('110010'));
''',
)],
spec=r'''
One operation changes a `0` to `1` or vice versa. Return the smallest number of operations so that no two neighbours are equal.

**Example**
```
"0100" → 1
"10"   → 0
"1111" → 2
```

**Constraints**
* `1 <= s.length <= 10^4`
''',
approach=r'''
**Two possible targets.** The result is `0101…` or `1010…`. Count the positions that differ from the first pattern. For the second pattern, exactly the other positions differ: `n - count`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class AlternatingBinaryString {

    public int minOperations(String s) {
        int wrong = 0;
        for (int i = 0; i < s.length(); i++) if (s.charAt(i) - '0' != i % 2) wrong++;
        return Math.min(wrong, s.length() - wrong);
    }
}
''',
test=r'''
class AlternatingBinaryStringTest {

    private final AlternatingBinaryString solution = new AlternatingBinaryString();

    @Test
    void examples() {
        assertEquals(1, solution.minOperations("0100"));
        assertEquals(0, solution.minOperations("10"));
        assertEquals(2, solution.minOperations("1111"));
    }
}
''',
trace=r'''
function run(s) {
  let w = 0; const h = {}, p = [...s].map((_, i) => i % 2).join(''); A.step('Compare with the pattern 0101…', A.chars('s', s), A.chars('pattern', p)); [...s].forEach((c, i) => { const b = +c !== i % 2; if (b) w++; h[i] = b ? 'bad' : 'ok'; A.step(`Position ${i}: ${b ? 'different' : 'equal'}.`, A.chars('s', s, { hl: h }), A.chars('pattern', p, { hl: { [i]: 'cur' } }), A.vars({ different: w })); }); const r = Math.min(w, s.length - w); A.step(`${w} changes for 0101…, ${s.length} − ${w} = ${s.length - w} for 1010….`, A.vars({ 'for 0101…': w, 'for 1010…': s.length - w })); A.step(`${r} operation${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('One change', '"0100"', () => run('0100'));
A.scenario('Second pattern is closer', '"110010"', () => run('110010'));
'''),

P(num=836, slug="rectangle-overlap", title="Rectangle Overlap", diff="Easy", topic="Math", cls="RectangleOverlap",
idea="Rectangles overlap exactly if their projections on both axes overlap.",
vname="Overlap in both directions",
variants=[dict(
name="Compute the common rectangle",
idea="The intersection goes from the larger start to the smaller end.",
approach=r'''
**Width and height.** The common part has the width `min(x2) - max(x1)` and the height `min(y2) - max(y1)`. Both must be positive. This version also delivers the overlapping area if it is needed.

* Time: **O(1)** — a few calculations.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class RectangleOverlap {

    public boolean isRectangleOverlap(int[] rec1, int[] rec2) {
        int left = Math.max(rec1[0], rec2[0]), right = Math.min(rec1[2], rec2[2]);
        int bottom = Math.max(rec1[1], rec2[1]), top = Math.min(rec1[3], rec2[3]);
        return left < right && bottom < top;
    }
}
''',
trace=r'''
function run(a, b) {
  const N = 6, I = (R, c, y) => c >= R[0] && c < R[2] && y >= R[1] && y < R[3], V = X => A.grid('unit squares (a, b, both)', [...Array(N)].map((_, r) => [...Array(N)].map((_, c) => (I(a, c, N - 1 - r) ? 'a' : '') + (I(b, c, N - 1 - r) ? 'b' : ''))), { hl: X ? Object.fromEntries([...Array(N * N).keys()].map(i => [`${Math.floor(i / N)},${i % N}`, I(X, i % N, N - 1 - Math.floor(i / N)) ? 'ok' : ''])) : {} }); const l = Math.max(a[0], b[0]), r = Math.min(a[2], b[2]), d = Math.max(a[1], b[1]), t = Math.min(a[3], b[3]); A.step('Compute the common part.', V()); A.step(`Left border max(${a[0]}, ${b[0]}) = ${l}, right border min(${a[2]}, ${b[2]}) = ${r}.`, V([l, 0, r, N])); A.step(`Lower border max(${a[1]}, ${b[1]}) = ${d}, upper border min(${a[3]}, ${b[3]}) = ${t}.`, V([0, d, N, t])); A.step(`Width ${r - l}, height ${t - d}.`, V([l, d, r, t])); const o = l < r && d < t; A.step(o ? `Common area ${(r - l) * (t - d)}.` : 'There is no common area.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Common corner area', '3 × 3 and 3 × 3', () => run([0, 0, 3, 3], [2, 1, 5, 4]));
A.scenario('Common edge only', 'side by side', () => run([0, 1, 2, 4], [2, 1, 5, 3]));
''',
)],
spec=r'''
A rectangle is `[x1, y1, x2, y2]` with the lower left and the upper right corner. Return whether the two rectangles share a positive area.

**Example**
```
[0,0,2,2], [1,1,3,3] → true
[0,0,1,1], [1,0,2,1] → false   (only an edge)
[0,0,1,1], [2,2,3,3] → false
```

**Constraints**
* coordinates from `-10^9` to `10^9`
''',
approach=r'''
**Two intervals.** On the x axis, `[a1, a2]` and `[b1, b2]` overlap if each begins before the other ends: `a1 < b2` and `b1 < a2`. The same must hold for y. The comparison is strict, since touching is not enough.

* Time: **O(1)** — four comparisons.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class RectangleOverlap {

    public boolean isRectangleOverlap(int[] rec1, int[] rec2) {
        return rec1[0] < rec2[2] && rec2[0] < rec1[2] && rec1[1] < rec2[3] && rec2[1] < rec1[3];
    }
}
''',
test=r'''
class RectangleOverlapTest {

    private final RectangleOverlap solution = new RectangleOverlap();

    @Test
    void examples() {
        assertTrue(solution.isRectangleOverlap(new int[]{0, 0, 2, 2}, new int[]{1, 1, 3, 3}));
        assertFalse(solution.isRectangleOverlap(new int[]{0, 0, 1, 1}, new int[]{1, 0, 2, 1}));
        assertFalse(solution.isRectangleOverlap(new int[]{0, 0, 1, 1}, new int[]{2, 2, 3, 3}));
        assertTrue(solution.isRectangleOverlap(new int[]{-1000000000, -1000000000, 1000000000, 1000000000}, new int[]{0, 0, 1, 1}));
        assertFalse(solution.isRectangleOverlap(new int[]{0, 0, 5, 1}, new int[]{1, 2, 3, 4}));
    }
}
''',
trace=r'''
function run(a, b) {
  const N = 6, V = h => A.grid('unit squares (a, b, both)', [...Array(N)].map((_, r) => [...Array(N)].map((_, c) => { const y = N - 1 - r, p = c >= a[0] && c < a[2] && y >= a[1] && y < a[3], q = c >= b[0] && c < b[2] && y >= b[1] && y < b[3]; return p && q ? 'ab' : p ? 'a' : q ? 'b' : ''; })), { hl: Object.fromEntries([...Array(N * N).keys()].map(i => { const r = Math.floor(i / N), c = i % N, y = N - 1 - r, p = c >= a[0] && c < a[2] && y >= a[1] && y < a[3], q = c >= b[0] && c < b[2] && y >= b[1] && y < b[3]; return [`${r},${c}`, p && q ? 'ok' : p ? 'sel' : q ? 'alt' : '']; })) }); A.step('Compare the two rectangles.', V(), A.vars({ a: `[${a}]`, b: `[${b}]` })); const T = [['x: a begins before b ends', a[0], b[2]], ['x: b begins before a ends', b[0], a[2]], ['y: a begins before b ends', a[1], b[3]], ['y: b begins before a ends', b[1], a[3]]]; let o = true; for (const [t, p, q] of T) { const k = p < q; A.step(`${t}: ${p} < ${q} is ${k}.`, V(), A.text('Check', k ? 'yes' : 'no', k ? 'ok' : 'bad')); o &&= k; } A.step(o ? 'All four hold: they overlap.' : 'Not all four hold: no common area.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Common corner area', '3 × 3 and 3 × 3', () => run([0, 0, 3, 3], [2, 1, 5, 4]));
A.scenario('Common edge only', 'side by side', () => run([0, 1, 2, 4], [2, 1, 5, 3]));
'''),

P(num=1502, slug="can-make-arithmetic-progression-from-sequence", title="Can Make Arithmetic Progression From Sequence", diff="Easy", topic="Array", cls="ArithmeticProgression",
idea="Minimum and maximum determine the step, and the step determines the index of every number.",
vname="Put each number at its place",
variants=[dict(
name="Sort and compare",
idea="In a progression, the sorted order has equal differences.",
approach=r'''
**Direct solution.** Sort a copy and compare each difference with the first one.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
''',
tc="nlogn", sc="n",
java=r'''
public class ArithmeticProgression {

    public boolean canMakeArithmeticProgression(int[] arr) {
        int[] a = arr.clone();
        Arrays.sort(a);
        for (int i = 2; i < a.length; i++) if (a[i] - a[i - 1] != a[1] - a[0]) return false;
        return true;
    }
}
''',
trace=r'''
function run(a) {
  A.step('The numbers in the given order.', A.arr('arr', a)); a = a.slice().sort((x, y) => x - y); const d = a[1] - a[0]; A.step(`Sort them. The first difference is ${d}.`, A.arr('sorted', a, { hl: { 0: 'ok', 1: 'ok' } })); for (let i = 2; i < a.length; i++) { const e = a[i] - a[i - 1], o = e === d; A.step(`${a[i]} − ${a[i - 1]} = ${e}${o ? '' : `, not ${d}`}.`, A.arr('sorted', a, { hl: { [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('No progression.', A.text('Result', false, 'bad')); return; } } A.step('All differences are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Possible', '[9,1,7,3,5]', () => run([9, 1, 7, 3, 5]));
A.scenario('Different steps', '[4,1,7,2]', () => run([4, 1, 7, 2]));
''',
)],
spec=r'''
Return whether the numbers can be reordered so that all neighbours have the same difference.

**Example**
```
[3,5,1] → true
[1,2,4] → false
```

**Constraints**
* `2 <= arr.length <= 1000`
''',
approach=r'''
**Cyclic placement.** The step is `(max - min) / (n - 1)` and must be a whole number. The number `x` belongs to index `(x - min) / step`; the division must work out without a remainder. Swap numbers to their places; if an equal number is already there, a duplicate has been found.

* Time: **O(n)** — each swap puts one number at its final place.
* Space: **O(1)** — in place.
''',
tc="n", sc="1",
java=r'''
public class ArithmeticProgression {

    public boolean canMakeArithmeticProgression(int[] arr) {
        int n = arr.length, min = arr[0], max = arr[0];
        for (int x : arr) {
            min = Math.min(min, x);
            max = Math.max(max, x);
        }
        if (min == max) return true;
        if ((max - min) % (n - 1) != 0) return false;
        int step = (max - min) / (n - 1);
        for (int i = 0; i < n; ) {
            if ((arr[i] - min) % step != 0) return false;
            int place = (arr[i] - min) / step;
            if (place == i) {
                i++;
                continue;
            }
            if (arr[place] == arr[i]) return false;
            int t = arr[place];
            arr[place] = arr[i];
            arr[i] = t;
        }
        return true;
    }
}
''',
test=r'''
class ArithmeticProgressionTest {

    private final ArithmeticProgression solution = new ArithmeticProgression();

    @Test
    void examples() {
        assertTrue(solution.canMakeArithmeticProgression(new int[]{3, 5, 1}));
        assertFalse(solution.canMakeArithmeticProgression(new int[]{1, 2, 4}));
        assertTrue(solution.canMakeArithmeticProgression(new int[]{7, 7, 7}));
        assertFalse(solution.canMakeArithmeticProgression(new int[]{1, 3, 3, 7}));
        assertTrue(solution.canMakeArithmeticProgression(new int[]{20, -10, 0, 10, -20}));
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const n = a.length, m = Math.min(...a), M = Math.max(...a); A.step(`Smallest ${m}, largest ${M}.`, A.arr('arr', a)); if (m === M) { A.step('All are equal.', A.text('Result', true, 'ok')); return; } if ((M - m) % (n - 1)) { A.step(`${M - m} is not divisible by ${n - 1}: there is no common step.`, A.arr('arr', a)); A.step('No progression.', A.text('Result', false, 'bad')); return; } const s = (M - m) / (n - 1); A.step(`The step must be ${M - m} / ${n - 1} = ${s}.`, A.arr('wanted', a.map((_, i) => m + i * s))); for (let i = 0; i < n;) { const x = a[i]; if ((x - m) % s) { A.step(`${x} does not fit into the progression.`, A.arr('arr', a, { hl: { [i]: 'bad' } })); A.step('No progression.', A.text('Result', false, 'bad')); return; } const p = (x - m) / s; if (p === i) { A.step(`${x} is at its place.`, A.arr('arr', a, { hl: { [i]: 'ok' } })); i++; continue; } if (a[p] === x) { A.step(`${x} belongs to index ${p}, but an equal number is there already.`, A.arr('arr', a, { hl: { [i]: 'bad', [p]: 'bad' } })); A.step('No progression.', A.text('Result', false, 'bad')); return; } [a[i], a[p]] = [a[p], a[i]]; A.step(`${x} belongs to index ${p}: swap.`, A.arr('arr', a, { hl: { [i]: 'cur', [p]: 'ok' } })); } A.step('Every number has its place.', A.text('Result', true, 'ok'));
}
A.scenario('Possible', '[9,1,7,3,5]', () => run([9, 1, 7, 3, 5]));
A.scenario('Duplicate', '[1,3,3,7]', () => run([1, 3, 3, 7]));
'''),

P(num=3170, slug="lexicographically-minimum-string-after-removing-stars", title="Lexicographically Minimum String After Removing Stars", diff="Medium", topic="Greedy", cls="ClearStars",
idea="A star removes the last occurrence of the smallest letter before it.",
vname="One stack per letter",
variants=[dict(
name="Search to the left",
idea="For each star, scan all letters before it.",
approach=r'''
**Simulation.** Walk left from the star and remember the smallest letter; with a strict comparison, the rightmost copy wins.

* Time: **O(n²)** — a scan per star.
* Space: **O(n)** — the character array.
''',
tc="n2", sc="n",
java=r'''
public class ClearStars {

    public String clearStars(String s) {
        char[] a = s.toCharArray();
        for (int i = 0; i < a.length; i++) {
            if (a[i] != '*') continue;
            int best = -1;
            for (int j = i - 1; j >= 0; j--) if (a[j] != '*' && (best < 0 || a[j] < a[best])) best = j;
            a[best] = '*';
        }
        return new String(a).replace("*", "");
    }
}
''',
trace=r'''
function run(s) {
  const a = [...s], D = {}; A.step('Go to the first star.', A.chars('s', a)); a.forEach((c, i) => { if (c !== '*') return; let b = -1; for (let j = i - 1; j >= 0; j--) if (!D[j] && (b < 0 || a[j] < a[b])) { b = j; A.step(`Going left: ${a[j]} at position ${j} is the smallest so far.`, A.chars('s', a, { hl: { ...D, [i]: 'cur', [j]: 'alt' } })); } D[i] = D[b] = 'bad'; A.step(`Remove the star and ${a[b]} at position ${b}.`, A.chars('s', a, { hl: D })); }); const r = a.filter((_, i) => !D[i]).join(''); A.step(`Remaining: "${r}".`, A.text('Result', r || '(empty)', 'ok'));
}
A.scenario('Two stars', '"bacda**"', () => run('bacda**'));
''',
)],
spec=r'''
Each `*` removes itself and one smallest letter to its left. Choose the letters so that the remaining string is lexicographically smallest, and return it.

**Example**
```
"aaba*" → "aab"
"abc"   → "abc"
```

**Constraints**
* `1 <= s.length <= 10^5`; all stars can be removed
''',
approach=r'''
**Rightmost copy.** If the smallest letter occurs several times, remove the last one: small letters at the front are worth more. Keep a stack of positions for each of the 26 letters; for a star, find the first non-empty stack and delete its top position.

* Time: **O(26 · n)** — up to 26 stacks are checked per star.
* Space: **O(n)** — the positions.
''',
tc="n", sc="n",
java=r'''
public class ClearStars {

    public String clearStars(String s) {
        List<Deque<Integer>> places = new ArrayList<>();
        for (int i = 0; i < 26; i++) places.add(new ArrayDeque<>());
        char[] a = s.toCharArray();
        for (int i = 0; i < a.length; i++) {
            if (a[i] != '*') {
                places.get(a[i] - 'a').push(i);
                continue;
            }
            int smallest = 0;
            while (places.get(smallest).isEmpty()) smallest++;
            a[places.get(smallest).pop()] = '*';
        }
        return new String(a).replace("*", "");
    }
}
''',
test=r'''
class ClearStarsTest {

    private final ClearStars solution = new ClearStars();

    @Test
    void examples() {
        assertEquals("aab", solution.clearStars("aaba*"));
        assertEquals("abc", solution.clearStars("abc"));
        assertEquals("", solution.clearStars("de**"));
        assertEquals("bcd", solution.clearStars("bacda**"));
    }
}
''',
trace=r'''
function run(s) {
  const a = [...s], P = {}, D = {}; const V = h => [A.chars('s', a, { hl: { ...D, ...h } }), A.map('positions', Object.fromEntries(Object.entries(P).sort().filter(e => e[1].length).map(([k, v]) => [k, v.join(', ')])))]; A.step('Store the positions of each letter.', V({})); a.forEach((c, i) => { if (c !== '*') { (P[c] ||= []).push(i); A.step(`Letter ${c} at position ${i}.`, V({ [i]: 'cur' })); return; } const k = Object.keys(P).filter(x => P[x].length).sort()[0], p = P[k].pop(); D[i] = 'bad'; D[p] = 'bad'; A.step(`The star removes the last ${k}, at position ${p}.`, V({ [i]: 'cur' })); }); const r = a.filter((_, i) => !D[i]).join(''); A.step(`Remaining: "${r}".`, A.text('Result', r || '(empty)', 'ok'));
}
A.scenario('Last copy of a', '"aaba*"', () => run('aaba*'));
A.scenario('Two stars', '"bacda**"', () => run('bacda**'));
'''),

P(num=3026, slug="maximum-good-subarray-sum", title="Maximum Good Subarray Sum", diff="Medium", topic="Prefix Sum", cls="GoodSubarraySum",
idea="For the last element x, the first one must be x - k or x + k; take the one with the smallest prefix sum.",
vname="Smallest prefix for each first value",
variants=[dict(
name="All pairs of ends",
idea="Extend from each start and check the last element.",
approach=r'''
**Brute force.** Keep the running sum and test the difference at every end.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class GoodSubarraySum {

    public long maximumSubarraySum(int[] nums, int k) {
        long best = Long.MIN_VALUE;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (Math.abs((long) nums[i] - nums[j]) == k) best = Math.max(best, sum);
            }
        }
        return best == Long.MIN_VALUE ? 0 : best;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = null; A.step('Extend from every start.', A.arr('nums', a), A.vars({ k })); a.forEach((x, i) => { let s = 0; const h = { [i]: 'cur' }, t = []; for (let j = i; j < a.length; j++) { s += a[j]; if (Math.abs(x - a[j]) === k) { h[j] = 'ok'; t.push(`to ${a[j]}: ${s}`); b = b === null ? s : Math.max(b, s); } } A.step(`From ${x}: ${t.join(', ') || 'no fitting end'}.`, A.arr('nums', a, { hl: h }), A.vars({ best: b ?? '–' })); }); A.step(b === null ? 'There is no good subarray.' : `Largest sum: ${b}.`, A.text('Result', b ?? 0, b === null ? 'bad' : 'ok'));
}
A.scenario('Positive and negative', 'k = 3', () => run([-1, 3, 2, 4, 5], 3));
''',
)],
spec=r'''
A subarray is good if its first and last element differ by exactly `k`. Return the largest sum of a good subarray, or 0 if there is none.

**Example**
```
[1,2,3,4,5,6], k = 1  → 11
[-1,3,2,4,5], k = 3   → 11
[-1,-2,-3,-4], k = 2  → -6
```

**Constraints**
* `2 <= nums.length <= 10^5`, `1 <= k <= 10^9`
''',
approach=r'''
**Hash map.** For each value, store the smallest prefix sum in front of one of its occurrences. The sum of a subarray is the prefix sum including the last element minus the one in front of the first. For every `x`, look up `x - k` and `x + k`, then store its own prefix.

* Time: **O(n)** — two lookups and one update per element.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class GoodSubarraySum {

    public long maximumSubarraySum(int[] nums, int k) {
        MyHashMap<Integer, Long> before = new MyHashMap<>(); // first value -> smallest prefix sum in front of it
        long sum = 0, best = Long.MIN_VALUE;
        for (int x : nums) {
            before.merge(x, sum, Math::min);
            sum += x;
            for (int first : new int[]{x - k, x + k}) {
                Long prefix = before.get(first);
                if (prefix != null) best = Math.max(best, sum - prefix);
            }
        }
        return best == Long.MIN_VALUE ? 0 : best;
    }
}
''',
test=r'''
class GoodSubarraySumTest {

    private final GoodSubarraySum solution = new GoodSubarraySum();

    @Test
    void examples() {
        assertEquals(11L, solution.maximumSubarraySum(new int[]{1, 2, 3, 4, 5, 6}, 1));
        assertEquals(11L, solution.maximumSubarraySum(new int[]{-1, 3, 2, 4, 5}, 3));
        assertEquals(-6L, solution.maximumSubarraySum(new int[]{-1, -2, -3, -4}, 2));
        assertEquals(0L, solution.maximumSubarraySum(new int[]{1, 5}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  const M = {}; let s = 0, b = null; A.step('For each value, keep the smallest prefix sum in front of it.', A.arr('nums', a), A.vars({ k })); a.forEach((x, i) => { M[x] = M[x] === undefined ? s : Math.min(M[x], s); s += x; const t = [x - k, x + k].map(f => { if (M[f] === undefined) return `${f} not seen`; const v = s - M[f]; b = b === null ? v : Math.max(b, v); return `from ${f}: ${s} − ${M[f] < 0 ? `(${M[f]})` : M[f]} = ${v}`; }); A.step(`End at ${x}: ${t.join('; ')}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map('smallest prefix by first value', M, { hl: x }), A.vars({ 'prefix sum': s, best: b ?? '–' })); }); A.step(b === null ? 'There is no good subarray.' : `Largest sum: ${b}.`, A.text('Result', b ?? 0, b === null ? 'bad' : 'ok'));
}
A.scenario('Positive and negative', 'k = 3', () => run([-1, 3, 2, 4, 5], 3));
A.scenario('Better first element', 'k = 2', () => run([3, -4, 3, 6, 5], 2));
'''),

P(num=2099, slug="find-subsequence-of-length-k-with-the-largest-sum", title="Find Subsequence of Length K With the Largest Sum", diff="Easy", topic="Heap", cls="LargestSumSubsequence",
idea="Keep the k largest elements with their indices, then restore the original order.",
vname="Heap with the k largest",
variants=[dict(
name="Remove the smallest repeatedly",
idea="Delete the smallest element until k are left.",
approach=r'''
**Simple and in order.** Deleting from a list keeps the order of the others, so no sorting is needed at the end.

* Time: **O(n · (n - k))** — a scan and a deletion per removed element.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class LargestSumSubsequence {

    public int[] maxSubsequence(int[] nums, int k) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        while (list.size() > k) list.remove(Collections.min(list));
        int[] out = new int[k];
        for (int i = 0; i < k; i++) out[i] = list.get(i);
        return out;
    }
}
''',
trace=r'''
function run(a, k) {
  const l = a.slice(); A.step(`Remove elements until ${k} are left.`, A.arr('list', l)); while (l.length > k) { const m = Math.min(...l), i = l.indexOf(m); A.step(`The smallest is ${m}.`, A.arr('list', l, { hl: { [i]: 'bad' } })); l.splice(i, 1); A.step(`${l.length} are left.`, A.arr('list', l)); } A.step(`Sum ${l.reduce((x, y) => x + y)}.`, A.arr('Result', l));
}
A.scenario('Three elements', 'k = 3', () => run([4, -2, 7, 1, 5, 3], 3));
''',
)],
spec=r'''
Return any subsequence of length `k` with the largest sum. The elements must keep their original order.

**Example**
```
[2,1,3,3], k = 2   → [3,3]
[-1,-2,3,4], k = 3 → [-1,3,4]
```

**Constraints**
* `1 <= k <= nums.length <= 1000`
''',
approach=r'''
**Min-heap of indices.** Add each index to a heap ordered by value; when it holds more than `k`, remove the smallest. Sort the remaining indices and read off the values.

* Time: **O(n log k)** — one heap operation per element.
* Space: **O(k)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class LargestSumSubsequence {

    public int[] maxSubsequence(int[] nums, int k) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.comparingInt(i -> nums[i]));
        for (int i = 0; i < nums.length; i++) {
            heap.add(i);
            if (heap.size() > k) heap.poll();
        }
        int[] out = new int[k];
        int at = 0;
        for (int i : heap.stream().sorted().toList()) out[at++] = nums[i];
        return out;
    }
}
''',
test=r'''
class LargestSumSubsequenceTest {

    private final LargestSumSubsequence solution = new LargestSumSubsequence();

    private void check(int sum, int[] nums, int k) {
        int[] out = solution.maxSubsequence(nums, k);
        assertEquals(k, out.length);
        int at = 0, total = 0;
        for (int x : nums) if (at < k && out[at] == x) total += out[at++];
        assertEquals(k, at);
        assertEquals(sum, total);
    }

    @Test
    void examples() {
        check(6, new int[]{2, 1, 3, 3}, 2);
        check(6, new int[]{-1, -2, 3, 4}, 3);
        check(7, new int[]{3, 4, 3, 3}, 2);
        check(-1, new int[]{-1}, 1);
    }
}
''',
trace=r'''
function run(a, k) {
  const h = []; A.step(`Keep the ${k} largest elements in a min-heap.`, A.arr('nums', a)); a.forEach((x, i) => { h.push(i); h.sort((p, q) => a[p] - a[q]); const d = h.length > k ? h.shift() : null; A.step(`Add ${x}${d !== null ? ` and remove the smallest, ${a[d]}` : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(h.map(j => [j, 'ok'])), ...(d !== null ? { [d]: 'bad' } : {}) } }), A.arr('heap (value at index)', h.map(j => `${a[j]} at ${j}`), { noIdx: true })); }); h.sort((p, q) => p - q); A.step('Sort the indices to restore the order.', A.arr('nums', a, { hl: Object.fromEntries(h.map(j => [j, 'ok'])) })); A.step(`Sum ${h.reduce((s, j) => s + a[j], 0)}.`, A.arr('Result', h.map(j => a[j])));
}
A.scenario('Three elements', 'k = 3', () => run([4, -2, 7, 1, 5, 3], 3));
A.scenario('Equal values', 'k = 2', () => run([2, 1, 3, 3], 2));
'''),

P(num=3191, slug="minimum-operations-to-make-binary-array-elements-equal-to-one-i", title="Minimum Operations to Make Binary Array Elements Equal to One I", diff="Medium", topic="Greedy", cls="FlipThreeToOnes",
idea="From left to right there is no choice: a 0 must be flipped by the group that starts there.",
vname="Carry the active flips",
variants=[dict(
name="Flip in a copy",
idea="Carry out each forced operation and check the last two elements.",
approach=r'''
**Simulation.** For every index that leaves room for a group, flip three elements if the value is 0. In the end, the last two elements must be 1.

* Time: **O(n)** — at most three changes per index.
* Space: **O(n)** — the copy.
''',
tc="n", sc="n",
java=r'''
public class FlipThreeToOnes {

    public int minOperations(int[] nums) {
        int[] a = nums.clone();
        int operations = 0, n = a.length;
        for (int i = 0; i + 2 < n; i++) {
            if (a[i] == 1) continue;
            for (int j = i; j < i + 3; j++) a[j] ^= 1;
            operations++;
        }
        return a[n - 2] == 1 && a[n - 1] == 1 ? operations : -1;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); let c = 0; const n = a.length; A.step('Flip the group at every 0, from left to right.', A.arr('nums', a)); for (let i = 0; i + 2 < n; i++) { if (a[i]) { A.step(`Index ${i} is 1.`, A.arr('nums', a, { hl: { [i]: 'ok' } }), A.vars({ operations: c })); continue; } for (let j = i; j < i + 3; j++) a[j] ^= 1; c++; A.step(`Index ${i} was 0: flip ${i} to ${i + 2}.`, A.arr('nums', a, { hl: { [i]: 'cur', [i + 1]: 'cur', [i + 2]: 'cur' } }), A.vars({ operations: c })); } const o = a[n - 2] && a[n - 1]; A.step(o ? 'The last two are 1 as well.' : 'One of the last two is still 0.', A.arr('nums', a, { hl: { [n - 2]: a[n - 2] ? 'ok' : 'bad', [n - 1]: a[n - 1] ? 'ok' : 'bad' } })); A.step(o ? `${c} operations.` : 'Impossible.', A.text('Result', o ? c : -1, o ? 'ok' : 'bad'));
}
A.scenario('Possible', '[0,1,1,1,0,0]', () => run([0, 1, 1, 1, 0, 0]));
A.scenario('Impossible', '[0,1,1,1]', () => run([0, 1, 1, 1]));
''',
)],
spec=r'''
One operation flips three consecutive elements of a binary array. Return the fewest operations that make all elements 1, or -1.

**Example**
```
[0,1,1,1,0,0] → 3
[0,1,1,1]     → -1
```

**Constraints**
* `3 <= nums.length <= 10^5`
''',
approach=r'''
**Greedy without changing the array.** The first element can only be changed by the first group, and so on. Whether index `i` is flipped by earlier groups depends only on the two groups starting at `i - 1` and `i - 2`. Keep these as two bits. If the current value is 0, a new group starts here, which must still fit into the array.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two bits.
''',
tc="n", sc="1",
java=r'''
public class FlipThreeToOnes {

    public int minOperations(int[] nums) {
        int operations = 0, last = 0, beforeLast = 0;
        for (int i = 0; i < nums.length; i++) {
            int now = 1 ^ nums[i] ^ last ^ beforeLast; // 1 if a group has to start here
            if (now == 1 && i + 2 >= nums.length) return -1;
            operations += now;
            beforeLast = last;
            last = now;
        }
        return operations;
    }
}
''',
test=r'''
class FlipThreeToOnesTest {

    private final FlipThreeToOnes solution = new FlipThreeToOnes();

    @Test
    void examples() {
        assertEquals(3, solution.minOperations(new int[]{0, 1, 1, 1, 0, 0}));
        assertEquals(-1, solution.minOperations(new int[]{0, 1, 1, 1}));
        assertEquals(0, solution.minOperations(new int[]{1, 1, 1}));
        assertEquals(1, solution.minOperations(new int[]{0, 0, 0}));
    }
}
''',
trace=r'''
function run(a) {
  let c = 0, p = 0, q = 0; const S = a.map(() => ''); A.step('Go from left to right and remember only the last two decisions.', A.arr('nums', a), A.arr('group starts here', S)); for (let i = 0; i < a.length; i++) { const v = a[i] ^ p ^ q, f = v ^ 1; if (f && i + 2 >= a.length) { A.step(`Index ${i} is 0 now, but no group of three fits here.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.arr('group starts here', S)); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } c += f; S[i] = f; A.step(`Index ${i}: ${a[i]} after ${p + q} flip${p + q === 1 ? '' : 's'} is ${v}. ${f ? 'Start a group here.' : 'Nothing to do.'}`, A.arr('nums', a, { hl: { [i]: f ? 'cur' : 'ok' } }), A.arr('group starts here', S, { hl: { [i]: f ? 'cur' : '', [i - 1]: 'sel', [i - 2]: 'sel' } }), A.vars({ operations: c })); q = p; p = f; } A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('Possible', '[0,1,1,1,0,0]', () => run([0, 1, 1, 1, 0, 0]));
A.scenario('Impossible', '[0,1,1,1]', () => run([0, 1, 1, 1]));
'''),

P(num=633, slug="sum-of-square-numbers", title="Sum of Square Numbers", diff="Medium", topic="Two Pointers", cls="SumOfSquareNumbers",
idea="Compare the sum of squares with c and move the pointer that brings it closer.",
vname="Close in from both sides",
variants=[dict(
name="Check the prime factors",
idea="By Fermat's theorem, primes of the form 4k + 3 must occur an even number of times.",
approach=r'''
**Number theory.** A number is a sum of two squares exactly if in its factorization every prime `p ≡ 3 (mod 4)` has an even exponent. Divide out the factors up to the square root; the rest is 1 or a prime.

* Time: **O(√c)** — trial division, often much shorter because `c` shrinks.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SumOfSquareNumbers {

    public boolean judgeSquareSum(int c) {
        for (int p = 2; (long) p * p <= c; p++) {
            int exponent = 0;
            for (; c % p == 0; c /= p) exponent++;
            if (p % 4 == 3 && exponent % 2 == 1) return false;
        }
        return c % 4 != 3;
    }
}
''',
trace=r'''
function run(c) {
  const z = c, F = []; A.step(`Factorize ${c}.`, A.vars({ rest: c })); for (let p = 2; p * p <= c; p++) { let e = 0; while (c % p === 0) { c /= p; e++; } if (!e) { A.step(`${p} is not a factor.`, A.vars({ rest: c })); continue; } F.push(`${p}^${e}`); const b = p % 4 === 3 && e % 2; A.step(`Factor ${p} with exponent ${e}; ${p} leaves ${p % 4} when divided by 4${b ? ': an odd exponent is not allowed' : ''}.`, A.arr('factors', F, { noIdx: true, hl: { [F.length - 1]: b ? 'bad' : 'ok' } }), A.vars({ rest: c })); if (b) { A.step(`${z} is not a sum of two squares.`, A.text('Result', false, 'bad')); return; } } const o = c % 4 !== 3; A.step(`The rest ${c} leaves ${c % 4} when divided by 4: ${o ? 'fine' : 'not allowed'}.`, A.arr('factors', F, { noIdx: true })); A.step(`${z} is ${o ? '' : 'not '}a sum of two squares.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Even exponent of 3', 'c = 90', () => run(90));
A.scenario('Odd exponent of 7', 'c = 140', () => run(140));
''',
)],
spec=r'''
Return whether there are integers `a` and `b` with `a² + b² = c`.

**Example**
```
5 → true   (1 + 4)
3 → false
```

**Constraints**
* `0 <= c <= 2^31 - 1`
''',
approach=r'''
**Two pointers.** Start with `a = 0` and `b = ⌊√c⌋`. If the sum is too small, only a larger `a` helps; if too large, only a smaller `b`. No possible pair is skipped. The sum needs `long`.

* Time: **O(√c)** — one of the pointers moves in each step.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SumOfSquareNumbers {

    public boolean judgeSquareSum(int c) {
        long a = 0, b = (long) Math.sqrt(c);
        while (a <= b) {
            long sum = a * a + b * b;
            if (sum == c) return true;
            if (sum < c) a++;
            else b--;
        }
        return false;
    }
}
''',
test=r'''
class SumOfSquareNumbersTest {

    private final SumOfSquareNumbers solution = new SumOfSquareNumbers();

    @Test
    void examples() {
        assertTrue(solution.judgeSquareSum(5));
        assertFalse(solution.judgeSquareSum(3));
        assertTrue(solution.judgeSquareSum(0));
        assertTrue(solution.judgeSquareSum(4));
        assertTrue(solution.judgeSquareSum(2147483600));
        assertFalse(solution.judgeSquareSum(2147483647));
    }
}
''',
trace=r'''
function run(c) {
  let a = 0, b = Math.floor(Math.sqrt(c)); const L = [...Array(b + 1).keys()]; A.step(`Numbers up to √${c}.`, A.arr('numbers', L), A.arr('squares', L.map(x => x * x))); while (a <= b) { const s = a * a + b * b; A.step(`${a}² + ${b}² = ${s}: ${s === c ? 'found' : s < c ? 'too small, raise a' : 'too large, lower b'}.`, A.arr('numbers', L, { hl: { [a]: s === c ? 'ok' : 'cur', [b]: s === c ? 'ok' : 'alt' } }), A.vars({ a, b, sum: s })); if (s === c) { A.step(`${c} is a sum of two squares.`, A.text('Result', true, 'ok')); return; } if (s < c) a++; else b--; } A.step('The pointers passed each other: no pair exists.', A.text('Result', false, 'bad'));
}
A.scenario('Found', 'c = 65', () => run(65));
A.scenario('Not possible', 'c = 43', () => run(43));
'''),

P(num=2965, slug="find-missing-and-repeated-values", title="Find Missing and Repeated Values", diff="Easy", topic="Math", cls="MissingAndRepeated",
idea="Two equations give the two unknown numbers.",
vname="Sum and sum of squares",
variants=[dict(
name="Count the numbers",
idea="Mark each number; the one with count 2 is repeated, the one with 0 is missing.",
approach=r'''
**Counters.** One counter for each number from 1 to n².

* Time: **O(n²)** — grid and counters.
* Space: **O(n²)** — the counters.
''',
tc="n2", sc="n2",
java=r'''
public class MissingAndRepeated {

    public int[] findMissingAndRepeatedValues(int[][] grid) {
        int[] count = new int[grid.length * grid.length + 1], out = new int[2];
        for (int[] row : grid) for (int x : row) count[x]++;
        for (int x = 1; x < count.length; x++) {
            if (count[x] == 2) out[0] = x;
            if (count[x] == 0) out[1] = x;
        }
        return out;
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length, c = new Array(n * n + 1).fill(0); c[0] = '–'; A.step('One counter for each number.', A.grid('grid', G), A.arr('count', c)); G.forEach((r, i) => { r.forEach(x => c[x]++); A.step(`Count row ${i}.`, A.grid('grid', G, { hl: Object.fromEntries(r.map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('count', c, { hl: Object.fromEntries(r.map(x => [x, c[x] > 1 ? 'bad' : 'ok'])) })); }); const a = c.indexOf(2), b = c.indexOf(0); A.step(`${a} has the count 2 and ${b} the count 0.`, A.arr('count', c, { hl: { [a]: 'ok', [b]: 'bad' } })); A.step('Done.', A.arr('Result', [a, b]));
}
A.scenario('Larger grid', '3 × 3', () => run([[9, 1, 7], [8, 9, 2], [3, 4, 6]]));
''',
)],
spec=r'''
An `n × n` grid contains the numbers `1 … n²`, but `a` occurs twice and `b` is missing. Return `[a, b]`.

**Example**
```
[[1,3],[2,2]]             → [2,4]
[[9,1,7],[8,9,2],[3,4,6]] → [9,5]
```

**Constraints**
* `2 <= n <= 50`
''',
approach=r'''
**Differences.** Compared with the expected sums, the sum differs by `d = a - b` and the sum of squares by `q = a² - b² = (a - b)(a + b)`. So `a + b = q / d`, and both numbers follow.

* Time: **O(n²)** — one pass over the grid.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MissingAndRepeated {

    public int[] findMissingAndRepeatedValues(int[][] grid) {
        long d = 0, q = 0, expected = 1;
        for (int[] row : grid) {
            for (int x : row) {
                d += x - expected;
                q += (long) x * x - expected * expected;
                expected++;
            }
        }
        long sum = q / d;
        return new int[]{(int) (sum + d) / 2, (int) (sum - d) / 2};
    }
}
''',
test=r'''
class MissingAndRepeatedTest {

    private final MissingAndRepeated solution = new MissingAndRepeated();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 4}, solution.findMissingAndRepeatedValues(new int[][]{{1, 3}, {2, 2}}));
        assertArrayEquals(new int[]{9, 5}, solution.findMissingAndRepeatedValues(new int[][]{{9, 1, 7}, {8, 9, 2}, {3, 4, 6}}));
        assertArrayEquals(new int[]{1, 4}, solution.findMissingAndRepeatedValues(new int[][]{{1, 1}, {2, 3}}));
    }
}
''',
trace=r'''
function run(G) {
  let d = 0, q = 0, e = 1; A.step('Compare the numbers with 1, 2, 3, …', A.grid('grid', G)); G.forEach((r, i) => { const f = e; r.forEach(x => { d += x - e; q += x * x - e * e; e++; }); A.step(`Row ${i}: subtract ${f} to ${e - 1} and their squares.`, A.grid('grid', G, { hl: Object.fromEntries(r.map((_, j) => [`${i},${j}`, 'cur'])) }), A.vars({ 'difference of sums': d, 'difference of squares': q })); }); A.step(`a − b = ${d} and (a − b)(a + b) = ${q}, so a + b = ${q / d}.`, A.vars({ 'a − b': d, 'a + b': q / d })); const a = (q / d + d) / 2, b = (q / d - d) / 2; A.step(`a = ${a} occurs twice, b = ${b} is missing.`, A.grid('grid', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.map((x, j) => [`${i},${j}`, x === a ? 'ok' : '']))) }), A.arr('Result', [a, b]));
}
A.scenario('Larger grid', '3 × 3', () => run([[9, 1, 7], [8, 9, 2], [3, 4, 6]]));
A.scenario('Small grid', '2 × 2', () => run([[1, 3], [2, 2]]));
'''),

P(num=2563, slug="count-the-number-of-fair-pairs", title="Count the Number of Fair Pairs", diff="Medium", topic="Two Pointers", cls="CountFairPairs",
idea="Pairs with a sum in the range = pairs up to upper minus pairs below lower.",
vname="Count pairs below a limit twice",
variants=[dict(
name="Test all pairs",
idea="Compute every sum.",
approach=r'''
**Brute force.** Two loops; the sums need `long` only near the limits of `int`, which `2 · 10^9` does not exceed.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CountFairPairs {

    public long countFairPairs(int[] nums, int lower, int upper) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = 0; j < i; j++) {
                int sum = nums[i] + nums[j];
                if (lower <= sum && sum <= upper) pairs++;
            }
        }
        return pairs;
    }
}
''',
trace=r'''
function run(a, lo, up) {
  let p = 0; A.step('Test each number with all before it.', A.arr('nums', a), A.vars({ lower: lo, upper: up })); for (let i = 1; i < a.length; i++) { const h = { [i]: 'cur' }; let c = 0; for (let j = 0; j < i; j++) { const o = a[i] + a[j] >= lo && a[i] + a[j] <= up; h[j] = o ? 'ok' : 'bad'; if (o) c++; } p += c; A.step(`${a[i]} has ${c} fair partner${c === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: h }), A.vars({ pairs: p })); } A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Six numbers', 'sum from 3 to 6', () => run([0, 1, 7, 4, 4, 5], 3, 6));
''',
)],
spec=r'''
Return the number of pairs `i < j` with `lower <= nums[i] + nums[j] <= upper`.

**Example**
```
[0,1,7,4,4,5], lower = 3, upper = 6 → 6
[1,7,9,2,5], lower = 11, upper = 11 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Sort, then two pointers.** The order of indices does not matter for a pair. To count pairs with a sum of at most `limit`, put one pointer at each end: if the sum of both is small enough, the left element fits with everything up to the right pointer; move left. Otherwise move right.

* Time: **O(n log n)** — sorting, then two linear passes.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class CountFairPairs {

    public long countFairPairs(int[] nums, int lower, int upper) {
        Arrays.sort(nums);
        return countUpTo(nums, upper) - countUpTo(nums, lower - 1L);
    }

    private long countUpTo(int[] nums, long limit) {
        long pairs = 0;
        for (int l = 0, r = nums.length - 1; l < r; ) {
            if ((long) nums[l] + nums[r] <= limit) pairs += r - l++;
            else r--;
        }
        return pairs;
    }
}
''',
test=r'''
class CountFairPairsTest {

    private final CountFairPairs solution = new CountFairPairs();

    @Test
    void examples() {
        assertEquals(6L, solution.countFairPairs(new int[]{0, 1, 7, 4, 4, 5}, 3, 6));
        assertEquals(1L, solution.countFairPairs(new int[]{1, 7, 9, 2, 5}, 11, 11));
        assertEquals(0L, solution.countFairPairs(new int[]{3}, 0, 10));
        assertEquals(3L, solution.countFairPairs(new int[]{-1, -1, -1}, -2, -2));
    }
}
''',
trace=r'''
function run(a, lo, up) {
  a = a.slice().sort((x, y) => x - y); A.step('Sort the numbers.', A.arr('nums', a), A.vars({ lower: lo, upper: up })); const f = m => { let p = 0, l = 0, r = a.length - 1; while (l < r) { const s = a[l] + a[r], o = s <= m; if (o) p += r - l; A.step(`Sum at most ${m}: ${a[l]} + ${a[r]} = ${s}, ${o ? `fits, so ${r - l} pair${r - l > 1 ? 's' : ''} with ${a[l]}` : 'too large'}.`, A.arr('nums', a, { range: [l, r], hl: { [l]: o ? 'ok' : 'cur', [r]: o ? 'ok' : 'bad' } }), A.vars({ pairs: p })); if (o) l++; else r--; } return p; }; const u = f(up), v = f(lo - 1); A.step(`${u} pairs up to ${up}, ${v} of them below ${lo}.`, A.vars({ 'up to upper': u, 'below lower': v })); A.step(`${u} − ${v} = ${u - v}.`, A.text('Result', u - v, 'ok'));
}
A.scenario('Six numbers', 'sum from 3 to 6', () => run([0, 1, 7, 4, 4, 5], 3, 6));
A.scenario('One exact sum', 'sum 11', () => run([1, 7, 9, 2, 5], 11, 11));
'''),

P(num=2461, slug="maximum-sum-of-distinct-subarrays-with-length-k", title="Maximum Sum of Distinct Subarrays With Length K", diff="Medium", topic="Sliding Window", cls="DistinctWindowSum",
idea="Remember the last position of each value; the window must begin after a duplicate and be at most k long.",
vname="Window that shrinks at duplicates",
variants=[dict(
name="Check every window",
idea="Collect the elements of each window in a set.",
approach=r'''
**Brute force.** Stop at the first duplicate of a window.

* Time: **O(n · k)** — `k` elements per window.
* Space: **O(k)** — the set.
''',
tc="n2", sc="n",
java=r'''
public class DistinctWindowSum {

    public long maximumSubarraySum(int[] nums, int k) {
        long best = 0;
        for (int from = 0; from + k <= nums.length; from++) {
            MyHashSet<Integer> seen = new MyHashSet<>();
            long sum = 0;
            for (int i = from; i < from + k; i++) {
                seen.add(nums[i]);
                sum += nums[i];
            }
            if (seen.size() == k) best = Math.max(best, sum);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = 0; A.step(`Check all windows of length ${k}.`, A.arr('nums', a)); for (let f = 0; f + k <= a.length; f++) { const w = a.slice(f, f + k), S = new Set(w), s = w.reduce((x, y) => x + y), o = S.size === k; if (o) b = Math.max(b, s); A.step(o ? `${w.join(' + ')} = ${s}.` : `${w.join(', ')} has a duplicate.`, A.arr('nums', a, { range: [f, f + k - 1], hl: { ...Object.fromEntries(w.map((x, j) => [f + j, w.indexOf(x) !== w.lastIndexOf(x) ? 'bad' : 'ok'])) } }), A.hashTable('set', S), A.vars({ best: b })); } A.step(b ? `Largest sum: ${b}.` : 'No window with different elements.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Duplicates at the end', 'k = 3', () => run([1, 5, 4, 2, 9, 9, 9], 3));
''',
)],
spec=r'''
Return the largest sum of a subarray of length `k` whose elements are all different, or 0.

**Example**
```
[1,5,4,2,9,9,9], k = 3 → 15
[4,4,4], k = 3         → 0
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`
''',
approach=r'''
**Moving start.** For each new element, the start must be behind its previous occurrence and at least `i - k + 1`. Subtract the elements that leave. If the window has exactly `k` elements, its sum is a candidate.

* Time: **O(n)** — each element enters and leaves once.
* Space: **O(n)** — the last positions.
''',
tc="n", sc="n",
java=r'''
public class DistinctWindowSum {

    public long maximumSubarraySum(int[] nums, int k) {
        MyHashMap<Integer, Integer> last = new MyHashMap<>();
        long sum = 0, best = 0;
        int from = 0;
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            int start = Math.max(from, Math.max(i - k + 1, last.getOrDefault(nums[i], -1) + 1));
            while (from < start) sum -= nums[from++];
            last.put(nums[i], i);
            if (i - from + 1 == k) best = Math.max(best, sum);
        }
        return best;
    }
}
''',
test=r'''
class DistinctWindowSumTest {

    private final DistinctWindowSum solution = new DistinctWindowSum();

    @Test
    void examples() {
        assertEquals(15L, solution.maximumSubarraySum(new int[]{1, 5, 4, 2, 9, 9, 9}, 3));
        assertEquals(0L, solution.maximumSubarraySum(new int[]{4, 4, 4}, 3));
        assertEquals(9L, solution.maximumSubarraySum(new int[]{9, 9}, 1));
        assertEquals(12L, solution.maximumSubarraySum(new int[]{1, 2, 1, 5, 6}, 3));
    }
}
''',
trace=r'''
function run(a, k) {
  const L = {}; let s = 0, b = 0, f = 0; A.step(`Look for ${k} different neighbours with a large sum.`, A.arr('nums', a)); a.forEach((x, i) => { s += x; const p = L[x] ?? -1, g = Math.max(f, i - k + 1, p + 1), t = p + 1 > Math.max(f, i - k + 1) ? `${x} was at ${p}: start behind it` : g > f ? 'the window would be too long: drop the first element' : 'no conflict'; while (f < g) s -= a[f++]; L[x] = i; const o = i - f + 1 === k; if (o) b = Math.max(b, s); A.step(`Add ${x}: ${t}.${o ? ` Sum ${s}.` : ''}`, A.arr('nums', a, { range: [f, i], hl: { [i]: o ? 'ok' : 'cur' } }), A.vars({ sum: s, length: i - f + 1, best: b })); }); A.step(b ? `Largest sum: ${b}.` : 'No window with different elements.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Duplicates at the end', 'k = 3', () => run([1, 5, 4, 2, 9, 9, 9], 3));
A.scenario('Restart after a duplicate', 'k = 3', () => run([3, 8, 8, 2, 5, 3], 3));
'''),

P(num=2116, slug="check-if-a-parentheses-string-can-be-valid", title="Check if a Parentheses String Can Be Valid", diff="Medium", topic="Greedy", cls="ParenthesesCanBeValid",
idea="A free position can go up or down, so keep the smallest and largest possible number of open brackets.",
vname="Range of possible balances",
variants=[dict(
name="Two stacks",
idea="Keep the positions of fixed opening and of free brackets and match them.",
approach=r'''
**Matching.** A fixed `)` is matched with a fixed `(` first, otherwise with a free position before it. At the end, each remaining fixed `(` needs a free position behind it. Free positions that are left pair up among themselves, because the length is even.

* Time: **O(n)** — each position is pushed and popped once.
* Space: **O(n)** — the stacks.
''',
tc="n", sc="n",
java=r'''
public class ParenthesesCanBeValid {

    public boolean canBeValid(String s, String locked) {
        if (s.length() % 2 == 1) return false;
        Deque<Integer> open = new ArrayDeque<>(), free = new ArrayDeque<>();
        for (int i = 0; i < s.length(); i++) {
            if (locked.charAt(i) == '0') free.push(i);
            else if (s.charAt(i) == '(') open.push(i);
            else if (!open.isEmpty()) open.pop();
            else if (!free.isEmpty()) free.pop();
            else return false;
        }
        while (!open.isEmpty() && !free.isEmpty() && open.peek() < free.peek()) {
            open.pop();
            free.pop();
        }
        return open.isEmpty();
    }
}
''',
trace=r'''
function run(s, k) {
  const M = [...s].map((c, i) => (k[i] === '1' ? c : '?')), o = [], f = []; const V = h => [A.chars('fixed or free', M, { hl: h }), A.stack('fixed (', o), A.stack('free', f)]; A.step('Match the closing brackets with positions before them.', V({})); for (let i = 0; i < s.length; i++) { let t; if (M[i] === '?') { f.push(i); t = 'free: push its position'; } else if (M[i] === '(') { o.push(i); t = 'push its position'; } else if (o.length) t = `match with the ( at ${o.pop()}`; else if (f.length) t = `match with the free position ${f.pop()}`; else { A.step(`Position ${i}, ): nothing is left to match.`, V({ [i]: 'bad' })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } A.step(`Position ${i}, ${M[i]}: ${t}.`, V({ [i]: 'cur' })); } while (o.length && f.length && o.at(-1) < f.at(-1)) { const a = o.pop(), b = f.pop(); A.step(`The ( at ${a} is closed by the free position ${b}.`, V({ [a]: 'ok', [b]: 'ok' })); } const r = !o.length; A.step(r ? 'Everything is matched; free positions form pairs.' : 'An opening bracket stays open.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Possible', '"))()))"', () => run('))()))', '010100'));
A.scenario('Bracket stays open', '"()(("', () => run('()((', '0111'));
''',
)],
spec=r'''
`locked[i] = '1'` means that `s[i]` is fixed; the other brackets may be changed freely. Return whether `s` can become a valid parentheses string.

**Example**
```
s = "))()))", locked = "010100" → true
s = "()()", locked = "0000"     → true
s = ")", locked = "0"           → false
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Two bounds.** The length must be even. For a fixed bracket, both bounds change by the same step; for a free one, the lower bound falls and the upper one rises. If the upper bound gets negative, there are too many closing brackets. A negative lower bound is raised by 2 instead of to 0, since all possible balances have the same parity. In the end, 0 must be possible.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ParenthesesCanBeValid {

    public boolean canBeValid(String s, String locked) {
        if (s.length() % 2 == 1) return false;
        int low = 0, high = 0;
        for (int i = 0; i < s.length(); i++) {
            boolean free = locked.charAt(i) == '0', open = s.charAt(i) == '(';
            low += open && !free ? 1 : -1;
            high += open || free ? 1 : -1;
            if (high < 0) return false;
            if (low < 0) low += 2;
        }
        return low == 0;
    }
}
''',
test=r'''
class ParenthesesCanBeValidTest {

    private final ParenthesesCanBeValid solution = new ParenthesesCanBeValid();

    @Test
    void examples() {
        assertTrue(solution.canBeValid("))()))", "010100"));
        assertTrue(solution.canBeValid("()()", "0000"));
        assertFalse(solution.canBeValid(")", "0"));
        assertTrue(solution.canBeValid("(((())(((())", "111111010111"));
        assertFalse(solution.canBeValid("))", "11"));
        assertFalse(solution.canBeValid("((", "11"));
    }
}
''',
trace=r'''
function run(s, k) {
  let l = 0, h = 0; const M = [...s].map((c, i) => (k[i] === '1' ? c : '?')); A.step('A question mark may become ( or ).', A.chars('s', s), A.chars('fixed or free', M)); if (s.length % 2) { A.step('The length is odd.', A.vars({ length: s.length })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } for (let i = 0; i < s.length; i++) { const c = M[i]; l += c === '(' ? 1 : -1; h += c === ')' ? -1 : 1; if (h < 0) { A.step(`${c}: even the largest balance is negative.`, A.chars('fixed or free', M, { hl: { [i]: 'bad' } }), A.vars({ low: l, high: h })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } const f = l < 0; if (f) l += 2; A.step(`${c === '?' ? 'Free: the balance can go down or up' : c === '(' ? 'Fixed (: both rise' : 'Fixed ): both fall'}. Between ${l} and ${h}${f ? ' (never below 0)' : ''}.`, A.chars('fixed or free', M, { hl: { [i]: 'cur' } }), A.vars({ low: l, high: h })); } const o = l === 0; A.step(o ? 'Balance 0 is possible at the end.' : `At least ${l} brackets stay open.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Possible', '"))()))"', () => run('))()))', '010100'));
A.scenario('Too many closing brackets', '"())(()"', () => run('())(()', '011011'));
'''),

P(num=1695, slug="maximum-erasure-value", title="Maximum Erasure Value", diff="Medium", topic="Sliding Window", cls="MaximumErasureValue",
idea="All numbers are positive, so for every right end the longest valid window has the largest sum.",
vname="Longest window without repetition by sum",
variants=[dict(
name="Start at every index",
idea="Extend from each start until a value repeats.",
approach=r'''
**Brute force.** A new set for each start.

* Time: **O(n²)** — up to `n` elements per start.
* Space: **O(n)** — the set.
''',
tc="n2", sc="n",
java=r'''
public class MaximumErasureValue {

    public int maximumUniqueSubarray(int[] nums) {
        int best = 0;
        for (int from = 0; from < nums.length; from++) {
            MyHashSet<Integer> seen = new MyHashSet<>();
            int sum = 0;
            for (int i = from; i < nums.length && !seen.contains(nums[i]); i++) {
                seen.add(nums[i]);
                sum += nums[i];
            }
            best = Math.max(best, sum);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, f) => { const S = new Set(); let i = f, s = 0; while (i < a.length && !S.has(a[i])) { S.add(a[i]); s += a[i++]; } b = Math.max(b, s); A.step(`From index ${f}: sum ${s}${i < a.length ? `, then ${a[i]} repeats` : ', up to the end'}.`, A.arr('nums', a, { range: [f, i - 1], hl: i < a.length ? { [i]: 'bad' } : {} }), A.vars({ best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One repetition', '[4,2,4,5,6]', () => run([4, 2, 4, 5, 6]));
''',
), dict(
name="Jump with last positions",
idea="Prefix sums and the last position of each value make single removals unnecessary.",
approach=r'''
**Direct jump.** The start moves at once behind the last occurrence of the current value. The sum is a difference of two prefix sums.

* Time: **O(n)** — constant work per element.
* Space: **O(n + V)** — prefix sums and positions for `V = 10^4` values.
''',
tc="n", sc="n",
java=r'''
public class MaximumErasureValue {

    public int maximumUniqueSubarray(int[] nums) {
        int[] prefix = new int[nums.length + 1], after = new int[10_001];
        int best = 0, from = 0;
        for (int i = 0; i < nums.length; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
            from = Math.max(from, after[nums[i]]);
            best = Math.max(best, prefix[i + 1] - prefix[from]);
            after[nums[i]] = i + 1;
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const p = [0], L = {}; let b = 0, f = 0; A.step('Keep prefix sums and the last position of each value.', A.arr('nums', a)); a.forEach((x, i) => { p.push(p[i] + x); const o = f; f = Math.max(f, (L[x] ?? -1) + 1); const s = p[i + 1] - p[f]; b = Math.max(b, s); A.step(`${f > o ? `${x} was at ${L[x]}: jump to ${f}. ` : ''}${p[i + 1]} − ${p[f]} = ${s}.`, A.arr('nums', a, { range: [f, i], hl: { [i]: 'cur' } }), A.arr('prefix', p, { hl: { [i + 1]: 'ok', [f]: 'alt' } }), A.vars({ best: b })); L[x] = i; }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One repetition', '[4,2,4,5,6]', () => run([4, 2, 4, 5, 6]));
''',
)],
spec=r'''
Return the largest sum of a subarray whose elements are all different.

**Example**
```
[4,2,4,5,6]         → 17   (2 + 4 + 5 + 6)
[5,2,1,2,5,2,1,2,5] → 8
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^4`
''',
approach=r'''
**Set of the window.** Before adding an element, remove elements on the left until it is no longer in the set.

* Time: **O(n)** — each element is added and removed at most once.
* Space: **O(n)** — the set.
''',
tc="n", sc="n",
java=r'''
public class MaximumErasureValue {

    public int maximumUniqueSubarray(int[] nums) {
        MyHashSet<Integer> window = new MyHashSet<>();
        int sum = 0, best = 0, from = 0;
        for (int x : nums) {
            while (window.contains(x)) {
                window.remove(nums[from]);
                sum -= nums[from++];
            }
            window.add(x);
            sum += x;
            best = Math.max(best, sum);
        }
        return best;
    }
}
''',
test=r'''
class MaximumErasureValueTest {

    private final MaximumErasureValue solution = new MaximumErasureValue();

    @Test
    void examples() {
        assertEquals(17, solution.maximumUniqueSubarray(new int[]{4, 2, 4, 5, 6}));
        assertEquals(8, solution.maximumUniqueSubarray(new int[]{5, 2, 1, 2, 5, 2, 1, 2, 5}));
        assertEquals(7, solution.maximumUniqueSubarray(new int[]{7, 7}));
    }
}
''',
trace=r'''
function run(a) {
  const S = new Set(); let s = 0, b = 0, f = 0; A.step('Grow the window to the right.', A.arr('nums', a)); a.forEach((x, i) => { const d = []; while (S.has(x)) { S.delete(a[f]); d.push(a[f]); s -= a[f++]; } S.add(x); s += x; b = Math.max(b, s); A.step(`${d.length ? `${x} is in the window: remove ${d.join(', ')}. ` : ''}Add ${x}: sum ${s}.`, A.arr('nums', a, { range: [f, i], hl: { [i]: s === b ? 'ok' : 'cur' } }), A.hashTable('window', S, { hl: x }), A.vars({ sum: s, best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One repetition', '[4,2,4,5,6]', () => run([4, 2, 4, 5, 6]));
A.scenario('Many repetitions', '9 numbers', () => run([5, 2, 1, 2, 5, 2, 1, 2, 5]));
'''),

P(num=873, slug="length-of-longest-fibonacci-subsequence", title="Length of Longest Fibonacci Subsequence", diff="Medium", topic="Multidimensional DP", cls="LongestFibonacciSubsequence",
idea="The last two elements determine the one before them, which two pointers find.",
vname="DP over the last two elements",
variants=[dict(
name="Follow every starting pair",
idea="The first two elements determine the whole sequence; look up the next one in a set.",
approach=r'''
**Hash set.** The values at least double every two steps, so a sequence has at most about 43 elements up to `10^9`. Follow each pair until the next sum is missing.

* Time: **O(n² log V)** — `V` is the largest value.
* Space: **O(n)** — the set.
''',
tc="n2", sc="n",
java=r'''
public class LongestFibonacciSubsequence {

    public int lenLongestFibSubseq(int[] arr) {
        MyHashSet<Integer> values = new MyHashSet<>();
        for (int x : arr) values.add(x);
        int best = 0;
        for (int i = 0; i < arr.length; i++) {
            for (int j = i + 1; j < arr.length; j++) {
                int a = arr[i], b = arr[j], length = 2;
                while (values.contains(a + b)) {
                    b += a;
                    a = b - a;
                    length++;
                }
                if (length > 2) best = Math.max(best, length);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const S = new Set(a); let b = 0; A.step('Follow each pair as long as the next sum exists.', A.arr('arr', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const q = [a[i], a[j]]; while (S.has(q.at(-1) + q.at(-2))) q.push(q.at(-1) + q.at(-2)); if (q.length > 2) b = Math.max(b, q.length); if (q.length > 2 || i === 0) A.step(q.length > 2 ? `${q.join(', ')}: length ${q.length}.` : `${q.join(', ')}: ${q[0] + q[1]} is missing.`, A.arr('arr', a, { hl: Object.fromEntries(a.map((x, k) => [k, q.includes(x) ? (q.length > 2 ? 'ok' : 'bad') : ''])) }), A.vars({ best: b })); } A.step(b ? `Longest: ${b}.` : 'There is no such subsequence.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Short sequences', '7 numbers', () => run([1, 3, 7, 11, 12, 14, 18]));
''',
)],
spec=r'''
`arr` is strictly increasing. Return the length of the longest subsequence of at least three elements in which each element from the third on is the sum of the two before it, or 0.

**Example**
```
[1,2,3,4,5,6,7,8]   → 5   (1,2,3,5,8)
[1,3,7,11,12,14,18] → 3
```

**Constraints**
* `3 <= arr.length <= 1000`
''',
approach=r'''
**State = pair.** `length[j][k]` is the longest sequence ending with `arr[j], arr[k]`. For the last element `arr[k]`, look for pairs `i < j` with `arr[i] + arr[j] = arr[k]` using two pointers from both ends; then `length[j][k] = length[i][j] + 1`, starting with 2 for any pair.

* Time: **O(n²)** — a linear scan per last element.
* Space: **O(n²)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class LongestFibonacciSubsequence {

    public int lenLongestFibSubseq(int[] arr) {
        int n = arr.length, best = 0;
        int[][] length = new int[n][n];
        for (int k = 2; k < n; k++) {
            for (int i = 0, j = k - 1; i < j; ) {
                int sum = arr[i] + arr[j];
                if (sum < arr[k]) i++;
                else if (sum > arr[k]) j--;
                else {
                    length[j][k] = Math.max(2, length[i][j]) + 1;
                    best = Math.max(best, length[j][k]);
                    i++;
                    j--;
                }
            }
        }
        return best;
    }
}
''',
test=r'''
class LongestFibonacciSubsequenceTest {

    private final LongestFibonacciSubsequence solution = new LongestFibonacciSubsequence();

    @Test
    void examples() {
        assertEquals(5, solution.lenLongestFibSubseq(new int[]{1, 2, 3, 4, 5, 6, 7, 8}));
        assertEquals(3, solution.lenLongestFibSubseq(new int[]{1, 3, 7, 11, 12, 14, 18}));
        assertEquals(0, solution.lenLongestFibSubseq(new int[]{1, 2, 4}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, L = {}; let b = 0; A.step('For each last element, find two earlier ones that add up to it.', A.arr('arr', a)); for (let k = 2; k < n; k++) { let i = 0, j = k - 1; const f = [], h = { [k]: 'cur' }; while (i < j) { const s = a[i] + a[j]; if (s < a[k]) i++; else if (s > a[k]) j--; else { const v = Math.max(2, L[`${a[i]}, ${a[j]}`] || 0) + 1; L[`${a[j]}, ${a[k]}`] = v; b = Math.max(b, v); f.push(`${a[i]} + ${a[j]}, length ${v}`); h[i] = h[j] = 'ok'; i++; j--; } } A.step(`${a[k]} = ${f.join('; ') || 'no sum of two earlier elements'}.`, A.arr('arr', a, { hl: h }), A.map('length by last two elements', L), A.vars({ best: b })); } A.step(b ? `Longest: ${b}.` : 'There is no such subsequence.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('One to eight', '8 numbers', () => run([1, 2, 3, 4, 5, 6, 7, 8]));
A.scenario('Short sequences', '7 numbers', () => run([1, 3, 7, 11, 12, 14, 18]));
'''),

P(num=2058, slug="find-the-minimum-and-maximum-number-of-nodes-between-critical-points", title="Find the Minimum and Maximum Number of Nodes Between Critical Points", diff="Medium", topic="Linked List", cls="CriticalPoints",
idea="The largest distance is between the first and last critical point, the smallest one between neighbours.",
vname="First, last and previous point", helpers=["ListNode"],
variants=[dict(
name="Collect all positions",
idea="Store the positions of all critical points and evaluate the list.",
approach=r'''
**Two steps.** The positions are sorted by construction. The largest distance is last minus first; the smallest is found among neighbours.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the positions.
''',
tc="n", sc="n",
java=r'''
public class CriticalPoints {

    public int[] nodesBetweenCriticalPoints(ListNode head) {
        List<Integer> points = new ArrayList<>();
        int at = 1;
        for (ListNode a = head; a.next.next != null; a = a.next, at++) {
            int x = a.val, y = a.next.val, z = a.next.next.val;
            if (y > x && y > z || y < x && y < z) points.add(at);
        }
        if (points.size() < 2) return new int[]{-1, -1};
        int smallest = Integer.MAX_VALUE;
        for (int i = 1; i < points.size(); i++) smallest = Math.min(smallest, points.get(i) - points.get(i - 1));
        return new int[]{smallest, points.getLast() - points.getFirst()};
    }
}
''',
trace=r'''
function run(a) {
  const p = []; A.step('Collect the positions of the critical points.', A.list('list', a)); for (let i = 1; i + 1 < a.length; i++) { const c = (a[i] > a[i - 1] && a[i] > a[i + 1]) || (a[i] < a[i - 1] && a[i] < a[i + 1]); if (c) p.push(i); A.step(`${a[i - 1]}, ${a[i]}, ${a[i + 1]}: ${c ? 'critical' : 'not critical'}.`, A.list('list', a, { hl: { [i - 1]: 'sel', [i + 1]: 'sel', [i]: c ? 'ok' : 'cur' } }), A.arr('positions', p, { noIdx: true })); } if (p.length < 2) { A.step('Fewer than two critical points.', A.arr('Result', [-1, -1])); return; } const d = p.slice(1).map((x, i) => x - p[i]); A.step('Distances between neighbouring points.', A.arr('positions', p, { noIdx: true }), A.arr('distances', d, { noIdx: true })); A.step('Smallest distance, and last minus first.', A.arr('Result', [Math.min(...d), p.at(-1) - p[0]]));
}
A.scenario('Three critical points', '7 nodes', () => run([5, 3, 1, 2, 5, 1, 2]));
''',
)],
spec=r'''
A node is critical if it has both neighbours and is strictly larger or strictly smaller than both. Return `[smallest, largest]` distance between two critical points, or `[-1, -1]` if there are fewer than two.

**Example**
```
[3,1]               → [-1,-1]
[5,3,1,2,5,1,2]     → [1,3]
[1,3,2,2,3,2,2,2,7] → [3,3]
```

**Constraints**
* `2 <= nodes <= 10^5`
''',
approach=r'''
**One pass.** Walk with the previous value and a position counter. At each critical point, compare the distance to the previous one with the minimum; the maximum is the distance to the first one.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CriticalPoints {

    public int[] nodesBetweenCriticalPoints(ListNode head) {
        int first = 0, last = 0, smallest = Integer.MAX_VALUE;
        ListNode node = head.next;
        for (int before = head.val, at = 1; node.next != null; at++) {
            int x = node.val, after = node.next.val;
            if (x > Math.max(before, after) || x < Math.min(before, after)) {
                if (first == 0) first = at;
                else smallest = Math.min(smallest, at - last);
                last = at;
            }
            before = x;
            node = node.next;
        }
        return first == last ? new int[]{-1, -1} : new int[]{smallest, last - first};
    }
}
''',
test=r'''
class CriticalPointsTest {

    private final CriticalPoints solution = new CriticalPoints();

    @Test
    void examples() {
        assertArrayEquals(new int[]{-1, -1}, solution.nodesBetweenCriticalPoints(ListNode.of(3, 1)));
        assertArrayEquals(new int[]{1, 3}, solution.nodesBetweenCriticalPoints(ListNode.of(5, 3, 1, 2, 5, 1, 2)));
        assertArrayEquals(new int[]{3, 3}, solution.nodesBetweenCriticalPoints(ListNode.of(1, 3, 2, 2, 3, 2, 2, 2, 7)));
        assertArrayEquals(new int[]{-1, -1}, solution.nodesBetweenCriticalPoints(ListNode.of(1, 3, 2)));
    }
}
''',
trace=r'''
function run(a) {
  let f = -1, l = -1, m = Infinity; const C = {}; A.step('Compare each inner node with both neighbours.', A.list('list', a)); for (let i = 1; i + 1 < a.length; i++) { const u = a[i] > a[i - 1] && a[i] > a[i + 1], d = a[i] < a[i - 1] && a[i] < a[i + 1]; let t = 'not critical'; if (u || d) { t = `a local ${u ? 'maximum' : 'minimum'}`; if (f < 0) f = i; else { m = Math.min(m, i - l); t += `, ${i - l} after the previous one`; } l = i; C[i] = 'ok'; } A.step(`Node ${i} with value ${a[i]}: ${t}.`, A.list('list', a, { hl: { ...C, [i]: u || d ? 'ok' : 'cur' } }), A.vars({ first: f < 0 ? '–' : f, last: l < 0 ? '–' : l, smallest: m === Infinity ? '–' : m })); } const r = f === l ? [-1, -1] : [m, l - f]; A.step(f === l ? 'Fewer than two critical points.' : `Smallest ${m}, largest ${l} − ${f} = ${l - f}.`, A.arr('Result', r));
}
A.scenario('Three critical points', '7 nodes', () => run([5, 3, 1, 2, 5, 1, 2]));
A.scenario('Equal neighbours', '9 nodes', () => run([1, 3, 2, 2, 3, 2, 2, 2, 7]));
'''),

P(num=2438, slug="range-product-queries-of-powers", title="Range Product Queries of Powers", diff="Medium", topic="Bit Manipulation", cls="PowerRangeProducts",
idea="A product of powers of two is a power of two whose exponent is the sum.",
vname="Add the exponents",
variants=[dict(
name="Multiply the range",
idea="Multiply up to 30 powers for each query.",
approach=r'''
**Direct solution.** Extract the powers bit by bit and multiply modulo `10^9 + 7`.

* Time: **O(q log n)** — up to 30 factors per query.
* Space: **O(1)** — at most 30 powers.
''',
tc="nlogn", sc="1",
java=r'''
public class PowerRangeProducts {

    public int[] productQueries(int n, int[][] queries) {
        List<Integer> powers = new ArrayList<>();
        for (int rest = n; rest > 0; rest &= rest - 1) powers.add(rest & -rest);
        int[] out = new int[queries.length];
        for (int i = 0; i < out.length; i++) {
            long product = 1;
            for (int j = queries[i][0]; j <= queries[i][1]; j++) product = product * powers.get(j) % 1_000_000_007;
            out[i] = (int) product;
        }
        return out;
    }
}
''',
trace=r'''
function run(n, Q) {
  const P = []; let r = n; A.step('Take off the lowest 1 bit again and again.', A.chars('bits', n.toString(2))); while (r) { const l = r & -r; P.push(l); r &= r - 1; A.step(`Lowest bit ${l}, rest ${r}.`, A.arr('powers', P), A.vars({ rest: r })); } const o = Q.map(([a, b]) => { const v = P.slice(a, b + 1).reduce((x, y) => x * y % 1000000007, 1); A.step(`Query ${a} to ${b}: ${P.slice(a, b + 1).join(' × ')} = ${v}.`, A.arr('powers', P, { range: [a, b], hl: Object.fromEntries([...Array(b - a + 1).keys()].map(i => [a + i, 'ok'])) })); return v; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Four powers', 'n = 15', () => run(15, [[0, 1], [2, 2], [0, 3]]));
''',
)],
spec=r'''
`powers` is the sorted array of the fewest powers of 2 that sum to `n`. For every query `[l, r]`, return `powers[l] · … · powers[r]` modulo `10^9 + 7`.

**Example**
```
n = 15, queries = [[0,1],[2,2],[0,3]] → [2,4,64]
n = 2, queries = [[0,0]]              → [2]
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^5` queries
''',
approach=r'''
**Prefix sums of exponents.** The powers are the 1 bits of `n`. Store the prefix sums of their exponents. A query needs `2^(sum of exponents)`; the sum is at most 435, so all powers of 2 up to there are computed in advance.

* Time: **O(log n + q)** — constant time per query.
* Space: **O(1)** — at most 30 prefix sums and 436 powers.
''',
tc="n", sc="1",
java=r'''
public class PowerRangeProducts {

    public int[] productQueries(int n, int[][] queries) {
        int[] prefix = new int[Integer.bitCount(n) + 1], power = new int[436];
        int count = 0;
        for (int bit = 0; bit < 30; bit++) {
            if ((n >> bit & 1) == 0) continue;
            prefix[count + 1] = prefix[count] + bit;
            count++;
        }
        power[0] = 1;
        for (int i = 1; i < power.length; i++) power[i] = 2 * power[i - 1] % 1_000_000_007;
        int[] out = new int[queries.length];
        for (int i = 0; i < out.length; i++) out[i] = power[prefix[queries[i][1] + 1] - prefix[queries[i][0]]];
        return out;
    }
}
''',
test=r'''
class PowerRangeProductsTest {

    private final PowerRangeProducts solution = new PowerRangeProducts();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 4, 64}, solution.productQueries(15, new int[][]{{0, 1}, {2, 2}, {0, 3}}));
        assertArrayEquals(new int[]{2}, solution.productQueries(2, new int[][]{{0, 0}}));
        assertArrayEquals(new int[]{8}, solution.productQueries(9, new int[][]{{0, 1}}));
        assertArrayEquals(new int[]{162830473}, solution.productQueries(508562502, new int[][]{{0, 10}}));
    }
}
''',
trace=r'''
function run(n, Q) {
  const E = [...n.toString(2)].reverse().map((b, i) => (b === '1' ? i : -1)).filter(i => i >= 0), p = [0]; A.step(`${n} is ${n.toString(2)} in binary.`, A.chars('bits', n.toString(2))); E.forEach(e => p.push(p.at(-1) + e)); A.step('Each 1 bit is a power of 2.', A.arr('powers', E.map(e => 2 ** e)), A.arr('exponents', E)); A.step('Prefix sums of the exponents.', A.arr('exponents', E), A.arr('prefix', p)); const o = Q.map(([l, r]) => { const s = p[r + 1] - p[l], v = Number(2n ** BigInt(s) % 1000000007n); A.step(`Query ${l} to ${r}: exponent ${p[r + 1]} − ${p[l]} = ${s}, product ${v}.`, A.arr('powers', E.map(e => 2 ** e), { range: [l, r] }), A.arr('prefix', p, { hl: { [r + 1]: 'ok', [l]: 'alt' } })); return v; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Four powers', 'n = 15', () => run(15, [[0, 1], [2, 2], [0, 3]]));
A.scenario('Gaps between the bits', 'n = 1354', () => run(1354, [[0, 4], [1, 3], [3, 4]]));
'''),
]
