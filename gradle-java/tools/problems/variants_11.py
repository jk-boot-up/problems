"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
146: {"variants": [dict(
name="List in order of use",
idea="Keep all pairs in one list; the oldest one is at the front.",
approach=r'''
**One simple structure.** Each entry is a pair of key and value. `get` and `put` search the list for the key and move the pair to the end, so the end is the most recently used one. If the list becomes too long, remove the first pair.

* Time: **O(capacity)** — per call, for the search and the removal inside the list.
* Space: **O(capacity)** — one pair per cached key.
''',
tc="n", sc="n",
java=r'''
public class LRUCache {

    private final int capacity;
    private final List<int[]> entries = new ArrayList<>(); // {key, value}, most recently used last

    public LRUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        int[] entry = take(key);
        if (entry == null) return -1;
        entries.add(entry);
        return entry[1];
    }

    public void put(int key, int value) {
        take(key);
        entries.add(new int[]{key, value});
        if (entries.size() > capacity) entries.removeFirst();
    }

    private int[] take(int key) {
        for (int i = 0; i < entries.size(); i++) if (entries.get(i)[0] == key) return entries.remove(i);
        return null;
    }
}
''',
trace=r'''
function run(cap, ops) {
  let L = []; const V = h => A.arr('entries, most recent last', L.map(e => `${e[0]}: ${e[1]}`), { noIdx: true, hl: h }); A.step(`The cache holds ${cap} pairs.`, V({}));
  for (const [k, v] of ops) { const i = L.findIndex(e => e[0] === k), old = i >= 0 ? L.splice(i, 1)[0] : null; if (v === undefined) { if (old) L.push(old); A.step(old ? `get ${k}: found after ${i + 1} step${i ? 's' : ''}, value ${old[1]}. Move it to the end.` : `get ${k}: not in the list, return -1.`, V(old ? { [L.length - 1]: 'ok' } : {})); continue; } L.push([k, v]); const o = L.length > cap ? L.shift() : null; A.step(`put ${k}: ${old ? 'replace the old pair' : 'append a new pair'}${o ? ` and remove the oldest key ${o[0]}` : ''}.`, V({ [L.length - 1]: 'cur' })); }
}
A.scenario('Capacity 2', 'put 1, put 2, get 1, put 3, get 2, put 4, get 1, get 3', () => run(2, [[1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3]]));
A.scenario('Overwriting a key', 'put 1, put 2, put 1, put 3, get 1', () => run(2, [[1, 1], [2, 2], [1, 10], [3, 3], [1]]));
''',
)], },
56: {"variants": [dict(
name="Insert one after the other",
idea="Keep a sorted list of separate intervals and merge each new one into it.",
approach=r'''
**Insert interval, repeated.** For a new interval, copy all intervals that end before it, absorb all that overlap, and then copy the rest. The list stays sorted and without overlaps, so no sorting is needed in advance.

* Time: **O(n²)** — each insertion goes through the whole list.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class MergeIntervals {

    public int[][] merge(int[][] intervals) {
        List<int[]> merged = new ArrayList<>();
        for (int[] interval : intervals) merged = insert(merged, interval[0], interval[1]);
        return merged.toArray(new int[0][]);
    }

    private List<int[]> insert(List<int[]> list, int start, int end) {
        List<int[]> before = new ArrayList<>(), after = new ArrayList<>();
        for (int[] other : list) {
            if (other[1] < start) before.add(other);
            else if (other[0] > end) after.add(other);
            else {
                start = Math.min(start, other[0]);
                end = Math.max(end, other[1]);
            }
        }
        before.add(new int[]{start, end});
        before.addAll(after);
        return before;
    }
}
''',
trace=r'''
function run(I) {
  let L = []; const F = x => x.map(([a, b]) => `${a}–${b}`); A.step('Begin with an empty list.', A.arr('intervals', F(I)), A.arr('merged', [], { noIdx: true })); I.forEach(([a, b], i) => { let s = a, e = b; const O = L.filter(x => x[1] >= a && x[0] <= b); L.forEach(x => { if (x[1] >= s && x[0] <= e) { s = Math.min(s, x[0]); e = Math.max(e, x[1]); } }); const N = [...L.filter(x => x[1] < s), [s, e], ...L.filter(x => x[0] > e)]; A.step(O.length ? `${a} to ${b} overlaps ${F(O).join(' and ')}: merge to ${s} to ${e}.` : `${a} to ${b} overlaps nothing: insert it at its place.`, A.arr('intervals', F(I), { hl: { [i]: 'cur' } }), A.arr('merged', F(N), { noIdx: true, hl: { [N.findIndex(x => x[0] === s)]: 'ok' } })); L = N; }); A.step(`${L.length} intervals remain.`, A.arr('Result', F(L), { noIdx: true }));
}
A.scenario('Two overlaps', '[[1,3],[2,6],[8,10],[15,18]]', () => run([[1, 3], [2, 6], [8, 10], [15, 18]]));
A.scenario('Unsorted and nested', '[[2,3],[0,5],[1,4],[6,7]]', () => run([[2, 3], [0, 5], [1, 4], [6, 7]]));
''',
)], },
20: {"variants": [dict(
name="Remove inner pairs",
idea="Delete (), [] and {} until nothing changes.",
approach=r'''
**Work from the inside.** A valid string always contains two matching neighbours. Removing them keeps it valid. If the string becomes empty in the end, it was valid.

* Time: **O(n²)** — up to `n / 2` rounds, each over the whole string.
* Space: **O(n)** — the new strings.
''',
tc="n2", sc="n",
java=r'''
public class ValidParentheses {

    public boolean isValid(String s) {
        int before;
        do {
            before = s.length();
            s = s.replace("()", "").replace("[]", "").replace("{}", "");
        } while (s.length() < before);
        return s.isEmpty();
    }
}
''',
trace=r'''
function run(s) {
  A.step('Look for matching neighbours.', A.chars('s', s)); for (let r = 1; ; r++) { const h = {}; for (let i = 0; i + 1 < s.length; i++) if (['()', '[]', '{}'].includes(s.slice(i, i + 2))) h[i] = h[i + 1] = 'ok'; const n = Object.keys(h).length / 2; A.step(n ? `Round ${r}: ${n} pair${n > 1 ? 's' : ''} can be removed.` : `Round ${r}: no pair is left.`, A.chars('s', s || ' ', { hl: h })); if (!n) break; s = [...s].filter((_, i) => !h[i]).join(''); A.step(s ? `${s.length} characters are left.` : 'Nothing is left.', A.chars('s', s || ' ')); } A.step(s ? 'Characters remain: not valid.' : 'The string is empty: valid.', A.vars({ length: s.length })); A.step(s ? 'Not valid.' : 'Valid.', A.text('Result', !s, s ? 'bad' : 'ok'));
}
A.scenario('Nested', 's = "{[()]}()"', () => run('{[()]}()'));
A.scenario('Wrong order', 's = "([)]"', () => run('([)]'));
''',
)], },
14: {"variants": [dict(
name="Compare the two extremes",
idea="After sorting, the first and the last word differ the most.",
approach=r'''
**Sort the words.** In alphabetical order, all words with a common beginning stand together. If the first and the last word share a prefix, every word between them shares it too. So only these two are compared.

* Time: **O(L · n log n)** — sorting `n` words of length up to `L`.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class LongestCommonPrefix {

    public String longestCommonPrefix(String[] strs) {
        String[] sorted = strs.clone();
        Arrays.sort(sorted);
        String first = sorted[0], last = sorted[sorted.length - 1];
        int length = 0;
        while (length < first.length() && length < last.length() && first.charAt(length) == last.charAt(length)) length++;
        return first.substring(0, length);
    }
}
''',
trace=r'''
function run(W) {
  const s = W.slice().sort(), a = s[0], b = s.at(-1); A.step('The words.', A.arr('strs', W)); A.step('Sort them: the first and the last word differ the most.', A.arr('sorted', s, { hl: { 0: 'cur', [s.length - 1]: 'cur' } })); let n = 0; for (;; n++) { const o = n < a.length && n < b.length && a[n] === b[n], h = Object.fromEntries([...Array(n).keys()].map(i => [i, 'ok'])); A.step(o ? `Both have ${a[n]} at ${n}.` : `Position ${n} is different or one word ends.`, A.chars('first', a, { hl: { ...h, [n]: o ? 'ok' : 'bad' } }), A.chars('last', b, { hl: { ...h, [n]: o ? 'ok' : 'bad' } })); if (!o) break; } A.step(`Common prefix of length ${n}.`, A.vars({ length: n })); A.step(n ? `${a.slice(0, n)}.` : 'Nothing in common.', A.text('Result', `"${a.slice(0, n)}"`, 'ok'));
}
A.scenario('Shared prefix', '["flower","flow","flight"]', () => run(['flower', 'flow', 'flight']));
A.scenario('No common prefix', '["dog","racecar","car"]', () => run(['dog', 'racecar', 'car']));
''',
)], },
994: {"variants": [dict(
name="Scan the grid every minute",
idea="Search the whole grid for oranges that rotted in the last minute.",
approach=r'''
**Simulation without a queue.** The value 2 means rotten at the beginning, 3 rotten after one minute, and so on. In minute `t`, go through all cells with the value `t + 2` and set their fresh neighbours to `t + 3`. The process ends when nothing changes. The input grid stores all marks.

* Time: **O((m · n)²)** — up to `m · n` minutes, each with a complete scan.
* Space: **O(1)** — the grid itself is changed.
''',
tc="n2", sc="1",
java=r'''
public class RottingOranges {

    public int orangesRotting(int[][] grid) {
        int minutes = 0;
        while (spread(grid, minutes + 2)) minutes++;
        for (int[] row : grid) for (int cell : row) if (cell == 1) return -1;
        return minutes;
    }

    private boolean spread(int[][] grid, int rotten) {
        boolean changed = false;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == rotten)
                    changed |= infect(grid, r - 1, c, rotten + 1) | infect(grid, r + 1, c, rotten + 1)
                            | infect(grid, r, c - 1, rotten + 1) | infect(grid, r, c + 1, rotten + 1);
            }
        }
        return changed;
    }

    private boolean infect(int[][] grid, int r, int c, int value) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] != 1) return false;
        grid[r][c] = value;
        return true;
    }
}
''',
trace=r'''
function run(G) {
  G = G.map(r => r.slice()); const H = f => Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (f(x) ? [[`${i},${j}`, f(x)]] : [])))); A.step('2 is rotten, 1 is fresh.', A.grid('grid', G, { hl: H(x => (x === 2 ? 'bad' : '')) })); let t = 0; for (;; t++) { const N = []; G.forEach((r, i) => r.forEach((x, j) => { if (x === t + 2) for (const [a, b] of [[i - 1, j], [i + 1, j], [i, j - 1], [i, j + 1]]) if (G[a]?.[b] === 1) { G[a][b] = t + 3; N.push(1); } })); A.step(N.length ? `Minute ${t + 1}: scan for ${t + 2}. ${N.length} neighbour${N.length > 1 ? 's' : ''} become${N.length > 1 ? '' : 's'} ${t + 3}.` : `Scan for ${t + 2}: no fresh neighbour.`, A.grid('grid', G, { hl: H(x => (x === t + 3 ? 'cur' : x > 1 ? 'bad' : '')) }), A.vars({ minutes: N.length ? t + 1 : t })); if (!N.length) break; } const f = G.flat().filter(x => x === 1).length; A.step(f ? `${f} orange${f > 1 ? 's stay' : ' stays'} fresh.` : 'No orange is fresh.', A.grid('grid', G, { hl: H(x => (x === 1 ? 'ok' : '')) })); A.step(f ? 'Impossible.' : `${t} minutes.`, A.text('Result', f ? -1 : t, f ? 'bad' : 'ok'));
}
A.scenario('Four minutes', '3 × 3', () => run([[2, 1, 1], [1, 1, 0], [0, 1, 1]]));
A.scenario('Unreachable orange', '3 × 3', () => run([[2, 1, 1], [0, 1, 1], [1, 0, 1]]));
''',
)], },
239: {"variants": [dict(
name="Search every window",
idea="Look through all k numbers of each window.",
approach=r'''
**Brute force.** Every window is searched from the beginning, although neighbouring windows share almost all numbers.

* Time: **O(n · k)** — `k` numbers for each window.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class SlidingWindowMaximum {

    public int[] maxSlidingWindow(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        for (int start = 0; start < out.length; start++) {
            out[start] = nums[start];
            for (int i = start + 1; i < start + k; i++) out[start] = Math.max(out[start], nums[i]);
        }
        return out;
    }
}
''',
trace=r'''
function run(a, k) {
  const R = []; A.step(`Windows of length ${k}.`, A.arr('nums', a)); for (let s = 0; s + k <= a.length; s++) { const w = a.slice(s, s + k), m = Math.max(...w); R.push(m); A.step(`Maximum of ${w.join(', ')}: ${m}.`, A.arr('nums', a, { range: [s, s + k - 1], hl: { [s + w.indexOf(m)]: 'ok' } }), A.arr('out', R, { hl: { [s]: 'ok' } }), A.vars({ 'numbers read': (s + 1) * k })); } A.step('All windows.', A.arr('Result', R));
}
A.scenario('Changing maximum', 'k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
A.scenario('Falling numbers', 'k = 2', () => run([9, 7, 5, 3, 1], 2));
''',
), dict(
name="Max-heap with late removal",
idea="The largest number is on top; remove it only when it lies outside the window.",
approach=r'''
**Heap of indices.** Add each index, ordered by its number. Before reading the maximum, remove the top as long as its index is left of the window. Smaller old numbers may stay in the heap; they do no harm.

* Time: **O(n log n)** — each index is added and removed at most once.
* Space: **O(n)** — the heap may keep old indices.
''',
tc="nlogn", sc="n",
java=r'''
public class SlidingWindowMaximum {

    public int[] maxSlidingWindow(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        PriorityQueue<Integer> heap = new PriorityQueue<>((a, b) -> Integer.compare(nums[b], nums[a]));
        for (int i = 0; i < nums.length; i++) {
            heap.add(i);
            while (heap.peek() <= i - k) heap.poll();
            if (i >= k - 1) out[i - k + 1] = nums[heap.peek()];
        }
        return out;
    }
}
''',
trace=r'''
function run(a, k) {
  const R = []; let H = []; A.step('The heap is ordered by number, largest first.', A.arr('nums', a)); a.forEach((x, i) => { H.push(i); H.sort((p, q) => a[q] - a[p]); const D = []; while (H[0] <= i - k) D.push(a[H.shift()]); if (i >= k - 1) R.push(a[H[0]]); A.step(`Add ${x}.${D.length ? ` ${D.join(' and ')} on top lies outside: remove it.` : ''}${i >= k - 1 ? ` The maximum is ${a[H[0]]}.` : ''}`, A.arr('nums', a, { range: [Math.max(0, i - k + 1), i], hl: { [H[0]]: 'ok' } }), A.arr('heap', H.map(j => a[j]), { noIdx: true, hl: { 0: 'ok' } }), A.arr('out', R)); }); A.step('All windows.', A.arr('Result', R));
}
A.scenario('Changing maximum', 'k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
A.scenario('Falling numbers', 'k = 2', () => run([9, 7, 5, 3, 1], 2));
''',
)], },
394: {"variants": [dict(
name="Recursion",
idea="Each opening bracket starts a call that decodes the inner part.",
approach=r'''
**The call stack replaces the stacks.** A shared position moves through the string. `decode` reads letters until a closing bracket or the end. After a number, it skips the bracket, calls itself for the inner part and repeats the answer.

* Time: **O(output)** — every letter of the output is written once per nesting level.
* Space: **O(output)** — the parts and the recursion depth.
''',
tc="n", sc="n",
java=r'''
public class DecodeString {

    private String s;
    private int pos;

    public String decodeString(String s) {
        this.s = s;
        pos = 0;
        return decode();
    }

    private String decode() {
        StringBuilder out = new StringBuilder();
        while (pos < s.length() && s.charAt(pos) != ']') {
            if (!Character.isDigit(s.charAt(pos))) {
                out.append(s.charAt(pos++));
                continue;
            }
            int count = 0;
            while (s.charAt(pos) != '[') count = 10 * count + s.charAt(pos++) - '0';
            pos++; // [
            String inner = decode();
            pos++; // ]
            out.append(inner.repeat(count));
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  let p = 0; const K = []; const V = o => [A.chars('s', s, { hl: { [p]: 'cur' } }), A.stack('open calls', K.slice()), A.text('text of this call', o || '(empty)')]; const f = () => { let o = ''; while (p < s.length && s[p] !== ']') { if (!/\d/.test(s[p])) { o += s[p]; A.step(`Letter ${s[p]}.`, V(o)); p++; continue; } let c = 0; while (s[p] !== '[') c = 10 * c + +s[p++]; A.step(`${c} times: call for the part in the bracket.`, V(o)); p++; K.push(`${c} × […]`); const i = f(); A.step(`The bracket is closed: ${i} ${c} times.`, V(o + i.repeat(c))); K.pop(); p++; o += i.repeat(c); } return o; }; A.step('Begin with the outer call.', V('')); const r = f(); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Nested', '3[a2[c]]', () => run('3[a2[c]]'));
A.scenario('One after the other', '2[ab]3[c]d', () => run('2[ab]3[c]d'));
''',
)], },
33: {"variants": [dict(
name="Find the rotation first",
idea="One binary search finds the smallest number, a second one searches the target.",
approach=r'''
**Two simple searches.** If the middle is larger than the last number, the smallest one lies to the right, otherwise at the middle or to the left. With this start index, the array can be read as if it were sorted: position `i` means index `(start + i) % n`. Then an ordinary binary search is enough.

* Time: **O(log n)** — two binary searches.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class SearchRotatedArray {

    public int search(int[] nums, int target) {
        int n = nums.length, lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        int start = lo;
        lo = 0;
        hi = n - 1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1, index = (start + mid) % n;
            if (nums[index] == target) return index;
            if (nums[index] < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
}
''',
trace=r'''
function run(a, t) {
  const n = a.length; let l = 0, h = n - 1; A.step('First search the smallest number.', A.arr('nums', a)); while (l < h) { const m = (l + h) >> 1, r = a[m] > a[h]; A.step(`${a[m]} is ${r ? 'larger' : 'smaller'} than ${a[h]}: go ${r ? 'right' : 'left'}.`, A.arr('nums', a, { range: [l, h], hl: { [m]: 'cur' } })); if (r) l = m + 1; else h = m; } const s = l, S = a.map((_, i) => a[(s + i) % n]); A.step(`The sorted order begins at index ${s}.`, A.arr('nums', a, { hl: { [s]: 'ok' } }), A.arr('read from there', S)); l = 0; h = n - 1; while (l <= h) { const m = (l + h) >> 1, i = (s + m) % n, o = a[i] === t; A.step(`Position ${m} is index ${i}: ${a[i]}${o ? ', found' : a[i] < t ? ' is too small' : ' is too large'}.`, A.arr('read from there', S, { range: [l, h], hl: { [m]: o ? 'ok' : 'cur' } })); if (o) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } if (a[i] < t) l = m + 1; else h = m - 1; } A.step(`${t} is not there.`, A.text('Result', -1, 'bad'));
}
A.scenario('Found after the rotation', 'target = 0', () => run([4, 5, 6, 7, 0, 1, 2], 0));
A.scenario('Absent', 'target = 3', () => run([4, 5, 6, 7, 0, 1, 2], 3));
''',
)], },
560: {"variants": [dict(
name="Extend every start",
idea="Add numbers one by one from each start index.",
approach=r'''
**Brute force with a running sum.** For a fixed start, each step to the right adds only one number. Do not stop at a match, because negative numbers and zeros can produce further ones.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SubarraySumEqualsK {

    public int subarraySum(int[] nums, int k) {
        int count = 0;
        for (int start = 0; start < nums.length; start++) {
            int sum = 0;
            for (int end = start; end < nums.length; end++) {
                sum += nums[end];
                if (sum == k) count++;
            }
        }
        return count;
    }
}
''',
trace=r'''
function run(a, k) {
  let c = 0; A.step(`Search the sum ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = 0; for (let j = i; j < a.length; j++) { s += a[j]; const o = s === k; if (o) c++; A.step(`${i} to ${j}: sum ${s}${o ? ', a match' : ''}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'cur' } }), A.vars({ sum: s, count: c })); } } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('With negatives', 'k = 0', () => run([1, -1, 1, -1], 0));
A.scenario('Positive numbers', 'k = 3', () => run([1, 2, 3], 3));
''',
)], },
54: {"variants": [dict(
name="Walk and turn at obstacles",
idea="Go straight on until the border or a visited cell, then turn right.",
approach=r'''
**Simulation with marks.** The direction `(dr, dc)` becomes `(dc, -dr)` after a right turn. Before each step, look at the next cell; if it is outside or already visited, turn first.

* Time: **O(m · n)** — one step per cell.
* Space: **O(m · n)** — the marks.
''',
tc="n", sc="n",
java=r'''
public class SpiralMatrix {

    public List<Integer> spiralOrder(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, r = 0, c = 0, dr = 0, dc = 1;
        boolean[][] seen = new boolean[m][n];
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < m * n; i++) {
            out.add(matrix[r][c]);
            seen[r][c] = true;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == m || b == n || seen[a][b]) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return out;
    }
}
''',
trace=r'''
function run(M) {
  const m = M.length, n = M[0].length, S = {}, O = []; let r = 0, c = 0, d = [0, 1]; A.step('Begin in the upper left corner and go right.', A.grid('matrix', M)); for (let i = 0; i < m * n; i++) { O.push(M[r][c]); S[`${r},${c}`] = 'ok'; const a = r + d[0], b = c + d[1], t = M[a]?.[b] === undefined || S[`${a},${b}`]; A.step(`Visit ${M[r][c]}.${t && i < m * n - 1 ? ` The next cell is ${M[a]?.[b] === undefined ? 'outside' : 'visited'}: turn right.` : ''}`, A.grid('matrix', M, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.arr('out', O, { noIdx: true })); if (t) d = [d[1], -d[0]]; r += d[0]; c += d[1]; } A.step('All cells are visited.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Square', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Wide matrix', '3 × 4', () => run([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]));
''',
)], },
875: {"variants": [dict(
name="Try every speed",
idea="Begin with one banana per hour and go up until the time is enough.",
approach=r'''
**Linear search.** The first sufficient speed is the answer. For large piles, this tests far too many speeds.

* Time: **O(n · M)** — `M` is the answer, at most the largest pile.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class KokoEatingBananas {

    public int minEatingSpeed(int[] piles, int h) {
        int speed = 1;
        while (hours(piles, speed) > h) speed++;
        return speed;
    }

    private long hours(int[] piles, int speed) {
        long hours = 0;
        for (int pile : piles) hours += (pile - 1) / speed + 1;
        return hours;
    }
}
''',
trace=r'''
function run(P, h) {
  A.step(`At most ${h} hours.`, A.arr('piles', P)); for (let k = 1; ; k++) { const H = P.map(p => Math.ceil(p / k)), s = H.reduce((a, b) => a + b), o = s <= h; A.step(`Speed ${k}: ${H.join(' + ')} = ${s} hours, ${o ? 'fast enough' : 'too slow'}.`, A.arr('piles', P), A.arr('hours', H, { hl: Object.fromEntries(H.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ speed: k })); if (o) { A.step(`${k} bananas per hour.`, A.text('Result', k, 'ok')); return; } }
}
A.scenario('Eight hours', 'piles = [3,6,7,11]', () => run([3, 6, 7, 11], 8));
A.scenario('One hour per pile', 'piles = [5,2,7], h = 3', () => run([5, 2, 7], 3));
''',
)], },
125: {"variants": [dict(
name="Clean and reverse",
idea="Build the text without other characters and compare it with its reverse.",
approach=r'''
**Direct translation.** Keep only letters and digits in lower case. The rest is a comparison of two strings.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the cleaned and the reversed text.
''',
tc="n", sc="n",
java=r'''
public class ValidPalindrome {

    public boolean isPalindrome(String s) {
        StringBuilder clean = new StringBuilder();
        for (char c : s.toCharArray()) if (Character.isLetterOrDigit(c)) clean.append(Character.toLowerCase(c));
        String text = clean.toString();
        return text.equals(clean.reverse().toString());
    }
}
''',
trace=r'''
function run(s) {
  const t = s.toLowerCase().replace(/[^a-z0-9]/g, ''), r = [...t].reverse().join(''), o = t === r; A.step('The original text.', A.chars('s', s)); A.step('Mark all letters and digits.', A.chars('s', s, { hl: Object.fromEntries([...s].map((c, i) => [i, /[a-z0-9]/i.test(c) ? 'ok' : 'bad'])) })); A.step('Keep only them, in lower case.', A.chars('clean', t)); const h = Object.fromEntries([...t].map((c, i) => [i, c === r[i] ? 'ok' : 'bad'])); A.step('Reverse the text and compare.', A.chars('clean', t, { hl: h }), A.chars('reversed', r, { hl: h })); A.step(o ? 'Both are equal.' : 'They are different.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Sentence', 'Was it a cat, I saw?', () => run('Was it a cat, I saw?'));
A.scenario('Not a palindrome', 'race a car', () => run('race a car'));
''',
)], },
283: {"variants": [dict(
name="Copy to a second array",
idea="Collect the other numbers in order; the rest of a new array is zero anyway.",
approach=r'''
**Extra array.** Write all numbers except zeros one after the other into a new array, then copy it back.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the second array.
''',
tc="n", sc="n",
java=r'''
public class MoveZeroes {

    public void moveZeroes(int[] nums) {
        int[] result = new int[nums.length];
        int k = 0;
        for (int x : nums) if (x != 0) result[k++] = x;
        System.arraycopy(result, 0, nums, 0, nums.length);
    }
}
''',
trace=r'''
function run(a) {
  const R = a.map(() => 0); let k = 0; A.step('A new array contains only zeros.', A.arr('nums', a), A.arr('result', R)); a.forEach((x, i) => { if (x) R[k++] = x; A.step(x ? `Write ${x} to index ${k - 1}.` : 'Skip the zero.', A.arr('nums', a, { hl: { [i]: x ? 'cur' : 'bad' } }), A.arr('result', R, { hl: x ? { [k - 1]: 'ok' } : {} })); }); A.step('Copy everything back.', A.arr('Result', R));
}
A.scenario('Two zeros', '[0,1,0,3,12]', () => run([0, 1, 0, 3, 12]));
A.scenario('Zeros at the end already', '[4,2,0,0]', () => run([4, 2, 0, 0]));
''',
)], },
443: {"variants": [dict(
name="Build a second string",
idea="Write letters and counts to a StringBuilder, then copy it back.",
approach=r'''
**Separate output.** With a separate buffer, nothing unread can be overwritten. The compressed text is never longer than the input, so it always fits.

* Time: **O(n)** — one pass and the copy.
* Space: **O(n)** — the buffer.
''',
tc="n", sc="n",
java=r'''
public class StringCompression {

    public int compress(char[] chars) {
        StringBuilder out = new StringBuilder();
        int run = 0;
        for (int i = 0; i < chars.length; i++) {
            run++;
            if (i + 1 < chars.length && chars[i + 1] == chars[i]) continue;
            out.append(chars[i]);
            if (run > 1) out.append(run);
            run = 0;
        }
        for (int i = 0; i < out.length(); i++) chars[i] = out.charAt(i);
        return out.length();
    }
}
''',
trace=r'''
function run(s) {
  let o = '', r = 0; A.step('Count equal neighbours.', A.chars('chars', s)); [...s].forEach((c, i) => { r++; if (s[i + 1] === c) { A.step(`${c}: the run goes on.`, A.chars('chars', s, { range: [i - r + 1, i], hl: { [i]: 'cur' } }), A.chars('out', o || ' '), A.vars({ run: r })); return; } o += c + (r > 1 ? r : ''); A.step(`The run of ${c} ends with length ${r}: write ${c}${r > 1 ? r : ''}.`, A.chars('chars', s, { range: [i - r + 1, i], hl: { [i]: 'ok' } }), A.chars('out', o), A.vars({ run: r })); r = 0; }); A.step(`Copy back. The new length is ${o.length}.`, A.chars('Result', o));
}
A.scenario('Three runs', 'aabbccc', () => run('aabbccc'));
A.scenario('Single letters', 'abcc', () => run('abcc'));
''',
)], },
735: {"variants": [dict(
name="Search the next collision",
idea="Find two neighbours that fly towards each other and resolve them, until there are none.",
approach=r'''
**Simulation on a list.** Only a positive number directly followed by a negative one collides. Remove the smaller one, or both if they are equal, and start the search again.

* Time: **O(n²)** — up to `n` collisions, each with a new search.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class AsteroidCollision {

    public int[] asteroidCollision(int[] asteroids) {
        List<Integer> row = new ArrayList<>();
        for (int a : asteroids) row.add(a);
        int i;
        while ((i = nextCollision(row)) >= 0) {
            int sum = row.get(i) + row.get(i + 1); // the sign shows the winner
            if (sum >= 0) row.remove(i + 1);
            if (sum <= 0) row.remove(i);
        }
        return row.stream().mapToInt(Integer::intValue).toArray();
    }

    private int nextCollision(List<Integer> row) {
        for (int i = 0; i + 1 < row.size(); i++) if (row.get(i) > 0 && row.get(i + 1) < 0) return i;
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); A.step('Positive numbers fly to the right, negative ones to the left.', A.arr('row', a)); for (;;) { const i = a.findIndex((x, j) => x > 0 && a[j + 1] < 0); if (i < 0) break; const [x, y] = [a[i], a[i + 1]], s = x + y; A.step(`${x} meets ${y}: ${s > 0 ? `${x} survives` : s < 0 ? `${y} survives` : 'both explode'}.`, A.arr('row', a, { hl: { [i]: s > 0 ? 'ok' : 'bad', [i + 1]: s < 0 ? 'ok' : 'bad' } })); a.splice(s > 0 ? i + 1 : i, s ? 1 : 2); A.step(`${a.length} left.`, A.arr('row', a)); } A.step('Nobody meets any more.', A.arr('row', a)); A.step('These remain.', A.arr('Result', a, { noIdx: true }));
}
A.scenario('Chain collision', '[10,2,-5]', () => run([10, 2, -5]));
A.scenario('Several collisions', '[5,10,-5,-15,3]', () => run([5, 10, -5, -15, 3]));
''',
)], },
380: {"variants": [dict(
name="Only a list",
idea="Search the list before each insertion and removal.",
approach=r'''
**Without an index.** `getRandom` is fast, because a list has direct access. But finding a value takes a complete search. The hash map of the next version removes exactly this weakness.

* Time: **O(n)** — for `insert` and `remove`; `getRandom` takes O(1).
* Space: **O(n)** — the list.
''',
tc="n", sc="n",
java=r'''
public class RandomizedSet {

    private final List<Integer> values = new ArrayList<>();
    private final Random random;

    public RandomizedSet() {
        this(new Random());
    }

    RandomizedSet(Random random) {
        this.random = random;
    }

    public boolean insert(int val) {
        return !values.contains(val) && values.add(val);
    }

    public boolean remove(int val) {
        return values.remove(Integer.valueOf(val));
    }

    public int getRandom() {
        return values.get(random.nextInt(values.size()));
    }
}
''',
trace=r'''
function run(ops) {
  const L = []; A.step('The list is empty.', A.arr('values', L)); for (const [o, x] of ops) { if (o === 'random') { const i = Math.floor(L.length / 2); A.step(`getRandom: index ${i} was drawn, value ${L[i]}. Every index is equally likely.`, A.arr('values', L, { hl: { [i]: 'ok' } })); continue; } const i = L.indexOf(x), s = i < 0 ? L.length : i + 1; if (o === 'insert') { if (i < 0) L.push(x); A.step(i < 0 ? `insert ${x}: not found after ${s} comparison${s === 1 ? '' : 's'}, append it.` : `insert ${x}: already there, return false.`, A.arr('values', L, { hl: { [i < 0 ? L.length - 1 : i]: i < 0 ? 'ok' : 'bad' } })); } else { A.step(i < 0 ? `remove ${x}: not found, return false.` : `remove ${x}: found at ${i}. All values behind it move up.`, A.arr('values', L, { hl: { [i]: 'bad' } })); if (i >= 0) L.splice(i, 1); } } A.step('Final state.', A.arr('values', L));
}
A.scenario('Insert, remove, random', 'insert 10, 20, 30, 40 · remove 20 · getRandom', () => run([['insert', 10], ['insert', 20], ['insert', 30], ['insert', 40], ['remove', 20], ['random']]));
A.scenario('Duplicate and missing value', 'insert 1, 1 · remove 2, 1', () => run([['insert', 1], ['insert', 1], ['remove', 2], ['insert', 5], ['remove', 1]]));
''',
)], },
210: {"variants": [dict(
name="Depth-first search",
idea="A course is finished after all of its requirements, so write it down when its call ends.",
approach=r'''
**Post-order.** Each course calls all courses it needs, and is appended afterwards. Three states detect cycles: not visited, in progress, done. Reaching a course that is in progress means a circle, so no order exists.

* Time: **O(V + E)** — each course and each requirement once.
* Space: **O(V + E)** — lists, states and recursion depth.
''',
tc="n", sc="n",
java=r'''
public class CourseScheduleII {

    private List<List<Integer>> needs;
    private int[] state; // 0 = new, 1 = in progress, 2 = done
    private int[] order;
    private int taken;

    public int[] findOrder(int numCourses, int[][] prerequisites) {
        needs = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) needs.add(new ArrayList<>());
        for (int[] p : prerequisites) needs.get(p[0]).add(p[1]);
        state = new int[numCourses];
        order = new int[numCourses];
        taken = 0;
        for (int c = 0; c < numCourses; c++) if (!finish(c)) return new int[0];
        return order;
    }

    private boolean finish(int course) {
        if (state[course] > 0) return state[course] == 2;
        state[course] = 1;
        for (int need : needs.get(course)) if (!finish(need)) return false;
        state[course] = 2;
        order[taken++] = course;
        return true;
    }
}
''',
trace=r'''
function run(n, E) {
  const S = {}, O = [], N = [...Array(n).keys()].map(i => ({ id: i })), G = E.map(([a, b]) => [a, b]), V = () => [A.graph('course → requirement', N, G, { directed: true, hl: { ...S } }), A.arr('order', O, { noIdx: true })]; A.step('Each arrow leads to a required course.', V()); const f = c => { if (S[c]) { A.step(S[c] === 'ok' ? `Course ${c} is already done.` : `Course ${c} is still in progress: a circle.`, V()); return S[c] === 'ok'; } S[c] = 'cur'; A.step(`Begin course ${c}: first all requirements.`, V()); for (const [a, b] of E) if (a === c && !f(b)) return false; S[c] = 'ok'; O.push(c); A.step(`Everything for ${c} is done: write it down.`, V()); return true; }; for (let c = 0; c < n; c++) if (!S[c] && !f(c)) { A.step('There is no order.', A.text('Result', '[]', 'bad')); return; } A.step('All courses are ordered.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two ways to the last course', '4 courses', () => run(4, [[1, 0], [2, 0], [3, 1], [3, 2]]));
A.scenario('Circle', '3 courses', () => run(3, [[0, 1], [1, 2], [2, 0]]));
''',
)], },
68: {"variants": [dict(
name="Hand out spaces one by one",
idea="Append single spaces to the words in turn until the line is full.",
approach=r'''
**Round robin.** Collect the words of a line. For a full line, go around all words except the last and append one space each time. The left gaps automatically get the extra ones, without a division. The last line and lines with one word are filled at the end.

* Time: **O(L)** — one step per character of the output.
* Space: **O(maxWidth)** — the words of one line.
''',
tc="n", sc="n",
java=r'''
public class TextJustification {

    public List<String> fullJustify(String[] words, int maxWidth) {
        List<String> lines = new ArrayList<>();
        List<StringBuilder> line = new ArrayList<>();
        int letters = 0;
        for (String word : words) {
            if (letters + line.size() + word.length() > maxWidth) {
                int gaps = Math.max(1, line.size() - 1);
                for (int i = 0; i < maxWidth - letters; i++) line.get(i % gaps).append(' ');
                lines.add(String.join("", line));
                line.clear();
                letters = 0;
            }
            line.add(new StringBuilder(word));
            letters += word.length();
        }
        String last = String.join(" ", line);
        lines.add(last + " ".repeat(maxWidth - last.length()));
        return lines;
    }
}
''',
trace=r'''
function run(W, w) {
  const O = []; let L = [], n = 0; const D = x => x.replaceAll(' ', '·'); A.step(`Lines of width ${w}. A dot shows a space.`, A.arr('words', W)); W.forEach((x, k) => { if (n + L.length + x.length > w) { const g = Math.max(1, L.length - 1), f = w - n; A.step(`"${x}" does not fit. Hand out ${f} space${f === 1 ? '' : 's'} to ${g} gap${g > 1 ? 's' : ''}.`, A.arr('line', L, { noIdx: true })); for (let i = 0; i < f; i++) L[i % g] += ' '; O.push(L.join('')); A.step('The line is full.', A.arr('line', L.map(D), { noIdx: true }), A.arr('lines', O.map(D), { hl: { [O.length - 1]: 'ok' } })); L = []; n = 0; } L.push(x); n += x.length; A.step(`Add "${x}".`, A.arr('words', W, { hl: { [k]: 'cur' } }), A.arr('line', L, { noIdx: true })); }); O.push(L.join(' ').padEnd(w)); A.step('The last line is aligned to the left.', A.arr('Result', O.map(D)));
}
A.scenario('Three lines', 'maxWidth = 16', () => run(['This', 'is', 'an', 'example', 'of', 'text', 'justification.'], 16));
A.scenario('Single long word', 'maxWidth = 12', () => run(['to', 'acknowledge', 'it', 'all'], 12));
''',
)], },
76: {"variants": [dict(
name="Extend from each start",
idea="For every start, go right until all letters are found.",
approach=r'''
**Brute force.** Count down the needed letters from each start index. As soon as nothing is missing, this is the shortest window for this start.

* Time: **O(m²)** — up to `m` steps for each of the `m` starts, `m` is the length of `s`.
* Space: **O(1)** — 128 counters.
''',
tc="n2", sc="1",
java=r'''
public class MinimumWindowSubstring {

    public String minWindow(String s, String t) {
        String best = "";
        for (int start = 0; start < s.length(); start++) {
            int[] need = new int[128];
            for (char c : t.toCharArray()) need[c]++;
            int missing = t.length();
            for (int end = start; end < s.length(); end++) {
                if (need[s.charAt(end)]-- > 0) missing--;
                if (missing > 0) continue;
                if (best.isEmpty() || end - start + 1 < best.length()) best = s.substring(start, end + 1);
                break;
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(s, t) {
  let b = ''; A.step(`Search a window with ${[...t].join(', ')}.`, A.chars('s', s)); for (let i = 0; i < s.length; i++) { const N = [...t]; let j = i; for (; j < s.length; j++) { const k = N.indexOf(s[j]); if (k >= 0) N.splice(k, 1); if (!N.length) break; } const o = j < s.length; if (o && (!b || j - i + 1 < b.length)) b = s.slice(i, j + 1); A.step(o ? `From ${i}: complete at ${j}, length ${j - i + 1}.` : `From ${i}: ${N.join(', ')} missing at the end.`, A.chars('s', s, { range: [i, Math.min(j, s.length - 1)], hl: { [i]: 'cur', [j]: 'ok' } }), A.text('best', b || '(none)')); } A.step(b ? `Shortest window: ${b}.` : 'There is no window.', A.text('Result', `"${b}"`, b ? 'ok' : 'bad'));
}
A.scenario('Several windows', 's = "ADOBECODEBANC", t = "ABC"', () => run('ADOBECODEBANC', 'ABC'));
A.scenario('Letter needed twice', 's = "abca", t = "aa"', () => run('abca', 'aa'));
''',
)], },
155: {"variants": [dict(
name="Search the minimum",
idea="An ordinary stack; getMin looks at all values.",
approach=r'''
**Nothing extra is stored.** `push`, `pop` and `top` are ordinary list operations. Only `getMin` is slow, because it goes through the whole stack.

* Time: **O(n)** — for `getMin`; all other methods take O(1).
* Space: **O(n)** — the values.
''',
tc="n", sc="n",
java=r'''
public class MinStack {

    private final List<Integer> values = new ArrayList<>();

    public void push(int val) {
        values.add(val);
    }

    public void pop() {
        values.removeLast();
    }

    public int top() {
        return values.getLast();
    }

    public int getMin() {
        int min = values.getFirst();
        for (int v : values) min = Math.min(min, v);
        return min;
    }
}
''',
trace=r'''
function run(ops) {
  const S = []; A.step('The stack is empty.', A.stack('stack', S)); for (const o of ops) { if (typeof o === 'number') { S.push(o); A.step(`push ${o}.`, A.stack('stack', S)); } else if (o === 'pop') { const x = S.pop(); A.step(`pop removes ${x}.`, A.stack('stack', S)); } else if (o === 'top') A.step(`top returns ${S.at(-1)}.`, A.stack('stack', S)); else { const m = Math.min(...S); A.step(`getMin compares ${S.length} value${S.length > 1 ? 's' : ''}: ${m}.`, A.arr('values', S, { hl: { [S.indexOf(m)]: 'ok' } }), A.stack('stack', S)); } }
}
A.scenario('Minimum changes back', 'push -2, 0, -3 · getMin · pop · top · getMin', () => run([-2, 0, -3, 'getMin', 'pop', 'top', 'getMin']));
A.scenario('Equal minima', 'push 1, 1 · pop · getMin', () => run([4, 1, 1, 'pop', 'getMin']));
''',
)], },
}
