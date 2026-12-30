"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
1351: {"variants": [dict(
name="Binary search in each row",
idea="Find the first negative number of every row.",
approach=r'''
**Sorted rows.** Every row decreases, so all numbers behind the first negative one are negative, too. This does not use that the columns are sorted as well.

* Time: **O(m · log n)** — one search per row; the chart shows the next larger class.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class CountNegatives {

    public int countNegatives(int[][] grid) {
        int count = 0;
        for (int[] row : grid) {
            int low = 0, high = row.length;
            while (low < high) {
                int mid = (low + high) >>> 1;
                if (row[mid] < 0) high = mid;
                else low = mid + 1;
            }
            count += row.length - low;
        }
        return count;
    }
}
''',
trace=r'''
function run(G) {
  const D = {}; let k = 0; A.step('Search the first negative number of each row.', A.grid('grid', G)); G.forEach((q, r) => { let l = 0, h = q.length; while (l < h) { const m = (l + h) >> 1, g = q[m] < 0; A.step(`Row ${r}, column ${m}: ${q[m]} is ${g ? 'negative, look on the left' : 'not negative, look on the right'}.`, A.grid('grid', G, { hl: { ...D, ...Object.fromEntries([...Array(h - l).keys()].map(i => [`${r},${l + i}`, 'sel'])), [`${r},${m}`]: 'cur' } }), A.vars({ count: k })); if (g) h = m; else l = m + 1; } for (let c = l; c < q.length; c++) D[`${r},${c}`] = 'ok'; k += q.length - l; A.step(`Row ${r} contains ${q.length - l} negative number${q.length - l === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...D } }), A.vars({ count: k })); }); A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Four rows', '4 × 4 grid', () => run([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]));
A.scenario('Two rows', '2 × 3 grid', () => run([[5, 1, 0], [-5, -5, -5]]));
''',
)], },
1381: {"variants": [dict(
name="Change the values directly",
idea="Add the amount to each of the lowest k elements.",
approach=r'''
**Direct translation.** The stack is an array with a counter. `push` and `pop` are fast, but `increment` touches up to `k` values.

* Time: **O(k)** — for `increment`; O(1) for `push` and `pop`.
* Space: **O(maxSize)** — the array.
''',
tc="n", sc="n",
java=r'''
public class CustomStack {

    private final int[] values;
    private int size;

    public CustomStack(int maxSize) {
        values = new int[maxSize];
    }

    public void push(int x) {
        if (size < values.length) values[size++] = x;
    }

    public int pop() {
        return size == 0 ? -1 : values[--size];
    }

    public void increment(int k, int val) {
        for (int i = 0; i < Math.min(k, size); i++) values[i] += val;
    }
}
''',
trace=r'''
function run(m, O) {
  const V = Array(m).fill(''); let s = 0; A.step(`Room for ${m} numbers.`, A.arr('values', V), A.vars({ size: s })); for (const [o, a, b] of O) { if (o === 'push') { const f = s < m; if (f) V[s++] = a; A.step(f ? `push(${a}).` : `push(${a}): the stack is full, ignore it.`, A.arr('values', V, { hl: f ? { [s - 1]: 'ok' } : {} }), A.vars({ size: s })); } else if (o === 'pop') { const r = s ? V[--s] : -1; if (r !== -1) V[s] = ''; A.step(`pop() returns ${r}.`, A.arr('values', V, { hl: r !== -1 ? { [s]: 'bad' } : {} }), A.vars({ size: s })); } else { const n = Math.min(a, s); for (let i = 0; i < n; i++) V[i] += b; A.step(`increment(${a}, ${b}) changes ${n} value${n === 1 ? '' : 's'}.`, A.arr('values', V, { hl: Object.fromEntries([...Array(n).keys()].map(i => [i, 'cur'])) }), A.vars({ size: s })); } }
}
A.scenario('Room for three', 'maxSize 3', () => run(3, [['push', 1], ['push', 2], ['pop'], ['push', 2], ['push', 3], ['push', 4], ['inc', 5, 100], ['inc', 2, 100], ['pop'], ['pop'], ['pop'], ['pop']]));
''',
)], },
1396: {"variants": [dict(
name="List of all trips",
idea="Store every finished trip and compute the average when it is asked for.",
approach=r'''
**No preparation.** `checkOut` searches the open trip of the person from the end of the list. The average reads all trips. The single trips stay available, but only sums and counts are needed.

* Time: **O(P)** — for `checkOut` and `getAverageTime` with `P` trips so far; O(1) for `checkIn`.
* Space: **O(P)** — all trips.
''',
tc="n", sc="n",
java=r'''
public class UndergroundSystem {

    private static class Trip {
        int id, begin, end = -1;
        String from, to;
    }

    private final List<Trip> trips = new ArrayList<>();

    public void checkIn(int id, String stationName, int t) {
        Trip trip = new Trip();
        trip.id = id;
        trip.from = stationName;
        trip.begin = t;
        trips.add(trip);
    }

    public void checkOut(int id, String stationName, int t) {
        int i = trips.size() - 1;
        while (trips.get(i).id != id) i--;
        trips.get(i).to = stationName;
        trips.get(i).end = t;
    }

    public double getAverageTime(String startStation, String endStation) {
        long total = 0, count = 0;
        for (Trip trip : trips) {
            if (trip.end < 0 || !trip.from.equals(startStation) || !trip.to.equals(endStation)) continue;
            total += trip.end - trip.begin;
            count++;
        }
        return (double) total / count;
    }
}
''',
trace=r'''
function run(O) {
  const T = []; const V = (h = {}) => A.grid('person, from, in, to, out', T.length ? T : [['', '', '', '', '']], { hl: h }); A.step('No trip yet.', V()); const R = (i, c) => Object.fromEntries([0, 1, 2, 3, 4].map(k => [`${i},${k}`, c])); for (const [o, a, b, t] of O) { if (o === 'in') { T.push([a, b, t, '', '']); A.step(`Person ${a} enters at ${b}, time ${t}.`, V(R(T.length - 1, 'cur'))); } else if (o === 'out') { let i = T.length - 1; while (T[i][0] !== a) i--; T[i][3] = b; T[i][4] = t; A.step(`Person ${a} leaves at ${b}, time ${t}.`, V(R(i, 'ok'))); } else { const I = T.map((_, i) => i).filter(i => T[i][1] === a && T[i][3] === b), D = I.map(i => T[i][4] - T[i][2]), v = D.reduce((x, y) => x + y, 0) / D.length; A.step(`${a} to ${b}: ${D.length > 1 ? `(${D.join(' + ')}) / ${D.length}` : D[0]}${D.length > 1 ? ` = ${v}` : ''}.`, V(Object.assign({}, ...I.map(i => R(i, 'ok')))), A.text('Returned', v, 'ok')); } }
}
A.scenario('Three trips', 'Leyton, Paradise', () => run([['in', 45, 'Leyton', 3], ['in', 32, 'Paradise', 8], ['in', 27, 'Leyton', 10], ['out', 45, 'Waterloo', 15], ['out', 27, 'Waterloo', 20], ['out', 32, 'Cambridge', 22], ['avg', 'Paradise', 'Cambridge'], ['avg', 'Leyton', 'Waterloo']]));
''',
)], },
1462: {"variants": [dict(
name="Search for each question",
idea="Look for a way from the first to the second course every time.",
approach=r'''
**Depth-first search.** Without preparation, equal parts of the graph are searched for many questions again. This is fine if there are only a few.

* Time: **O(q · (n + E))** — one search for each of the `q` questions; `E` can be up to `n²`.
* Space: **O(n + E)** — neighbour lists and marks.
''',
tc="n3", sc="n2",
java=r'''
public class CourseScheduleIV {

    public List<Boolean> checkIfPrerequisite(int numCourses, int[][] prerequisites, int[][] queries) {
        List<List<Integer>> later = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) later.add(new ArrayList<>());
        for (int[] p : prerequisites) later.get(p[0]).add(p[1]);
        List<Boolean> out = new ArrayList<>();
        for (int[] q : queries) out.add(reaches(later, q[0], q[1], new boolean[numCourses]));
        return out;
    }

    private boolean reaches(List<List<Integer>> later, int from, int to, boolean[] seen) {
        if (from == to) return true;
        seen[from] = true;
        for (int next : later.get(from)) if (!seen[next] && reaches(later, next, to, seen)) return true;
        return false;
    }
}
''',
trace=r'''
function run(P, E, Q) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), O = []; const V = h => [A.graph('courses', N, E, { directed: true, hl: h }), A.arr('answers', O, { noIdx: true })]; A.step('An arrow leads to the later course.', V({})); for (const [a, b] of Q) { const S = {}; A.step(`Must ${a} be taken before ${b}?`, V({ [a]: 'cur', [b]: 'alt' })); const f = x => { if (x === b) return true; S[x] = 'sel'; const L = E.filter(e => e[0] === x).map(e => e[1]).filter(y => !S[y]); A.step(L.length ? `From ${x}, go on to ${L.join(' and ')}.` : `${x} leads nowhere new.`, V({ ...S, [b]: 'alt', [x]: 'cur' })); return L.some(y => !S[y] && f(y)); }, r = f(a); O.push(r); A.step(r ? `${b} is reached: yes.` : `${b} is not reached: no.`, V({ ...S, [b]: r ? 'ok' : 'bad' })); } A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two questions', 'four courses', () => run([[40, 100], [140, 40], [140, 160], [240, 100]], [[0, 1], [0, 2], [2, 3]], [[0, 3], [1, 3]]));
''',
)], },
1658: {"variants": [dict(
name="Look up the matching start",
idea="Store all sums from the left and combine them with sums from the right.",
approach=r'''
**Hash map.** `left` maps the sum of the first `i` numbers to `i`. Then take numbers from the right one after the other and look up the missing rest. Both parts may not overlap, so together they contain at most `n` numbers.

* Time: **O(n)** — two passes with one map access per step.
* Space: **O(n)** — the sums.
''',
tc="n", sc="n",
java=r'''
public class MinOperationsReduceX {

    public int minOperations(int[] nums, int x) {
        int n = nums.length, sum = 0, best = n + 1;
        MyHashMap<Integer, Integer> left = new MyHashMap<>();
        left.put(0, 0);
        for (int i = 0; i < n; i++) left.put(sum += nums[i], i + 1);
        sum = 0;
        for (int taken = 0; taken <= n; taken++) {
            Integer front = left.get(x - sum);
            if (front != null && front + taken <= n) best = Math.min(best, front + taken);
            if (taken < n) sum += nums[n - 1 - taken];
        }
        return best > n ? -1 : best;
    }
}
''',
trace=r'''
function run(a, x) {
  const n = a.length, L = new Map([[0, 0]]); let s = 0, b = n + 1; a.forEach((v, i) => L.set((s += v), i + 1)); A.step('Sums of the first numbers and how many they need.', A.arr('nums', a), A.hashTable('left', L)); s = 0; for (let t = 0; t <= n; t++) { const f = L.get(x - s), o = f !== undefined && f + t <= n; if (o) b = Math.min(b, f + t); const H = {}; for (let k = n - t; k < n; k++) H[k] = 'sel'; if (o) for (let k = 0; k < f; k++) H[k] = 'ok'; A.step(`${t} from the right: ${s}. ${x - s < 0 ? 'This is too much' : o ? `The rest ${x - s} needs ${f} from the left` : f !== undefined ? `The rest ${x - s} would overlap` : `No start has the sum ${x - s}`}.`, A.arr('nums', a, { hl: H }), A.hashTable('left', L, o ? { hl: x - s } : {}), A.vars({ best: b > n ? '–' : b })); if (x - s < 0) break; if (t < n) s += a[n - 1 - t]; } const r = b > n ? -1 : b; A.step(r < 0 ? 'Not possible.' : `${r} operation${r === 1 ? '' : 's'}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Both ends', '[3,2,20,1,1,3], x = 10', () => run([3, 2, 20, 1, 1, 3], 10));
A.scenario('Impossible', '[5,6,7,8,9], x = 4', () => run([5, 6, 7, 8, 9], 4));
''',
)], },
1672: {"variants": [dict(
name="Store all totals",
idea="Compute the wealth of each customer first and search the largest one.",
approach=r'''
**Two steps.** The totals are kept in an array, although only the largest is needed. In return, the matrix may be read in any order; here, bank by bank.

* Time: **O(m · n)** — each account once.
* Space: **O(m)** — one total per customer.
''',
tc="n2", sc="n",
java=r'''
public class RichestCustomerWealth {

    public int maximumWealth(int[][] accounts) {
        int[] wealth = new int[accounts.length];
        for (int bank = 0; bank < accounts[0].length; bank++)
            for (int customer = 0; customer < accounts.length; customer++) wealth[customer] += accounts[customer][bank];
        return Arrays.stream(wealth).max().getAsInt();
    }
}
''',
trace=r'''
function run(M) {
  const W = M.map(() => 0); A.step('Rows are customers, columns are banks.', A.grid('accounts', M), A.arr('wealth', W)); for (let b = 0; b < M[0].length; b++) { M.forEach((r, c) => (W[c] += r[b])); A.step(`Add bank ${b}.`, A.grid('accounts', M, { hl: Object.fromEntries(M.map((_, c) => [`${c},${b}`, 'cur'])) }), A.arr('wealth', W)); } const m = Math.max(...W); A.step(`The largest total is ${m}.`, A.arr('wealth', W, { hl: { [W.indexOf(m)]: 'ok' } }), A.text('Result', m, 'ok'));
}
A.scenario('Three customers', '[[1,5],[7,3],[3,5]]', () => run([[1, 5], [7, 3], [3, 5]]));
A.scenario('Three banks', '[[2,8,7],[7,1,3],[1,9,5]]', () => run([[2, 8, 7], [7, 1, 3], [1, 9, 5]]));
''',
)], },
1700: {"variants": [dict(
name="Simulate the queue",
idea="Let the students go to the end until nobody wants the top sandwich.",
approach=r'''
**Direct translation.** A counter tells how many students in a row have refused. If it reaches the length of the queue, nothing changes any more.

* Time: **O(n²)** — up to a full round per sandwich.
* Space: **O(n)** — the queue.
''',
tc="n2", sc="n",
java=r'''
public class StudentsUnableToEat {

    public int countStudents(int[] students, int[] sandwiches) {
        Deque<Integer> queue = new ArrayDeque<>();
        for (int s : students) queue.add(s);
        int top = 0, refused = 0;
        while (refused < queue.size()) {
            int student = queue.poll();
            if (student == sandwiches[top]) {
                top++;
                refused = 0;
            } else {
                queue.add(student);
                refused++;
            }
        }
        return queue.size();
    }
}
''',
trace=r'''
function run(S, W) {
  const Q = S.slice(); let t = 0, r = 0; A.step('0 and 1 are the two kinds of sandwiches.', A.arr('queue', Q, { noIdx: true }), A.arr('sandwiches', W)); while (r < Q.length) { const s = Q.shift(), o = s === W[t]; const w = W[t]; if (o) { t++; r = 0; } else { Q.push(s); r++; } A.step(o ? `The student wants ${s} and takes it.` : `The student wants ${s}, not ${w}, and goes to the end.`, A.arr('queue', Q, { noIdx: true, hl: o ? {} : { [Q.length - 1]: 'bad' } }), A.arr('sandwiches', W, { hl: { ...Object.fromEntries([...Array(t).keys()].map(i => [i, 'ok'])), ...(o ? {} : { [t]: 'cur' }) } }), A.vars({ refused: r })); } A.step(Q.length ? `All ${Q.length} have refused.` : 'Everybody has eaten.', A.text('Result', Q.length, 'ok'));
}
A.scenario('Some stay hungry', '[1,1,0] and [1,0,0]', () => run([1, 1, 0], [1, 0, 0]));
A.scenario('Everybody eats', '[1,1,0,0] and [0,1,0,1]', () => run([1, 1, 0, 0], [0, 1, 0, 1]));
''',
)], },
1710: {"variants": [dict(
name="Sort the box types",
idea="Load the types with the most units first.",
approach=r'''
**Greedy.** Every box needs the same room, so the units per box decide. Only the last type may be loaded in part.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
''',
tc="nlogn", sc="1",
java=r'''
public class MaximumUnitsOnTruck {

    public int maximumUnits(int[][] boxTypes, int truckSize) {
        Arrays.sort(boxTypes, (a, b) -> Integer.compare(b[1], a[1]));
        int units = 0;
        for (int[] type : boxTypes) {
            int boxes = Math.min(type[0], truckSize);
            units += boxes * type[1];
            truckSize -= boxes;
        }
        return units;
    }
}
''',
trace=r'''
function run(B, t) {
  A.step(`Room for ${t} boxes.`, A.grid('boxes, units', B)); B = B.slice().sort((a, b) => b[1] - a[1]); let u = 0; A.step('Sort by units per box.', A.grid('boxes, units', B), A.vars({ room: t, units: u })); B.forEach(([n, k], i) => { const m = Math.min(n, t); u += m * k; t -= m; A.step(m ? `Load ${m} box${m > 1 ? 'es' : ''} with ${k} units each.` : 'The truck is full.', A.grid('boxes, units', B, { hl: { [`${i},0`]: m === n ? 'ok' : m ? 'alt' : 'bad', [`${i},1`]: m === n ? 'ok' : m ? 'alt' : 'bad' } }), A.vars({ room: t, units: u })); }); A.step(`${u}.`, A.text('Result', u, 'ok'));
}
A.scenario('Truck gets full', 'truckSize 10', () => run([[5, 10], [2, 5], [4, 7], [3, 9]], 10));
A.scenario('Room is left', 'truckSize 8', () => run([[1, 3], [2, 2], [3, 1]], 8));
''',
)], },
1721: {"variants": [dict(
name="Nodes in an array",
idea="Store all nodes, so that both can be reached by index.",
approach=r'''
**Direct access.** The node at `k` from the front has the index `k - 1`, the one from the end `n - k`.

* Time: **O(n)** — one walk.
* Space: **O(n)** — references to all nodes.
''',
tc="n", sc="n",
java=r'''
public class SwapNodesInList {

    public ListNode swapNodes(ListNode head, int k) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        ListNode a = nodes.get(k - 1), b = nodes.get(nodes.size() - k);
        int value = a.val;
        a.val = b.val;
        b.val = value;
        return head;
    }
}
''',
trace=r'''
function run(L, k) {
  const n = L.length, i = k - 1, j = n - k; A.step('Put all nodes into an array.', A.list('list', L), A.arr('nodes', L)); A.step(`Number ${k} from the front: index ${i}.`, A.arr('nodes', L, { hl: { [i]: 'cur' } })); A.step(`Number ${k} from the end: index ${n} - ${k} = ${j}.`, A.arr('nodes', L, { hl: { [i]: 'cur', [j]: 'alt' } })); const M = L.slice(); [M[i], M[j]] = [M[j], M[i]]; A.step(`Swap ${L[i]} and ${L[j]}.`, A.list('Result', M, { hl: { [i]: 'ok', [j]: 'ok' } }));
}
A.scenario('Second node', '1→2→3→4→5, k = 2', () => run([1, 2, 3, 4, 5], 2));
A.scenario('Neighbours', '1→2→3→4, k = 2', () => run([1, 2, 3, 4], 2));
''',
)], },
1791: {"variants": [dict(
name="Count the edges of each node",
idea="Only the center belongs to all edges.",
approach=r'''
**Degrees.** The graph has `n - 1` edges, and the center is part of each. All other nodes have one edge.

* Time: **O(n)** — one pass over the edges.
* Space: **O(n)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class FindCenterOfStar {

    public int findCenter(int[][] edges) {
        int[] degree = new int[edges.length + 2];
        for (int[] edge : edges) {
            degree[edge[0]]++;
            degree[edge[1]]++;
        }
        int center = 1;
        while (degree[center] < edges.length) center++;
        return center;
    }
}
''',
trace=r'''
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), D = Array(E.length + 2).fill(0); D[0] = '–'; A.step('Count the edges of each node.', A.graph('graph', N, E), A.arr('degree', D)); E.forEach(([a, b], i) => { D[a]++; D[b]++; A.step(`Edge ${a}–${b}.`, A.graph('graph', N, E.map((e, j) => [...e, '', j === i ? 'cur' : ''])), A.arr('degree', D, { hl: { [a]: 'cur', [b]: 'cur' } })); }); const c = D.indexOf(E.length); A.step(`Node ${c} has all ${E.length} edges.`, A.graph('graph', N, E, { hl: { [c]: 'ok' } }), A.arr('degree', D, { hl: { [c]: 'ok' } }), A.text('Result', c, 'ok'));
}
A.scenario('Five nodes', '[[1,2],[5,1],[1,3],[1,4]]', () => run([[1, 2], [5, 1], [1, 3], [1, 4]], [[150, 100], [60, 40], [240, 40], [240, 160], [60, 160]]));
''',
)], },
1971: {"variants": [dict(
name="Breadth-first search",
idea="Spread from the source and look whether the destination is reached.",
approach=r'''
**One search.** The neighbour lists contain each edge in both directions. This answers exactly one question; union–find can answer further ones without a new search.

* Time: **O(n + E)** — each node and each edge at most once per direction.
* Space: **O(n + E)** — neighbour lists, marks and queue.
''',
tc="n", sc="n",
java=r'''
public class FindIfPathExists {

    public boolean validPath(int n, int[][] edges, int source, int destination) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        boolean[] seen = new boolean[n];
        seen[source] = true;
        Deque<Integer> queue = new ArrayDeque<>(List.of(source));
        while (!queue.isEmpty() && !seen[destination]) {
            for (int next : graph.get(queue.poll())) {
                if (seen[next]) continue;
                seen[next] = true;
                queue.add(next);
            }
        }
        return seen[destination];
    }
}
''',
trace=r'''
function run(P, E, s, t) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), S = { [s]: 'ok' }, Q = [s]; const V = h => [A.graph('graph', N, E, { hl: { [t]: 'alt', ...S, ...h } }), A.arr('queue', Q, { noIdx: true })]; A.step(`From ${s} to ${t}.`, V({})); while (Q.length && !S[t]) { const x = Q.shift(), L = [...new Set(E.flatMap(([a, b]) => (a === x ? [b] : b === x ? [a] : [])))].filter(y => !S[y]); L.forEach(y => { S[y] = 'ok'; Q.push(y); }); A.step(L.length ? `${x} leads to ${L.join(' and ')}.` : `${x} leads to nothing new.`, V({ [x]: 'cur' })); } A.step(S[t] ? `${t} is reached.` : `The queue is empty, ${t} was not reached.`, A.text('Result', !!S[t], S[t] ? 'ok' : 'bad'));
}
A.scenario('Two separate parts', '0 to 5', () => run([[60, 100], [140, 40], [140, 160], [220, 100], [300, 40], [300, 160]], [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5));
A.scenario('Reachable', '0 to 3', () => run([[60, 100], [140, 40], [140, 160], [220, 100], [300, 100]], [[0, 1], [0, 2], [2, 3], [3, 4]], 0, 3));
''',
)], },
637: {"after": [dict(
name="Depth-first search",
idea="Collect the sum and the count of each level.",
approach=r'''
**Depth as index.** The nodes of a level are visited at different times, so a sum and a counter are kept per level. The averages are computed at the end. `double` avoids an overflow of the sums.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one entry per level, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class AverageOfLevels {

    public List<Double> averageOfLevels(TreeNode root) {
        List<double[]> levels = new ArrayList<>();
        visit(root, 0, levels);
        List<Double> out = new ArrayList<>();
        for (double[] level : levels) out.add(level[0] / level[1]);
        return out;
    }

    private void visit(TreeNode node, int depth, List<double[]> levels) {
        if (node == null) return;
        if (depth == levels.size()) levels.add(new double[2]);
        levels.get(depth)[0] += node.val;
        levels.get(depth)[1]++;
        visit(node.left, depth + 1, levels);
        visit(node.right, depth + 1, levels);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = []; A.step('Sum and count per level.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; if (!L[d]) L.push([0, 0]); L[d][0] += x.val; L[d][1]++; A.step(`Add ${x.val} to level ${d}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.grid('sum, count', L, { hl: { [`${d},0`]: 'ok', [`${d},1`]: 'ok' } })); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('Divide each sum by its count.', A.arr('Result', L.map(l => l[0] / l[1])));
}
A.scenario('Three levels', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Left side is deeper', '[4,2,8,1,3]', () => run([4, 2, 8, 1, 3]));
''',
)], },
201: {"variants": [dict(
name="Combine all numbers",
idea="Apply the operation to each number until the result is 0.",
approach=r'''
**Direct translation.** Once the result is 0, it stays 0, so the loop can end. For ranges with a large common part, all numbers must be visited. `long` avoids an endless loop at the largest `int`.

* Time: **O(n)** — for a range with `n` numbers.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RangeBitwiseAnd {

    public int rangeBitwiseAnd(int left, int right) {
        int out = left;
        for (long x = left; x <= right && out != 0; x++) out &= (int) x;
        return out;
    }
}
''',
trace=r'''
function run(l, r) {
  const w = r.toString(2).length, B = x => x.toString(2).padStart(w, '0'); let o = l; A.step(`Begin with ${l}.`, A.chars('result', B(o))); for (let x = l + 1; x <= r && o; x++) { o &= x; A.step(`Combine with ${x}: ${o}.`, A.chars(`${x}`, B(x), { hl: Object.fromEntries([...B(x)].map((c, i) => [i, c === '1' ? 'sel' : 'bad'])) }), A.chars('result', B(o), { hl: Object.fromEntries([...B(o)].map((c, i) => [i, c]).filter(p => p[1] === '1').map(p => [p[0], 'ok'])) })); } A.step(o ? 'The range is finished.' : 'The result is 0 and cannot change any more.', A.text('Result', o, 'ok'));
}
A.scenario('Short range', '5 to 7', () => run(5, 7));
A.scenario('Ends early', '6 to 20', () => run(6, 20));
''',
)], "after": [dict(
name="Remove the lowest ones",
idea="Clear the last 1 of the right number until it is not larger than the left one.",
approach=r'''
**Skip many numbers at once.** `right & (right - 1)` removes the lowest 1. This number still lies in the range as long as it is not below `left`, so its missing bits are 0 in the result anyway. What is left is the common beginning.

* Time: **O(1)** — at most 31 steps, one per 1 of `right`.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class RangeBitwiseAnd {

    public int rangeBitwiseAnd(int left, int right) {
        while (right > left) right &= right - 1;
        return right;
    }
}
''',
trace=r'''
function run(l, r) {
  const w = r.toString(2).length, B = x => x.toString(2).padStart(w, '0'); A.step(`From ${l} to ${r}.`, A.chars(`left = ${l}`, B(l)), A.chars(`right = ${r}`, B(r))); while (r > l) { const n = r & (r - 1), k = [...B(r)].findIndex((c, i) => c !== B(n)[i]); A.step(`${r} is larger than ${l}: remove the lowest 1.`, A.chars(`left = ${l}`, B(l)), A.chars(`right = ${r}`, B(r), { hl: { [k]: 'bad' } })); r = n; A.step(`${r} is left.`, A.chars(`left = ${l}`, B(l)), A.chars(`right = ${r}`, B(r), { hl: { [k]: 'ok' } })); } A.step(`${r} is not larger than ${l}: finished.`, A.text('Result', r, 'ok'));
}
A.scenario('Short range', '5 to 7', () => run(5, 7));
A.scenario('Common beginning', '12 to 15', () => run(12, 15));
''',
)], },
145: {"variants": [dict(
name="Recursion",
idea="Write the left side, the right side and then the node.",
approach=r'''
**Direct translation.** The definition of postorder is already the algorithm.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class PostorderTraversal {

    public List<Integer> postorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        visit(root, out);
        return out;
    }

    private void visit(TreeNode node, List<Integer> out) {
        if (node == null) return;
        visit(node.left, out);
        visit(node.right, out);
        out.add(node.val);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), O = [], S = [], D = {}; const W = (m, h) => A.step(m, A.tree('tree', R, { hl: { ...D, ...h } }), A.stack('open calls', S), A.arr('output', O, { noIdx: true })); W('Call for the root.', {}); const f = x => { if (!x) return; S.push(x.val); if (x.left || x.right) W(`${x.val} waits for its children.`, { [x.id]: 'cur' }); f(x.left); f(x.right); O.push(x.val); D[x.id] = 'ok'; W(`Write ${x.val}.`, {}); S.pop(); }; f(R); A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
''',
)], "after": [dict(
name="Remember the last written node",
idea="Leave a node on the stack until its right side is finished.",
approach=r'''
**True postorder.** Go to the left as far as possible. The node on top may be written if it has no right child or if this child was written last. The output is created in the final order, so it need not be reversed.

* Time: **O(n)** — every node is pushed and removed once.
* Space: **O(h)** — the way from the root, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class PostorderTraversal {

    public List<Integer> postorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode node = root, last = null;
        while (node != null || !stack.isEmpty()) {
            while (node != null) {
                stack.push(node);
                node = node.left;
            }
            TreeNode top = stack.peek();
            if (top.right != null && top.right != last) {
                node = top.right;
                continue;
            }
            last = stack.pop();
            out.add(last.val);
        }
        return out;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), S = [], O = [], D = {}; let x = R, l = null; const W = (m, h) => A.step(m, A.tree('tree', R, { hl: { ...D, ...h } }), A.stack('stack', S.map(y => y.val)), A.arr('output', O, { noIdx: true })); W('Begin at the root.', {}); while (x || S.length) { if (x) { const P = []; while (x) { S.push(x); P.push(x.val); x = x.left; } W(`Go to the left: push ${P.join(', ')}.`, { [S.at(-1).id]: 'cur' }); } const t = S.at(-1); if (t.right && t.right !== l) { W(`${t.val} still has a right side: go to ${t.right.val}.`, { [t.id]: 'sel', [t.right.id]: 'cur' }); x = t.right; continue; } l = S.pop(); O.push(l.val); D[l.id] = 'ok'; W(`Write ${l.val}.`, {}); } A.step('Done.', A.arr('Result', O));
}
A.scenario('Five nodes', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('No left side at the root', '[1,null,2,3]', () => run([1, null, 2, 3]));
''',
)], },
872: {"after": [dict(
name="Compare leaf by leaf",
idea="Walk through both trees at the same time and stop at the first difference.",
approach=r'''
**Two stacks.** Each stack remembers the unfinished part of its tree. `nextLeaf` goes on to the next leaf. No list of leaves is stored, and a difference at the beginning ends the work early.

* Time: **O(n + m)** — each node at most once.
* Space: **O(h)** — the heights of both trees, up to `n + m`.
''',
tc="n", sc="n",
java=r'''
public class LeafSimilarTrees {

    public boolean leafSimilar(TreeNode root1, TreeNode root2) {
        Deque<TreeNode> a = new ArrayDeque<>(List.of(root1)), b = new ArrayDeque<>(List.of(root2));
        while (!a.isEmpty() && !b.isEmpty()) if (nextLeaf(a) != nextLeaf(b)) return false;
        return a.isEmpty() && b.isEmpty();
    }

    private int nextLeaf(Deque<TreeNode> stack) {
        while (true) {
            TreeNode node = stack.pop();
            if (node.left == null && node.right == null) return node.val;
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
    }
}
''',
trace=r'''
function run(p, q) {
  const P = A.mkTree(p), Q = A.mkTree(q), a = [P], b = [Q], H = {}, K = {}; const N = s => { for (;;) { const x = s.pop(); if (!x.left && !x.right) return x; if (x.right) s.push(x.right); if (x.left) s.push(x.left); } }; const V = () => [A.tree('root1', P, { hl: H }), A.tree('root2', Q, { hl: K }), A.stack('stack 1', a.map(x => x.val)), A.stack('stack 2', b.map(x => x.val))]; A.step('Both stacks contain the root.', V()); while (a.length && b.length) { const x = N(a), y = N(b), o = x.val === y.val; H[x.id] = K[y.id] = o ? 'ok' : 'bad'; A.step(o ? `Both next leaves are ${x.val}.` : `${x.val} and ${y.val} are different.`, V()); if (!o) { A.step('Not similar.', A.text('Result', false, 'bad')); return; } } const r = !a.length && !b.length; A.step(r ? 'Both trees are finished.' : 'One tree has more leaves.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Similar', 'leaves 6, 7, 4', () => run([3, 5, 4, 6, 7], [3, 6, 1, null, null, 7, 4]));
A.scenario('Different order', 'leaves 2, 3 and 3, 2', () => run([1, 2, 3], [1, 3, 2]));
''',
)], },
1161: {"after": [dict(
name="Depth-first search",
idea="Add each node to the sum of its level and compare all sums at the end.",
approach=r'''
**Sums per level.** Levels grow at different times, so the comparison must wait until all nodes were visited. Only a larger sum replaces the best one, so the first level wins if sums are equal.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one sum per level, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class MaximumLevelSum {

    public int maxLevelSum(TreeNode root) {
        List<Integer> sums = new ArrayList<>();
        visit(root, 0, sums);
        int best = 0;
        for (int i = 1; i < sums.size(); i++) if (sums.get(i) > sums.get(best)) best = i;
        return best + 1;
    }

    private void visit(TreeNode node, int depth, List<Integer> sums) {
        if (node == null) return;
        if (depth == sums.size()) sums.add(0);
        sums.set(depth, sums.get(depth) + node.val);
        visit(node.left, depth + 1, sums);
        visit(node.right, depth + 1, sums);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), S = []; A.step('One sum per level.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; S[d] = (S[d] || 0) + x.val; A.step(`Add ${x.val} to level ${d + 1}: ${S[d]}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.arr('sums', S, { hl: { [d]: 'ok' } })); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); const m = Math.max(...S), i = S.indexOf(m); A.step(`Level ${i + 1} has the largest sum ${m}.`, A.arr('sums', S, { hl: { [i]: 'ok' } }), A.text('Result', i + 1, 'ok'));
}
A.scenario('Second level', '[1,7,0,7,-8]', () => run([1, 7, 0, 7, -8]));
A.scenario('Negative root', '[-5,-1,-2,3]', () => run([-5, -1, -2, 3]));
''',
)], },
2336: {"variants": [dict(
name="Set of removed numbers",
idea="Count up from 1 to the first number that was not removed.",
approach=r'''
**Store the gaps.** The infinite set is described by what is missing. Adding back means to forget the removal. Each `popSmallest` begins the search at 1 again.

* Time: **O(n)** — for `popSmallest` after `n` removals; O(1) for `addBack`.
* Space: **O(n)** — the removed numbers.
''',
tc="n", sc="n",
java=r'''
public class SmallestInfiniteSet {

    private final MyHashSet<Integer> removed = new MyHashSet<>();

    public int popSmallest() {
        int x = 1;
        while (!removed.add(x)) x++;
        return x;
    }

    public void addBack(int num) {
        removed.remove(num);
    }
}
''',
trace=r'''
function run(O) {
  const R = new Set(); A.step('Nothing is removed.', A.hashTable('removed', R)); for (const [o, k] of O) { if (o === 'pop') { let x = 1; while (R.has(x)) x++; R.add(x); A.step(`popSmallest(): ${x > 1 ? `${x - 1} number${x > 2 ? 's are' : ' is'} missing in front, ` : ''}return ${x}.`, A.hashTable('removed', R, { hl: x }), A.text('Returned', x, 'ok')); } else { const h = R.delete(k); A.step(h ? `addBack(${k}): no longer removed.` : `addBack(${k}): it is still in the set, no change.`, A.hashTable('removed', R)); } }
}
A.scenario('Remove and add back', 'addBack 2, three times pop, addBack 1, three times pop', () => run([['add', 2], ['pop'], ['pop'], ['pop'], ['add', 1], ['pop'], ['pop'], ['pop']]));
''',
)], },
654: {"variants": [dict(
name="Search the maximum of each part",
idea="The largest number is the root; both sides are built in the same way.",
approach=r'''
**Direct translation.** Each call searches its part of the array for the maximum. Sorted numbers produce a chain, where every search is as long as possible.

* Time: **O(n²)** — worst case; O(n log n) if the parts are about equal.
* Space: **O(n)** — recursion depth in the worst case.
''',
tc="n2", sc="n",
java=r'''
public class MaximumBinaryTree {

    public TreeNode constructMaximumBinaryTree(int[] nums) {
        return build(nums, 0, nums.length);
    }

    private TreeNode build(int[] nums, int from, int to) {
        if (from == to) return null;
        int top = from;
        for (int i = from; i < to; i++) if (nums[i] > nums[top]) top = i;
        TreeNode node = new TreeNode(nums[top]);
        node.left = build(nums, from, top);
        node.right = build(nums, top + 1, to);
        return node;
    }
}
''',
trace=r'''
function run(a) {
  const N = { r: null }; A.step('The largest number becomes the root.', A.arr('nums', a)); const f = (l, h, set) => { if (l === h) return; let t = l; for (let i = l; i < h; i++) if (a[i] > a[t]) t = i; const x = A.node(a[t]); set(x); A.step(`Part ${l} to ${h - 1}: ${a[t]} is the largest.`, A.arr('nums', a, { range: [l, h - 1], hl: { [t]: 'ok' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } })); f(l, t, y => (x.left = y)); f(t + 1, h, y => (x.right = y)); }; f(0, a.length, x => (N.r = x)); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Six numbers', '[3,2,1,6,0,5]', () => run([3, 2, 1, 6, 0, 5]));
A.scenario('Decreasing numbers', '[3,2,1]', () => run([3, 2, 1]));
''',
)], },
669: {"after": [dict(
name="Two walks without recursion",
idea="Find the new root and cut off the wrong parts on both borders.",
approach=r'''
**Iterative.** First, move the root until it lies in the range. Then walk along the lower border: a left child that is too small is replaced by its right child. The upper border works in the same way with the sides swapped. All other nodes lie between the borders and stay.

* Time: **O(h)** — two walks down; up to `n` for a chain.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class TrimBST {

    public TreeNode trimBST(TreeNode root, int low, int high) {
        while (root != null && (root.val < low || root.val > high)) root = root.val < low ? root.right : root.left;
        for (TreeNode node = root; node != null; node = node.left)
            while (node.left != null && node.left.val < low) node.left = node.left.right;
        for (TreeNode node = root; node != null; node = node.right)
            while (node.right != null && node.right.val > high) node.right = node.right.left;
        return root;
    }
}
''',
trace=r'''
function run(V, l, h) {
  let R = A.mkTree(V); A.step(`Keep the values from ${l} to ${h}.`, A.tree('tree', R)); while (R && (R.val < l || R.val > h)) { const s = R.val < l; A.step(`The root ${R.val} is too ${s ? 'small: go to the right' : 'large: go to the left'}.`, A.tree('tree', R, { hl: { [R.id]: 'bad' } })); R = s ? R.right : R.left; } if (!R) { A.step('Nothing is left.', A.text('Result', 'null', 'bad')); return; } A.step(`The root ${R.val} stays.`, A.tree('tree', R, { hl: { [R.id]: 'ok' } })); for (const [k, o, t, w] of [['left', 'right', v => v < l, 'small'], ['right', 'left', v => v > h, 'large']]) for (let x = R; x; x = x[k]) { while (x[k] && t(x[k].val)) { A.step(`${x[k].val} is too ${w}: replace it by its ${o} child.`, A.tree('tree', R, { hl: { [x.id]: 'cur', [x[k].id]: 'bad' } })); x[k] = x[k][o]; } A.step(x[k] ? `The ${k} child of ${x.val} fits.` : `${x.val} has no ${k} child any more: this border is finished.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } })); } A.step('Done.', A.tree('Result', R));
}
A.scenario('Keep 1 to 3', '[3,0,4,null,2,null,null,1]', () => run([3, 0, 4, null, 2, null, null, 1], 1, 3));
A.scenario('New root', '[2,1,5,null,null,4,7], 3 to 6', () => run([2, 1, 5, null, null, 4, 7], 3, 6));
''',
)], },
747: {"variants": [dict(
name="Test each number",
idea="Compare the double of all others with each candidate.",
approach=r'''
**Brute force.** At most one number can be twice as large as every other one. For most candidates, the test ends early.

* Time: **O(n²)** — a full comparison for each candidate in the worst case.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LargestAtLeastTwice {

    public int dominantIndex(int[] nums) {
        for (int i = 0; i < nums.length; i++) {
            int j = 0;
            while (j < nums.length && (j == i || nums[i] >= 2 * nums[j])) j++;
            if (j == nums.length) return i;
        }
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Test each number as the candidate.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const j = a.findIndex((x, k) => k !== i && a[i] < 2 * x); A.step(j < 0 ? `${a[i]} is at least twice every other number.` : `${a[i]} is smaller than 2 · ${a[j]}.`, A.arr('nums', a, { hl: { [i]: j < 0 ? 'ok' : 'cur', ...(j < 0 ? {} : { [j]: 'bad' }) } })); if (j < 0) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('No number fits.', A.text('Result', -1, 'bad'));
}
A.scenario('Large enough', '[3,6,1,0]', () => run([3, 6, 1, 0]));
A.scenario('Not large enough', '[1,2,3,4]', () => run([1, 2, 3, 4]));
''',
)], },
}
