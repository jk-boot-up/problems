PROBLEMS = [
P(num=819, slug="most-common-word", title="Most Common Word", diff="Easy", topic="Hashmap", cls="MostCommonWord",
idea="Read letter by letter; at the end of each word, count it unless it is banned.",
vname="Count while reading",
variants=[dict(
name="Compare all words",
idea="Split the text and count each word with a loop over all words.",
approach=r'''
**No map.** For every word that is not banned, count equal words in the list and keep the best.

* Time: **O(w² · l)** — `w` words of length `l`, all pairs compared.
* Space: **O(n)** — the list of words.
''',
tc="n2", sc="n",
java=r'''
public class MostCommonWord {

    public String mostCommonWord(String paragraph, String[] banned) {
        String[] words = paragraph.toLowerCase().split("[^a-z]+");
        String best = "";
        int most = 0;
        for (String w : words) {
            if (w.isEmpty() || Arrays.asList(banned).contains(w)) continue;
            int count = 0;
            for (String x : words) if (x.equals(w)) count++;
            if (count > most) {
                most = count;
                best = w;
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(p, ban) {
  const W = p.toLowerCase().split(/[^a-z]+/).filter(Boolean); let b = '', m = 0; A.step('Split the text into words.', A.arr('words', W, { noIdx: true })); W.forEach((w, i) => { if (ban.includes(w)) { A.step(`"${w}" is banned.`, A.arr('words', W, { noIdx: true, hl: { [i]: 'bad' } })); return; } const n = W.filter(x => x === w).length; if (n > m) { m = n; b = w; } A.step(`"${w}" occurs ${n} time${n > 1 ? 's' : ''}.`, A.arr('words', W, { noIdx: true, hl: Object.fromEntries(W.map((x, j) => [j, x === w ? 'ok' : ''])) }), A.vars({ best: b, count: m })); }); A.step(`Most common: "${b}".`, A.text('Result', b, 'ok'));
}
A.scenario('One banned word', 'banned: hit', () => run('Bob hit a ball, the hit BALL flew.', ['hit']));
''',
)],
spec=r'''
Return the most frequent word of `paragraph` that is not in `banned`, in lower case. Upper and lower case do not matter, and punctuation separates words. The answer is unique.

**Example**
```
"Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"] → "ball"
"a.", banned = []                                                           → "a"
```

**Constraints**
* `1 <= paragraph.length <= 1000`; symbols are `!?',;.` and space
''',
approach=r'''
**One pass.** Collect lower-case letters in a buffer. Any other character (or the end) finishes a word: look it up in the set of banned words, count it in a hash map and compare with the best count so far.

* Time: **O(n + b)** — text length plus the length of the banned words.
* Space: **O(n + b)** — map and set.
''',
tc="n", sc="n",
java=r'''
public class MostCommonWord {

    public String mostCommonWord(String paragraph, String[] banned) {
        MyHashSet<String> skip = new MyHashSet<>();
        for (String b : banned) skip.add(b);
        MyHashMap<String, Integer> count = new MyHashMap<>();
        StringBuilder word = new StringBuilder();
        String best = "";
        for (char c : (paragraph + ".").toCharArray()) {
            if (Character.isLetter(c)) {
                word.append(Character.toLowerCase(c));
                continue;
            }
            String w = word.toString();
            word.setLength(0);
            if (w.isEmpty() || skip.contains(w)) continue;
            if (count.merge(w, 1, Integer::sum) > count.getOrDefault(best, 0)) best = w;
        }
        return best;
    }
}
''',
test=r'''
class MostCommonWordTest {

    private final MostCommonWord solution = new MostCommonWord();

    @Test
    void examples() {
        assertEquals("ball", solution.mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.", new String[]{"hit"}));
        assertEquals("a", solution.mostCommonWord("a.", new String[]{}));
        assertEquals("b", solution.mostCommonWord("a, a, a, a, b,b,b,c, c", new String[]{"a"}));
    }
}
''',
trace=r'''
function run(p, ban) {
  const W = p.toLowerCase().split(/[^a-z]+/).filter(Boolean), c = {}; let b = ''; A.step('Split the text into lower-case words.', A.arr('words', W, { noIdx: true }), A.arr('banned', ban, { noIdx: true })); W.forEach((w, i) => { const x = ban.includes(w); if (!x) { c[w] = (c[w] || 0) + 1; if (c[w] > (c[b] || 0)) b = w; } A.step(x ? `"${w}" is banned: skip it.` : `"${w}" seen ${c[w]} time${c[w] > 1 ? 's' : ''}.`, A.arr('words', W, { noIdx: true, hl: { [i]: x ? 'bad' : 'cur' } }), A.map('count', c, { hl: w }), A.vars({ best: b || '–' })); }); A.step(`Most common: "${b}".`, A.text('Result', b, 'ok'));
}
A.scenario('One banned word', 'banned: hit', () => run('Bob hit a ball, the hit BALL flew.', ['hit']));
A.scenario('Nothing banned', 'no banned words', () => run('To be, or not to be; to see!', []));
'''),

P(num=1358, slug="number-of-substrings-containing-all-three-characters", title="Number of Substrings Containing All Three Characters", diff="Medium", topic="Sliding Window", cls="SubstringsWithAllThree",
idea="For each end, every start up to the smallest last position gives a valid substring.",
vname="Last position of each letter",
variants=[dict(
name="Extend from every start",
idea="For each start, find the first end with all three letters; all longer ones count too.",
approach=r'''
**Shortest valid end.** Once the substring from `i` to `j` has all letters, every extension has them as well: `n - j` substrings.

* Time: **O(n²)** — a scan per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SubstringsWithAllThree {

    public int numberOfSubstrings(String s) {
        int n = s.length(), count = 0;
        for (int i = 0; i < n; i++) {
            int seen = 0;
            for (int j = i; j < n; j++) {
                seen |= 1 << s.charAt(j) - 'a';
                if (seen < 7) continue;
                count += n - j;
                break;
            }
        }
        return count;
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length; let c = 0; A.step('Find the shortest valid substring for each start.', A.chars('s', s)); for (let i = 0; i < n; i++) { let j = i; const S = new Set(); while (j < n && S.add(s[j]).size < 3) j++; if (j < n) { c += n - j; A.step(`From ${i}: complete at ${j}, so ${n - j} ends are possible.`, A.chars('s', s, { range: [i, j], hl: Object.fromEntries([...Array(n - j).keys()].map(k => [j + k, 'ok'])) }), A.vars({ count: c })); } else A.step(`From ${i}: never complete.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.vars({ count: c })); } A.step(`${c} substrings.`, A.text('Result', c, 'ok'));
}
A.scenario('Repeating letters', '"abcabc"', () => run('abcabc'));
''',
)],
spec=r'''
`s` consists of `a`, `b` and `c`. Return how many substrings contain each of the three letters at least once.

**Example**
```
"abcabc" → 10
"aaacb"  → 3
"abc"    → 1
```

**Constraints**
* `3 <= s.length <= 5 * 10^4`
''',
approach=r'''
**Count by the right end.** Remember where `a`, `b` and `c` were seen last. A substring ending at `i` contains all three exactly if it starts at or before the smallest of these positions, so there are `min + 1` of them (0 while a letter is missing).

* Time: **O(n)** — constant work per letter.
* Space: **O(1)** — three positions.
''',
tc="n", sc="1",
java=r'''
public class SubstringsWithAllThree {

    public int numberOfSubstrings(String s) {
        int[] last = {-1, -1, -1};
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            last[s.charAt(i) - 'a'] = i;
            count += 1 + Math.min(last[0], Math.min(last[1], last[2]));
        }
        return count;
    }
}
''',
test=r'''
class SubstringsWithAllThreeTest {

    private final SubstringsWithAllThree solution = new SubstringsWithAllThree();

    @Test
    void examples() {
        assertEquals(10, solution.numberOfSubstrings("abcabc"));
        assertEquals(3, solution.numberOfSubstrings("aaacb"));
        assertEquals(1, solution.numberOfSubstrings("abc"));
        assertEquals(0, solution.numberOfSubstrings("aabb"));
    }
}
''',
trace=r'''
function run(s) {
  const l = { a: -1, b: -1, c: -1 }; let n = 0; A.step('Remember the last position of each letter.', A.chars('s', s), A.map('last', l)); [...s].forEach((x, i) => { l[x] = i; const m = Math.min(l.a, l.b, l.c); n += m + 1; A.step(m < 0 ? `Ending at ${i}: a letter is still missing.` : `Ending at ${i}: every start from 0 to ${m} works, ${m + 1} more.`, A.chars('s', s, { hl: { ...Object.fromEntries([...Array(m + 1).keys()].map(k => [k, 'ok'])), [i]: 'cur' } }), A.map('last', l, { hl: x }), A.vars({ count: n })); }); A.step(`${n} substrings.`, A.text('Result', n, 'ok'));
}
A.scenario('Repeating letters', '"abcabc"', () => run('abcabc'));
A.scenario('Late letters', '"aaacb"', () => run('aaacb'));
'''),

P(num=1801, slug="number-of-orders-in-the-backlog", title="Number of Orders in the Backlog", diff="Medium", topic="Heap", cls="OrdersInBacklog",
idea="Buy orders meet the cheapest sell order, sell orders the most expensive buy order.",
vname="Two heaps",
variants=[dict(
name="Search a list",
idea="Keep the backlog in a plain list and scan for the best partner each time.",
approach=r'''
**Direct simulation.** For each trade, look through the whole backlog for the cheapest seller or the best paying buyer that matches.

* Time: **O(n²)** — a scan per trade; each trade finishes a batch.
* Space: **O(n)** — the backlog.
''',
tc="n2", sc="n",
java=r'''
public class OrdersInBacklog {

    public int getNumberOfBacklogOrders(int[][] orders) {
        List<int[]> backlog = new ArrayList<>();
        for (int[] order : orders) {
            int[] o = order.clone();
            int sign = o[2] == 0 ? 1 : -1; // for sellers, compare the other way round
            while (o[1] > 0) {
                int[] best = null;
                for (int[] b : backlog)
                    if (b[2] != o[2] && sign * (o[0] - b[0]) >= 0 && (best == null || sign * (best[0] - b[0]) > 0)) best = b;
                if (best == null) break;
                int traded = Math.min(o[1], best[1]);
                o[1] -= traded;
                best[1] -= traded;
                if (best[1] == 0) backlog.remove(best);
            }
            if (o[1] > 0) backlog.add(o);
        }
        long total = 0;
        for (int[] o : backlog) total += o[1];
        return (int) (total % 1_000_000_007);
    }
}
''',
trace=r'''
function run(O) {
  const L = [], N = ['buy', 'sell']; const V = hl => A.arr('backlog', L.map(x => `${N[x[2]]} ${x[1]} at ${x[0]}`), { noIdx: true, hl }); A.step('Search the whole backlog for the best partner.', V({})); for (const q of O) { const o = q.slice(), s = o[2] ? -1 : 1; A.step(`New: ${N[o[2]]} ${o[1]} at ${o[0]}.`, V({})); while (o[1]) { let b = -1; L.forEach((x, i) => { if (x[2] !== o[2] && s * (o[0] - x[0]) >= 0 && (b < 0 || s * (L[b][0] - x[0]) > 0)) b = i; }); if (b < 0) break; const t = Math.min(o[1], L[b][1]); A.step(`Best partner: ${N[L[b][2]]} at ${L[b][0]}. Trade ${t}.`, V({ [b]: 'ok' })); o[1] -= t; L[b][1] -= t; if (!L[b][1]) L.splice(b, 1); } if (o[1]) { L.push(o); A.step(`${o[1]} without a partner join the backlog.`, V({ [L.length - 1]: 'cur' })); } } const r = L.reduce((a, b) => a + b[1], 0); A.step(`${r} orders are left.`, A.text('Result', r, 'ok'));
}
A.scenario('A late buyer', '4 batches', () => run([[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]]));
''',
)],
spec=r'''
`orders[i] = [price, amount, type]` stands for `amount` orders, type 0 to buy, type 1 to sell. A buy order is matched with the cheapest sell order in the backlog if that costs at most its price; a sell order with the highest buy order that pays at least its price. Unmatched orders join the backlog. Return their number at the end, modulo `10^9 + 7`.

**Example**
```
[[10,5,0],[15,2,1],[25,1,1],[30,4,0]] → 6
```

**Constraints**
* up to `10^5` entries, prices and amounts up to `10^9`
''',
approach=r'''
**Whole batches.** A min-heap holds the sell batches, a max-heap the buy batches. A new batch trades with the top of the other heap as long as prices match; the smaller amount disappears each time. What is left goes into its own heap.

* Time: **O(n log n)** — each trade finishes at least one batch.
* Space: **O(n)** — the heaps.
''',
tc="nlogn", sc="n",
java=r'''
public class OrdersInBacklog {

    public int getNumberOfBacklogOrders(int[][] orders) {
        PriorityQueue<int[]> buy = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        PriorityQueue<int[]> sell = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        for (int[] o : orders) {
            boolean buying = o[2] == 0;
            PriorityQueue<int[]> other = buying ? sell : buy;
            int left = o[1];
            while (left > 0 && !other.isEmpty() && (buying ? other.peek()[0] <= o[0] : other.peek()[0] >= o[0])) {
                int traded = Math.min(left, other.peek()[1]);
                left -= traded;
                if ((other.peek()[1] -= traded) == 0) other.poll();
            }
            if (left > 0) (buying ? buy : sell).add(new int[]{o[0], left});
        }
        long total = 0;
        for (int[] o : buy) total += o[1];
        for (int[] o : sell) total += o[1];
        return (int) (total % 1_000_000_007);
    }
}
''',
test=r'''
class OrdersInBacklogTest {

    private final OrdersInBacklog solution = new OrdersInBacklog();

    @Test
    void examples() {
        assertEquals(6, solution.getNumberOfBacklogOrders(new int[][]{{10, 5, 0}, {15, 2, 1}, {25, 1, 1}, {30, 4, 0}}));
        assertEquals(999999984, solution.getNumberOfBacklogOrders(new int[][]{{7, 1000000000, 1}, {15, 3, 0}, {5, 999999995, 0}, {5, 1, 1}}));
        assertEquals(0, solution.getNumberOfBacklogOrders(new int[][]{{5, 3, 0}, {5, 3, 1}}));
    }
}
''',
trace=r'''
function run(O) {
  const B = [], S = []; const V = () => [A.arr('buy backlog, highest first', B.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } }), A.arr('sell backlog, cheapest first', S.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } })]; A.step('Both backlogs are empty.', V()); for (const [p, n, t] of O) { let l = n; const o = t ? B : S; const m = []; while (l && o.length && (t ? o[0][0] >= p : o[0][0] <= p)) { const k = Math.min(l, o[0][1]); m.push(`${k} at ${o[0][0]}`); l -= k; o[0][1] -= k; if (!o[0][1]) o.shift(); } if (l) { const q = t ? S : B; q.push([p, l]); q.sort((a, b) => (t ? a[0] - b[0] : b[0] - a[0])); } A.step(`${t ? 'Sell' : 'Buy'} ${n} at ${p}: ${m.length ? `trade ${m.join(', ')}` : 'no match'}${l ? `; ${l} join the backlog` : '; all done'}.`, V()); } const r = [...B, ...S].reduce((a, b) => a + b[1], 0); A.step(`${r} orders are left.`, A.text('Result', r, 'ok'));
}
A.scenario('A late buyer', '4 batches', () => run([[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]]));
A.scenario('Sellers meet buyers', '4 batches', () => run([[8, 3, 0], [9, 2, 0], [7, 4, 1], [10, 2, 1]]));
'''),

P(num=3607, slug="power-grid-maintenance", title="Power Grid Maintenance", diff="Medium", topic="Union Find", cls="PowerGridMaintenance",
idea="Stations only go offline, so a pointer into the sorted list of each grid never has to go back.",
vname="Grid lists with moving pointers",
variants=[dict(
name="Search the grid for each check",
idea="Run a breadth-first search over the cables whenever the station is offline.",
approach=r'''
**Search on demand.** From the offline station, visit its whole grid (cables of offline stations still connect) and take the smallest online number.

* Time: **O(q · (c + n))** — a search per check.
* Space: **O(c + n)** — neighbour lists, queue and marks.
''',
tc="n2", sc="n",
java=r'''
public class PowerGridMaintenance {

    public int[] processQueries(int c, int[][] connections, int[][] queries) {
        List<List<Integer>> near = new ArrayList<>();
        for (int i = 0; i <= c; i++) near.add(new ArrayList<>());
        for (int[] e : connections) {
            near.get(e[0]).add(e[1]);
            near.get(e[1]).add(e[0]);
        }
        boolean[] offline = new boolean[c + 1];
        List<Integer> answers = new ArrayList<>();
        for (int[] q : queries) {
            if (q[0] == 2) offline[q[1]] = true;
            else answers.add(offline[q[1]] ? smallest(near, offline, q[1]) : q[1]);
        }
        return answers.stream().mapToInt(Integer::intValue).toArray();
    }

    private int smallest(List<List<Integer>> near, boolean[] offline, int start) {
        boolean[] seen = new boolean[offline.length];
        Deque<Integer> queue = new ArrayDeque<>(List.of(start));
        seen[start] = true;
        int best = -1;
        while (!queue.isEmpty()) {
            int x = queue.poll();
            if (!offline[x] && (best < 0 || x < best)) best = x;
            for (int y : near.get(x)) {
                if (seen[y]) continue;
                seen[y] = true;
                queue.add(y);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(c, E, Q) {
  const N = [...Array(c).keys()].map(i => ({ id: i + 1, label: i + 1, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / c)), y: Math.round(145 - 105 * Math.cos(2 * Math.PI * i / c)) })), off = {}, o = []; const V = hl => A.graph('stations', N, E, { hl: { ...Object.fromEntries(Object.keys(off).map(k => [k, 'bad'])), ...hl } }); A.step('Search the grid only when a station is offline.', V({})); for (const [t, x] of Q) { if (t === 2) { off[x] = 1; A.step(`Station ${x} goes offline.`, V({})); continue; } if (!off[x]) { o.push(x); A.step(`Check ${x}: online.`, V({ [x]: 'ok' }), A.arr('answers', o)); continue; } const s = [x]; for (const y of s) E.forEach(([a, b]) => { const z = a === y ? b : b === y ? a : 0; if (z && !s.includes(z)) s.push(z); }); A.step(`Check ${x}: offline. Visit its grid: ${s.join(', ')}.`, V(Object.fromEntries(s.map(y => [y, off[y] ? 'bad' : 'cur'])))); const g = s.filter(y => !off[y]), r = g.length ? Math.min(...g) : -1; o.push(r); A.step(r > 0 ? `The smallest online station is ${r}.` : 'Nobody is online.', V(r > 0 ? { [r]: 'ok' } : {}), A.arr('answers', o)); } A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Two grids', '6 stations', () => run(6, [[1, 4], [4, 6], [2, 5]], [[2, 4], [1, 4], [2, 5], [1, 5], [2, 2], [1, 5]]));
''',
)],
spec=r'''
Stations `1` to `c` are joined by cables into grids and all start online. Query `[2, x]` takes station `x` offline (cables stay). Query `[1, x]` asks who handles a check of `x`: `x` itself if online, otherwise the online station with the smallest number in its grid, or -1. Return the answers of all queries of type 1.

**Example**
```
c = 5, connections = [[1,2],[2,3],[3,4],[4,5]], queries = [[1,3],[2,1],[1,1],[2,2],[1,2]] → [3,2,3]
c = 3, connections = [], queries = [[1,1],[2,1],[1,1]]                                     → [1,-1]
```

**Constraints**
* `c, n <= 10^5`, up to `2 * 10^5` queries
''',
approach=r'''
**Union find plus sorted members.** Find the grids with union find. Adding the stations in increasing order gives a sorted list per grid. For a check of an offline station, move the pointer of the grid past all offline stations; the next one is the answer. As no station ever returns, each is passed only once.

* Time: **O((c + n) log c + q)** — unions with path halving; all pointer moves together are O(c).
* Space: **O(c)** — parents, lists and pointers.
''',
tc="nlogn", sc="n",
java=r'''
public class PowerGridMaintenance {

    public int[] processQueries(int c, int[][] connections, int[][] queries) {
        int[] parent = new int[c + 1], next = new int[c + 1];
        List<List<Integer>> members = new ArrayList<>();
        for (int i = 0; i <= c; i++) {
            parent[i] = i;
            members.add(new ArrayList<>());
        }
        for (int[] e : connections) parent[find(parent, e[0])] = find(parent, e[1]);
        for (int i = 1; i <= c; i++) members.get(find(parent, i)).add(i);
        boolean[] offline = new boolean[c + 1];
        List<Integer> answers = new ArrayList<>();
        for (int[] q : queries) {
            int x = q[1];
            if (q[0] == 2) offline[x] = true;
            else if (!offline[x]) answers.add(x);
            else {
                int grid = find(parent, x);
                List<Integer> list = members.get(grid);
                while (next[grid] < list.size() && offline[list.get(next[grid])]) next[grid]++;
                answers.add(next[grid] < list.size() ? list.get(next[grid]) : -1);
            }
        }
        return answers.stream().mapToInt(Integer::intValue).toArray();
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
test=r'''
class PowerGridMaintenanceTest {

    private final PowerGridMaintenance solution = new PowerGridMaintenance();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 2, 3}, solution.processQueries(5, new int[][]{{1, 2}, {2, 3}, {3, 4}, {4, 5}}, new int[][]{{1, 3}, {2, 1}, {1, 1}, {2, 2}, {1, 2}}));
        assertArrayEquals(new int[]{1, -1}, solution.processQueries(3, new int[][]{}, new int[][]{{1, 1}, {2, 1}, {1, 1}}));
        assertArrayEquals(new int[]{4, 4, -1}, solution.processQueries(4, new int[][]{{1, 3}, {4, 2}}, new int[][]{{2, 2}, {1, 2}, {1, 4}, {2, 4}, {1, 2}}));
    }
}
''',
trace=r'''
function run(c, E, Q) {
  const N = [...Array(c).keys()].map(i => ({ id: i + 1, label: i + 1, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / c)), y: Math.round(145 - 105 * Math.cos(2 * Math.PI * i / c)) })), p = [...Array(c + 1).keys()], f = x => (p[x] === x ? x : f(p[x])), off = {}, o = []; E.forEach(([a, b]) => (p[f(a)] = f(b))); const G = x => [...Array(c).keys()].map(i => i + 1).filter(y => f(y) === f(x)); const V = hl => A.graph('stations', N, E, { hl: { ...Object.fromEntries(Object.keys(off).map(k => [k, 'bad'])), ...hl } }); A.step('Find the grids. All stations are online.', V({})); for (const [t, x] of Q) { if (t === 2) { off[x] = 1; A.step(`Station ${x} goes offline.`, V({})); continue; } if (!off[x]) { o.push(x); A.step(`Check ${x}: it is online and handles it itself.`, V({ [x]: 'ok' }), A.arr('answers', o)); continue; } const g = G(x), r = g.find(y => !off[y]) ?? -1; o.push(r); A.step(`Check ${x}: offline. ${r > 0 ? `The first online station of its grid is ${r}` : 'Its whole grid is offline'}.`, V(r > 0 ? { [r]: 'ok' } : {}), A.arr('sorted grid', g, { noIdx: true, hl: Object.fromEntries(g.map((y, i) => [i, off[y] ? 'bad' : y === r ? 'ok' : ''])) }), A.arr('answers', o)); } A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('One long grid', '5 stations', () => run(5, [[1, 2], [2, 3], [3, 4], [4, 5]], [[1, 3], [2, 1], [1, 1], [2, 2], [1, 2]]));
A.scenario('Two grids', '6 stations', () => run(6, [[1, 4], [4, 6], [2, 5]], [[2, 4], [1, 4], [2, 5], [1, 5], [2, 2], [1, 5]]));
'''),

P(num=905, slug="sort-array-by-parity", title="Sort Array By Parity", diff="Easy", topic="Two Pointers", cls="SortArrayByParity",
idea="Keep the border of the even part; every even number found is swapped to it.",
vname="Swap even numbers forward",
variants=[dict(
name="Two passes into a new array",
idea="Copy the even numbers first, then the odd ones.",
approach=r'''
**Stable copy.** Both parts keep their original order, at the cost of a second array.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the new array.
''',
tc="n", sc="n",
java=r'''
public class SortArrayByParity {

    public int[] sortArrayByParity(int[] nums) {
        int[] out = new int[nums.length];
        int k = 0;
        for (int parity = 0; parity < 2; parity++)
            for (int x : nums) if (x % 2 == parity) out[k++] = x;
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const o = []; A.step('First pass: even numbers.', A.arr('nums', a)); for (const p of [0, 1]) a.forEach((x, i) => { if (x % 2 === p) { o.push(x); A.step(`Copy ${x}${p ? ', an odd number' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('new', o, { hl: { [o.length - 1]: 'ok' } })); } }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Mixed numbers', '[3,1,2,4]', () => run([3, 1, 2, 4]));
''',
)],
spec=r'''
Move all even numbers of `nums` to the front, followed by all odd ones. Any order inside the two parts is accepted.

**Example**
```
[3,1,2,4] → [2,4,1,3] (or another valid order)
```

**Constraints**
* `1 <= nums.length <= 5000`
''',
approach=r'''
**Partition in place.** `even` is the number of even values placed so far. When the reader finds an even value, swap it with the element at `even` and move the border on.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SortArrayByParity {

    public int[] sortArrayByParity(int[] nums) {
        int even = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] % 2 != 0) continue;
            int t = nums[i];
            nums[i] = nums[even];
            nums[even++] = t;
        }
        return nums;
    }
}
''',
test=r'''
class SortArrayByParityTest {

    private final SortArrayByParity solution = new SortArrayByParity();

    private void check(int... nums) {
        int[] out = solution.sortArrayByParity(nums.clone());
        boolean odd = false;
        for (int x : out) {
            if (x % 2 != 0) odd = true;
            else assertFalse(odd);
        }
        int[] a = nums.clone(), b = out.clone();
        Arrays.sort(a);
        Arrays.sort(b);
        assertArrayEquals(a, b);
    }

    @Test
    void examples() {
        check(3, 1, 2, 4);
        check(0);
        check(1, 3, 5);
        check(2, 7, 0, 9, 9, 4);
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); let e = 0; A.step('The even part is still empty.', A.arr('nums', a), A.vars({ even: 0 })); a.slice().forEach((_, i) => { if (a[i] % 2) { A.step(`${a[i]} is odd: leave it.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ even: e })); return; } const x = a[i]; [a[i], a[e]] = [a[e], a[i]]; e++; A.step(`${x} is even: swap it to position ${e - 1}.`, A.arr('nums', a, { range: [0, e - 1], hl: { [e - 1]: 'ok', ...(i !== e - 1 ? { [i]: 'alt' } : {}) } }), A.vars({ even: e })); }); A.step('Even numbers first, odd ones after.', A.arr('Result', a, { hl: Object.fromEntries(a.map((x, i) => [i, x % 2 ? '' : 'ok'])) }));
}
A.scenario('Mixed numbers', '[3,1,2,4]', () => run([3, 1, 2, 4]));
A.scenario('Even at the start and end', '[2,7,0,9,4]', () => run([2, 7, 0, 9, 4]));
'''),

P(num=1021, slug="remove-outermost-parentheses", title="Remove Outermost Parentheses", diff="Easy", topic="Stack", cls="RemoveOuterParentheses",
idea="A bracket is an outer one if it opens at depth 0 or closes back to depth 0.",
vname="Depth counter",
variants=[dict(
name="Cut out primitive parts",
idea="Find the end of each part and copy everything between its first and last bracket.",
approach=r'''
**Balance zero.** A primitive part ends where the balance returns to 0. Take the substring without its first and last character and continue behind it.

* Time: **O(n)** — finding and copying each part.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class RemoveOuterParentheses {

    public String removeOuterParentheses(String s) {
        StringBuilder out = new StringBuilder();
        for (int from = 0, i = 0, balance = 0; i < s.length(); i++) {
            balance += s.charAt(i) == '(' ? 1 : -1;
            if (balance > 0) continue;
            out.append(s, from + 1, i);
            from = i + 1;
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  let b = 0, f = 0, o = ''; const B = []; let x = 0; for (const c of s) B.push(x += c === '(' ? 1 : -1); A.step('Compute the balance. Each 0 ends a part.', A.chars('s', s), A.arr('balance', B, { hl: Object.fromEntries(B.map((v, i) => [i, v ? '' : 'ok'])) })); B.forEach((v, i) => { if (v) return; A.step(`Positions ${f} to ${i} form a part.`, A.chars('s', s, { range: [f, i], hl: { [f]: 'bad', [i]: 'bad' } })); o += s.slice(f + 1, i); A.step(`Copy "${s.slice(f + 1, i)}".`, A.chars('s', s, { range: [f, i] }), A.vars({ result: o || '–' })); f = i + 1; }); A.step(`Result: "${o}".`, A.text('Result', o || '""', 'ok'));
}
A.scenario('Two parts', '"(()())(())"', () => run('(()())(())'));
''',
)],
spec=r'''
A valid parentheses string is a chain of primitive parts, which cannot be split any further. Remove the outer pair of each primitive part.

**Example**
```
"(()())(())" → "()()()"
"()()"       → ""
```

**Constraints**
* `1 <= s.length <= 10^5`, `s` is valid
''',
approach=r'''
**Track the depth.** For `(`, copy it only if the depth before it is above 0. For `)`, lower the depth first and copy it only if the depth is still above 0.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class RemoveOuterParentheses {

    public String removeOuterParentheses(String s) {
        StringBuilder out = new StringBuilder();
        int depth = 0;
        for (char c : s.toCharArray()) {
            if (c == ')') depth--;
            if (depth > 0) out.append(c);
            if (c == '(') depth++;
        }
        return out.toString();
    }
}
''',
test=r'''
class RemoveOuterParenthesesTest {

    private final RemoveOuterParentheses solution = new RemoveOuterParentheses();

    @Test
    void examples() {
        assertEquals("()()()", solution.removeOuterParentheses("(()())(())"));
        assertEquals("()()()()(())", solution.removeOuterParentheses("(()())(())(()(()))"));
        assertEquals("", solution.removeOuterParentheses("()()"));
    }
}
''',
trace=r'''
function run(s) {
  let d = 0, o = ''; const k = {}; A.step('Copy only what lies inside another pair.', A.chars('s', s)); [...s].forEach((c, i) => { if (c === ')') d--; const u = d > 0; if (u) o += c; k[i] = u ? 'ok' : 'bad'; A.step(u ? `${c} at depth ${d}: copy it.` : `${c} is an outer bracket: skip it.`, A.chars('s', s, { hl: k }), A.vars({ result: o || '–' })); if (c === '(') d++; }); A.step(`Result: "${o}".`, A.text('Result', o || '""', 'ok'));
}
A.scenario('Two parts', '"(()())(())"', () => run('(()())(())'));
A.scenario('Nothing remains', '"()()"', () => run('()()'));
'''),

P(num=1386, slug="cinema-seat-allocation", title="Cinema Seat Allocation", diff="Medium", topic="Bit Manipulation", cls="CinemaSeats",
idea="Only rows with reservations need a look; three masks test the possible places for a group.",
vname="Bit mask per row",
variants=[dict(
name="Sort the reservations",
idea="Sort by row, then test the three blocks for each run of equal rows.",
approach=r'''
**Groups of equal rows.** After sorting, the reservations of a row are neighbours. For each run, note which blocks are hit, seat by seat, and add the difference to two groups per row.

* Time: **O(r log r)** — sorting `r` reservations.
* Space: **O(r)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class CinemaSeats {

    public int maxNumberOfFamilies(int n, int[][] reservedSeats) {
        int[][] seats = reservedSeats.clone();
        Arrays.sort(seats, Comparator.comparingInt(s -> s[0]));
        int groups = 2 * n;
        for (int i = 0; i < seats.length; ) {
            boolean left = true, middle = true, right = true;
            for (int row = seats[i][0]; i < seats.length && seats[i][0] == row; i++) {
                int s = seats[i][1];
                if (s >= 2 && s <= 5) left = false;
                if (s >= 4 && s <= 7) middle = false;
                if (s >= 6 && s <= 9) right = false;
            }
            if (left && right) continue;
            groups -= left || right || middle ? 1 : 2;
        }
        return groups;
    }
}
''',
trace=r'''
function run(n, R) {
  const S = R.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), L = S.map(s => `${s[0]}: ${s[1]}`); let g = 2 * n; A.step('Sort the reserved seats by row (row: seat).', A.arr('reserved', L, { noIdx: true }), A.vars({ groups: g })); for (let i = 0; i < S.length;) { const f = i, r = S[i][0]; let l = true, m = true, q = true; for (; i < S.length && S[i][0] === r; i++) { const s = S[i][1]; if (s >= 2 && s <= 5) l = false; if (s >= 4 && s <= 7) m = false; if (s >= 6 && s <= 9) q = false; } const x = l && q ? 0 : l || q || m ? 1 : 2; g -= x; A.step(`Row ${r}: 2–5 ${l ? 'free' : 'hit'}, 4–7 ${m ? 'free' : 'hit'}, 6–9 ${q ? 'free' : 'hit'}. ${x ? `${x} group${x > 1 ? 's' : ''} fewer` : 'Both groups still fit'}.`, A.arr('reserved', L, { noIdx: true, range: [f, i - 1] }), A.vars({ groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Three rows', '6 reserved seats', () => run(3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]));
''',
)],
spec=r'''
Each of `n` rows has seats 1 to 10 with aisles after seats 3 and 7. A group of four needs seats 2–5, 6–9 or 4–7 of one row. Return how many groups fit at most, given the reserved seats `[row, seat]`.

**Example**
```
n = 3, [[1,2],[1,3],[1,8],[2,6],[3,1],[3,10]] → 4
n = 2, [[2,1],[1,8],[2,6]]                    → 2
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` reserved seats
''',
approach=r'''
**Start with two groups per row.** Rows without reservations hold two groups. For the others, collect the reserved seats as bits. If 2–5 and 6–9 are free, two groups fit; if any of the three blocks is free, one; otherwise none.

* Time: **O(r)** — `r` reserved seats.
* Space: **O(r)** — a mask for each row that occurs.
''',
tc="n", sc="n",
java=r'''
public class CinemaSeats {

    public int maxNumberOfFamilies(int n, int[][] reservedSeats) {
        MyHashMap<Integer, Integer> reserved = new MyHashMap<>();
        for (int[] s : reservedSeats) reserved.merge(s[0], 1 << s[1], (a, b) -> a | b);
        int left = 0b0000111100, right = 0b1111000000, middle = 0b0011110000;
        int groups = 2 * (n - reserved.size());
        for (int row : reserved.values()) {
            boolean l = (row & left) == 0, r = (row & right) == 0;
            if (l && r) groups += 2;
            else if (l || r || (row & middle) == 0) groups++;
        }
        return groups;
    }
}
''',
test=r'''
class CinemaSeatsTest {

    private final CinemaSeats solution = new CinemaSeats();

    @Test
    void examples() {
        assertEquals(4, solution.maxNumberOfFamilies(3, new int[][]{{1, 2}, {1, 3}, {1, 8}, {2, 6}, {3, 1}, {3, 10}}));
        assertEquals(2, solution.maxNumberOfFamilies(2, new int[][]{{2, 1}, {1, 8}, {2, 6}}));
        assertEquals(4, solution.maxNumberOfFamilies(4, new int[][]{{4, 3}, {1, 4}, {4, 6}, {1, 7}}));
        assertEquals(1999999999, solution.maxNumberOfFamilies(1000000000, new int[][]{{5, 5}}));
    }
}
''',
trace=r'''
function run(n, R) {
  const G = [...Array(n)].map(() => new Array(10).fill('')); R.forEach(([r, s]) => (G[r - 1][s - 1] = '✕')); const D = {}; let g = 0; A.step('✕ marks reserved seats. Possible places are seats 2–5, 6–9 and 4–7.', A.grid('cinema (columns are seats 1 to 10)', G)); for (let r = 0; r < n; r++) { const f = (a, b) => G[r].slice(a - 1, b).every(x => !x), P = f(2, 5) && f(6, 9) ? [[2, 5], [6, 9]] : f(2, 5) ? [[2, 5]] : f(6, 9) ? [[6, 9]] : f(4, 7) ? [[4, 7]] : []; P.forEach(([a, b], k) => { for (let s = a; s <= b; s++) D[`${r},${s - 1}`] = k ? 'alt' : 'ok'; }); g += P.length; A.step(`Row ${r + 1}: ${P.length ? P.map(p => `seats ${p.join('–')}`).join(' and ') : 'no block is free'}.`, A.grid('cinema (columns are seats 1 to 10)', G, { hl: D }), A.vars({ groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Three rows', '6 reserved seats', () => run(3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]));
A.scenario('A full row', '5 reserved seats', () => run(3, [[1, 5], [1, 6], [2, 3], [2, 8], [3, 10]]));
'''),

P(num=1922, slug="count-good-numbers", title="Count Good Numbers", diff="Medium", topic="Math", cls="CountGoodNumbers",
idea="Multiply 5 choices for even places and 4 for odd places, with powers by squaring.",
vname="Fast exponentiation",
variants=[dict(
name="Multiply place by place",
idea="Go through all places and multiply by 5 or 4.",
approach=r'''
**Simple loop.** Correct, but hopeless for lengths like 10^15.

* Time: **O(n)** — one multiplication per place.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CountGoodNumbers {

    public int countGoodNumbers(long n) {
        long result = 1;
        for (long i = 0; i < n; i++) result = result * (i % 2 == 0 ? 5 : 4) % 1_000_000_007;
        return (int) result;
    }
}
''',
trace=r'''
function run(n) {
  let r = 1; const C = [...Array(n).keys()].map(i => (i % 2 ? 4 : 5)); A.step('5 even digits for even places, 4 primes for odd places.', A.arr('choices per place', C)); C.forEach((c, i) => { r *= c; A.step(`Place ${i}: times ${c} makes ${r}.`, A.arr('choices per place', C, { hl: { [i]: 'cur' } }), A.vars({ result: r })); }); A.step(`${r} good strings.`, A.text('Result', r, 'ok'));
}
A.scenario('Odd length', 'n = 5', () => run(5));
''',
)],
spec=r'''
A digit string is good if the digits at even indices are even (0, 2, 4, 6, 8) and those at odd indices are prime (2, 3, 5, 7). Return how many good strings of length `n` exist, modulo `10^9 + 7`.

**Example**
```
1  → 5
4  → 400
50 → 564908303
```

**Constraints**
* `1 <= n <= 10^15`
''',
approach=r'''
**5^⌈n/2⌉ · 4^⌊n/2⌋.** The places are independent. Two neighbouring places have 20 choices, so compute `20^(n / 2)` and multiply by 5 for an odd length. Squaring the base while halving the exponent needs about 50 steps for the largest `n`.

* Time: **O(log n)** — one step per bit of the exponent.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class CountGoodNumbers {

    public int countGoodNumbers(long n) {
        long mod = 1_000_000_007, result = n % 2 == 0 ? 1 : 5, base = 20;
        for (long e = n / 2; e > 0; e /= 2) {
            if (e % 2 == 1) result = result * base % mod;
            base = base * base % mod;
        }
        return (int) result;
    }
}
''',
test=r'''
class CountGoodNumbersTest {

    private final CountGoodNumbers solution = new CountGoodNumbers();

    @Test
    void examples() {
        assertEquals(5, solution.countGoodNumbers(1));
        assertEquals(400, solution.countGoodNumbers(4));
        assertEquals(564908303, solution.countGoodNumbers(50));
        assertEquals(2000, solution.countGoodNumbers(5));
    }
}
''',
trace=r'''
function run(n) {
  const M = 1000000007n; let r = n % 2 ? 5n : 1n, b = 20n, e = Math.floor(n / 2); A.step(`Length ${n}: ${e} pair${e === 1 ? '' : 's'} with 5 × 4 = 20 choices${n % 2 ? ' and one single even place with 5' : ''}.`, A.arr('choices per place', [...Array(Math.min(n, 14)).keys()].map(i => (i % 2 ? 4 : 5)))); A.step(`Compute 20^${e}. In binary, ${e} is ${e.toString(2)}.`, A.vars({ result: String(r), base: String(b), exponent: e })); while (e) { const o = e % 2; if (o) r = r * b % M; b = b * b % M; e = Math.floor(e / 2); A.step(`${o ? 'The last bit is 1: multiply the result. ' : 'The last bit is 0. '}Then square the base.`, A.vars({ result: String(r), base: String(b), exponent: e })); } A.step(`${r} good strings (modulo 10⁹ + 7).`, A.text('Result', String(r), 'ok'));
}
A.scenario('Odd length', 'n = 5', () => run(5));
A.scenario('Longer string', 'n = 50', () => run(50));
'''),

P(num=1614, slug="maximum-nesting-depth-of-the-parentheses", title="Maximum Nesting Depth of the Parentheses", diff="Easy", topic="String", cls="MaxNestingDepth",
idea="The depth at each place is the number of open brackets; keep its maximum.",
vname="Count open brackets",
variants=[dict(
name="Remove inner pairs in rounds",
idea="Keep only brackets and delete all \"()\" again and again; the number of rounds is the depth.",
approach=r'''
**Peeling.** Each round removes the innermost pairs. Deleting `()` once can make new pairs, but these belong to the next round.

* Time: **O(n²)** — up to n/2 rounds over the string.
* Space: **O(n)** — the string.
''',
tc="n2", sc="n",
java=r'''
public class MaxNestingDepth {

    public int maxDepth(String s) {
        s = s.replaceAll("[^()]", "");
        int rounds = 0;
        while (!s.isEmpty()) {
            StringBuilder next = new StringBuilder();
            for (int i = 0; i < s.length(); i++) {
                if (s.startsWith("()", i)) i++;
                else next.append(s.charAt(i));
            }
            s = next.toString();
            rounds++;
        }
        return rounds;
    }
}
''',
trace=r'''
function run(s) {
  A.step('Start with the expression.', A.chars('s', s)); s = s.replace(/[^()]/g, ''); A.step('Keep only the brackets.', A.chars('brackets', s)); let r = 0; while (s) { let o = ''; const hl = {}; for (let i = 0; i < s.length; i++) { if (s.startsWith('()', i)) { hl[i] = hl[i + 1] = 'bad'; i++; } else o += s[i]; } r++; A.step(`Round ${r}: remove the marked pairs.`, A.chars('brackets', s, { hl }), A.vars({ rounds: r })); s = o; } A.step(`Nothing is left after ${r} rounds.`, A.text('Result', r, 'ok'));
}
A.scenario('An expression', '"(1+(2*3)+((8)/4))+1"', () => run('(1+(2*3)+((8)/4))+1'));
''',
)],
spec=r'''
Return the largest number of nested parentheses in the valid expression `s`, which may also contain digits and `+ - * /`.

**Example**
```
"(1+(2*3)+((8)/4))+1" → 3
"()(())((()()))"      → 3
```

**Constraints**
* `1 <= s.length <= 100`
''',
approach=r'''
**Counter.** `(` raises the depth, `)` lowers it, everything else is ignored.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaxNestingDepth {

    public int maxDepth(String s) {
        int depth = 0, best = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') best = Math.max(best, ++depth);
            else if (c == ')') depth--;
        }
        return best;
    }
}
''',
test=r'''
class MaxNestingDepthTest {

    private final MaxNestingDepth solution = new MaxNestingDepth();

    @Test
    void examples() {
        assertEquals(3, solution.maxDepth("(1+(2*3)+((8)/4))+1"));
        assertEquals(3, solution.maxDepth("(1)+((2))+(((3)))"));
        assertEquals(3, solution.maxDepth("()(())((()()))"));
        assertEquals(0, solution.maxDepth("1+2"));
    }
}
''',
trace=r'''
function run(s) {
  let d = 0, b = 0; A.step('Follow the depth.', A.chars('s', s)); [...s].forEach((c, i) => { if (c === '(') b = Math.max(b, ++d); else if (c === ')') d--; else return; A.step(c === '(' ? `( opens: depth ${d}.` : `) closes: depth ${d}.`, A.chars('s', s, { hl: { [i]: c === '(' ? 'ok' : 'cur' } }), A.vars({ depth: d, best: b })); }); A.step(`Largest depth: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('An expression', '"(1+(2*3)+((8)/4))+1"', () => run('(1+(2*3)+((8)/4))+1'));
A.scenario('Brackets only', '"()(())"', () => run('()(())'));
'''),

P(num=829, slug="consecutive-numbers-sum", title="Consecutive Numbers Sum", diff="Hard", topic="Math", cls="ConsecutiveNumbersSum",
idea="Each odd divisor of n belongs to exactly one way of writing n as a sum of consecutive numbers.",
vname="Count odd divisors",
variants=[dict(
name="Try every length",
idea="For each number of terms, check whether the first term is a whole number.",
approach=r'''
**Solve for the first term.** `k` terms starting at `a` give `k·a + k(k - 1)/2`. So `n - k(k - 1)/2` must be positive and divisible by `k`. The number of terms is at most about √(2n).

* Time: **O(√n)** — all possible lengths.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ConsecutiveNumbersSum {

    public int consecutiveNumbersSum(int n) {
        int ways = 0;
        for (int k = 1, rest = n; rest > 0; rest -= k++) if (rest % k == 0) ways++;
        return ways;
    }
}
''',
trace=r'''
function run(n) {
  let w = 0; A.step(`Try every number of terms for ${n}.`, A.vars({ n })); for (let k = 1, r = n; r > 0; r -= k++) { const ok = r % k === 0; if (ok) w++; A.step(`${k} term${k > 1 ? 's' : ''}: ${n} − ${k * (k - 1) / 2} = ${r}, ${ok ? `divisible by ${k}: first term ${r / k}` : `not divisible by ${k}`}.`, A.arr('terms', ok ? [...Array(k).keys()].map(i => r / k + i) : [], { noIdx: true }), A.vars({ ways: w })); } A.step(`${w} ways.`, A.text('Result', w, 'ok'));
}
A.scenario('Two prime factors', 'n = 15', () => run(15));
A.scenario('A power of two', 'n = 16', () => run(16));
''',
)],
spec=r'''
Return in how many ways `n` can be written as a sum of consecutive positive integers (a single number counts as well).

**Example**
```
5  → 2   (5, 2 + 3)
9  → 3   (9, 4 + 5, 2 + 3 + 4)
15 → 4
```

**Constraints**
* `1 <= n <= 10^9`
''',
approach=r'''
**Odd divisors.** A sum of `k` numbers with the first `a` is `k(2a + k - 1) / 2`. The factors `k` and `2a + k - 1` of `2n` have different parity, and every odd divisor of `n` leads to exactly one such pair. The number of odd divisors is the product of `exponent + 1` over the odd prime factors.

* Time: **O(√n)** — trial division.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ConsecutiveNumbersSum {

    public int consecutiveNumbersSum(int n) {
        while (n % 2 == 0) n /= 2;
        int ways = 1;
        for (int p = 3; p * p <= n; p += 2) {
            int exponent = 0;
            for (; n % p == 0; n /= p) exponent++;
            ways *= exponent + 1;
        }
        return n > 1 ? ways * 2 : ways;
    }
}
''',
test=r'''
class ConsecutiveNumbersSumTest {

    private final ConsecutiveNumbersSum solution = new ConsecutiveNumbersSum();

    @Test
    void examples() {
        assertEquals(2, solution.consecutiveNumbersSum(5));
        assertEquals(3, solution.consecutiveNumbersSum(9));
        assertEquals(4, solution.consecutiveNumbersSum(15));
        assertEquals(1, solution.consecutiveNumbersSum(16));
        assertEquals(6, solution.consecutiveNumbersSum(90));
    }
}
''',
trace=r'''
function run(n) {
  const N = n; A.step(`Factor ${n} and count its odd divisors.`, A.vars({ n })); while (n % 2 === 0) n /= 2; A.step(n === N ? 'It is odd already.' : `Remove all factors 2: ${n} remains.`, A.vars({ n })); let w = 1; for (let p = 3; p * p <= n; p += 2) { let e = 0; while (n % p === 0) { n /= p; e++; } w *= e + 1; A.step(e ? `${p} divides it ${e} time${e > 1 ? 's' : ''}: times ${e + 1}.` : `${p} does not divide it.`, A.vars({ p, rest: n, ways: w })); } if (n > 1) { w *= 2; A.step(`The rest ${n} is a prime: times 2.`, A.vars({ ways: w })); } const L = []; for (let k = 1; k * (k + 1) / 2 <= N; k++) { const r = N - k * (k - 1) / 2; if (r % k === 0) L.push([...Array(k).keys()].map(i => r / k + i).join(' + ')); } A.step('These are the sums.', A.arr('sums', L, { noIdx: true })); A.step(`${w} ways.`, A.text('Result', w, 'ok'));
}
A.scenario('Two prime factors', 'n = 15', () => run(15));
A.scenario('An even number', 'n = 90', () => run(90));
'''),

P(num=715, slug="range-module", title="Range Module", diff="Hard", topic="Design", cls="RangeModule",
idea="Keep merged ranges sorted by start; each operation touches only the neighbours it overlaps.",
vname="Disjoint ranges in a sorted map",
variants=[dict(
name="List of ranges",
idea="Rebuild the sorted list of ranges for every change.",
approach=r'''
**Linear scan.** To add, collect all overlapping ranges into one; to remove, split every range into the parts left and right of the hole.

* Time: **O(n)** — per call.
* Space: **O(n)** — the list.
''',
tc="n", sc="n",
java=r'''
public class RangeModule {

    private List<int[]> ranges = new ArrayList<>();

    public void addRange(int left, int right) {
        List<int[]> next = new ArrayList<>();
        for (int[] r : ranges) {
            if (r[1] < left || r[0] > right) next.add(r);
            else {
                left = Math.min(left, r[0]);
                right = Math.max(right, r[1]);
            }
        }
        next.add(new int[]{left, right});
        ranges = next;
    }

    public boolean queryRange(int left, int right) {
        for (int[] r : ranges) if (r[0] <= left && right <= r[1]) return true;
        return false;
    }

    public void removeRange(int left, int right) {
        List<int[]> next = new ArrayList<>();
        for (int[] r : ranges) {
            if (r[0] < Math.min(r[1], left)) next.add(new int[]{r[0], Math.min(r[1], left)});
            if (Math.max(r[0], right) < r[1]) next.add(new int[]{Math.max(r[0], right), r[1]});
        }
        ranges = next;
    }
}
''',
trace=r'''
function run(O) {
  let R = []; const N = r => `[${r[0]}, ${r[1]})`, V = hl => A.arr('ranges', R.map(N), { noIdx: true, hl: hl || {} }); A.step('Scan the whole list for each call.', V()); for (const [o, l, r] of O) { if (o === 'add') { const t = R.map((x, i) => i).filter(i => R[i][1] >= l && R[i][0] <= r); A.step(`add [${l}, ${r}): ${t.length} range${t.length === 1 ? '' : 's'} overlap or touch.`, V(Object.fromEntries(t.map(i => [i, 'cur'])))); const a = Math.min(l, ...t.map(i => R[i][0])), b = Math.max(r, ...t.map(i => R[i][1])); R = [...R.filter((_, i) => !t.includes(i)), [a, b]]; A.step(`Now ${N([a, b])} is in the list.`, V({ [R.length - 1]: 'ok' })); } else if (o === 'remove') { R = R.flatMap(([a, b]) => [[a, Math.min(b, l)], [Math.max(a, r), b]].filter(x => x[0] < x[1])); A.step(`remove [${l}, ${r}): keep the parts left and right of it.`, V()); } else { const k = R.findIndex(x => x[0] <= l && x[1] >= r); A.step(`query [${l}, ${r}): ${k >= 0}.`, V(k >= 0 ? { [k]: 'ok' } : {})); } }
}
A.scenario('Merge, then cut', '5 calls', () => run([['add', 1, 5], ['add', 8, 12], ['add', 4, 9], ['remove', 6, 7], ['query', 5, 8]]));
''',
)],
spec=r'''
Track half-open ranges of numbers: `addRange(l, r)` tracks `[l, r)`, `removeRange(l, r)` stops tracking it, and `queryRange(l, r)` returns whether every number in `[l, r)` is tracked.

**Example**
```
addRange(10, 20), removeRange(14, 16)
queryRange(10, 14) → true, queryRange(13, 15) → false, queryRange(16, 17) → true
```

**Constraints**
* `1 <= l < r <= 10^9`, up to `10^4` calls
''',
approach=r'''
**TreeMap from start to end.** The stored ranges never touch. *Query*: the range with the largest start at most `l` must reach to `r`. *Add*: extend `l` and `r` by the overlapping or touching ranges and replace all of them by one. *Remove*: cut off what sticks out on both sides and delete the rest.

* Time: **O(k log n)** — per call, `k` ranges are replaced; each added range is deleted only once, so O(log n) on average.
* Space: **O(n)** — the ranges.
''',
tc="n", sc="n",
java=r'''
public class RangeModule {

    private final TreeMap<Integer, Integer> ranges = new TreeMap<>();

    public void addRange(int left, int right) {
        Map.Entry<Integer, Integer> a = ranges.floorEntry(left), b = ranges.floorEntry(right);
        if (a != null && a.getValue() >= left) left = a.getKey();
        if (b != null && b.getValue() > right) right = b.getValue();
        ranges.subMap(left, true, right, true).clear();
        ranges.put(left, right);
    }

    public boolean queryRange(int left, int right) {
        Map.Entry<Integer, Integer> a = ranges.floorEntry(left);
        return a != null && a.getValue() >= right;
    }

    public void removeRange(int left, int right) {
        Map.Entry<Integer, Integer> a = ranges.lowerEntry(left), b = ranges.lowerEntry(right);
        if (b != null && b.getValue() > right) ranges.put(right, b.getValue());
        if (a != null && a.getValue() > left) ranges.put(a.getKey(), left);
        ranges.subMap(left, true, right, false).clear();
    }
}
''',
test=r'''
class RangeModuleTest {

    @Test
    void examples() {
        RangeModule m = new RangeModule();
        m.addRange(10, 20);
        m.removeRange(14, 16);
        assertTrue(m.queryRange(10, 14));
        assertFalse(m.queryRange(13, 15));
        assertTrue(m.queryRange(16, 17));
        m.addRange(14, 16);
        assertTrue(m.queryRange(10, 20));
        m.addRange(30, 40);
        m.addRange(15, 35);
        assertTrue(m.queryRange(10, 40));
        m.removeRange(5, 12);
        assertFalse(m.queryRange(11, 13));
        assertTrue(m.queryRange(12, 40));
        m.removeRange(1, 100);
        assertFalse(m.queryRange(20, 21));
    }
}
''',
trace=r'''
function run(O) {
  let R = []; const V = hl => A.arr('ranges', R.map(r => `[${r[0]}, ${r[1]})`), { noIdx: true, hl: hl || {} }); A.step('No range is tracked.', V()); for (const [o, l, r] of O) { if (o === 'add') { const t = R.filter(x => x[1] >= l && x[0] <= r), a = Math.min(l, ...t.map(x => x[0])), b = Math.max(r, ...t.map(x => x[1])); R = [...R.filter(x => !t.includes(x)), [a, b]].sort((x, y) => x[0] - y[0]); A.step(`add [${l}, ${r}): ${t.length ? `merge with ${t.length} range${t.length > 1 ? 's' : ''} to [${a}, ${b})` : 'a new range'}.`, V({ [R.findIndex(x => x[0] === a)]: 'ok' })); } else if (o === 'remove') { R = R.flatMap(([a, b]) => (b <= l || a >= r ? [[a, b]] : [[a, l], [r, b]].filter(x => x[0] < x[1]))); A.step(`remove [${l}, ${r}): cut it out of all ranges.`, V()); } else { const k = R.findIndex(x => x[0] <= l && x[1] >= r); A.step(`query [${l}, ${r}): ${k >= 0 ? 'inside one range' : 'no range covers it'}.`, V(k >= 0 ? { [k]: 'ok' } : {}), A.text('Result', k >= 0, k >= 0 ? 'ok' : 'bad')); } }
}
A.scenario('Cut a hole', 'add, remove, three queries', () => run([['add', 10, 20], ['remove', 14, 16], ['query', 10, 14], ['query', 13, 15], ['query', 16, 17]]));
A.scenario('Merge ranges', 'three ranges become one', () => run([['add', 1, 3], ['add', 6, 9], ['query', 2, 7], ['add', 3, 6], ['query', 2, 7]]));
'''),

P(num=2235, slug="add-two-integers", title="Add Two Integers", diff="Easy", topic="Math", cls="AddTwoIntegers",
idea="The language does it.",
vname="The plus operator",
variants=[dict(
name="Bitwise addition",
idea="XOR adds without carry; AND shifted left is the carry.",
approach=r'''
**What the processor does.** `a ^ b` adds each bit without carry, `(a & b) << 1` is the carry. Repeat with these two numbers until no carry is left. This also works for negative numbers in two's complement.

* Time: **O(1)** — at most 32 rounds.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class AddTwoIntegers {

    public int sum(int num1, int num2) {
        while (num2 != 0) {
            int carry = (num1 & num2) << 1;
            num1 ^= num2;
            num2 = carry;
        }
        return num1;
    }
}
''',
trace=r'''
function run(a, b) {
  const W = 8, f = x => (x & 255).toString(2).padStart(W, '0'); A.step(`${a} and ${b} in binary (last 8 bits).`, A.chars('a', f(a)), A.chars('b', f(b))); while (b) { const c = (a & b) << 1, x = a ^ b; A.step('XOR gives the sum without carry, AND shifted by one the carry.', A.chars('a', f(a)), A.chars('b', f(b)), A.chars('a xor b', f(x), { hl: Object.fromEntries([...f(x)].map((q, i) => [i, q === '1' ? 'ok' : ''])) }), A.chars('carry', f(c), { hl: Object.fromEntries([...f(c)].map((q, i) => [i, q === '1' ? 'cur' : ''])) })); a = x; b = c; } A.step('No carry is left.', A.chars('sum', f(a))); A.step(`Sum: ${a}.`, A.text('Result', a, 'ok'));
}
A.scenario('Several carries', '15 and 6', () => run(15, 6));
A.scenario('One negative', '-10 and 4', () => run(-10, 4));
''',
)],
spec=r'''
Return the sum of `num1` and `num2`.

**Example**
```
12, 5  → 17
-10, 4 → -6
```

**Constraints**
* `-100 <= num1, num2 <= 100`
''',
approach=r'''
**Built-in addition.** Nothing to do but add; no overflow is possible in this range.

* Time: **O(1)** — one addition.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class AddTwoIntegers {

    public int sum(int num1, int num2) {
        return num1 + num2;
    }
}
''',
test=r'''
class AddTwoIntegersTest {

    private final AddTwoIntegers solution = new AddTwoIntegers();

    @Test
    void examples() {
        assertEquals(17, solution.sum(12, 5));
        assertEquals(-6, solution.sum(-10, 4));
        assertEquals(0, solution.sum(-7, 7));
        assertEquals(-200, solution.sum(-100, -100));
    }
}
''',
trace=r'''
function run(a, b) {
  const lo = Math.min(0, a, a + b) - 1, hi = Math.max(0, a, a + b) + 1, L = [...Array(hi - lo + 1).keys()].map(i => lo + i), at = v => v - lo; A.step('Think of a number line.', A.arr('number line', L, { noIdx: true, hl: { [at(0)]: 'cur' } })); A.step(`Go from 0 to ${a}.`, A.arr('number line', L, { noIdx: true, range: [at(Math.min(0, a)), at(Math.max(0, a))], hl: { [at(a)]: 'cur' } })); A.step(`From there, ${Math.abs(b)} step${Math.abs(b) === 1 ? '' : 's'} to the ${b < 0 ? 'left' : 'right'}.`, A.arr('number line', L, { noIdx: true, range: [at(Math.min(a, a + b)), at(Math.max(a, a + b))], hl: { [at(a + b)]: 'ok' } })); A.step(`${a} + ${b < 0 ? `(${b})` : b} = ${a + b}.`, A.vars({ num1: a, num2: b })); A.step(`Sum: ${a + b}.`, A.text('Result', a + b, 'ok'));
}
A.scenario('Both positive', '5 and 4', () => run(5, 4));
A.scenario('One negative', '-6 and 4', () => run(-6, 4));
'''),

P(num=1928, slug="minimum-cost-to-reach-destination-in-time", title="Minimum Cost to Reach Destination in Time", diff="Hard", topic="Shortest Path", cls="MinCostInTime",
idea="Expand the cheapest state first; a city is worth visiting again only if it is reached faster than ever before.",
vname="Dijkstra by cost, pruned by time",
variants=[dict(
name="DP over time",
idea="For every minute, store the smallest cost to be in each city at that time.",
approach=r'''
**Table by minutes.** `cost[t][city]` is the smallest cost of arriving exactly at minute `t`. Fill it minute by minute, using every road in both directions. Travel times are positive, so earlier rows are complete.

* Time: **O(T · E)** — all roads for every minute.
* Space: **O(T · n)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class MinCostInTime {

    public int minCost(int maxTime, int[][] edges, int[] passingFees) {
        int n = passingFees.length, none = 1_000_000_000, best = none;
        int[][] cost = new int[maxTime + 1][n];
        for (int[] row : cost) Arrays.fill(row, none);
        cost[0][0] = passingFees[0];
        for (int t = 1; t <= maxTime; t++) {
            for (int[] e : edges) {
                if (e[2] > t) continue;
                int[] before = cost[t - e[2]];
                cost[t][e[1]] = Math.min(cost[t][e[1]], before[e[0]] + passingFees[e[1]]);
                cost[t][e[0]] = Math.min(cost[t][e[0]], before[e[1]] + passingFees[e[0]]);
            }
            best = Math.min(best, cost[t][n - 1]);
        }
        return best >= none ? -1 : best;
    }
}
''',
trace=r'''
function run(T, E, F) {
  const n = F.length, C = [...Array(T + 1)].map(() => new Array(n).fill(Infinity)); C[0][0] = F[0]; const S = () => C.map(r => r.map(x => (x === Infinity ? '' : x))); A.step('Row: minute, column: city. Start in city 0.', A.grid('smallest cost', S(), { hl: { '0,0': 'ok' } })); let b = Infinity; for (let t = 1; t <= T; t++) { const hl = {}; for (const [x, y, m] of E) if (m <= t) for (const [p, q] of [[x, y], [y, x]]) if (C[t - m][p] + F[q] < C[t][q]) { C[t][q] = C[t - m][p] + F[q]; hl[`${t},${q}`] = q === n - 1 ? 'ok' : 'cur'; } b = Math.min(b, C[t][n - 1]); A.step(Object.keys(hl).length ? `Minute ${t}: ${Object.keys(hl).map(k => `city ${k.split(',')[1]} for $${C[t][k.split(',')[1]]}`).join(', ')}.` : `Minute ${t}: no arrival.`, A.grid('smallest cost', S(), { hl }), A.vars({ best: b === Infinity ? '–' : b })); } A.step(b === Infinity ? 'Never reached.' : `Smallest cost: ${b}.`, A.text('Result', b === Infinity ? -1 : b, b === Infinity ? 'bad' : 'ok'));
}
A.scenario('Four cities', '6 minutes', () => run(6, [[0, 1, 2], [1, 3, 3], [0, 2, 1], [2, 3, 2]], [1, 2, 9, 1]));
''',
)],
spec=r'''
Roads `[x, y, time]` connect cities. Passing a city `j` costs `passingFees[j]`, also for the start 0 and the destination `n - 1`. Return the smallest cost to get from 0 to `n - 1` within `maxTime` minutes, or -1.

**Example**
```
maxTime = 30, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]],
fees = [5,1,2,20,20,3] → 11   (0, 1, 2, 5)
maxTime = 29, same map → 48   (0, 3, 4, 5)
```

**Constraints**
* `maxTime, n, edges.length <= 1000`
''',
approach=r'''
**Two goals.** The heap delivers states `(cost, time, city)` by cost, then time. Whenever a city is taken out with a later or equal time than an earlier, cheaper visit, the state is useless. The first arrival at the destination is the cheapest within the time limit.

* Time: **O(E · T · log(E · T))** — each city can improve its time at most `T = maxTime` times.
* Space: **O(E · T)** — states in the heap in the worst case.
''',
tc="n2", sc="n",
java=r'''
public class MinCostInTime {

    public int minCost(int maxTime, int[][] edges, int[] passingFees) {
        int n = passingFees.length;
        List<List<int[]>> roads = new ArrayList<>();
        for (int i = 0; i < n; i++) roads.add(new ArrayList<>());
        for (int[] e : edges) {
            roads.get(e[0]).add(new int[]{e[1], e[2]});
            roads.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[] fastest = new int[n];
        Arrays.fill(fastest, Integer.MAX_VALUE);
        PriorityQueue<int[]> queue = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        queue.add(new int[]{passingFees[0], 0, 0});
        while (!queue.isEmpty()) {
            int[] s = queue.poll();
            int cost = s[0], time = s[1], city = s[2];
            if (city == n - 1) return cost;
            if (time >= fastest[city]) continue;
            fastest[city] = time;
            for (int[] r : roads.get(city)) {
                int arrival = time + r[1];
                if (arrival <= maxTime && arrival < fastest[r[0]]) queue.add(new int[]{cost + passingFees[r[0]], arrival, r[0]});
            }
        }
        return -1;
    }
}
''',
test=r'''
class MinCostInTimeTest {

    private final MinCostInTime solution = new MinCostInTime();

    @Test
    void examples() {
        assertEquals(11, solution.minCost(30, new int[][]{{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}}, new int[]{5, 1, 2, 20, 20, 3}));
        assertEquals(48, solution.minCost(29, new int[][]{{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}}, new int[]{5, 1, 2, 20, 20, 3}));
        assertEquals(-1, solution.minCost(25, new int[][]{{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}}, new int[]{5, 1, 2, 20, 20, 3}));
        assertEquals(7, solution.minCost(5, new int[][]{{0, 1, 9}, {1, 0, 5}}, new int[]{3, 4}));
    }
}
''',
trace=r'''
const POS = [[40, 140], [140, 50], [270, 50], [120, 230], [250, 230], [370, 140]];
function run(T, E, F) {
  const n = F.length, N = F.map((f, i) => ({ id: i, label: `${i} ($${f})`, x: POS[i][0], y: POS[i][1] })), G = E.map(e => [e[0], e[1], e[2]]), fast = {}; let Q = [[F[0], 0, 0]]; const V = c => [A.graph('cities with fees, roads with minutes', N, G, { hl: { ...Object.fromEntries(Object.keys(fast).map(k => [k, 'sel'])), ...(c === undefined ? {} : { [c]: 'cur' }) } }), A.arr('queue: cost, minutes, city', Q.map(q => `$${q[0]}, ${q[1]} min, ${q[2]}`), { noIdx: true })]; A.step(`At most ${T} minutes. The start costs $${F[0]}.`, V()); while (Q.length) { const [c, t, u] = Q.shift(); if (u === n - 1) { A.step(`City ${u} is reached with $${c} after ${t} minutes. Nothing cheaper is left.`, V(u)); A.step(`Smallest cost: ${c}.`, A.text('Result', c, 'ok')); return; } if (t >= (fast[u] ?? Infinity)) { A.step(`City ${u} after ${t} minutes: it was reached faster before, skip.`, V(u)); continue; } fast[u] = t; const late = []; E.forEach(([a, b, m]) => { const v = a === u ? b : b === u ? a : -1; if (v < 0 || t + m >= (fast[v] ?? Infinity)) return; if (t + m > T) late.push(v); else Q.push([c + F[v], t + m, v]); }); Q.sort((a, b) => a[0] - b[0] || a[1] - b[1]); A.step(`Take city ${u}: $${c}, ${t} minutes.${late.length ? ` City ${late.join(', ')} would be too late.` : ''}`, V(u)); } A.step('No way is fast enough.', A.text('Result', -1, 'bad'));
}
const E0 = [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]], F0 = [5, 1, 2, 20, 20, 3];
A.scenario('Enough time for the cheap way', '30 minutes', () => run(30, E0, F0));
A.scenario('Only the fast way fits', '29 minutes', () => run(29, E0, F0));
'''),

P(num=2448, slug="minimum-cost-to-make-array-equal", title="Minimum Cost to Make Array Equal", diff="Hard", topic="Greedy", cls="MinCostToEqualize",
idea="The total cost is smallest at the median when each value counts as often as its cost.",
vname="Weighted median",
variants=[dict(
name="Try every value as target",
idea="The best target is one of the values; compute the cost for each.",
approach=r'''
**Brute force.** Between two neighbouring values the cost changes linearly, so a minimum lies at one of the given values.

* Time: **O(n²)** — `n` targets, `n` terms each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MinCostToEqualize {

    public long minCost(int[] nums, int[] cost) {
        long best = Long.MAX_VALUE;
        for (int target : nums) {
            long total = 0;
            for (int i = 0; i < nums.length; i++) total += (long) Math.abs(nums[i] - target) * cost[i];
            best = Math.min(best, total);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, c) {
  let b = Infinity; A.step('Try each value as the target.', A.arr('nums', a), A.arr('cost', c)); a.forEach((t, k) => { const p = a.map((x, i) => Math.abs(x - t) * c[i]), s = p.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Target ${t}: total ${s}.`, A.arr('nums', a, { hl: { [k]: 'cur' } }), A.arr('price', p), A.vars({ best: b })); }); A.step(`Smallest total: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One heavy element', '[1,3,5,2]', () => run([1, 3, 5, 2], [2, 3, 1, 14]));
''',
), dict(
name="Binary search on the slope",
idea="The cost falls and then rises; compare neighbouring targets to find the turning point.",
approach=r'''
**Convex function.** If the cost at `mid` is larger than at `mid + 1`, the minimum lies further right, otherwise at `mid` or to the left.

* Time: **O(n log V)** — `V` is the range of values.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MinCostToEqualize {

    public long minCost(int[] nums, int[] cost) {
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int x : nums) {
            lo = Math.min(lo, x);
            hi = Math.max(hi, x);
        }
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (total(nums, cost, mid) > total(nums, cost, mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        return total(nums, cost, lo);
    }

    private long total(int[] nums, int[] cost, int target) {
        long sum = 0;
        for (int i = 0; i < nums.length; i++) sum += (long) Math.abs(nums[i] - target) * cost[i];
        return sum;
    }
}
''',
trace=r'''
function run(a, c) {
  const F = t => a.reduce((s, x, i) => s + Math.abs(x - t) * c[i], 0); let l = Math.min(...a), h = Math.max(...a); const L = l, X = [...Array(h - l + 1).keys()].map(i => L + i); A.step('Search the lowest point of the cost curve.', A.arr('nums', a), A.arr('cost', c)); while (l < h) { const m = (l + h) >> 1, p = F(m), q = F(m + 1); A.step(`Target ${m} costs ${p}, target ${m + 1} costs ${q}: go ${p > q ? 'right' : 'left'}.`, A.arr('targets', X, { noIdx: true, range: [l - L, h - L], hl: { [m - L]: 'cur', [m + 1 - L]: 'alt' } })); if (p > q) l = m + 1; else h = m; } A.step(`Only target ${l} is left.`, A.arr('targets', X, { noIdx: true, hl: { [l - L]: 'ok' } })); A.step(`Smallest total: ${F(l)}.`, A.text('Result', F(l), 'ok'));
}
A.scenario('Balanced costs', '[8,1,4,6,2]', () => run([8, 1, 4, 6, 2], [2, 3, 2, 3, 1]));
''',
)],
spec=r'''
Raising or lowering `nums[i]` by 1 costs `cost[i]`. Return the smallest total cost that makes all elements equal.

**Example**
```
nums = [1,3,5,2], cost = [2,3,1,14] → 8   (all become 2)
nums = [2,2,2,2,2], cost = [4,2,8,1,3] → 0
```

**Constraints**
* `1 <= n <= 10^5`, values up to `10^6`
''',
approach=r'''
**Weighted median.** Moving the target up by 1 costs the weights on its left and saves the weights on its right. It pays off while the left side weighs less than half. So sort by value and stop at the first one where the running weight reaches half of the total.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the order.
''',
tc="nlogn", sc="n",
java=r'''
public class MinCostToEqualize {

    public long minCost(int[] nums, int[] cost) {
        Integer[] order = new Integer[nums.length];
        long weight = 0, left = 0, total = 0;
        for (int i = 0; i < order.length; i++) {
            order[i] = i;
            weight += cost[i];
        }
        Arrays.sort(order, Comparator.comparingInt(i -> nums[i]));
        int target = 0;
        for (int i : order) {
            left += cost[i];
            if (2 * left >= weight) {
                target = nums[i];
                break;
            }
        }
        for (int i = 0; i < nums.length; i++) total += (long) Math.abs(nums[i] - target) * cost[i];
        return total;
    }
}
''',
test=r'''
class MinCostToEqualizeTest {

    private final MinCostToEqualize solution = new MinCostToEqualize();

    @Test
    void examples() {
        assertEquals(8L, solution.minCost(new int[]{1, 3, 5, 2}, new int[]{2, 3, 1, 14}));
        assertEquals(0L, solution.minCost(new int[]{2, 2, 2, 2, 2}, new int[]{4, 2, 8, 1, 3}));
        assertEquals(999999000000L, solution.minCost(new int[]{1, 1000000}, new int[]{1000000, 1000000}));
    }
}
''',
trace=r'''
function run(a, c) {
  const o = a.map((_, i) => i).sort((x, y) => a[x] - a[y]), v = o.map(i => a[i]), w = o.map(i => c[i]), W = w.reduce((x, y) => x + y); A.step('Sort the values together with their costs.', A.arr('nums', v), A.arr('cost', w)); let l = 0, t = 0; for (let i = 0; i < v.length; i++) { l += w[i]; const ok = 2 * l >= W; A.step(`Weight up to ${v[i]}: ${l} of ${W}. ${ok ? 'At least half: this is the target.' : 'Less than half: go on.'}`, A.arr('nums', v, { hl: { [i]: ok ? 'ok' : 'cur' } }), A.arr('cost', w, { range: [0, i] })); if (ok) { t = v[i]; break; } } const p = v.map((x, i) => Math.abs(x - t) * w[i]), s = p.reduce((x, y) => x + y); A.step(`Move everything to ${t}.`, A.arr('nums', v), A.arr('price', p)); A.step(`Total: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One heavy element', '[1,3,5,2]', () => run([1, 3, 5, 2], [2, 3, 1, 14]));
A.scenario('Balanced costs', '[8,1,4,6,2]', () => run([8, 1, 4, 6, 2], [2, 3, 2, 3, 1]));
'''),

P(num=2141, slug="maximum-running-time-of-n-computers", title="Maximum Running Time of N Computers", diff="Hard", topic="Greedy", cls="MaxRunningTime",
idea="A battery above the average can serve one computer all the time; the rest share evenly.",
vname="Set aside batteries that are too large",
variants=[dict(
name="Binary search on the time",
idea="A time t is possible if the batteries, each capped at t, provide n · t minutes.",
approach=r'''
**Check a time.** No battery can be used longer than `t` minutes in `t` minutes, since it serves only one computer at once. If the capped sum is at least `n · t`, there is always a schedule. Longer times are harder, so search for the largest possible one.

* Time: **O(n log V)** — `V` is the largest possible time.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class MaxRunningTime {

    public long maxRunTime(int n, int[] batteries) {
        long lo = 0, hi = 0;
        for (int b : batteries) hi += b;
        hi /= n;
        while (lo < hi) {
            long mid = (lo + hi + 1) >>> 1, usable = 0;
            for (int b : batteries) usable += Math.min(b, mid);
            if (usable >= n * mid) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
''',
trace=r'''
function run(n, b) {
  let l = 0, h = Math.floor(b.reduce((x, y) => x + y) / n); A.step(`Search the longest time. At most ${h} minutes.`, A.arr('batteries', b)); while (l < h) { const m = (l + h + 1) >> 1, u = b.map(x => Math.min(x, m)), s = u.reduce((x, y) => x + y), ok = s >= n * m; A.step(`${m} minutes: usable ${s}, needed ${n} × ${m} = ${n * m}. ${ok ? 'Possible.' : 'Not possible.'}`, A.arr('batteries', b), A.arr(`usable, at most ${m}`, u, { hl: Object.fromEntries(u.map((x, i) => [i, x < b[i] ? 'alt' : ''])) }), A.vars({ low: l, high: h })); if (ok) l = m; else h = m - 1; } A.step(`${l} minutes.`, A.text('Result', l, 'ok'));
}
A.scenario('One large battery', '3 computers', () => run(3, [10, 3, 5, 4]));
''',
)],
spec=r'''
`n` computers must run at the same time. Each needs one battery at any moment, and batteries can be swapped at whole minutes. `batteries[i]` lasts so many minutes in total. Return how many minutes all computers can run.

**Example**
```
n = 2, [3,3,3]   → 4
n = 2, [1,1,1,1] → 2
```

**Constraints**
* `1 <= n <= batteries.length <= 10^5`
''',
approach=r'''
**Compare with the average.** The time cannot exceed `sum / n`. If the largest battery lasts longer than this, it cannot be used up: give it to one computer for good, and solve the rest with `n - 1` computers. Once the largest is not above the average, the energy can be divided completely.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MaxRunningTime {

    public long maxRunTime(int n, int[] batteries) {
        Arrays.sort(batteries);
        long sum = 0;
        for (int b : batteries) sum += b;
        for (int i = batteries.length - 1; batteries[i] > sum / n; i--) {
            sum -= batteries[i];
            n--;
        }
        return sum / n;
    }
}
''',
test=r'''
class MaxRunningTimeTest {

    private final MaxRunningTime solution = new MaxRunningTime();

    @Test
    void examples() {
        assertEquals(4L, solution.maxRunTime(2, new int[]{3, 3, 3}));
        assertEquals(2L, solution.maxRunTime(2, new int[]{1, 1, 1, 1}));
        assertEquals(8L, solution.maxRunTime(3, new int[]{10, 10, 3, 5}));
        assertEquals(43L, solution.maxRunTime(1, new int[]{10, 10, 3, 5, 15}));
        assertEquals(1000000000L, solution.maxRunTime(1, new int[]{1000000000}));
    }
}
''',
trace=r'''
function run(n, b) {
  b = b.slice().sort((x, y) => x - y); let s = b.reduce((x, y) => x + y), i = b.length - 1; const D = {}; A.step('Sort the batteries.', A.arr('batteries', b), A.vars({ sum: s, computers: n })); while (true) { const a = Math.floor(s / n), big = b[i] > a; A.step(`${s} minutes for ${n} computer${n > 1 ? 's' : ''}: at most ${a} each. The largest battery has ${b[i]}: ${big ? 'more than it can use' : 'it can be used up'}.`, A.arr('batteries', b, { hl: { ...D, [i]: big ? 'cur' : 'ok' } }), A.vars({ sum: s, computers: n })); if (!big) break; D[i] = 'sel'; s -= b[i--]; n--; A.step('Give it to one computer for good.', A.arr('batteries', b, { hl: D }), A.vars({ sum: s, computers: n })); } A.step(`${Math.floor(s / n)} minutes.`, A.text('Result', Math.floor(s / n), 'ok'));
}
A.scenario('One large battery', '3 computers', () => run(3, [10, 3, 5, 4]));
A.scenario('Equal batteries', '2 computers', () => run(2, [3, 3, 3]));
'''),

P(num=1275, slug="find-winner-on-a-tic-tac-toe-game", title="Find Winner on a Tic Tac Toe Game", diff="Easy", topic="Matrix", cls="TicTacToeWinner",
idea="Add 1 for A and subtract 1 for B in each row, column and diagonal; 3 marks win.",
vname="Count marks per line",
variants=[dict(
name="Play and check all lines",
idea="Fill the board, then test the eight lines.",
approach=r'''
**Finished board.** The moves are valid, so at most one player has a full line. Fill in all marks and compare the three cells of each line.

* Time: **O(m)** — the moves and eight lines.
* Space: **O(1)** — the board.
''',
tc="n", sc="1",
java=r'''
public class TicTacToeWinner {

    public String tictactoe(int[][] moves) {
        char[] board = "         ".toCharArray();
        for (int i = 0; i < moves.length; i++) board[3 * moves[i][0] + moves[i][1]] = i % 2 == 0 ? 'A' : 'B';
        int[][] lines = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6}, {1, 4, 7}, {2, 5, 8}, {0, 4, 8}, {2, 4, 6}};
        for (int[] l : lines)
            if (board[l[0]] != ' ' && board[l[0]] == board[l[1]] && board[l[1]] == board[l[2]]) return String.valueOf(board[l[0]]);
        return moves.length == 9 ? "Draw" : "Pending";
    }
}
''',
trace=r'''
function run(M) {
  const b = new Array(9).fill(''); M.forEach(([r, c], i) => (b[3 * r + c] = i % 2 ? 'O' : 'X')); const G = [0, 3, 6].map(i => b.slice(i, i + 3)); A.step('Fill in all moves.', A.grid('board', G)); for (const l of [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]) { const w = b[l[0]] && l.every(i => b[i] === b[l[0]]); A.step(w ? 'Three equal marks!' : 'This line is not complete.', A.grid('board', G, { hl: Object.fromEntries(l.map(i => [`${Math.floor(i / 3)},${i % 3}`, w ? 'ok' : 'cur'])) })); if (w) { const n = b[l[0]] === 'X' ? 'A' : 'B'; A.step(`${n} wins.`, A.text('Result', n, 'ok')); return; } } const s = M.length === 9 ? 'Draw' : 'Pending'; A.step(`No line is complete: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('A wins on the diagonal', '5 moves', () => run([[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]));
''',
)],
spec=r'''
`moves` lists the moves of a tic-tac-toe game, starting with A. Return `"A"` or `"B"` if that player has won, `"Draw"` if the board is full, and `"Pending"` otherwise.

**Example**
```
[[0,0],[2,0],[1,1],[2,1],[2,2]]       → "A"
[[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]] → "B"
```

**Constraints**
* `1 <= moves.length <= 9`, moves are valid
''',
approach=r'''
**Eight counters.** Each move changes one row, one column and maybe the diagonals. As soon as one of them reaches 3 or -3, the player who moved has won.

* Time: **O(m)** — `m` moves, constant work each.
* Space: **O(1)** — eight counters.
''',
tc="n", sc="1",
java=r'''
public class TicTacToeWinner {

    public String tictactoe(int[][] moves) {
        int[] rows = new int[3], cols = new int[3];
        int down = 0, up = 0;
        for (int i = 0; i < moves.length; i++) {
            int r = moves[i][0], c = moves[i][1], p = i % 2 == 0 ? 1 : -1;
            rows[r] += p;
            cols[c] += p;
            if (r == c) down += p;
            if (r + c == 2) up += p;
            if (rows[r] == 3 * p || cols[c] == 3 * p || down == 3 * p || up == 3 * p) return p == 1 ? "A" : "B";
        }
        return moves.length == 9 ? "Draw" : "Pending";
    }
}
''',
test=r'''
class TicTacToeWinnerTest {

    private final TicTacToeWinner solution = new TicTacToeWinner();

    @Test
    void examples() {
        assertEquals("A", solution.tictactoe(new int[][]{{0, 0}, {2, 0}, {1, 1}, {2, 1}, {2, 2}}));
        assertEquals("B", solution.tictactoe(new int[][]{{0, 0}, {1, 1}, {0, 1}, {0, 2}, {1, 0}, {2, 0}}));
        assertEquals("Draw", solution.tictactoe(new int[][]{{0, 0}, {1, 1}, {2, 0}, {1, 0}, {1, 2}, {2, 1}, {0, 1}, {0, 2}, {2, 2}}));
        assertEquals("Pending", solution.tictactoe(new int[][]{{0, 0}, {1, 1}}));
    }
}
''',
trace=r'''
function run(M) {
  const G = [['', '', ''], ['', '', ''], ['', '', '']], R = [0, 0, 0], C = [0, 0, 0]; let d = 0, u = 0; const V = h => [A.grid('board', G, { hl: h }), A.arr('rows', R), A.arr('columns', C), A.vars({ 'diagonal ↘': d, 'diagonal ↗': u })]; A.step('A counts +1, B counts −1.', V({})); for (let i = 0; i < M.length; i++) { const [r, c] = M[i], p = i % 2 ? -1 : 1, n = i % 2 ? 'B' : 'A'; G[r][c] = i % 2 ? 'O' : 'X'; R[r] += p; C[c] += p; if (r === c) d += p; if (r + c === 2) u += p; const w = [R[r], C[c], d, u].includes(3 * p); A.step(`${n} plays (${r}, ${c}).${w ? ` A line reaches ${3 * p}!` : ''}`, V({ [`${r},${c}`]: w ? 'ok' : 'cur' })); if (w) { A.step(`${n} wins.`, A.text('Result', n, 'ok')); return; } } const s = M.length === 9 ? 'Draw' : 'Pending'; A.step(s === 'Draw' ? 'The board is full and nobody has won.' : 'The game can go on.', A.text('Result', s, 'ok'));
}
A.scenario('A wins on the diagonal', '5 moves', () => run([[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]));
A.scenario('Nobody wins', '9 moves', () => run([[0, 0], [1, 1], [2, 0], [1, 0], [1, 2], [2, 1], [0, 1], [0, 2], [2, 2]]));
'''),

P(num=1044, slug="longest-duplicate-substring", title="Longest Duplicate Substring", diff="Hard", topic="String Matching", cls="LongestDuplicateSubstring",
idea="If a length occurs twice, all shorter ones do too; test each length with a rolling hash.",
vname="Binary search with a rolling hash",
variants=[dict(
name="Compare all pairs of starts",
idea="Compute the common length of any two suffixes with dynamic programming.",
approach=r'''
**Common prefixes.** `same[j]` is the length of the common beginning of the suffixes at `i` and `j`: one more than for `i + 1` and `j + 1` if the letters are equal. Going from right to left, one row is enough. The largest value over `i < j` is the answer.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class LongestDuplicateSubstring {

    public String longestDupSubstring(String s) {
        int n = s.length(), best = 0, start = 0;
        int[] same = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i + 1; j < n; j++) {
                same[j] = s.charAt(i) == s.charAt(j) ? same[j + 1] + 1 : 0;
                if (same[j] > best) {
                    best = same[j];
                    start = i;
                }
            }
        }
        return s.substring(start, start + best);
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, D = [...Array(n)].map(() => new Array(n).fill('')); let b = 0, p = 0; A.step('Cell (i, j): common length of the texts starting at i and j.', A.chars('s', s), A.grid('common length', D)); for (let i = n - 2; i >= 0; i--) { const hl = {}; for (let j = i + 1; j < n; j++) { D[i][j] = s[i] === s[j] ? (D[i + 1]?.[j + 1] || 0) + 1 : 0; if (D[i][j]) hl[`${i},${j}`] = 'cur'; if (D[i][j] > b) { b = D[i][j]; p = i; hl[`${i},${j}`] = 'ok'; } } A.step(`Compare the text from ${i} ('${s[i]}') with all later ones.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid('common length', D, { hl }), A.vars({ best: s.slice(p, p + b) || '–' })); } A.step(`Longest: "${s.slice(p, p + b)}".`, A.text('Result', s.slice(p, p + b) || '""', 'ok'));
}
A.scenario('Overlapping copies', '"banana"', () => run('banana'));
''',
)],
spec=r'''
Return the longest substring that occurs at least twice in `s` (the occurrences may overlap), or `""`.

**Example**
```
"banana" → "ana"
"abcd"   → ""
```

**Constraints**
* `2 <= s.length <= 3 * 10^4`
''',
approach=r'''
**Search the length.** For a length, slide a window over `s` and update a hash value: remove the first letter, append the next. Equal hashes may be a chance hit, so compare the texts with all earlier starts of this hash. A 61-bit prime makes chance hits practically impossible.

* Time: **O(n log n)** — on average; one linear pass per tested length, with one text comparison for the hit.
* Space: **O(n)** — the hash values of a pass.
''',
tc="nlogn", sc="n",
java=r'''
public class LongestDuplicateSubstring {

    private static final long MOD = (1L << 61) - 1, BASE = 911;

    public String longestDupSubstring(String s) {
        int lo = 0, hi = s.length() - 1, start = 0;
        while (lo < hi) {
            int length = (lo + hi + 1) >>> 1, at = duplicate(s, length);
            if (at < 0) hi = length - 1;
            else {
                lo = length;
                start = at;
            }
        }
        return s.substring(start, start + lo);
    }

    private int duplicate(String s, int length) {
        MyHashMap<Long, List<Integer>> starts = new MyHashMap<>();
        long hash = 0, power = 1;
        for (int i = 0; i < length; i++) power = times(power, BASE);
        for (int i = 0; i < s.length(); i++) {
            hash = (times(hash, BASE) + s.charAt(i)) % MOD;
            if (i >= length) hash = (hash - times(power, s.charAt(i - length)) + MOD) % MOD;
            if (i < length - 1) continue;
            int from = i - length + 1;
            List<Integer> same = starts.computeIfAbsent(hash, k -> new ArrayList<>());
            for (int other : same) if (s.regionMatches(from, s, other, length)) return from;
            same.add(from);
        }
        return -1;
    }

    private static long times(long a, long b) {
        long high = Math.multiplyHigh(a, b), low = a * b;
        long sum = (low & MOD) + (high << 3 | low >>> 61);
        return sum >= MOD ? sum - MOD : sum;
    }
}
''',
test=r'''
class LongestDuplicateSubstringTest {

    private final LongestDuplicateSubstring solution = new LongestDuplicateSubstring();

    @Test
    void examples() {
        assertEquals("ana", solution.longestDupSubstring("banana"));
        assertEquals("", solution.longestDupSubstring("abcd"));
        assertEquals("aaaa", solution.longestDupSubstring("aaaaa"));
        assertEquals("abc", solution.longestDupSubstring("abcxabcy"));
        assertEquals(299, solution.longestDupSubstring("a".repeat(300)).length());
    }
}
''',
trace=r'''
function run(s) {
  let l = 0, h = s.length - 1, r = ''; A.step('Search the longest length that occurs twice.', A.chars('s', s)); while (l < h) { const m = (l + h + 1) >> 1, S = new Map(); let f = -1; A.step(`Test length ${m}.`, A.chars('s', s), A.vars({ low: l, high: h })); for (let i = 0; i + m <= s.length; i++) { const w = s.slice(i, i + m), d = S.has(w); if (d) { f = i; A.step(`"${w}" was seen at ${S.get(w)} already.`, A.chars('s', s, { hl: Object.fromEntries([...Array(m).keys()].flatMap(k => [[S.get(w) + k, 'alt'], [i + k, 'ok']])) }), A.arr('seen (as hash values)', [...S.keys()], { noIdx: true })); break; } S.set(w, i); } if (f < 0) { A.step(`No text of length ${m} occurs twice: go shorter.`, A.arr('seen (as hash values)', [...S.keys()], { noIdx: true })); h = m - 1; } else { l = m; r = s.slice(f, f + m); } } A.step(`Longest: "${r}".`, A.text('Result', r || '""', 'ok'));
}
A.scenario('Overlapping copies', '"banana"', () => run('banana'));
A.scenario('Separate copies', '"abcxabcy"', () => run('abcxabcy'));
'''),

P(num=802, slug="find-eventual-safe-states", title="Find Eventual Safe States", diff="Medium", topic="Graph DFS", cls="EventualSafeStates",
idea="A node on the current path that is met again lies on a cycle; everything leading to it is unsafe.",
vname="DFS with three colours",
variants=[dict(
name="Peel from the end",
idea="Start at the nodes without outgoing edges and go backwards.",
approach=r'''
**Reverse topological order.** A node is safe once all its outgoing edges lead to safe nodes. Count the open edges and reverse the graph. Each safe node lowers the count of its predecessors; at 0 they are safe too.

* Time: **O(n + e)** — each node and edge once.
* Space: **O(n + e)** — the reversed graph.
''',
tc="n", sc="n",
java=r'''
public class EventualSafeStates {

    public List<Integer> eventualSafeNodes(int[][] graph) {
        int n = graph.length;
        List<List<Integer>> before = new ArrayList<>();
        for (int i = 0; i < n; i++) before.add(new ArrayList<>());
        int[] open = new int[n];
        Deque<Integer> safe = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            open[i] = graph[i].length;
            for (int j : graph[i]) before.get(j).add(i);
            if (open[i] == 0) safe.add(i);
        }
        while (!safe.isEmpty()) for (int i : before.get(safe.poll())) if (--open[i] == 0) safe.add(i);
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < n; i++) if (open[i] == 0) out.add(i);
        return out;
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length, N = G.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = G.flatMap((l, i) => l.map(j => [i, j])), o = G.map(l => l.length), Q = o.map((_, i) => i).filter(i => !o[i]); const V = u => [A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(o.map((x, i) => [i, x ? '' : 'ok'])), ...(u === undefined ? {} : { [u]: 'cur' }) } }), A.arr('open edges', o)]; A.step(`No outgoing edges: ${Q.join(', ')}. They are safe.`, V()); while (Q.length) { const x = Q.shift(), nw = [], p = []; G.forEach((l, i) => { if (l.includes(x)) { p.push(i); if (!--o[i]) { nw.push(i); Q.push(i); } } }); A.step(p.length ? `${x} is safe: one open edge fewer for ${p.join(', ')}${nw.length ? `. Now safe: ${nw.join(', ')}` : ''}.` : `Nothing leads to ${x}.`, V(x)); } const r = o.map((_, i) => i).filter(i => !o[i]); A.step(`Safe nodes: ${r.join(', ')}.`, A.arr('Result', r));
}
A.scenario('A cycle of three', '7 nodes', () => run([[1, 2], [2, 3], [5], [0], [5], [], []]));
''',
)],
spec=r'''
A node of a directed graph is safe if every path from it ends at a node without outgoing edges. Return all safe nodes in increasing order.

**Example**
```
[[1,2],[2,3],[5],[0],[5],[],[]]  → [2,4,5,6]
[[1,2,3,4],[1,2],[3,4],[0,4],[]] → [4]
```

**Constraints**
* `1 <= n <= 10^4`, up to `4 * 10^4` edges
''',
approach=r'''
**White, grey, black.** A node is grey while its search is running. Meeting a grey node means a cycle, so the node stays grey for ever, and so does everyone who reaches it. If all neighbours are safe, the node becomes black. Each node is examined once.

* Time: **O(n + e)** — each node and edge once.
* Space: **O(n)** — colours and recursion.
''',
tc="n", sc="n",
java=r'''
public class EventualSafeStates {

    public List<Integer> eventualSafeNodes(int[][] graph) {
        int[] color = new int[graph.length]; // 0 new, 1 on the path or unsafe, 2 safe
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < graph.length; i++) if (safe(graph, i, color)) out.add(i);
        return out;
    }

    private boolean safe(int[][] graph, int u, int[] color) {
        if (color[u] > 0) return color[u] == 2;
        color[u] = 1;
        for (int v : graph[u]) if (!safe(graph, v, color)) return false;
        color[u] = 2;
        return true;
    }
}
''',
test=r'''
class EventualSafeStatesTest {

    private final EventualSafeStates solution = new EventualSafeStates();

    @Test
    void examples() {
        assertEquals(List.of(2, 4, 5, 6), solution.eventualSafeNodes(new int[][]{{1, 2}, {2, 3}, {5}, {0}, {5}, {}, {}}));
        assertEquals(List.of(4), solution.eventualSafeNodes(new int[][]{{1, 2, 3, 4}, {1, 2}, {3, 4}, {0, 4}, {}}));
        assertEquals(List.of(), solution.eventualSafeNodes(new int[][]{{0}}));
    }
}
''',
trace=r'''
function run(G) {
  const n = G.length, N = G.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = G.flatMap((l, i) => l.map(j => [i, j])), c = {}; const V = u => A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(Object.entries(c).map(([k, v]) => [k, v === 2 ? 'ok' : v === 3 ? 'bad' : 'sel'])), ...(u === undefined ? {} : { [u]: 'cur' }) } }); A.step('Search from every node. Green means safe, red unsafe.', V()); const f = u => { if (c[u]) return c[u] === 2; c[u] = 1; A.step(`Visit ${u}.`, V(u)); for (const v of G[u]) { const seen = c[v]; if (!f(v)) { c[u] = 3; A.step(seen === 1 ? `${v} is still on the path: a cycle. ${u} is unsafe.` : `${v} is unsafe, so ${u} is too.`, V(u)); return false; } } c[u] = 2; A.step(G[u].length ? `All ways from ${u} are safe.` : `${u} has no outgoing edge: safe.`, V(u)); return true; }; const o = []; for (let i = 0; i < n; i++) if (f(i)) o.push(i); A.step(`Safe nodes: ${o.join(', ') || 'none'}.`, A.arr('Result', o));
}
A.scenario('A cycle of three', '7 nodes', () => run([[1, 2], [2, 3], [5], [0], [5], [], []]));
A.scenario('Only one safe node', '5 nodes', () => run([[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]));
'''),

P(num=2615, slug="sum-of-distances", title="Sum of Distances", diff="Medium", topic="Prefix Sum", cls="SumOfDistances",
idea="From both sides, the distance to equal elements follows from their number and the sum of their indices.",
vname="Running count and sum per value",
variants=[dict(
name="Compare all pairs",
idea="Add the distance for every pair of equal elements.",
approach=r'''
**Brute force.** Each pair adds its distance to both elements.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the result.
''',
tc="n2", sc="n",
java=r'''
public class SumOfDistances {

    public long[] distance(int[] nums) {
        long[] out = new long[nums.length];
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                if (nums[i] != nums[j]) continue;
                out[i] += j - i;
                out[j] += j - i;
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const o = a.map(() => 0); A.step('Compare all pairs.', A.arr('nums', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const e = x === y; if (e) { o[i] += j - i; o[j] += j - i; } A.step(e ? `Equal at ${i} and ${j}: distance ${j - i} for both.` : `${x} and ${y} differ.`, A.arr('nums', a, { hl: { [i]: e ? 'ok' : 'cur', [j]: e ? 'ok' : 'cur' } }), A.arr('distances', o)); })); A.step('Done.', A.arr('Result', o));
}
A.scenario('Three equal numbers', '[1,3,1,1,2]', () => run([1, 3, 1, 1, 2]));
''',
)],
spec=r'''
For each index `i`, return the sum of `|i - j|` over all other indices `j` with `nums[j] == nums[i]`.

**Example**
```
[1,3,1,1,2] → [5,0,3,4,0]
[0,5,3]     → [0,0,0]
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Two passes.** Going from left to right, keep the number and the index sum of each value seen so far. The equal elements on the left contribute `count · i - sum`. A pass from the right adds `sum - count · i` for the right side.

* Time: **O(n)** — two passes.
* Space: **O(n)** — counts and sums per value.
''',
tc="n", sc="n",
java=r'''
public class SumOfDistances {

    public long[] distance(int[] nums) {
        int n = nums.length;
        long[] out = new long[n];
        for (int side = 0; side < 2; side++) {
            MyHashMap<Integer, long[]> seen = new MyHashMap<>(); // count and index sum
            for (int k = 0; k < n; k++) {
                int i = side == 0 ? k : n - 1 - k;
                long[] s = seen.computeIfAbsent(nums[i], x -> new long[2]);
                out[i] += Math.abs(s[0] * i - s[1]);
                s[0]++;
                s[1] += i;
            }
        }
        return out;
    }
}
''',
test=r'''
class SumOfDistancesTest {

    private final SumOfDistances solution = new SumOfDistances();

    @Test
    void examples() {
        assertArrayEquals(new long[]{5, 0, 3, 4, 0}, solution.distance(new int[]{1, 3, 1, 1, 2}));
        assertArrayEquals(new long[]{0, 0, 0}, solution.distance(new int[]{0, 5, 3}));
        assertArrayEquals(new long[]{3, 2, 3}, solution.distance(new int[]{4, 4, 4}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, o = a.map(() => 0); A.step('First from left to right.', A.arr('nums', a)); for (const d of [0, 1]) { const m = {}; if (d) A.step('Now from right to left.', A.arr('nums', a), A.arr('distances', o)); for (let k = 0; k < n; k++) { const i = d ? n - 1 - k : k, s = (m[a[i]] ||= [0, 0]), x = Math.abs(s[0] * i - s[1]); o[i] += x; A.step(s[0] ? `${a[i]} at ${i}: ${s[0]} equal ${d ? 'later' : 'earlier'} with index sum ${s[1]}, so |${s[0]} × ${i} − ${s[1]}| = ${x}.` : `${a[i]} at ${i}: nothing equal ${d ? 'later' : 'before'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((y, j) => [j, y === a[i] && (d ? j > i : j < i) ? 'ok' : ''])), [i]: 'cur' } }), A.arr('distances', o)); s[0]++; s[1] += i; } } A.step('Done.', A.arr('Result', o));
}
A.scenario('Three equal numbers', '[1,3,1,1,2]', () => run([1, 3, 1, 1, 2]));
A.scenario('Two values', '[2,5,2,5]', () => run([2, 5, 2, 5]));
'''),

P(num=1008, slug="construct-binary-search-tree-from-preorder-traversal", title="Construct Binary Search Tree from Preorder Traversal", diff="Medium", topic="Binary Search Tree", cls="BstFromPreorder",
idea="Take values one after the other as long as they fit below the current bound.",
vname="Recursion with an upper bound", helpers=["TreeNode"],
variants=[dict(
name="Insert one by one",
idea="Insert each value into the search tree in the given order.",
approach=r'''
**Ordinary insertion.** The preorder lists every parent before its children, so inserting in this order recreates the same tree.

* Time: **O(n²)** — for a chain; O(n log n) for a balanced tree.
* Space: **O(1)** — besides the tree.
''',
tc="n2", sc="1",
java=r'''
public class BstFromPreorder {

    public TreeNode bstFromPreorder(int[] preorder) {
        TreeNode root = new TreeNode(preorder[0]);
        for (int i = 1; i < preorder.length; i++) {
            TreeNode at = root, node = new TreeNode(preorder[i]);
            while (true) {
                if (node.val < at.val) {
                    if (at.left == null) {
                        at.left = node;
                        break;
                    }
                    at = at.left;
                } else {
                    if (at.right == null) {
                        at.right = node;
                        break;
                    }
                    at = at.right;
                }
            }
        }
        return root;
    }
}
''',
trace=r'''
function run(P) {
  const R = A.node(P[0]); A.step(`${P[0]} is the root.`, A.arr('preorder', P, { hl: { 0: 'cur' } }), A.tree('tree', R)); P.slice(1).forEach((v, i) => { let a = R; const w = [], hl = {}; while (true) { hl[a.id] = 'sel'; const s = v < a.val ? 'left' : 'right'; w.push(`${s} of ${a.val}`); if (!a[s]) { a[s] = A.node(v); hl[a[s].id] = 'ok'; break; } a = a[s]; } A.step(`Insert ${v}: ${w.join(', ')}.`, A.arr('preorder', P, { hl: { [i + 1]: 'cur' } }), A.tree('tree', R, { hl })); }); A.step('All values are placed.', A.tree('Result', R));
}
A.scenario('Both sides', '[8,5,1,7,10,12]', () => run([8, 5, 1, 7, 10, 12]));
''',
), dict(
name="Stack of open ancestors",
idea="Pop all smaller ancestors; the last one popped gets the new node as its right child.",
approach=r'''
**Iterative.** The stack holds nodes that can still get a right child. A smaller value becomes the left child of the top. A larger one belongs to the right of the last popped node.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class BstFromPreorder {

    public TreeNode bstFromPreorder(int[] preorder) {
        TreeNode root = new TreeNode(preorder[0]);
        Deque<TreeNode> stack = new ArrayDeque<>(List.of(root));
        for (int i = 1; i < preorder.length; i++) {
            TreeNode node = new TreeNode(preorder[i]), parent = null;
            while (!stack.isEmpty() && stack.peek().val < node.val) parent = stack.pop();
            if (parent != null) parent.right = node;
            else stack.peek().left = node;
            stack.push(node);
        }
        return root;
    }
}
''',
trace=r'''
function run(P) {
  const R = A.node(P[0]), S = [R]; A.step(`${P[0]} is the root.`, A.tree('tree', R), A.stack('stack', S.map(x => x.val))); P.slice(1).forEach(v => { const n = A.node(v); let p = null; const o = []; while (S.length && S.at(-1).val < v) { p = S.pop(); o.push(p.val); } if (p) p.right = n; else S.at(-1).left = n; const q = p || S.at(-1); S.push(n); A.step(p ? `${v}: pop ${o.join(', ')}; it goes to the right of ${p.val}.` : `${v} is smaller than the top: left child of ${q.val}.`, A.tree('tree', R, { hl: { [n.id]: 'ok', [q.id]: 'cur' } }), A.stack('stack', S.map(x => x.val))); }); A.step('All values are placed.', A.tree('Result', R));
}
A.scenario('Both sides', '[8,5,1,7,10,12]', () => run([8, 5, 1, 7, 10, 12]));
''',
)],
spec=r'''
Build the binary search tree that has the given preorder traversal (root, left subtree, right subtree).

**Example**
```
[8,5,1,7,10,12] → [8,5,10,1,7,null,12]
[1,3]           → [1,null,3]
```

**Constraints**
* up to `100` different values
''',
approach=r'''
**One shared index.** The next value becomes the root of the current subtree if it is smaller than the bound. Its left subtree may only take values smaller than itself, its right subtree values below the old bound. A value that is too large is left for an ancestor.

* Time: **O(n)** — each value becomes a node once.
* Space: **O(n)** — recursion depth for a chain.
''',
tc="n", sc="n",
java=r'''
public class BstFromPreorder {

    private int next;

    public TreeNode bstFromPreorder(int[] preorder) {
        next = 0;
        return build(preorder, Integer.MAX_VALUE);
    }

    private TreeNode build(int[] values, int bound) {
        if (next == values.length || values[next] > bound) return null;
        TreeNode node = new TreeNode(values[next++]);
        node.left = build(values, node.val);
        node.right = build(values, bound);
        return node;
    }
}
''',
test=r'''
class BstFromPreorderTest {

    private final BstFromPreorder solution = new BstFromPreorder();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(8, 5, 10, 1, 7, null, 12)), TreeNode.toList(solution.bstFromPreorder(new int[]{8, 5, 1, 7, 10, 12})));
        assertEquals(TreeNode.toList(TreeNode.of(1, null, 3)), TreeNode.toList(solution.bstFromPreorder(new int[]{1, 3})));
        assertEquals(TreeNode.toList(TreeNode.of(3, 2, null, 1)), TreeNode.toList(solution.bstFromPreorder(new int[]{3, 2, 1})));
    }
}
''',
trace=r'''
function run(P) {
  let k = 0, R = null; A.step('Read the values from left to right.', A.arr('preorder', P)); const f = (b, set) => { if (k === P.length || P[k] > b) return; const n = A.node(P[k]); set(n); R ||= n; A.step(`${n.val} ${b === Infinity ? 'fits: there is no bound' : `is below the bound ${b}`}.`, A.arr('preorder', P, { hl: { [k]: 'cur' } }), A.tree('tree', R, { hl: { [n.id]: 'ok' } })); k++; f(n.val, x => (n.left = x)); if (k < P.length && P[k] <= b) f(b, x => (n.right = x)); }; f(Infinity, () => {}); A.step('All values are placed.', A.tree('Result', R));
}
A.scenario('Both sides', '[8,5,1,7,10,12]', () => run([8, 5, 1, 7, 10, 12]));
A.scenario('Zigzag', '[4,2,3,9,6]', () => run([4, 2, 3, 9, 6]));
'''),
]
