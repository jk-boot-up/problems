"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
853: {"variants": [dict(
name="Count slower cars ahead",
idea="A car leads its own fleet if no car in front needs at least as long.",
approach=r'''
**Brute force.** Compute the arrival time without traffic. A car joins another fleet exactly if some car further ahead needs the same time or longer. Count the cars for which this is not true. To avoid rounding, compare the times with a cross product.

* Time: **O(n²)** — all pairs of cars.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CarFleet {

    public int carFleet(int target, int[] position, int[] speed) {
        int fleets = 0;
        for (int i = 0; i < position.length; i++) {
            boolean leads = true;
            for (int j = 0; j < position.length && leads; j++) {
                boolean ahead = position[j] > position[i];
                boolean slower = (long) (target - position[j]) * speed[i] >= (long) (target - position[i]) * speed[j];
                if (ahead && slower) leads = false;
            }
            if (leads) fleets++;
        }
        return fleets;
    }
}
''',
trace=r'''
function run(t, P, S) {
  const T = P.map((p, i) => (t - p) / S[i]), L = P.map((p, i) => `at ${p}: ${+T[i].toFixed(2)} h`); let c = 0; A.step('Compute the time each car needs alone.', A.arr('position', P), A.arr('speed', S), A.arr('time alone', L)); P.forEach((p, i) => { const j = P.findIndex((q, k) => q > p && T[k] >= T[i]), o = j < 0; if (o) c++; A.step(o ? `The car at ${p} catches nobody${P.some(q => q > p) ? '' : ', it is in front'}: it leads a fleet.` : `The car at ${p} catches the one from ${P[j]}, which needs ${+T[j].toFixed(2)}.`, A.arr('time alone', L, { hl: { [i]: o ? 'ok' : 'bad', ...(o ? {} : { [j]: 'sel' }) } }), A.vars({ fleets: c })); }); A.step(`${c} fleet${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Five cars', 'target 12', () => run(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]));
A.scenario('All in one fleet', 'target 100', () => run(100, [0, 2, 4], [4, 2, 1]));
''',
)], },
417: {"variants": [dict(
name="Search from every cell",
idea="Let water flow from each cell and see which oceans it reaches.",
approach=r'''
**Brute force.** A depth-first search follows neighbours that are not higher. If it reaches the upper or left border, the Pacific is reached; the lower or right border belongs to the Atlantic. Each start needs its own marks.

* Time: **O((m · n)²)** — one search per cell.
* Space: **O(m · n)** — marks and recursion.
''',
tc="n3", sc="n2",
java=r'''
public class PacificAtlanticWaterFlow {

    public List<List<Integer>> pacificAtlantic(int[][] heights) {
        List<List<Integer>> out = new ArrayList<>();
        for (int r = 0; r < heights.length; r++)
            for (int c = 0; c < heights[0].length; c++)
                if (flow(heights, r, c, new boolean[heights.length][heights[0].length]) == 3) out.add(List.of(r, c));
        return out;
    }

    private int flow(int[][] h, int r, int c, boolean[][] seen) {
        seen[r][c] = true;
        int oceans = r == 0 || c == 0 ? 1 : 0;
        if (r == h.length - 1 || c == h[0].length - 1) oceans |= 2;
        for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
            int a = r + d[0], b = c + d[1];
            if (a < 0 || b < 0 || a == h.length || b == h[0].length || seen[a][b] || h[a][b] > h[r][c]) continue;
            oceans |= flow(h, a, b, seen);
        }
        return oceans;
    }
}
''',
trace=r'''
function run(H) {
  const m = H.length, n = H[0].length, D = {}; let k = 0; A.step('Water flows to neighbours that are not higher.', A.grid('heights', H)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { const S = {}; const f = (x, y) => { S[`${x},${y}`] = 'sel'; let o = !x || !y ? 1 : 0; if (x === m - 1 || y === n - 1) o |= 2; for (const [a, b] of [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]]) if (H[a]?.[b] <= H[x][y] && !S[`${a},${b}`]) o |= f(a, b); return o; }; const o = f(r, c); if (o === 3) { D[`${r},${c}`] = 'ok'; k++; } A.step(`From (${r}, ${c}): ${o === 3 ? 'both oceans' : o === 1 ? 'only the Pacific' : o === 2 ? 'only the Atlantic' : 'no ocean'}.`, A.grid('heights', H, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.grid('both oceans', H, { hl: D })); } A.step(`${k} cells reach both.`, A.grid('Result', H, { hl: D }));
}
A.scenario('Hill in the middle', '3 × 4 heights', () => run([[1, 2, 2, 3], [3, 2, 4, 4], [2, 4, 1, 1]]));
''',
)], },
706: {"variants": [dict(
name="Array with all keys",
idea="The key is the index, and -1 means that it is absent.",
approach=r'''
**Direct addressing.** Keys go up to 10⁶, so one array with a place for each possible key is enough. There are no collisions and no hash function, but the array has its full size even for a single entry.

* Time: **O(1)** — for every method.
* Space: **O(R)** — `R` is the number of possible keys.
''',
tc="1", sc="n",
java=r'''
public class DesignHashMap {

    private final int[] values = new int[1_000_001];

    public DesignHashMap() {
        Arrays.fill(values, -1);
    }

    public void put(int key, int value) {
        values[key] = value;
    }

    public int get(int key) {
        return values[key];
    }

    public void remove(int key) {
        values[key] = -1;
    }
}
''',
trace=r'''
function run(O) {
  const a = new Array(10).fill(-1), V = h => A.arr('values (first 10 of 1,000,001)', a, { hl: h }); A.step('Every key has its own place.', V({})); for (const [o, k, v] of O) { if (o === 'put') { const u = a[k] >= 0; a[k] = v; A.step(`put ${k}: ${u ? 'overwrite with' : 'write'} ${v}.`, V({ [k]: 'ok' })); } else if (o === 'get') A.step(`get ${k}: ${a[k] < 0 ? 'absent, return -1' : `return ${a[k]}`}.`, V({ [k]: a[k] < 0 ? 'bad' : 'cur' })); else { a[k] = -1; A.step(`remove ${k}: write -1.`, V({ [k]: 'bad' })); } }
}
A.scenario('Write, read, remove', 'keys 1 to 7', () => run([['put', 1, 10], ['put', 7, 70], ['get', 1], ['get', 3], ['put', 7, 77], ['get', 7], ['remove', 1], ['get', 1]]));
''',
)], },
232: {"variants": [dict(
name="Move at each push",
idea="Keep the front on top by moving everything twice for a new element.",
approach=r'''
**Expensive insertion.** To put the new element at the bottom, move all others to a second stack, push the new one, and move them back. Reading and removing are simple, but `push` always handles the whole queue.

* Time: **O(n)** — for `push`; the other methods take O(1).
* Space: **O(n)** — both stacks.
''',
tc="n", sc="n",
java=r'''
public class MyQueue {

    private final Deque<Integer> stack = new ArrayDeque<>(), helper = new ArrayDeque<>();

    public void push(int x) {
        while (!stack.isEmpty()) helper.push(stack.pop());
        stack.push(x);
        while (!helper.isEmpty()) stack.push(helper.pop());
    }

    public int pop() {
        return stack.pop();
    }

    public int peek() {
        return stack.peek();
    }

    public boolean empty() {
        return stack.isEmpty();
    }
}
''',
trace=r'''
function run(O) {
  const S = [], H = [], V = () => [A.stack('stack', S.slice()), A.stack('helper', H.slice())]; A.step('The front of the queue is always on top.', V()); for (const [o, x] of O) { if (o === 'push') { const n = S.length; while (S.length) H.push(S.pop()); if (n) A.step(`push ${x}: move ${n} element${n > 1 ? 's' : ''} to the helper.`, V()); S.push(x); A.step(`push ${x}: put it at the bottom.`, V()); while (H.length) S.push(H.pop()); if (n) A.step('Move the others back.', V()); } else if (o === 'pop') { const y = S.pop(); A.step(`pop: ${y}.`, V()); } else A.step(`peek: ${S.at(-1)}.`, V()); }
}
A.scenario('Push and pop', 'push 1, 2, 3 · peek · pop · push 4 · pop', () => run([['push', 1], ['push', 2], ['push', 3], ['peek'], ['pop'], ['push', 4], ['pop']]));
''',
)], },
733: {"variants": [dict(
name="Recursion",
idea="Color the cell and call the method for its four neighbours.",
approach=r'''
**Depth-first search.** A call ends outside of the image or at a different color. Painting is also the mark for visited cells, so the new color must differ from the old one; otherwise, the search would never end.

* Time: **O(m · n)** — each cell is painted at most once.
* Space: **O(m · n)** — recursion depth; large images can overflow the call stack.
''',
tc="n2", sc="n",
java=r'''
public class FloodFill {

    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        if (image[sr][sc] != color) fill(image, sr, sc, image[sr][sc], color);
        return image;
    }

    private void fill(int[][] image, int r, int c, int old, int color) {
        if (r < 0 || c < 0 || r == image.length || c == image[0].length || image[r][c] != old) return;
        image[r][c] = color;
        fill(image, r - 1, c, old, color);
        fill(image, r + 1, c, old, color);
        fill(image, r, c - 1, old, color);
        fill(image, r, c + 1, old, color);
    }
}
''',
trace=r'''
function run(G, sr, sc, k) {
  G = G.map(r => r.slice()); const o = G[sr][sc]; A.step(`Replace ${o} by ${k}, beginning at (${sr}, ${sc}).`, A.grid('image', G, { hl: { [`${sr},${sc}`]: 'cur' } })); if (o === k) { A.step('The color is already right: stop at once.', A.grid('image', G)); A.step('Nothing changes.', A.vars({ painted: 0 })); A.step('Done.', A.grid('Result', G)); return; } let d = 0, m = 0; const D = {}; const f = (r, c) => { if (G[r]?.[c] !== o) return; d++; m = Math.max(m, d); G[r][c] = k; D[`${r},${c}`] = 'ok'; A.step(`Paint (${r}, ${c}).`, A.grid('image', G, { hl: { ...D, [`${r},${c}`]: 'cur' } }), A.vars({ depth: d })); f(r - 1, c); f(r + 1, c); f(r, c - 1); f(r, c + 1); d--; }; f(sr, sc); A.step(`Painted; the deepest call was at depth ${m}.`, A.grid('Result', G, { hl: D }));
}
A.scenario('Connected area', 'start (1, 1), color 2', () => run([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2));
A.scenario('Same color', 'start (0, 0), color 0', () => run([[0, 0], [0, 0]], 0, 0, 0));
''',
)], },
523: {"variants": [dict(
name="Test all parts",
idea="Extend each start and check the remainder of the sum.",
approach=r'''
**Brute force.** Only parts with at least two numbers count. The sum is kept as a remainder, so it cannot overflow.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ContinuousSubarraySum {

    public boolean checkSubarraySum(int[] nums, int k) {
        for (int start = 0; start < nums.length; start++) {
            int rest = nums[start] % k;
            for (int end = start + 1; end < nums.length; end++) {
                rest = (rest + nums[end] % k) % k;
                if (rest == 0) return true;
            }
        }
        return false;
    }
}
''',
trace=r'''
function run(a, k) {
  A.step(`Which part with two or more numbers is divisible by ${k}?`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = a[i]; for (let j = i + 1; j < a.length; j++) { s += a[j]; const o = s % k === 0; A.step(`${i} to ${j}: sum ${s}, remainder ${s % k}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'bad' } }), A.vars({ sum: s, remainder: s % k })); if (o) { A.step('Found.', A.text('Result', true, 'ok')); return; } } } A.step('No part works.', A.text('Result', false, 'bad'));
}
A.scenario('Found', '[23,2,4,6,7], k = 6', () => run([23, 2, 4, 6, 7], 6));
A.scenario('Not found', '[23,2,6,4,7], k = 13', () => run([23, 2, 6, 4, 7], 13));
''',
)], },
1091: {"after": [dict(
name="Prefer cells near the goal",
idea="A* search visits first where the shortest total way is still possible.",
approach=r'''
**Estimate the rest.** From `(r, c)`, at least `max(n-1-r, n-1-c)` more steps are needed. The heap is ordered by the length so far plus this estimate. Since the estimate is never too large, the first arrival at the goal is optimal. In open areas, far fewer cells are visited than with a plain search.

* Time: **O(n² log n)** — each cell can enter the heap; often much less.
* Space: **O(n²)** — distances and heap.
''',
tc="nlogn", sc="n2",
java=r'''
public class ShortestPathBinaryMatrix {

    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        int[][] length = new int[n][n];
        length[0][0] = 1;
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(x -> x[0]));
        heap.add(new int[]{n, 0, 0, 1});
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int r = top[1], c = top[2], steps = top[3];
            if (r == n - 1 && c == n - 1) return steps;
            if (steps > length[r][c]) continue;
            for (int a = Math.max(0, r - 1); a <= Math.min(n - 1, r + 1); a++) {
                for (int b = Math.max(0, c - 1); b <= Math.min(n - 1, c + 1); b++) {
                    if (grid[a][b] == 1 || length[a][b] > 0 && length[a][b] <= steps + 1) continue;
                    length[a][b] = steps + 1;
                    heap.add(new int[]{steps + 1 + Math.max(n - 1 - a, n - 1 - b), a, b, steps + 1});
                }
            }
        }
        return -1;
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length, L = G.map(r => r.map(() => '')), Q = [[n, 0, 0, 1]], D = {}; if (G[0][0] || G[n - 1][n - 1]) return; L[0][0] = 1; let v = 0; const V = h => [A.grid('grid', G, { hl: { ...D, ...h } }), A.grid('length', L)]; A.step(`The best possible length is ${n}.`, V({ '0,0': 'cur' })); while (Q.length) { Q.sort((x, y) => x[0] - y[0]); const [e, r, c, s] = Q.shift(); if (r === n - 1 && c === n - 1) { A.step(`The goal is reached with length ${s}.`, V({ [`${r},${c}`]: 'ok' }), A.vars({ visited: v })); A.step(`${s}.`, A.text('Result', s, 'ok')); return; } if (s > L[r][c]) continue; v++; const N = []; for (let a = Math.max(0, r - 1); a <= Math.min(n - 1, r + 1); a++) for (let b = Math.max(0, c - 1); b <= Math.min(n - 1, c + 1); b++) { if (G[a][b] || (L[a][b] !== '' && L[a][b] <= s + 1)) continue; L[a][b] = s + 1; Q.push([s + 1 + Math.max(n - 1 - a, n - 1 - b), a, b, s + 1]); N.push(`${a},${b}`); } D[`${r},${c}`] = 'sel'; A.step(`Visit (${r}, ${c}) with length ${s}, total at least ${e}: ${N.length} new neighbour${N.length === 1 ? '' : 's'}.`, V({ ...Object.fromEntries(N.map(k => [k, 'alt'])), [`${r},${c}`]: 'cur' }), A.vars({ visited: v })); } A.step('The heap is empty: no way.', A.text('Result', -1, 'bad'));
}
A.scenario('Open area', '4 × 4, one blocked cell', () => run([[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
A.scenario('Detour', '4 × 4 with a wall', () => run([[0, 0, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 0, 0]]));
A.scenario('No way', '3 × 3', () => run([[0, 1, 0], [1, 1, 0], [0, 0, 0]]));
''',
)], },
1094: {"variants": [dict(
name="Count at each boarding",
idea="The car can only become too full where somebody gets in.",
approach=r'''
**Brute force.** For the start of each trip, add the passengers of all trips that are running at this place. A trip that ends there does not count any more.

* Time: **O(n²)** — all pairs of trips.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CarPooling {

    public boolean carPooling(int[][] trips, int capacity) {
        for (int[] now : trips) {
            int passengers = 0;
            for (int[] trip : trips) if (trip[1] <= now[1] && now[1] < trip[2]) passengers += trip[0];
            if (passengers > capacity) return false;
        }
        return true;
    }
}
''',
trace=r'''
function run(T, k) {
  const N = T.map(t => `${t[0]} from ${t[1]} to ${t[2]}`); A.step('Test each place where somebody gets in.', A.arr('trips', N), A.vars({ capacity: k })); for (let i = 0; i < T.length; i++) { const x = T[i][1], R = T.map((_, j) => j).filter(j => T[j][1] <= x && x < T[j][2]), p = R.reduce((a, j) => a + T[j][0], 0); A.step(`At ${x}: ${R.map(j => T[j][0]).join(' + ')} = ${p} passengers${p > k ? ', too many' : ''}.`, A.arr('trips', N, { hl: Object.fromEntries(R.map(j => [j, p > k ? 'bad' : 'ok'])) }), A.vars({ place: x, passengers: p, capacity: k })); if (p > k) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } A.step('The car is never too full.', A.text('Result', true, 'ok'));
}
A.scenario('Too full', 'capacity 4', () => run([[2, 1, 5], [3, 3, 7]], 4));
A.scenario('Fits', 'capacity 5', () => run([[2, 1, 5], [3, 3, 7], [4, 7, 9]], 5));
''',
), dict(
name="Heap of running trips",
idea="Go through the trips by start and let passengers out in time.",
approach=r'''
**Simulation.** Sort by start. Before new passengers get in, remove all trips from the heap whose end has been reached. The heap is ordered by the end, so they are on top.

* Time: **O(n log n)** — sorting, and each trip enters and leaves the heap once.
* Space: **O(n)** — sorted copy and heap.
''',
tc="nlogn", sc="n",
java=r'''
public class CarPooling {

    public boolean carPooling(int[][] trips, int capacity) {
        int[][] sorted = trips.clone();
        Arrays.sort(sorted, Comparator.comparingInt(t -> t[1]));
        PriorityQueue<int[]> running = new PriorityQueue<>(Comparator.comparingInt(t -> t[2]));
        int passengers = 0;
        for (int[] trip : sorted) {
            while (!running.isEmpty() && running.peek()[2] <= trip[1]) passengers -= running.poll()[0];
            passengers += trip[0];
            if (passengers > capacity) return false;
            running.add(trip);
        }
        return true;
    }
}
''',
trace=r'''
function run(T, k) {
  T = T.slice().sort((a, b) => a[1] - b[1]); const N = T.map(t => `${t[0]} from ${t[1]} to ${t[2]}`), Q = []; let p = 0; const V = i => [A.arr('trips', N, { hl: { [i]: 'cur' } }), A.arr('running, by end', Q.map(t => `${t[0]} until ${t[2]}`), { noIdx: true }), A.vars({ passengers: p, capacity: k })]; A.step('Sort the trips by start.', V(-1)); for (let i = 0; i < T.length; i++) { const t = T[i]; Q.sort((a, b) => a[2] - b[2]); while (Q.length && Q[0][2] <= t[1]) { const e = Q.shift(); p -= e[0]; A.step(`At ${e[2]}, ${e[0]} passengers have left.`, V(i)); } p += t[0]; Q.push(t); Q.sort((a, b) => a[2] - b[2]); A.step(`At ${t[1]}, ${t[0]} get in: ${p} in the car.`, V(i)); if (p > k) { A.step('Too many.', A.text('Result', false, 'bad')); return; } } A.step('The car was never too full.', A.text('Result', true, 'ok'));
}
A.scenario('Too full', 'capacity 4', () => run([[2, 1, 5], [3, 3, 7]], 4));
A.scenario('Leaving and entering at one place', 'capacity 11', () => run([[3, 2, 7], [3, 7, 9], [8, 3, 9]], 11));
''',
)], },
452: {"variants": [dict(
name="Shrink the common part",
idea="Sort by start and keep the area that hits all balloons of the group.",
approach=r'''
**Intersection.** The balloons of a group share an area; its right end is the smallest right end so far. If the next balloon begins behind it, a new arrow is needed. This is the counterpart to sorting by the end.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — stack of the sort; the input is sorted in place.
''',
tc="nlogn", sc="logn",
java=r'''
public class MinimumArrows {

    public int findMinArrowShots(int[][] points) {
        Arrays.sort(points, Comparator.comparingInt(p -> p[0]));
        int arrows = 1, end = points[0][1];
        for (int[] p : points) {
            if (p[0] > end) {
                arrows++;
                end = p[1];
            } else {
                end = Math.min(end, p[1]);
            }
        }
        return arrows;
    }
}
''',
trace=r'''
function run(P) {
  P = P.slice().sort((a, b) => a[0] - b[0]); const N = P.map(p => `${p[0]}–${p[1]}`); let k = 1, s = P[0][0], e = P[0][1]; A.step('Sort by start.', A.arr('balloons', N)); P.forEach((p, i) => { const o = p[0] > e; if (o) { k++; s = p[0]; e = p[1]; } else { s = p[0]; e = Math.min(e, p[1]); } A.step(i === 0 ? `The group begins with ${N[0]}.` : o ? `${N[i]} begins too late: arrow ${k}.` : `${N[i]} fits: the common part is now ${s}–${e}.`, A.arr('balloons', N, { hl: { [i]: o ? 'alt' : 'ok' } }), A.vars({ arrows: k, 'common part': `${s}–${e}` })); }); A.step(`${k} arrows.`, A.text('Result', k, 'ok'));
}
A.scenario('Two groups', '[[10,16],[2,8],[1,6],[7,12]]', () => run([[10, 16], [2, 8], [1, 6], [7, 12]]));
A.scenario('Touching ends', '[[1,2],[2,3],[3,4],[4,5]]', () => run([[1, 2], [2, 3], [3, 4], [4, 5]]));
''',
)], },
61: {"variants": [dict(
name="One step at a time",
idea="Bring the last node to the front, k times.",
approach=r'''
**Simulation.** One rotation needs a walk to the second-last node. After `n` rotations, the list is as before, so only `k % n` are needed.

* Time: **O(n²)** — up to `n - 1` rotations with one pass each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class RotateList {

    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null) return head;
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        for (int round = k % n; round > 0; round--) {
            ListNode beforeLast = head;
            while (beforeLast.next.next != null) beforeLast = beforeLast.next;
            ListNode last = beforeLast.next;
            beforeLast.next = null;
            last.next = head;
            head = last;
        }
        return head;
    }
}
''',
trace=r'''
function run(L, k) {
  const n = L.length, m = k % n; A.step(`${n} nodes: ${k} rotation${k > 1 ? 's' : ''} ${m === k ? 'are needed' : `are the same as ${m}`}.`, A.list('list', L)); for (let r = 1; r <= m; r++) { A.step(`Rotation ${r}: walk to ${L[n - 2]}, before the last node.`, A.list('list', L, { hl: { [n - 2]: 'cur', [n - 1]: 'sel' } })); L = [L[n - 1], ...L.slice(0, -1)]; A.step(`${L[0]} becomes the new head.`, A.list('list', L, { hl: { 0: 'ok' } })); } A.step('Done.', A.list('Result', L));
}
A.scenario('Two rotations', 'k = 2', () => run([1, 2, 3, 4, 5], 2));
A.scenario('More rotations than nodes', 'k = 4', () => run([0, 1, 2], 4));
''',
)], },
100: {"variants": [dict(
name="Queue of pairs",
idea="Compare the nodes level by level without recursion.",
approach=r'''
**Breadth-first search.** The queue holds pairs of places that must be equal. Two empty places are fine; one empty place or different values end the comparison. The children are added in the same order for both trees.

* Time: **O(n)** — each pair is compared once.
* Space: **O(w)** — the widest level.
''',
tc="n", sc="n",
java=r'''
public class SameTree {

    public boolean isSameTree(TreeNode p, TreeNode q) {
        LinkedList<TreeNode> queue = new LinkedList<>();
        queue.add(p);
        queue.add(q);
        while (!queue.isEmpty()) {
            TreeNode a = queue.poll(), b = queue.poll();
            if (a == null && b == null) continue;
            if (a == null || b == null || a.val != b.val) return false;
            queue.add(a.left);
            queue.add(b.left);
            queue.add(a.right);
            queue.add(b.right);
        }
        return true;
    }
}
''',
trace=r'''
function run(x, y) {
  const P = A.mkTree(x), Q = A.mkTree(y), q = [[P, Q]]; const V = (a, b, c) => [A.tree('p', P, { hl: a ? { [a.id]: c } : {} }), A.tree('q', Q, { hl: b ? { [b.id]: c } : {} }), A.arr('queue', q.map(([m, n]) => `${m ? m.val : 'empty'} and ${n ? n.val : 'empty'}`), { noIdx: true })]; A.step('Begin with both roots.', V(null, null, 'cur')); while (q.length) { const [a, b] = q.shift(); if (!a && !b) { A.step('Two empty places: equal.', V(null, null, 'cur')); continue; } if (!a || !b || a.val !== b.val) { A.step(`${a ? a.val : 'Empty'} and ${b ? b.val : 'empty'} differ.`, V(a, b, 'bad')); A.step('Different trees.', A.text('Result', false, 'bad')); return; } q.push([a.left, b.left], [a.right, b.right]); A.step(`${a.val} and ${b.val} are equal: add their children.`, V(a, b, 'ok')); } A.step('All pairs are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Equal trees', '[1,2,3] twice', () => run([1, 2, 3], [1, 2, 3]));
A.scenario('Mirrored shape', '[1,2] and [1,null,2]', () => run([1, 2], [1, null, 2]));
''',
)], },
66: {"variants": [dict(
name="Convert to a large integer",
idea="Read the digits as a number, add 1, and split it again.",
approach=r'''
**Library arithmetic.** The number can have 100 digits, so `long` is not enough. The conversion between text and number costs more than the addition itself.

* Time: **O(n²)** — conversion of a long number from and to decimal text.
* Space: **O(n)** — text and number.
''',
tc="n2", sc="n",
java=r'''
public class PlusOne {

    public int[] plusOne(int[] digits) {
        StringBuilder text = new StringBuilder();
        for (int d : digits) text.append(d);
        java.math.BigInteger next = new java.math.BigInteger(text.toString()).add(java.math.BigInteger.ONE);
        return next.toString().chars().map(c -> c - '0').toArray();
    }
}
''',
trace=r'''
function run(D) {
  let t = ''; A.step('Join the digits to a text.', A.arr('digits', D)); D.forEach((d, i) => { t += d; A.step(`Append ${d}.`, A.arr('digits', D, { hl: { [i]: 'cur' } }), A.text('text', t)); }); const s = String(BigInt(t) + 1n); A.step(`${t} + 1 = ${s}.`, A.text('sum', s)); A.step('Split into digits.', A.arr('Result', [...s].map(Number)));
}
A.scenario('Carry', '[1,2,9,9]', () => run([1, 2, 9, 9]));
A.scenario('Only nines', '[9,9,9]', () => run([9, 9, 9]));
''',
)], },
63: {"variants": [dict(
name="Recursion",
idea="Add the ways from the cell above and from the cell on the left.",
approach=r'''
**Direct translation.** An obstacle or a cell outside of the grid has no way. The start has exactly one. The same cells are computed for every way that leads through them.

* Time: **O(2^(m+n))** — two calls per cell.
* Space: **O(m + n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class UniquePathsII {

    public int uniquePathsWithObstacles(int[][] obstacleGrid) {
        return ways(obstacleGrid, obstacleGrid.length - 1, obstacleGrid[0].length - 1);
    }

    private int ways(int[][] grid, int r, int c) {
        if (r < 0 || c < 0 || grid[r][c] == 1) return 0;
        if (r == 0 && c == 0) return 1;
        return ways(grid, r - 1, c) + ways(grid, r, c - 1);
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, P = {}; let w = 0; A.step('Go back from the goal to the start.', A.grid('grid', G)); const V = (h) => [A.grid('grid', G, { hl: { ...P, ...h } }), A.vars({ ways: w })]; const f = (r, c) => { if (r < 0 || c < 0) return; const k = `${r},${c}`; if (G[r][c]) { A.step(`Obstacle at (${r}, ${c}).`, V({ [k]: 'bad' })); return; } P[k] = 'sel'; if (!r && !c) { w++; A.step(`The start is reached: way ${w}.`, V(Object.fromEntries(Object.keys(P).map(x => [x, 'ok'])))); } else { A.step(`At (${r}, ${c}): look up and left.`, V({ [k]: 'cur' })); f(r - 1, c); f(r, c - 1); } delete P[k]; }; f(m - 1, n - 1); A.step(`${w} way${w === 1 ? '' : 's'}.`, A.text('Result', w, w ? 'ok' : 'bad'));
}
A.scenario('Obstacle in the middle', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [0, 0, 0]]));
A.scenario('Wall with a gap', '3 × 3', () => run([[0, 0, 0], [1, 1, 0], [0, 0, 0]]));
''',
)], },
328: {"variants": [dict(
name="Collect in two passes",
idea="Put the nodes at odd positions into a list first, then those at even ones.",
approach=r'''
**New order in an array.** Store all nodes, take every second one from index 0, then every second one from index 1, and link them in this order.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the list of nodes.
''',
tc="n", sc="n",
java=r'''
public class OddEvenLinkedList {

    public ListNode oddEvenList(ListNode head) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int start = 0; start < 2; start++) {
            for (int i = start; i < nodes.size(); i += 2) {
                tail.next = nodes.get(i);
                tail = tail.next;
            }
        }
        tail.next = null;
        return dummy.next;
    }
}
''',
trace=r'''
function run(L) {
  const O = []; A.step('Store all nodes.', A.arr('nodes', L)); for (const s of [0, 1]) for (let i = s; i < L.length; i += 2) { O.push(L[i]); A.step(`${s ? 'Even' : 'Odd'} position ${i + 1}: append ${L[i]}.`, A.arr('nodes', L, { hl: { [i]: s ? 'alt' : 'cur' } }), A.list('new list', O, { hl: { [O.length - 1]: 'ok' } })); } A.step('The last node points to nothing.', A.list('Result', O));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
A.scenario('Values in any order', '2→1→3→5', () => run([2, 1, 3, 5]));
''',
)], },
279: {"variants": [dict(
name="Recursion",
idea="Subtract each possible square and solve the rest.",
approach=r'''
**Direct translation.** The number of squares for `n` is 1 plus the smallest result for `n - s·s`. The same rests are solved again and again.

* Time: **O(√nⁿ)** — an upper bound; up to `√n` calls per level.
* Space: **O(n)** — recursion depth, if only ones are subtracted.
''',
tc="exp", sc="n",
java=r'''
public class PerfectSquares {

    public int numSquares(int n) {
        if (n == 0) return 0;
        int best = n;
        for (int s = 1; s * s <= n; s++) best = Math.min(best, 1 + numSquares(n - s * s));
        return best;
    }
}
''',
trace=r'''
function run(n) {
  let c = 0; const C = {}, B = {}, Q = [], b = x => { if (x in B) return B[x]; if (!x) return (B[x] = []); let r = null; for (let s = 1; s * s <= x; s++) { const y = b(x - s * s); if (!r || y.length + 1 < r.length) r = [s * s, ...y]; } return (B[x] = r); }; const f = x => { c++; C[x] = (C[x] || 0) + 1; for (let s = 1; s * s <= x; s++) f(x - s * s); }; f(n); A.step(`Which squares can be subtracted from ${n}?`, A.vars({ n })); for (let x = 1; x <= n; x++) { const O = []; for (let s = 1; s * s <= x; s++) O.push(`${s * s} + rest ${x - s * s}`); A.step(`Rest ${x} is solved ${C[x] || 0} time${C[x] === 1 ? '' : 's'}: best ${b(x).join(' + ')}.`, A.arr('choices', O, { noIdx: true }), A.vars({ rest: x, squares: b(x).length })); } A.step(`${c} calls in total.`, A.vars({ calls: c })); A.step(`${n} = ${b(n).join(' + ')}.`, A.text('Result', b(n).length, 'ok'));
}
A.scenario('Large square is not best', 'n = 12', () => run(12));
''',
)], "after": [dict(
name="Theorem of Lagrange",
idea="Four squares are always enough, so test the cases 1, 2 and 4 directly.",
approach=r'''
**Number theory.** Every number is the sum of at most four squares. Exactly four are needed only for numbers of the form `4ᵃ · (8b + 7)`. A square needs one, and a sum of two squares can be found by trying the first one. Everything else needs three.

* Time: **O(√n)** — trying one square; the class shown in the chart is the next larger one.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PerfectSquares {

    public int numSquares(int n) {
        if (isSquare(n)) return 1;
        int rest = n;
        while (rest % 4 == 0) rest /= 4;
        if (rest % 8 == 7) return 4;
        for (int s = 1; s * s <= n; s++) if (isSquare(n - s * s)) return 2;
        return 3;
    }

    private boolean isSquare(int x) {
        int root = (int) Math.sqrt(x);
        return root * root == x;
    }
}
''',
trace=r'''
function run(n) {
  const q = x => Number.isInteger(Math.sqrt(x)); A.step(`At most four squares are needed for ${n}.`, A.vars({ n })); if (q(n)) { A.step(`${n} is ${Math.sqrt(n)}².`, A.vars({ root: Math.sqrt(n) })); A.step('One square.', A.text('Result', 1, 'ok')); return; } A.step(`${n} is no square.`, A.vars({ root: Math.sqrt(n).toFixed(3) })); let r = n; while (r % 4 === 0) { r /= 4; A.step(`Divide by 4: ${r}.`, A.vars({ rest: r })); } A.step(`${r} mod 8 = ${r % 8}${r % 8 === 7 ? ': four squares are necessary' : ': fewer than four are enough'}.`, A.vars({ rest: r, 'mod 8': r % 8 })); if (r % 8 === 7) { A.step('Four squares.', A.text('Result', 4, 'ok')); return; } for (let s = 1; s * s <= n; s++) { const o = q(n - s * s); A.step(`${n} - ${s * s} = ${n - s * s}: ${o ? 'a square' : 'no square'}.`, A.vars({ first: s * s, second: n - s * s })); if (o) { A.step('Two squares.', A.text('Result', 2, 'ok')); return; } } A.step('Only three is left.', A.text('Result', 3, 'ok'));
}
A.scenario('Three squares', 'n = 12', () => run(12));
A.scenario('Two squares', 'n = 13', () => run(13));
A.scenario('Four squares', 'n = 28', () => run(28));
''',
)], },
235: {"variants": [dict(
name="Compare both paths",
idea="Collect the way to each node and find the last common entry.",
approach=r'''
**Two lists.** The search path from the root to a node is unique. Both paths begin equally; the last node they share is the lowest common ancestor.

* Time: **O(h)** — two paths; O(n) for a chain.
* Space: **O(h)** — both paths.
''',
tc="n", sc="n",
java=r'''
public class LowestCommonAncestorBST {

    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        List<TreeNode> a = path(root, p.val), b = path(root, q.val);
        int i = 0;
        while (i + 1 < Math.min(a.size(), b.size()) && a.get(i + 1) == b.get(i + 1)) i++;
        return a.get(i);
    }

    private List<TreeNode> path(TreeNode node, int target) {
        List<TreeNode> path = new ArrayList<>(List.of(node));
        while (node.val != target) {
            node = target < node.val ? node.left : node.right;
            path.add(node);
        }
        return path;
    }
}
''',
trace=r'''
function run(V, p, q) {
  const R = A.mkTree(V), W = []; A.step('Search both nodes from the root.', A.tree('tree', R)); for (const t of [p, q]) { const P = []; let x = R; for (;;) { P.push(x); A.step(x.val === t ? `${t} found.` : `${t} is ${t < x.val ? 'smaller' : 'larger'} than ${x.val}: go ${t < x.val ? 'left' : 'right'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(k => [k.id, 'sel'])), [x.id]: x.val === t ? 'ok' : 'cur' } }), A.arr(`path to ${t}`, P.map(k => k.val), { noIdx: true })); if (x.val === t) break; x = t < x.val ? x.left : x.right; } W.push(P); } let i = 0; while (i + 1 < Math.min(W[0].length, W[1].length) && W[0][i + 1] === W[1][i + 1]) i++; const H = Object.fromEntries([...Array(i + 1).keys()].map(k => [k, 'ok'])); A.step('Compare the paths from the left.', A.arr(`path to ${p}`, W[0].map(k => k.val), { hl: H }), A.arr(`path to ${q}`, W[1].map(k => k.val), { hl: H })); A.step(`The last common node is ${W[0][i].val}.`, A.tree('tree', R, { hl: { [W[0][i].id]: 'ok' } }), A.text('Result', W[0][i].val, 'ok'));
}
A.scenario('Deep split', 'p = 3, q = 5', () => run([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 3, 5));
A.scenario('One node above the other', 'p = 2, q = 4', () => run([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 2, 4));
''',
)], },
450: {"variants": [dict(
name="Rebuild from the values",
idea="Read all values in order, leave out the key, and build a balanced tree.",
approach=r'''
**New tree.** An in-order walk returns the values sorted. The middle value of the rest becomes the root, and both halves become its subtrees. This is correct, but touches every node, although only one should disappear.

* Time: **O(n)** — read and build all nodes.
* Space: **O(n)** — the values and the new tree.
''',
tc="n", sc="n",
java=r'''
public class DeleteNodeInBST {

    public TreeNode deleteNode(TreeNode root, int key) {
        List<Integer> values = new ArrayList<>();
        collect(root, key, values);
        return build(values, 0, values.size());
    }

    private void collect(TreeNode node, int key, List<Integer> values) {
        if (node == null) return;
        collect(node.left, key, values);
        if (node.val != key) values.add(node.val);
        collect(node.right, key, values);
    }

    private TreeNode build(List<Integer> values, int from, int end) {
        if (from == end) return null;
        int middle = (from + end) >>> 1;
        TreeNode node = new TreeNode(values.get(middle));
        node.left = build(values, from, middle);
        node.right = build(values, middle + 1, end);
        return node;
    }
}
''',
trace=r'''
function run(T, k) {
  const R = A.mkTree(T), V = [], D = {}; A.step(`Read the values in order without ${k}.`, A.tree('tree', R)); const c = x => { if (!x) return; c(x.left); const o = x.val === k; if (!o) V.push(x.val); D[x.id] = o ? 'bad' : 'ok'; A.step(o ? `Leave out ${k}.` : `Collect ${x.val}.`, A.tree('tree', R, { hl: { ...D, [x.id]: o ? 'bad' : 'cur' } }), A.arr('values', V)); c(x.right); }; c(R); const N = { r: null }; const b = (f, e, set) => { if (f === e) return; const m = (f + e) >> 1, x = A.node(V[m]); set(x); A.step(`The middle ${V[m]} becomes a root.`, A.arr('values', V, { range: [f, e - 1], hl: { [m]: 'cur' } }), A.tree('new tree', N.r, { hl: { [x.id]: 'ok' } })); b(f, m, y => (x.left = y)); b(m + 1, e, y => (x.right = y)); }; b(0, V.length, x => (N.r = x)); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Two children', 'delete 3', () => run([5, 3, 6, 2, 4, null, 7], 3));
A.scenario('Delete the root', 'delete 5', () => run([5, 3, 6], 5));
''',
)], },
1584: {"variants": [dict(
name="Sort all connections",
idea="Kruskal's algorithm: take the shortest connection that joins two groups.",
approach=r'''
**Union-find.** List all pairs with their distance and sort them. A connection inside one group would be superfluous. After `n - 1` connections, all points belong together. The list of all pairs is large here, since every pair is possible.

* Time: **O(n² log n)** — sorting `n(n-1)/2` pairs.
* Space: **O(n²)** — the pairs.
''',
tc="nlogn", sc="n2",
java=r'''
public class MinCostConnectPoints {

    public int minCostConnectPoints(int[][] points) {
        int n = points.length, total = 0;
        List<int[]> pairs = new ArrayList<>();
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                pairs.add(new int[]{Math.abs(points[i][0] - points[j][0]) + Math.abs(points[i][1] - points[j][1]), i, j});
        pairs.sort(Comparator.comparingInt(p -> p[0]));
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int[] p : pairs) {
            int a = find(parent, p[1]), b = find(parent, p[2]);
            if (a == b) continue;
            parent[a] = b;
            total += p[0];
        }
        return total;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
trace=r'''
function run(P) {
  const n = P.length, E = []; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) E.push([Math.abs(P[i][0] - P[j][0]) + Math.abs(P[i][1] - P[j][1]), i, j]); E.sort((a, b) => a[0] - b[0]); const mx = Math.max(...P.map(p => p[0])), my = Math.max(...P.map(p => p[1])), nx = Math.min(...P.map(p => p[0])), ny = Math.min(...P.map(p => p[1])); const N = P.map((p, i) => ({ id: i, label: String(i), x: 40 + (p[0] - nx) / (mx - nx || 1) * 280, y: 170 - (p[1] - ny) / (my - ny || 1) * 130 })), T = [], F = P.map((_, i) => i), f = x => (F[x] === x ? x : f(F[x])); let t = 0; const V = (e, c) => A.graph('points', N, [...T, ...(e ? [[e[1], e[2], String(e[0]), c]] : [])], { hl: e ? { [e[1]]: c, [e[2]]: c } : {} }); A.step('Sort all pairs by distance.', V(null), A.arr('pairs', E.map(e => `${e[1]}–${e[2]}: ${e[0]}`))); for (let k = 0; k < E.length && T.length < n - 1; k++) { const e = E[k], a = f(e[1]), b = f(e[2]), o = a !== b; if (o) { F[a] = b; t += e[0]; } A.step(o ? `${e[1]}–${e[2]} with ${e[0]} joins two groups.` : `${e[1]} and ${e[2]} are already connected: skip.`, V(e, o ? 'ok' : 'bad'), A.vars({ total: t, connections: T.length + (o ? 1 : 0) })); if (o) T.push([e[1], e[2], String(e[0]), 'ok']); } A.step(`All points are connected with ${t}.`, V(null), A.text('Result', t, 'ok'));
}
A.scenario('Five points', '[[0,0],[2,2],[3,10],[5,2],[7,0]]', () => run([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]));
''',
)], },
355: {"variants": [dict(
name="One list of all posts",
idea="Scan all posts from the newest until ten fit.",
approach=r'''
**Simple storage.** All posts stand in one list in order of time. For a news feed, go backwards and take posts of the user and of followed people. If these rarely post, almost the whole list is read.

* Time: **O(T)** — for the feed with `T` posts; the other methods take O(1).
* Space: **O(T + E)** — posts and `E` follow relations.
''',
tc="n", sc="n",
java=r'''
public class Twitter {

    private record Post(int user, int id) { }

    private final List<Post> posts = new ArrayList<>();
    private final MyHashMap<Integer, MyHashSet<Integer>> followed = new MyHashMap<>();

    public void postTweet(int userId, int tweetId) {
        posts.add(new Post(userId, tweetId));
    }

    public List<Integer> getNewsFeed(int userId) {
        MyHashSet<Integer> people = followed.getOrDefault(userId, new MyHashSet<>());
        List<Integer> feed = new ArrayList<>();
        for (int i = posts.size() - 1; i >= 0 && feed.size() < 10; i--) {
            Post post = posts.get(i);
            if (post.user() == userId || people.contains(post.user())) feed.add(post.id());
        }
        return feed;
    }

    public void follow(int followerId, int followeeId) {
        followed.computeIfAbsent(followerId, id -> new MyHashSet<>()).add(followeeId);
    }

    public void unfollow(int followerId, int followeeId) {
        if (followed.containsKey(followerId)) followed.get(followerId).remove(followeeId);
    }
}
''',
trace=r'''
function run(O) {
  const P = [], F = {}; const V = h => [A.arr('posts, oldest first', P.map(p => `${p[1]} by ${p[0]}`), { hl: h }), A.map('follows', Object.fromEntries(Object.entries(F).map(([a, b]) => [a, [...b].join(', ') || 'nobody'])))]; A.step('One list for all posts.', V({})); for (const [o, a, b] of O) { if (o === 'post') { P.push([a, b]); A.step(`User ${a} posts ${b}.`, V({ [P.length - 1]: 'ok' })); } else if (o === 'follow') { (F[a] ??= new Set()).add(b); A.step(`User ${a} follows user ${b}.`, V({})); } else if (o === 'unfollow') { F[a]?.delete(b); A.step(`User ${a} no longer follows user ${b}.`, V({})); } else { const H = {}, R = []; for (let i = P.length - 1; i >= 0 && R.length < 10; i--) { const k = P[i][0] === a || F[a]?.has(P[i][0]); H[i] = k ? 'ok' : 'bad'; if (k) R.push(P[i][1]); } A.step(`Feed of user ${a}, from the newest: ${R.join(', ') || 'empty'}.`, V(H), A.arr('feed', R, { noIdx: true })); } }
}
A.scenario('Follow and unfollow', 'three users', () => run([['post', 1, 5], ['post', 3, 9], ['feed', 1], ['follow', 1, 2], ['post', 2, 6], ['feed', 1], ['unfollow', 1, 2], ['feed', 1]]));
''',
)], },
345: {"variants": [dict(
name="Collect the vowels",
idea="Take all vowels out and put them back in opposite order.",
approach=r'''
**Stack.** The first pass pushes all vowels. In the second pass, every place with a vowel gets the top of the stack, which is the last one not used yet.

* Time: **O(n)** — two passes.
* Space: **O(n)** — stack and result.
''',
tc="n", sc="n",
java=r'''
public class ReverseVowels {

    public String reverseVowels(String s) {
        Deque<Character> vowels = new ArrayDeque<>();
        for (char c : s.toCharArray()) if (isVowel(c)) vowels.push(c);
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) out.append(isVowel(c) ? vowels.pop() : c);
        return out.toString();
    }

    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }
}
''',
trace=r'''
function run(s) {
  const S = [], v = c => 'aeiouAEIOU'.includes(c); A.step('First collect the vowels.', A.chars('s', s)); [...s].forEach((c, i) => { if (!v(c)) return; S.push(c); A.step(`Push ${c}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('vowels', S.slice())); }); let o = ''; [...s].forEach((c, i) => { const w = v(c), x = w ? S.pop() : c; o += x; A.step(w ? `${c} is replaced by ${x}.` : `${c} stays.`, A.chars('s', s, { hl: { [i]: w ? 'ok' : 'sel' } }), A.chars('result', o), A.stack('vowels', S.slice())); }); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Four vowels', '"leetcode"', () => run('leetcode'));
A.scenario('Large and small letters', '"IceCreAm"', () => run('IceCreAm'));
''',
)], },
}
