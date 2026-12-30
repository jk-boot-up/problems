PROBLEMS = [
P(num=535, slug="encode-and-decode-tinyurl", title="Encode and Decode TinyURL", diff="Medium", topic="Design", cls="TinyUrlCodec",
idea="Number the links and write the number with 62 symbols; the number leads straight back to the link.",
vname="Counter in base 62",
variants=[dict(
name="Random codes",
idea="Draw six random symbols and store them in a map; draw again if the code is taken.",
approach=r'''
**Codes that cannot be guessed.** With a counter, neighbouring codes are easy to guess. Random codes avoid that. A map from code to link decodes; repeated codes are extremely rare and simply drawn again.

* Time: **O(L)** — expected, per call.
* Space: **O(n · L)** — the map.
''',
tc="n", sc="n",
java=r'''
public class TinyUrlCodec {

    private static final String SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    private static final String BASE = "http://tinyurl.com/";
    private final MyHashMap<String, String> byCode = new MyHashMap<>();
    private final Random random = new Random();

    public String encode(String longUrl) {
        String code;
        do {
            StringBuilder b = new StringBuilder();
            for (int i = 0; i < 6; i++) b.append(SYMBOLS.charAt(random.nextInt(62)));
            code = b.toString();
        } while (byCode.containsKey(code));
        byCode.put(code, longUrl);
        return BASE + code;
    }

    public String decode(String shortUrl) {
        return byCode.get(shortUrl.substring(BASE.length()));
    }
}
''',
trace=r'''
function run(list) {
  const M = {}; A.step('Every link gets six random symbols.', A.map('code → link', M)); list.forEach(([u, tries]) => tries.forEach(c => { if (M[c]) A.step(`"${c}" is taken already: draw again.`, A.map('code → link', M, { hl: c })); else { M[c] = u; A.step(`Draw "${c}" for "${u}".`, A.map('code → link', M, { hl: c }), A.text('short URL', `tinyurl.com/${c}`, 'ok')); } })); const c = Object.keys(M)[0]; A.step(`decode "${c}": look it up.`, A.map('code → link', M, { hl: c }), A.text('Result', M[c], 'ok'));
}
A.scenario('One repeated draw', 'three links', () => run([['leetcode.com/problems', ['4e9iAk']], ['example.org/news', ['Zk02pq']], ['example.org/help', ['4e9iAk', 'mT7xQ1']]]));
''',
)],
spec=r'''
Design `encode(longUrl)`, which returns a short URL, and `decode(shortUrl)`, which returns the original one. How the short code is made is up to you.

**Example**
```
encode("https://leetcode.com/problems/design-tinyurl") → "http://tinyurl.com/…"
decode(that)                                          → the original URL
```

**Constraints**
* `1 <= url.length <= 10^4`
''',
approach=r'''
**Numbers as names.** Store each new link in a list; its index is unique. Writing the index in base 62 (digits, lower and upper case letters) keeps it short: six symbols are enough for 56 billion links. Decoding turns the symbols back into the index.

* Time: **O(L)** — reading or writing a URL of length `L`; the code itself has O(log n) symbols.
* Space: **O(n · L)** — the stored links.
''',
tc="n", sc="n",
java=r'''
public class TinyUrlCodec {

    private static final String SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    private static final String BASE = "http://tinyurl.com/";
    private final List<String> urls = new ArrayList<>();

    public String encode(String longUrl) {
        int id = urls.size();
        urls.add(longUrl);
        StringBuilder code = new StringBuilder();
        do {
            code.append(SYMBOLS.charAt(id % 62));
            id /= 62;
        } while (id > 0);
        return BASE + code.reverse();
    }

    public String decode(String shortUrl) {
        int id = 0;
        for (int i = BASE.length(); i < shortUrl.length(); i++) id = id * 62 + SYMBOLS.indexOf(shortUrl.charAt(i));
        return urls.get(id);
    }
}
''',
test=r'''
class TinyUrlCodecTest {

    private final TinyUrlCodec solution = new TinyUrlCodec();

    @Test
    void examples() {
        String url = "https://leetcode.com/problems/design-tinyurl";
        assertEquals(url, solution.decode(solution.encode(url)));
        List<String> codes = new ArrayList<>();
        for (int i = 0; i < 200; i++) codes.add(solution.encode(url + "/" + i));
        for (int i = 0; i < 200; i++) assertEquals(url + "/" + i, solution.decode(codes.get(i)));
        assertEquals(200L, codes.stream().distinct().count());
    }
}
''',
trace=r'''
function run(start, urls) {
  const Y = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', L = {}; let id = start, c = ''; A.step(`${start} links are stored already.`, A.vars({ 'next number': id })); urls.forEach(u => { let x = id; const d = []; do { d.unshift(x % 62); x = Math.floor(x / 62); } while (x); c = d.map(k => Y[k]).join(''); L[id] = u; A.step(`encode: "${u}" gets number ${id}.`, A.map('number → link', L)); A.step(`${id} in base 62 has the digits ${d.join(', ')}, written as "${c}".`, A.text('short URL', `tinyurl.com/${c}`, 'ok')); id++; }); let v = 0; [...c].forEach(ch => { const o = v; v = v * 62 + Y.indexOf(ch); A.step(`decode: '${ch}' is digit ${Y.indexOf(ch)}: ${o} × 62 + ${Y.indexOf(ch)} = ${v}.`, A.vars({ number: v })); }); A.step(`Number ${v} leads to "${L[v]}".`, A.map('number → link', L, { hl: v }), A.text('Result', L[v], 'ok'));
}
A.scenario('Two links', 'after 124 stored links', () => run(124, ['leetcode.com/problems', 'example.org/news']));
'''),

P(num=1413, slug="minimum-value-to-get-positive-step-by-step-sum", title="Minimum Value to Get Positive Step by Step Sum", diff="Easy", topic="Prefix Sum", cls="MinimumStartValue",
idea="The start value only has to lift the lowest running sum up to 1.",
vname="Lowest prefix sum",
variants=[dict(
name="Try start values",
idea="Test 1, 2, 3 … until the sum stays positive.",
approach=r'''
**Trial.** For each start value, walk through the numbers and stop if the sum falls below 1.

* Time: **O(n · V)** — `V` is the answer.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MinimumStartValue {

    public int minStartValue(int[] nums) {
        for (int start = 1; ; start++) {
            int sum = start;
            boolean ok = true;
            for (int x : nums) {
                sum += x;
                ok &= sum >= 1;
            }
            if (ok) return start;
        }
    }
}
''',
trace=r'''
function run(a) {
  A.step('Try start values from 1 upwards.', A.arr('nums', a)); for (let v = 1; ; v++) { const p = []; let s = v; for (const x of a) { s += x; p.push(s); if (s < 1) break; } const ok = p.length === a.length && s >= 1; A.step(ok ? `Start ${v}: never below 1.` : `Start ${v}: falls to ${s} after ${p.length} number${p.length > 1 ? 's' : ''}.`, A.arr('nums', a), A.arr('sum', p, { hl: { [p.length - 1]: ok ? 'ok' : 'bad' } })); if (ok) { A.step(`Smallest start value: ${v}.`, A.text('Result', v, 'ok')); return; } }
}
A.scenario('Falling', '[1,-2,-3]', () => run([1, -2, -3]));
''',
)],
spec=r'''
Starting from a positive `startValue`, add the numbers of `nums` one after another. Return the smallest start value for which the sum is never below 1.

**Example**
```
[-3,2,-3,4,2] → 5
[1,2]         → 1
[1,-2,-3]     → 5
```

**Constraints**
* `1 <= nums.length <= 100`
''',
approach=r'''
**The deepest point decides.** Compute the running sum from 0 and its minimum `low` (including the 0 at the start). The start value must satisfy `start + low >= 1`, so it is `1 - low`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinimumStartValue {

    public int minStartValue(int[] nums) {
        int sum = 0, low = 0;
        for (int x : nums) {
            sum += x;
            low = Math.min(low, sum);
        }
        return 1 - low;
    }
}
''',
test=r'''
class MinimumStartValueTest {

    private final MinimumStartValue solution = new MinimumStartValue();

    @Test
    void examples() {
        assertEquals(5, solution.minStartValue(new int[]{-3, 2, -3, 4, 2}));
        assertEquals(1, solution.minStartValue(new int[]{1, 2}));
        assertEquals(5, solution.minStartValue(new int[]{1, -2, -3}));
    }
}
''',
trace=r'''
function run(a) {
  let s = 0, l = 0; const P = []; A.step('Track the running sum and its lowest value.', A.arr('nums', a)); a.forEach((x, i) => { s += x; const w = s < l; l = Math.min(l, s); P.push(s); A.step(`Running sum ${s}${w ? ': a new low' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('running sum', P, { hl: { [i]: w ? 'bad' : 'ok' } }), A.vars({ lowest: l })); }); A.step(`Start with 1 − (${l}) = ${1 - l}.`, A.arr('sums with this start', P.map(x => x + 1 - l)), A.text('Result', 1 - l, 'ok'));
}
A.scenario('Goes below zero twice', '[-3,2,-3,4,2]', () => run([-3, 2, -3, 4, 2]));
A.scenario('Falling', '[1,-2,-3]', () => run([1, -2, -3]));
'''),

P(num=2559, slug="count-vowel-strings-in-ranges", title="Count Vowel Strings in Ranges", diff="Medium", topic="Prefix Sum", cls="VowelStringsInRanges",
idea="Count good words up to each index once; every query is then one subtraction.",
vname="Prefix counts",
variants=[dict(
name="Count for every query",
idea="Walk through the range of each query.",
approach=r'''
**Direct count.** Test each word in the range.

* Time: **O(q · n)** — a full range per query.
* Space: **O(1)** — besides the answers.
''',
tc="n2", sc="1",
java=r'''
public class VowelStringsInRanges {

    public int[] vowelStrings(String[] words, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int q = 0; q < queries.length; q++)
            for (int i = queries[q][0]; i <= queries[q][1]; i++) if (words[i].matches("[aeiou](.*[aeiou])?")) answer[q]++;
        return answer;
    }
}
''',
trace=r'''
function run(W, Q) {
  const g = w => /^[aeiou]/.test(w) && /[aeiou]$/.test(w); A.step('Look at every word of each range.', A.arr('words', W)); const r = Q.map(([a, b]) => { let n = 0; for (let i = a; i <= b; i++) { if (g(W[i])) n++; A.step(`Query ${a} to ${b}: "${W[i]}" ${g(W[i]) ? 'counts' : 'does not count'}.`, A.arr('words', W, { range: [a, b], hl: { [i]: g(W[i]) ? 'ok' : 'bad' } }), A.vars({ count: n })); } return n; }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('LeetCode example', '5 words, 3 queries', () => run(['aba', 'bcb', 'ece', 'aa', 'e'], [[0, 2], [1, 4], [1, 1]]));
''',
)],
spec=r'''
For each query `[l, r]`, return how many of `words[l..r]` start and end with a vowel.

**Example**
```
["aba","bcb","ece","aa","e"], [[0,2],[1,4],[1,1]] → [2,3,0]
["a","e","i"], [[0,2],[0,1],[2,2]]                → [3,2,1]
```

**Constraints**
* up to `10^5` words and queries
''',
approach=r'''
**Prefix sums.** `count[i]` is the number of good words among the first `i`. The answer to `[l, r]` is `count[r + 1] - count[l]`.

* Time: **O(n + q)** — one pass over the words, O(1) per query.
* Space: **O(n)** — the prefix counts.
''',
tc="n", sc="n",
java=r'''
public class VowelStringsInRanges {

    public int[] vowelStrings(String[] words, int[][] queries) {
        int[] count = new int[words.length + 1];
        for (int i = 0; i < words.length; i++) {
            String w = words[i];
            boolean good = isVowel(w.charAt(0)) && isVowel(w.charAt(w.length() - 1));
            count[i + 1] = count[i] + (good ? 1 : 0);
        }
        int[] answer = new int[queries.length];
        for (int q = 0; q < queries.length; q++) answer[q] = count[queries[q][1] + 1] - count[queries[q][0]];
        return answer;
    }

    private boolean isVowel(char c) {
        return "aeiou".indexOf(c) >= 0;
    }
}
''',
test=r'''
class VowelStringsInRangesTest {

    private final VowelStringsInRanges solution = new VowelStringsInRanges();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 3, 0}, solution.vowelStrings(new String[]{"aba","bcb","ece","aa","e"}, new int[][]{{0, 2}, {1, 4}, {1, 1}}));
        assertArrayEquals(new int[]{3, 2, 1}, solution.vowelStrings(new String[]{"a","e","i"}, new int[][]{{0, 2}, {0, 1}, {2, 2}}));
    }
}
''',
trace=r'''
function run(W, Q) {
  const g = w => /^[aeiou]/.test(w) && /[aeiou]$/.test(w), c = [0]; A.step('Count words that start and end with a vowel.', A.arr('words', W)); W.forEach((w, i) => { c.push(c[i] + (g(w) ? 1 : 0)); A.step(`"${w}" ${g(w) ? 'counts' : 'does not count'}.`, A.arr('words', W, { hl: { [i]: g(w) ? 'ok' : 'bad' } }), A.arr('count', c, { hl: { [i + 1]: 'cur' } })); }); const r = Q.map(([a, b]) => { const x = c[b + 1] - c[a]; A.step(`Query ${a} to ${b}: ${c[b + 1]} − ${c[a]} = ${x}.`, A.arr('words', W, { range: [a, b] }), A.arr('count', c, { hl: { [b + 1]: 'ok', [a]: 'alt' } })); return x; }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('LeetCode example', '5 words, 3 queries', () => run(['aba', 'bcb', 'ece', 'aa', 'e'], [[0, 2], [1, 4], [1, 1]]));
'''),

P(num=611, slug="valid-triangle-number", title="Valid Triangle Number", diff="Medium", topic="Two Pointers", cls="ValidTriangleNumber",
idea="With the longest side fixed, two pointers find all pairs whose sum is larger.",
vname="Fix the longest side",
variants=[dict(
name="Test all triplets",
idea="Try every three sides after sorting.",
approach=r'''
**Brute force.** Three nested loops with the condition `a + b > c`.

* Time: **O(n³)** — all triplets.
* Space: **O(1)** — besides sorting.
''',
tc="n3", sc="1",
java=r'''
public class ValidTriangleNumber {

    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int total = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                for (int k = j + 1; k < nums.length; k++) if (nums[i] + nums[j] > nums[k]) total++;
        return total;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort, then test every triplet.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) for (let k = j + 1; k < a.length; k++) { const ok = a[i] + a[j] > a[k]; if (ok) t++; A.step(`${a[i]} + ${a[j]} ${ok ? '>' : '≤'} ${a[k]}.`, A.arr('nums', a, { hl: { [i]: ok ? 'ok' : 'bad', [j]: ok ? 'ok' : 'bad', [k]: 'alt' } }), A.vars({ total: t })); } A.step(`${t} triangles.`, A.text('Result', t, 'ok'));
}
A.scenario('Four sides', '[2,2,3,4]', () => run([2, 2, 3, 4]));
''',
), dict(
name="Binary search for the third side",
idea="For every two shorter sides, search how far the third side may go.",
approach=r'''
**Sorted lookup.** For `i < j`, the third side must be smaller than `nums[i] + nums[j]`. Binary search finds the first index that is too large; everything between `j` and it works.

* Time: **O(n² log n)** — a search for each pair.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class ValidTriangleNumber {

    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                int lo = j + 1, hi = nums.length;
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (nums[mid] < nums[i] + nums[j]) lo = mid + 1;
                    else hi = mid;
                }
                total += lo - j - 1;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort the sides.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length - 1; j++) { let k = j + 1; while (k < a.length && a[k] < a[i] + a[j]) k++; t += k - j - 1; A.step(`${a[i]} and ${a[j]}: the third side must be below ${a[i] + a[j]}: ${k - j - 1} choice${k - j === 2 ? '' : 's'}.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: 'cur', ...Object.fromEntries(a.map((_, q) => [q, q]).filter(([q]) => q > j).map(([q]) => [q, q < k ? 'ok' : 'bad'])) } }), A.vars({ total: t })); } A.step(`${t} triangles.`, A.text('Result', t, 'ok'));
}
A.scenario('Five sides', '[1,3,4,5,6]', () => run([1, 3, 4, 5, 6]));
''',
)],
spec=r'''
Return the number of index triplets of `nums` whose values can be the sides of a triangle.

**Example**
```
[2,2,3,4] → 3
[4,2,3,4] → 4
```

**Constraints**
* `1 <= nums.length <= 1000`, `0 <= nums[i] <= 1000`
''',
approach=r'''
**One condition is enough.** After sorting, `a <= b <= c` form a triangle exactly if `a + b > c`. For each `c`, start with the smallest `a` and the largest `b`. If their sum is larger, every `a` up to `b` works with this `b`: add `hi - lo` and lower `b`. Otherwise raise `a`.

* Time: **O(n²)** — one two-pointer pass per longest side.
* Space: **O(1)** — besides sorting.
''',
tc="n2", sc="1",
java=r'''
public class ValidTriangleNumber {

    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int total = 0;
        for (int c = nums.length - 1; c >= 2; c--) {
            for (int lo = 0, hi = c - 1; lo < hi; ) {
                if (nums[lo] + nums[hi] > nums[c]) total += hi-- - lo;
                else lo++;
            }
        }
        return total;
    }
}
''',
test=r'''
class ValidTriangleNumberTest {

    private final ValidTriangleNumber solution = new ValidTriangleNumber();

    @Test
    void examples() {
        assertEquals(3, solution.triangleNumber(new int[]{2, 2, 3, 4}));
        assertEquals(4, solution.triangleNumber(new int[]{4, 2, 3, 4}));
        assertEquals(0, solution.triangleNumber(new int[]{0, 0, 0}));
        assertEquals(0, solution.triangleNumber(new int[]{1, 2, 3}));
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort the sides.', A.arr('nums', a)); for (let c = a.length - 1; c >= 2; c--) for (let l = 0, h = c - 1; l < h;) { const ok = a[l] + a[h] > a[c]; if (ok) t += h - l; A.step(ok ? `${a[l]} + ${a[h]} > ${a[c]}: every partner from ${l} to ${h - 1} works, add ${h - l}.` : `${a[l]} + ${a[h]} ≤ ${a[c]}: a longer short side is needed.`, A.arr('nums', a, { hl: { [l]: 'cur', [h]: ok ? 'ok' : 'cur', [c]: 'alt' } }), A.vars({ total: t })); if (ok) h--; else l++; } A.step(`${t} triangles.`, A.text('Result', t, 'ok'));
}
A.scenario('Four sides', '[2,2,3,4]', () => run([2, 2, 3, 4]));
A.scenario('Five sides', '[1,3,4,5,6]', () => run([1, 3, 4, 5, 6]));
'''),

P(num=310, slug="minimum-height-trees", title="Minimum Height Trees", diff="Medium", topic="Graph BFS", cls="MinimumHeightTrees",
idea="Remove all leaves layer by layer; the last one or two nodes are the middle of the longest path.",
vname="Peel leaves to the centre",
variants=[dict(
name="Measure every root",
idea="Compute the height for each node as the root and keep the smallest.",
approach=r'''
**Brute force.** A depth-first search from every node gives its height.

* Time: **O(n²)** — one search per root.
* Space: **O(n)** — neighbour lists and recursion.
''',
tc="n2", sc="n",
java=r'''
public class MinimumHeightTrees {

    private List<List<Integer>> adj;

    public List<Integer> findMinHeightTrees(int n, int[][] edges) {
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        List<Integer> best = new ArrayList<>();
        int lowest = n;
        for (int i = 0; i < n; i++) {
            int h = height(i, -1);
            if (h < lowest) {
                lowest = h;
                best.clear();
            }
            if (h == lowest) best.add(i);
        }
        return best;
    }

    private int height(int x, int parent) {
        int h = 0;
        for (int y : adj.get(x)) if (y != parent) h = Math.max(h, 1 + height(y, x));
        return h;
    }
}
''',
trace=r'''
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), H = {}; let b = Infinity; const h = (x, p) => Math.max(0, ...E.flatMap(([a, c]) => { const y = a === x ? c : c === x ? a : p; return y !== p && y >= 0 && (a === x || c === x) ? [1 + h(y, x)] : []; })); A.step('Try every node as the root.', A.graph('tree', N, E)); for (let i = 0; i < n; i++) { H[i] = h(i, -1); b = Math.min(b, H[i]); A.step(`Root ${i}: height ${H[i]}.`, A.graph('tree', N, E, { hl: { [i]: H[i] === b ? 'ok' : 'cur' } }), A.map('height', H)); } const r = Object.keys(H).filter(i => H[i] === b); A.step(`Smallest height ${b}: ${r.join(' and ')}.`, A.text('Result', `[${r}]`, 'ok'));
}
A.scenario('Two centres', '6 nodes', () => run(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]], [[60, 40], [60, 120], [60, 200], [180, 120], [290, 120], [400, 120]]));
''',
)],
spec=r'''
A tree with `n` nodes can be rooted at any node. Return all roots that give the smallest height.

**Example**
```
n = 4, [[1,0],[1,2],[1,3]]             → [1]
n = 6, [[3,0],[3,1],[3,2],[3,4],[5,4]] → [3,4]
```

**Constraints**
* `1 <= n <= 2 * 10^4`
''',
approach=r'''
**The centre of the tree.** The best root lies in the middle of the longest path, so there are one or two. Removing all current leaves shortens this path by one at both ends. Repeat until at most two nodes remain.

* Time: **O(n)** — each node is removed once.
* Space: **O(n)** — neighbour lists and degrees.
''',
tc="n", sc="n",
java=r'''
public class MinimumHeightTrees {

    public List<Integer> findMinHeightTrees(int n, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] degree = new int[n];
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
            degree[e[0]]++;
            degree[e[1]]++;
        }
        List<Integer> leaves = new ArrayList<>();
        for (int i = 0; i < n; i++) if (degree[i] <= 1) leaves.add(i);
        for (int left = n; left > 2; ) {
            left -= leaves.size();
            List<Integer> next = new ArrayList<>();
            for (int x : leaves) for (int y : adj.get(x)) if (--degree[y] == 1) next.add(y);
            leaves = next;
        }
        return leaves;
    }
}
''',
test=r'''
class MinimumHeightTreesTest {

    private final MinimumHeightTrees solution = new MinimumHeightTrees();

    private List<Integer> solve(int n, int[][] edges) {
        List<Integer> out = new ArrayList<>(solution.findMinHeightTrees(n, edges));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of(1), solve(4, new int[][]{{1, 0}, {1, 2}, {1, 3}}));
        assertEquals(List.of(3, 4), solve(6, new int[][]{{3, 0}, {3, 1}, {3, 2}, {3, 4}, {5, 4}}));
        assertEquals(List.of(0), solve(1, new int[][]{}));
        assertEquals(List.of(0, 1), solve(2, new int[][]{{0, 1}}));
    }
}
''',
trace=r'''
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })); let L = N, e = E; A.step('Look for the middle of the tree.', A.graph('tree', L, e)); while (L.length > 2) { const lv = L.map(x => x.id).filter(i => e.filter(q => q.includes(i)).length <= 1); A.step(`Leaves ${lv.join(', ')} are never better than their neighbours: remove them.`, A.graph('tree', L, e, { hl: Object.fromEntries(lv.map(i => [i, 'bad'])) })); L = L.filter(x => !lv.includes(x.id)); e = e.filter(q => !lv.includes(q[0]) && !lv.includes(q[1])); A.step(`${L.length} node${L.length > 1 ? 's' : ''} left.`, A.graph('tree', L, e)); } A.step(`Best root${L.length > 1 ? 's' : ''}: ${L.map(x => x.id).join(' and ')}.`, A.graph('tree', N, E, { hl: Object.fromEntries(L.map(x => [x.id, 'ok'])) }), A.text('Result', `[${L.map(x => x.id)}]`, 'ok'));
}
A.scenario('Two centres', '6 nodes', () => run(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]], [[60, 40], [60, 120], [60, 200], [180, 120], [290, 120], [400, 120]]));
A.scenario('A long path', '7 nodes', () => run(7, [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5], [5, 6]], [[40, 80], [120, 80], [200, 80], [280, 80], [360, 80], [200, 160], [280, 200]]));
'''),

P(num=480, slug="sliding-window-median", title="Sliding Window Median", diff="Hard", topic="Heap", cls="SlidingWindowMedian",
idea="Keep the smaller half and the larger half of the window in two sorted sets; the median sits where they meet.",
vname="Two balanced halves",
variants=[dict(
name="Sorted window",
idea="Keep the window as a sorted array; insert and delete with binary search.",
approach=r'''
**One sorted array.** The median can be read from the middle. Moving the window deletes one value and inserts another, shifting up to `k` elements.

* Time: **O(n · k)** — shifting elements in every step.
* Space: **O(k)** — the sorted window.
''',
tc="n2", sc="n",
java=r'''
public class SlidingWindowMedian {

    public double[] medianSlidingWindow(int[] nums, int k) {
        List<Integer> window = new ArrayList<>();
        double[] medians = new double[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            if (i >= k) window.remove(Collections.binarySearch(window, nums[i - k]));
            int at = Collections.binarySearch(window, nums[i]);
            window.add(at < 0 ? -at - 1 : at, nums[i]);
            if (i >= k - 1) medians[i - k + 1] = ((double) window.get((k - 1) / 2) + window.get(k / 2)) / 2;
        }
        return medians;
    }
}
''',
trace=r'''
function run(a, k) {
  const out = [], w = []; A.step('Keep the window sorted.', A.arr('nums', a)); a.forEach((x, i) => { if (i >= k) w.splice(w.indexOf(a[i - k]), 1); let p = w.findIndex(v => v >= x); if (p < 0) p = w.length; w.splice(p, 0, x); const full = i >= k - 1; if (full) out.push((w[(k - 1) >> 1] + w[k >> 1]) / 2); A.step(`${i >= k ? `Delete ${a[i - k]}, insert` : 'Insert'} ${x} at place ${p}.${full ? ` Median ${out.at(-1)}.` : ''}`, A.arr('nums', a, { range: [Math.max(0, i - k + 1), i] }), A.arr('sorted window', w, { hl: { [p]: 'cur', ...(full ? { [(k - 1) >> 1]: 'ok', [k >> 1]: 'ok' } : {}) } }), A.arr('medians', out)); }); A.step('Every window has its median.', A.arr('Result', out));
}
A.scenario('Odd window', '[1,3,-1,-3,5,3,6,7], k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
''',
)],
spec=r'''
A window of size `k` slides over `nums` one step at a time. Return the median of each window (for even `k`, the mean of the two middle values).

**Example**
```
[1,3,-1,-3,5,3,6,7], k = 3   → [1,-1,-1,3,5,6]
[1,2,3,4,2,3,1,4,2], k = 3   → [2,3,3,3,2,3,2]
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`
''',
approach=r'''
**Removable heaps.** A normal heap cannot delete an arbitrary element quickly, but a `TreeSet` of indices ordered by value can. `low` holds the smaller half and may have one element more than `high`. After adding and removing, move one element to restore the sizes. Use `long` for the mean, to avoid overflow.

* Time: **O(n log k)** — a constant number of set operations per step.
* Space: **O(k)** — both sets.
''',
tc="nlogn", sc="n",
java=r'''
public class SlidingWindowMedian {

    public double[] medianSlidingWindow(int[] nums, int k) {
        Comparator<Integer> byValue = (a, b) -> nums[a] != nums[b] ? Integer.compare(nums[a], nums[b]) : Integer.compare(a, b);
        TreeSet<Integer> low = new TreeSet<>(byValue), high = new TreeSet<>(byValue);
        double[] medians = new double[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            if (i >= k && !low.remove(i - k)) high.remove(i - k);
            low.add(i);
            high.add(low.pollLast());
            while (low.size() < high.size()) low.add(high.pollFirst());
            if (i < k - 1) continue;
            long middle = nums[low.last()];
            medians[i - k + 1] = k % 2 == 1 ? middle : (middle + nums[high.first()]) / 2.0;
        }
        return medians;
    }
}
''',
test=r'''
class SlidingWindowMedianTest {

    private final SlidingWindowMedian solution = new SlidingWindowMedian();

    @Test
    void examples() {
        assertArrayEquals(new double[]{1, -1, -1, 3, 5, 6}, solution.medianSlidingWindow(new int[]{1, 3, -1, -3, 5, 3, 6, 7}, 3), 1e-5);
        assertArrayEquals(new double[]{2, 3, 3, 3, 2, 3, 2}, solution.medianSlidingWindow(new int[]{1, 2, 3, 4, 2, 3, 1, 4, 2}, 3), 1e-5);
        assertArrayEquals(new double[]{2147483647.0}, solution.medianSlidingWindow(new int[]{2147483647, 2147483647}, 2), 1e-5);
        assertArrayEquals(new double[]{1.5, 2.5, 3.5}, solution.medianSlidingWindow(new int[]{1, 2, 3, 4}, 2), 1e-5);
        assertArrayEquals(new double[]{5, 1, 9}, solution.medianSlidingWindow(new int[]{5, 1, 9}, 1), 1e-5);
    }
}
''',
trace=r'''
function run(a, k) {
  const out = []; let w = []; A.step(`Keep the window of ${k} in two halves.`, A.arr('nums', a)); a.forEach((x, i) => { const gone = i >= k ? a[i - k] : null; if (gone !== null) w.splice(w.indexOf(gone), 1); w.push(x); w.sort((p, q) => p - q); const h = Math.ceil(w.length / 2), lo = w.slice(0, h), hi = w.slice(h); if (i < k - 1) { A.step(`Add ${x}. The window is not full yet.`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('lower half', lo, { noIdx: true }), A.arr('upper half', hi, { noIdx: true })); return; } const m = k % 2 ? lo.at(-1) : (lo.at(-1) + hi[0]) / 2; out.push(m); A.step(`${gone === null ? '' : `Remove ${gone}. `}Add ${x}. The median is ${k % 2 ? `the largest of the lower half: ${m}` : `the mean of ${lo.at(-1)} and ${hi[0]}: ${m}`}.`, A.arr('nums', a, { range: [i - k + 1, i], hl: { [i]: 'cur' } }), A.arr('lower half', lo, { noIdx: true, hl: { [lo.length - 1]: 'ok' } }), A.arr('upper half', hi, { noIdx: true, hl: k % 2 ? {} : { 0: 'ok' } }), A.arr('medians', out)); }); A.step('Every window has its median.', A.arr('Result', out));
}
A.scenario('Odd window', '[1,3,-1,-3,5,3,6,7], k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
A.scenario('Even window', '[4,1,7,2,6], k = 4', () => run([4, 1, 7, 2, 6], 4));
'''),

P(num=214, slug="shortest-palindrome", title="Shortest Palindrome", diff="Hard", topic="String Matching", cls="ShortestPalindrome",
idea="Find the longest palindrome at the start of s; only the rest has to be mirrored in front.",
vname="KMP on s + reverse",
variants=[dict(
name="Test every prefix",
idea="Check prefixes from the longest to the shortest until one is a palindrome.",
approach=r'''
**Two pointers.** For each end, compare characters from both sides. The first palindrome found is the longest.

* Time: **O(n²)** — up to n prefixes with up to n comparisons.
* Space: **O(n)** — the result.
''',
tc="n2", sc="1",
java=r'''
public class ShortestPalindrome {

    public String shortestPalindrome(String s) {
        int end = s.length();
        while (end > 0 && !palindrome(s, end)) end--;
        return new StringBuilder(s.substring(end)).reverse() + s;
    }

    private boolean palindrome(String s, int end) {
        for (int i = 0, j = end - 1; i < j; i++, j--) if (s.charAt(i) != s.charAt(j)) return false;
        return true;
    }
}
''',
trace=r'''
function run(s) {
  A.step('Test prefixes, the longest first.', A.chars('s', s)); for (let e = s.length; e > 0; e--) { let i = 0, j = e - 1; while (i < j && s[i] === s[j]) { i++; j--; } const ok = i >= j; A.step(ok ? `"${s.slice(0, e)}" is a palindrome.` : `"${s.slice(0, e)}": '${s[i]}' and '${s[j]}' differ.`, A.chars('s', s, { range: [0, e - 1], hl: ok ? Object.fromEntries([...Array(e).keys()].map(k => [k, 'ok'])) : { [i]: 'bad', [j]: 'bad' } })); if (ok) { const r = [...s.slice(e)].reverse().join(''); A.step(`Mirror the rest, "${s.slice(e)}", in front.`, A.text('Result', r + s, 'ok')); return; } }
}
A.scenario('Only one letter fits', '"abcd"', () => run('abcd'));
A.scenario('Palindrome at the start', '"aacecaaa"', () => run('aacecaaa'));
''',
)],
spec=r'''
Add characters in front of `s` to make it a palindrome. Return the shortest possible result.

**Example**
```
"aacecaaa" → "aaacecaaa"
"abcd"     → "dcbabcd"
```

**Constraints**
* `0 <= s.length <= 5 * 10^4`
''',
approach=r'''
**Prefix that equals a reversed suffix.** A prefix of `s` is a palindrome exactly if it is also the end of `reverse(s)`. The KMP failure table of `s + "#" + reverse(s)` gives at its last position the longest prefix of `s` with this property. Put the reversed remainder in front.

* Time: **O(n)** — one failure table of length 2n + 1.
* Space: **O(n)** — the table.
''',
tc="n", sc="n",
java=r'''
public class ShortestPalindrome {

    public String shortestPalindrome(String s) {
        String reversed = new StringBuilder(s).reverse().toString(), t = s + "#" + reversed;
        int[] fail = new int[t.length()];
        for (int i = 1, k = 0; i < t.length(); i++) {
            while (k > 0 && t.charAt(i) != t.charAt(k)) k = fail[k - 1];
            if (t.charAt(i) == t.charAt(k)) k++;
            fail[i] = k;
        }
        return reversed.substring(0, s.length() - fail[t.length() - 1]) + s;
    }
}
''',
test=r'''
class ShortestPalindromeTest {

    private final ShortestPalindrome solution = new ShortestPalindrome();

    @Test
    void examples() {
        assertEquals("aaacecaaa", solution.shortestPalindrome("aacecaaa"));
        assertEquals("dcbabcd", solution.shortestPalindrome("abcd"));
        assertEquals("", solution.shortestPalindrome(""));
        assertEquals("aba", solution.shortestPalindrome("aba"));
        assertEquals("aaa", solution.shortestPalindrome("aaa"));
    }
}
''',
trace=r'''
function run(s) {
  const r = [...s].reverse().join(''), t = s + '#' + r, f = [0]; A.step('Join s, a separator, and s reversed. Compute the failure table.', A.chars('text', t)); for (let i = 1, k = 0; i < t.length; i++) { while (k && t[i] !== t[k]) k = f[k - 1]; if (t[i] === t[k]) k++; f[i] = k; A.step(`Position ${i}, '${t[i]}': ${k ? `the last ${k} character${k > 1 ? 's equal' : ' equals'} the start` : 'nothing matches the start'}.`, A.chars('text', t, { hl: { ...Object.fromEntries([...Array(k).keys()].map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('fail', f)); } const k = f.at(-1); A.step(`The first ${k} character${k > 1 ? 's' : ''} "${s.slice(0, k)}" form the longest palindrome at the start.`, A.chars('s', s, { hl: Object.fromEntries([...s].map((_, j) => [j, j < k ? 'ok' : 'bad'])) })); A.step(`Put "${r.slice(0, s.length - k)}" in front.`, A.text('Result', r.slice(0, s.length - k) + s, 'ok'));
}
A.scenario('Palindrome at the start', '"aacecaaa"', () => run('aacecaaa'));
A.scenario('Only one letter fits', '"abcd"', () => run('abcd'));
'''),

P(num=860, slug="lemonade-change", title="Lemonade Change", diff="Easy", topic="Greedy", cls="LemonadeChange",
idea="Give a ten back whenever possible, because fives are useful for every kind of change.",
vname="Keep the fives",
variants=[dict(
name="Try both kinds of change",
idea="For a twenty, test both ways to give change and see whether one of them works to the end.",
approach=r'''
**Recursion.** Without the greedy insight, branch on every twenty: a ten and a five, or three fives.

* Time: **O(2^n)** — two choices per twenty.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class LemonadeChange {

    public boolean lemonadeChange(int[] bills) {
        return serve(bills, 0, 0, 0);
    }

    private boolean serve(int[] bills, int i, int fives, int tens) {
        if (fives < 0 || tens < 0) return false;
        if (i == bills.length) return true;
        if (bills[i] == 5) return serve(bills, i + 1, fives + 1, tens);
        if (bills[i] == 10) return serve(bills, i + 1, fives - 1, tens + 1);
        return serve(bills, i + 1, fives - 1, tens - 1) || serve(bills, i + 1, fives - 3, tens);
    }
}
''',
trace=r'''
function run(a) {
  A.step('Branch at every twenty.', A.arr('bills', a)); const g = (i, f, t, say) => { const bad = f < 0 || t < 0; A.step(bad ? `${say}: not possible.` : i === a.length ? `${say}. All customers are served.` : `${say}.`, A.arr('bills', a, { hl: { ...(i ? { [i - 1]: bad ? 'bad' : 'ok' } : {}) } }), A.vars({ fives: Math.max(f, 0), tens: Math.max(t, 0) })); if (bad) return false; if (i === a.length) return true; if (a[i] === 5) return g(i + 1, f + 1, t, 'Keep a five'); if (a[i] === 10) return g(i + 1, f - 1, t + 1, 'Take a ten, return a five'); return g(i + 1, f - 3, t, 'Return three fives') || g(i + 1, f - 1, t - 1, 'Return a ten and a five'); }; const r = g(0, 0, 0, 'Empty till'); A.step(r ? 'One way works.' : 'No way works.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Only one choice works', '[5,5,5,5,10,20,10,10]', () => run([5, 5, 5, 5, 10, 20, 10, 10]));
''',
)],
spec=r'''
A lemonade costs $5. Customers pay in order with a $5, $10 or $20 bill, and you start without change. Return whether every customer can get the correct change.

**Example**
```
[5,5,5,10,20]  → true
[5,5,10,10,20] → false
```

**Constraints**
* `1 <= bills.length <= 10^5`
''',
approach=r'''
**Count fives and tens.** A ten needs a five back. A twenty needs 15 back: a ten and a five, or three fives. Prefer the ten: it can only be used for a twenty, while fives are needed for everything.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
''',
tc="n", sc="1",
java=r'''
public class LemonadeChange {

    public boolean lemonadeChange(int[] bills) {
        int fives = 0, tens = 0;
        for (int b : bills) {
            if (b == 5) fives++;
            else if (b == 10) {
                tens++;
                fives--;
            } else if (tens > 0) {
                tens--;
                fives--;
            } else fives -= 3;
            if (fives < 0) return false;
        }
        return true;
    }
}
''',
test=r'''
class LemonadeChangeTest {

    private final LemonadeChange solution = new LemonadeChange();

    @Test
    void examples() {
        assertTrue(solution.lemonadeChange(new int[]{5, 5, 5, 10, 20}));
        assertFalse(solution.lemonadeChange(new int[]{5, 5, 10, 10, 20}));
        assertFalse(solution.lemonadeChange(new int[]{10}));
        assertTrue(solution.lemonadeChange(new int[]{5, 5, 5, 20}));
    }
}
''',
trace=r'''
function run(a) {
  let f = 0, t = 0; A.step('Start with an empty till.', A.arr('bills', a), A.vars({ fives: f, tens: t })); for (let i = 0; i < a.length; i++) { let s; if (a[i] === 5) { f++; s = 'no change needed'; } else if (a[i] === 10) { t++; f--; s = 'give back a five'; } else if (t) { t--; f--; s = 'give back a ten and a five'; } else { f -= 3; s = 'no ten, so give back three fives'; } const ok = f >= 0; A.step(`$${a[i]}: ${s}${ok ? '' : ', but there are not enough fives'}.`, A.arr('bills', a, { hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ fives: ok ? f : 'missing', tens: t })); if (!ok) { A.step('This customer cannot be served.', A.text('Result', 'false', 'bad')); return; } } A.step('Everyone got the correct change.', A.text('Result', 'true', 'ok'));
}
A.scenario('Change for everyone', '[5,5,5,10,20]', () => run([5, 5, 5, 10, 20]));
A.scenario('Two tens do not help', '[5,5,10,10,20]', () => run([5, 5, 10, 10, 20]));
'''),

P(num=3136, slug="valid-word", title="Valid Word", diff="Easy", topic="Strings", cls="ValidWord",
idea="Check each character once and remember whether a vowel and a consonant were seen.",
vname="One pass with flags",
variants=[dict(
name="Regular expressions",
idea="Express every rule as a pattern.",
approach=r'''
**One pattern per rule.** The word must match `[a-zA-Z0-9]{3,}`, contain a vowel, and contain a letter that is no vowel.

* Time: **O(n)** — the patterns are matched in a few linear passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ValidWord {

    public boolean isValid(String word) {
        return word.matches("[a-zA-Z0-9]{3,}")
                && word.matches(".*[aeiouAEIOU].*")
                && word.matches(".*[a-zA-Z&&[^aeiouAEIOU]].*");
    }
}
''',
trace=r'''
function run(w) {
  const R = [['at least three letters or digits', /^[a-z0-9]{3,}$/i], ['a vowel', /[aeiou]/i], ['a consonant', /[b-df-hj-np-tv-z]/i]]; A.step('Test three patterns.', A.chars('word', w)); let ok = true; R.forEach(([n, r]) => { const m = r.exec(w); ok = ok && !!m; A.step(`${m ? 'Found' : 'Missing'}: ${n}.`, A.chars('word', w, { hl: m ? Object.fromEntries([...m[0]].map((_, k) => [m.index + k, 'ok'])) : {} }), A.text('rule', n, m ? 'ok' : 'bad')); }); A.step(ok ? 'All rules hold: valid.' : 'Not valid.', A.text('Result', ok, ok ? 'ok' : 'bad'));
}
A.scenario('Valid', '"234Adas"', () => run('234Adas'));
A.scenario('Only vowels', '"aei"', () => run('aei'));
''',
)],
spec=r'''
A word is valid if it has at least 3 characters, contains only letters and digits, and has at least one vowel and at least one consonant (upper or lower case).

**Example**
```
"234Adas" → true
"b3"      → false
"a3$e"    → false
```

**Constraints**
* `1 <= word.length <= 20`, letters, digits, `@`, `#`, `$`
''',
approach=r'''
**Flags.** Reject short words. For each character: a digit is fine, a letter sets one of the two flags, anything else makes the word invalid.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ValidWord {

    public boolean isValid(String word) {
        if (word.length() < 3) return false;
        boolean vowel = false, consonant = false;
        for (char c : word.toCharArray()) {
            if ("aeiouAEIOU".indexOf(c) >= 0) vowel = true;
            else if (Character.isLetter(c)) consonant = true;
            else if (!Character.isDigit(c)) return false;
        }
        return vowel && consonant;
    }
}
''',
test=r'''
class ValidWordTest {

    private final ValidWord solution = new ValidWord();

    @Test
    void examples() {
        assertTrue(solution.isValid("234Adas"));
        assertFalse(solution.isValid("b3"));
        assertFalse(solution.isValid("a3$e"));
        assertFalse(solution.isValid("aei"));
        assertFalse(solution.isValid("123"));
        assertTrue(solution.isValid("UuE6b"));
    }
}
''',
trace=r'''
function run(w) {
  let v = false, c = false; A.step(`"${w}" has ${w.length} characters: ${w.length < 3 ? 'too short' : 'long enough'}.`, A.chars('word', w)); if (w.length < 3) { A.step('No other rule needs to be checked.', A.chars('word', w)); A.step('At least three characters are required.', A.vars({ length: w.length })); A.step('Not valid.', A.text('Result', 'false', 'bad')); return; } for (let i = 0; i < w.length; i++) { const x = w[i]; let s = 'a digit', ok = true; if (/[aeiou]/i.test(x)) { v = true; s = 'a vowel'; } else if (/[a-z]/i.test(x)) { c = true; s = 'a consonant'; } else if (!/\d/.test(x)) { s = 'not allowed'; ok = false; } A.step(`'${x}' is ${s}.`, A.chars('word', w, { hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ vowel: v, consonant: c })); if (!ok) { A.step('Not valid.', A.text('Result', 'false', 'bad')); return; } } A.step(v && c ? 'Vowel and consonant found: valid.' : `No ${v ? 'consonant' : 'vowel'}: not valid.`, A.text('Result', v && c, v && c ? 'ok' : 'bad'));
}
A.scenario('Valid', '"234Adas"', () => run('234Adas'));
A.scenario('Forbidden character', '"a3$e"', () => run('a3$e'));
A.scenario('Too short', '"b3"', () => run('b3'));
'''),

P(num=83, slug="remove-duplicates-from-sorted-list", title="Remove Duplicates from Sorted List", diff="Easy", topic="Linked List", cls="DeduplicateSortedList",
idea="In a sorted list equal values are neighbours, so unlink the next node while it repeats the current one.",
vname="Skip equal neighbours", helpers=["ListNode"],
variants=[dict(
name="Recursion",
idea="Clean the rest of the list first, then drop the head if it repeats.",
approach=r'''
**Trust the rest.** After the recursive call, the list behind the head has no duplicates. If its first value equals the head's, the head is not needed.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class DeduplicateSortedList {

    public ListNode deleteDuplicates(ListNode head) {
        if (head == null || head.next == null) return head;
        head.next = deleteDuplicates(head.next);
        return head.val == head.next.val ? head.next : head;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Go to the end, then work backwards.', A.list('list', a)); let r = [a.at(-1)]; A.step('The last node alone has no duplicates.', A.list('cleaned rest', r, { hl: { 0: 'ok' } })); for (let i = a.length - 2; i >= 0; i--) { const d = a[i] === r[0]; if (!d) r = [a[i], ...r]; A.step(d ? `${a[i]} is already first in the rest: drop this node.` : `${a[i]} is new: put it in front.`, A.list('list', a, { hl: { [i]: d ? 'bad' : 'cur' } }), A.list('cleaned rest', r, { hl: { 0: 'ok' } })); } A.step('The head is reached.', A.list('Result', r));
}
A.scenario('Two pairs', '[1,1,2,3,3]', () => run([1, 1, 2, 3, 3]));
''',
)],
spec=r'''
Given the head of a sorted linked list, delete duplicates so that each value appears once.

**Example**
```
[1,1,2]     → [1,2]
[1,1,2,3,3] → [1,2,3]
```

**Constraints**
* up to 300 nodes
''',
approach=r'''
**One pointer.** Stay on the current node. If the next node has the same value, link past it; only otherwise move on. Not moving after a deletion handles three or more copies.

* Time: **O(n)** — every node once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DeduplicateSortedList {

    public ListNode deleteDuplicates(ListNode head) {
        for (ListNode at = head; at != null && at.next != null; ) {
            if (at.next.val == at.val) at.next = at.next.next;
            else at = at.next;
        }
        return head;
    }
}
''',
test=r'''
class DeduplicateSortedListTest {

    private final DeduplicateSortedList solution = new DeduplicateSortedList();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2}, ListNode.toArray(solution.deleteDuplicates(ListNode.of(1, 1, 2))));
        assertArrayEquals(new int[]{1, 2, 3}, ListNode.toArray(solution.deleteDuplicates(ListNode.of(1, 1, 2, 3, 3))));
        assertArrayEquals(new int[]{4}, ListNode.toArray(solution.deleteDuplicates(ListNode.of(4, 4, 4))));
        assertNull(solution.deleteDuplicates(null));
    }
}
''',
trace=r'''
function run(a) {
  const L = a.slice(); let i = 0; A.step('Start at the head.', A.list('list', L, { hl: { 0: 'cur' } })); while (i < L.length - 1) { if (L[i + 1] === L[i]) { A.step(`The next value is ${L[i]} again: link past it.`, A.list('list', L, { hl: { [i]: 'cur', [i + 1]: 'bad' } })); L.splice(i + 1, 1); } else { A.step(`${L[i + 1]} is new: move on.`, A.list('list', L, { hl: { [i]: 'sel', [i + 1]: 'cur' } })); i++; } } A.step('The end is reached.', A.list('Result', L));
}
A.scenario('Two pairs', '[1,1,2,3,3]', () => run([1, 1, 2, 3, 3]));
A.scenario('Three copies', '[1,1,1,2]', () => run([1, 1, 1, 2]));
'''),

P(num=2251, slug="number-of-flowers-in-full-bloom", title="Number of Flowers in Full Bloom", diff="Hard", topic="Binary Search", cls="FlowersInFullBloom",
idea="At time t, the open flowers are those that have started, without those that have already ended.",
vname="Started minus ended",
variants=[dict(
name="Check every flower for every person",
idea="Count the intervals that contain the arrival time.",
approach=r'''
**Brute force.** Test `start <= t <= end` for all pairs.

* Time: **O(n · p)** — all pairs.
* Space: **O(1)** — besides the answer.
''',
tc="n2", sc="1",
java=r'''
public class FlowersInFullBloom {

    public int[] fullBloomFlowers(int[][] flowers, int[] people) {
        int[] answer = new int[people.length];
        for (int j = 0; j < people.length; j++)
            for (int[] f : flowers) if (f[0] <= people[j] && people[j] <= f[1]) answer[j]++;
        return answer;
    }
}
''',
trace=r'''
function run(F, P) {
  const L = F.map(f => f.join('–')), r = []; A.step('Test every flower for each person.', A.arr('flowers', L)); P.forEach(t => { const o = F.map(f => f[0] <= t && t <= f[1]), n = o.filter(Boolean).length; r.push(n); A.step(`Time ${t}: ${n} in bloom.`, A.arr('flowers', L, { hl: Object.fromEntries(o.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.arr('answer', r)); }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('Four flowers', 'people at 2, 3, 7, 11', () => run([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]));
''',
), dict(
name="Difference map",
idea="Add 1 at every start and subtract 1 after every end; the running sum is the number of open flowers.",
approach=r'''
**Sweep line.** A `TreeMap` stores the changes. Turning them into running sums gives, for each point of change, the number of flowers from then on. `floorEntry` finds the last change before a person arrives.

* Time: **O((n + p) log n)** — map operations.
* Space: **O(n)** — up to 2n points of change.
''',
tc="nlogn", sc="n",
java=r'''
public class FlowersInFullBloom {

    public int[] fullBloomFlowers(int[][] flowers, int[] people) {
        TreeMap<Integer, Integer> open = new TreeMap<>(Map.of(0, 0));
        for (int[] f : flowers) {
            open.merge(f[0], 1, Integer::sum);
            open.merge(f[1] + 1, -1, Integer::sum);
        }
        int sum = 0;
        for (Map.Entry<Integer, Integer> e : open.entrySet()) e.setValue(sum += e.getValue());
        int[] answer = new int[people.length];
        for (int j = 0; j < people.length; j++) answer[j] = open.floorEntry(people[j]).getValue();
        return answer;
    }
}
''',
trace=r'''
function run(F, P) {
  const d = {}; A.step('Record +1 at each start and −1 one day after each end.', A.arr('flowers', F.map(f => f.join('–')))); F.forEach(([a, b], i) => { d[a] = (d[a] || 0) + 1; d[b + 1] = (d[b + 1] || 0) - 1; A.step(`Flower ${a}–${b}: +1 at ${a}, −1 at ${b + 1}.`, A.arr('flowers', F.map(f => f.join('–')), { hl: { [i]: 'cur' } }), A.map('changes', d)); }); const K = Object.keys(d).map(Number).sort((x, y) => x - y); let s = 0; const o = {}; K.forEach(k => (o[k] = s += d[k])); A.step('Running sums give the number of open flowers from each day on.', A.arr('from day', K), A.arr('open', K.map(k => o[k]))); const r = P.map(t => { const i = K.filter(k => k <= t).length - 1, x = i < 0 ? 0 : o[K[i]]; A.step(`Time ${t}: ${i < 0 ? 'before the first flower' : `last change at ${K[i]}`}: ${x} open.`, A.arr('from day', K, { hl: { [i]: 'cur' } }), A.arr('open', K.map(k => o[k]), { hl: { [i]: 'ok' } })); return x; }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('Four flowers', 'people at 2, 3, 7, 11', () => run([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]));
''',
)],
spec=r'''
Flower `i` blooms from `start` to `end`, both inclusive. Person `j` arrives at time `people[j]`. Return for every person how many flowers are in bloom.

**Example**
```
[[1,6],[3,7],[9,12],[4,13]], people = [2,3,7,11] → [1,2,2,2]
[[1,10],[3,3]], people = [3,3,2]                 → [2,2,1]
```

**Constraints**
* up to `5 * 10^4` flowers and people, times up to `10^9`
''',
approach=r'''
**Two independent counts.** Which start belongs to which end does not matter. Sort all starts and all ends. The number of starts `<= t` minus the number of ends `< t` is the answer; both come from binary search.

* Time: **O((n + p) log n)** — sorting, then two searches per person.
* Space: **O(n)** — two sorted arrays.
''',
tc="nlogn", sc="n",
java=r'''
public class FlowersInFullBloom {

    public int[] fullBloomFlowers(int[][] flowers, int[] people) {
        int n = flowers.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = flowers[i][0];
            ends[i] = flowers[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int[] answer = new int[people.length];
        for (int j = 0; j < people.length; j++) answer[j] = below(starts, people[j] + 1) - below(ends, people[j]);
        return answer;
    }

    /** How many values are smaller than x. */
    private int below(int[] sorted, int x) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (sorted[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
''',
test=r'''
class FlowersInFullBloomTest {

    private final FlowersInFullBloom solution = new FlowersInFullBloom();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2, 2, 2}, solution.fullBloomFlowers(new int[][]{{1, 6}, {3, 7}, {9, 12}, {4, 13}}, new int[]{2, 3, 7, 11}));
        assertArrayEquals(new int[]{2, 2, 1}, solution.fullBloomFlowers(new int[][]{{1, 10}, {3, 3}}, new int[]{3, 3, 2}));
        assertArrayEquals(new int[]{0, 1, 1, 0}, solution.fullBloomFlowers(new int[][]{{5, 6}}, new int[]{4, 5, 6, 7}));
    }
}
''',
trace=r'''
function run(F, P) {
  const s = F.map(f => f[0]).sort((a, b) => a - b), e = F.map(f => f[1]).sort((a, b) => a - b), r = []; A.step('Sort starts and ends separately.', A.arr('flowers', F.map(f => f.join('–'))), A.arr('starts', s), A.arr('ends', e)); P.forEach(t => { const a = s.filter(x => x <= t).length, b = e.filter(x => x < t).length; r.push(a - b); A.step(`Time ${t}: ${a} have started, ${b} have ended before: ${a - b} in bloom.`, A.arr('starts', s, { hl: Object.fromEntries([...Array(a).keys()].map(i => [i, 'ok'])) }), A.arr('ends', e, { hl: Object.fromEntries([...Array(b).keys()].map(i => [i, 'bad'])) }), A.arr('answer', r)); }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('Four flowers', 'people at 2, 3, 7, 11', () => run([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]));
A.scenario('Bloom for one day', 'people at 3, 3, 2', () => run([[1, 10], [3, 3]], [3, 3, 2]));
'''),

P(num=2812, slug="find-the-safest-path-in-a-grid", title="Find the Safest Path in a Grid", diff="Medium", topic="Shortest Path", cls="SafestPathInGrid",
idea="First find each cell's distance to a thief, then always walk on through the safest cell available.",
vname="Distance map and widest path",
variants=[dict(
name="Lower the limit step by step",
idea="Demand a safeness, search for a path, and accept the first demand that works.",
approach=r'''
**Try each limit.** With all distances known, start with the largest possible value and look for a path that uses only cells of at least this distance. If there is none, lower the limit by one.

* Time: **O(n³)** — up to 2n limits with a search of O(n²).
* Space: **O(n²)** — distances and visited marks.
''',
tc="n3", sc="n2",
java=r'''
public class SafestPathInGrid {

    private int[][] far;

    public int maximumSafenessFactor(List<List<Integer>> grid) {
        int n = grid.size();
        far = new int[n][n];
        for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) far[r][c] = grid.get(r).get(c) == 1 ? 0 : 2 * n;
        for (int r = 0; r < n; r++) // distances from above and left, then from below and right
            for (int c = 0; c < n; c++) {
                if (r > 0) far[r][c] = Math.min(far[r][c], far[r - 1][c] + 1);
                if (c > 0) far[r][c] = Math.min(far[r][c], far[r][c - 1] + 1);
            }
        for (int r = n - 1; r >= 0; r--)
            for (int c = n - 1; c >= 0; c--) {
                if (r < n - 1) far[r][c] = Math.min(far[r][c], far[r + 1][c] + 1);
                if (c < n - 1) far[r][c] = Math.min(far[r][c], far[r][c + 1] + 1);
            }
        int limit = Math.min(far[0][0], far[n - 1][n - 1]);
        while (!reaches(limit)) limit--;
        return limit;
    }

    private boolean reaches(int limit) {
        int n = far.length;
        boolean[][] seen = new boolean[n][n];
        Deque<int[]> stack = new ArrayDeque<>();
        stack.push(new int[]{0, 0});
        while (!stack.isEmpty()) {
            int[] q = stack.pop();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == n || c == n || seen[r][c] || far[r][c] < limit) continue;
            if (r == n - 1 && c == n - 1) return true;
            seen[r][c] = true;
            stack.push(new int[]{r - 1, c});
            stack.push(new int[]{r, c - 1});
            stack.push(new int[]{r + 1, c});
            stack.push(new int[]{r, c + 1});
        }
        return false;
    }
}
''',
trace=r'''
function run(g) {
  const n = g.length, T = []; g.forEach((r, i) => r.forEach((x, j) => x && T.push([i, j]))); const D = g.map((r, i) => r.map((_, j) => Math.min(...T.map(t => Math.abs(t[0] - i) + Math.abs(t[1] - j))))); A.step('Thieves are marked red.', A.grid('grid', g, { hl: Object.fromEntries(T.map(t => [t, 'bad'])) })); A.step('Compute all distances first.', A.grid('distance to a thief', D)); for (let L = Math.min(D[0][0], D[n - 1][n - 1]); ; L--) { const s = { '0,0': 'ok' }, q = [[0, 0]]; while (q.length) { const [r, c] = q.pop(); for (const [a, b] of [[r, c + 1], [r + 1, c], [r, c - 1], [r - 1, c]]) if (D[a]?.[b] >= L && !s[`${a},${b}`]) { s[`${a},${b}`] = 'ok'; q.push([a, b]); } } const ok = s[`${n - 1},${n - 1}`]; A.step(`Only cells with distance at least ${L}: the goal ${ok ? 'is reached' : 'is cut off'}.`, A.grid('distance to a thief', D, { hl: { ...Object.fromEntries(D.flatMap((r, i) => r.flatMap((x, j) => (x < L ? [[`${i},${j}`, 'bad']] : [])))), ...s } })); if (ok) { A.step(`Largest safeness: ${L}.`, A.text('Result', L, 'ok')); return; } }
}
A.scenario('A thief in the middle', '4 × 4', () => run([[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
A.scenario('A wall of thieves', '4 × 4', () => run([[0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]]));
''',
)],
spec=r'''
In an `n x n` grid, 1 marks a thief. The safeness of a path from the top-left to the bottom-right is the smallest Manhattan distance from any of its cells to any thief. Return the largest possible safeness.

**Example**
```
[[1,0,0],[0,0,0],[0,0,1]]                     → 0
[[0,0,1],[0,0,0],[0,0,0]]                     → 2
[[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]]     → 2
```

**Constraints**
* `1 <= n <= 400`, at least one thief
''',
approach=r'''
**Two searches.** A BFS from all thieves together gives the distance of every cell. Then a max-heap version of Dijkstra maximizes the smallest value on the way: take the cell with the best safeness so far, and give each neighbour the minimum of that and its own distance.

* Time: **O(n² log n)** — the BFS is O(n²), the heap adds the logarithm.
* Space: **O(n²)** — distances and heap.
''',
tc="nlogn", sc="n2",
java=r'''
public class SafestPathInGrid {

    public int maximumSafenessFactor(List<List<Integer>> grid) {
        int n = grid.size();
        int[] d = {0, 1, 0, -1, 0};
        int[][] far = new int[n][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                far[r][c] = grid.get(r).get(c) == 1 ? 0 : -1;
                if (far[r][c] == 0) queue.add(new int[]{r, c});
            }
        }
        while (!queue.isEmpty()) {
            int[] q = queue.poll();
            for (int i = 0; i < 4; i++) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || far[r][c] >= 0) continue;
                far[r][c] = far[q[0]][q[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(b[2], a[2]));
        boolean[][] seen = new boolean[n][n];
        heap.add(new int[]{0, 0, far[0][0]});
        seen[0][0] = true;
        while (true) {
            int[] q = heap.poll();
            if (q[0] == n - 1 && q[1] == n - 1) return q[2];
            for (int i = 0; i < 4; i++) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                heap.add(new int[]{r, c, Math.min(q[2], far[r][c])});
            }
        }
    }
}
''',
test=r'''
class SafestPathInGridTest {

    private final SafestPathInGrid solution = new SafestPathInGrid();

    @Test
    void examples() {
        assertEquals(0, solution.maximumSafenessFactor(List.of(List.of(1, 0, 0), List.of(0, 0, 0), List.of(0, 0, 1))));
        assertEquals(2, solution.maximumSafenessFactor(List.of(List.of(0, 0, 1), List.of(0, 0, 0), List.of(0, 0, 0))));
        assertEquals(2, solution.maximumSafenessFactor(List.of(List.of(0, 0, 0, 1), List.of(0, 0, 0, 0), List.of(0, 0, 0, 0), List.of(1, 0, 0, 0))));
        assertEquals(0, solution.maximumSafenessFactor(List.of(List.of(1))));
    }
}
''',
trace=r'''
function run(g) {
  const n = g.length, T = [], D = g.map((r, i) => r.map((x, j) => { if (x) T.push([i, j]); return 0; })); D.forEach((r, i) => r.forEach((_, j) => (D[i][j] = Math.min(...T.map(t => Math.abs(t[0] - i) + Math.abs(t[1] - j)))))); A.step('1 marks a thief.', A.grid('grid', g, { hl: Object.fromEntries(T.map(t => [t, 'bad'])) })); A.step('A search from all thieves at once gives every cell its distance.', A.grid('distance to a thief', D, { hl: Object.fromEntries(T.map(t => [t, 'bad'])) })); const S = { '0,0': 1 }, done = {}; let h = [[0, 0, D[0][0]]]; for (; ;) { h.sort((a, b) => b[2] - a[2]); const [r, c, s] = h.shift(); done[`${r},${c}`] = 'sel'; const end = r === n - 1 && c === n - 1; A.step(end ? `The goal is taken from the heap with safeness ${s}.` : `Safest open cell: (${r}, ${c}) with ${s}.`, A.grid('distance to a thief', D, { hl: { ...Object.fromEntries(h.map(q => [`${q[0]},${q[1]}`, 'alt'])), ...done, [`${r},${c}`]: end ? 'ok' : 'cur' } }), A.vars({ safeness: s })); if (end) { A.step(`Largest safeness: ${s}.`, A.text('Result', s, 'ok')); return; } for (const [a, b] of [[r, c + 1], [r + 1, c], [r, c - 1], [r - 1, c]]) if (D[a]?.[b] !== undefined && !S[`${a},${b}`]) { S[`${a},${b}`] = 1; h.push([a, b, Math.min(s, D[a][b])]); } }
}
A.scenario('Thief in a corner', '3 × 3', () => run([[0, 0, 1], [0, 0, 0], [0, 0, 0]]));
A.scenario('Between two thieves', '4 × 4', () => run([[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]));
'''),

P(num=396, slug="rotate-function", title="Rotate Function", diff="Medium", topic="Math", cls="RotateFunction",
idea="One rotation raises every factor by 1, except for the last element, whose factor falls to 0.",
vname="Update from the previous rotation",
variants=[dict(
name="Compute every rotation",
idea="Evaluate F for each rotation from the start.",
approach=r'''
**Direct definition.** For rotation `k`, the element with factor `i` is `nums[(i - k + n) % n]`.

* Time: **O(n²)** — n rotations with n terms.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class RotateFunction {

    public int maxRotateFunction(int[] nums) {
        int n = nums.length, best = Integer.MIN_VALUE;
        for (int k = 0; k < n; k++) {
            int f = 0;
            for (int i = 0; i < n; i++) f += i * nums[(i - k + n) % n];
            best = Math.max(best, f);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length; let b = -Infinity; A.step('Rotate and add up each time.', A.arr('nums', a)); for (let k = 0; k < n; k++) { const r = a.map((_, i) => a[(i - k + n) % n]), f = r.reduce((t, x, i) => t + i * x, 0); b = Math.max(b, f); A.step(`F(${k}) = ${r.map((x, i) => `${i}·${x}`).join(' + ')} = ${f}.`, A.arr(`rotation ${k}`, r), A.vars({ F: f, best: b })); } A.step(`Largest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[4,3,2,6]', () => run([4, 3, 2, 6]));
''',
)],
spec=r'''
Let `arr_k` be `nums` rotated by `k` positions clockwise, and `F(k) = 0 * arr_k[0] + 1 * arr_k[1] + ... + (n - 1) * arr_k[n - 1]`. Return the largest of `F(0), ..., F(n - 1)`.

**Example**
```
[4,3,2,6] → 26   (F = 25, 16, 23, 26)
[100]     → 0
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Difference between neighbours.** Going from `F(k - 1)` to `F(k)`, all elements get a factor one larger, which adds `sum`. The element that was last had factor `n - 1` and gets 0, so take off `n` times its value: `F(k) = F(k - 1) + sum - n * nums[n - k]`.

* Time: **O(n)** — O(1) per rotation.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RotateFunction {

    public int maxRotateFunction(int[] nums) {
        int n = nums.length, sum = 0, f = 0;
        for (int i = 0; i < n; i++) {
            sum += nums[i];
            f += i * nums[i];
        }
        int best = f;
        for (int k = 1; k < n; k++) {
            f += sum - n * nums[n - k];
            best = Math.max(best, f);
        }
        return best;
    }
}
''',
test=r'''
class RotateFunctionTest {

    private final RotateFunction solution = new RotateFunction();

    @Test
    void examples() {
        assertEquals(26, solution.maxRotateFunction(new int[]{4, 3, 2, 6}));
        assertEquals(0, solution.maxRotateFunction(new int[]{100}));
        assertEquals(-1, solution.maxRotateFunction(new int[]{-1, -2}));
        assertEquals(330, solution.maxRotateFunction(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, S = a.reduce((x, y) => x + y); let f = a.reduce((t, x, i) => t + i * x, 0), b = f; A.step(`F(0) = ${a.map((x, i) => `${i}·${x}`).join(' + ')} = ${f}. The sum of all numbers is ${S}.`, A.arr('rotation 0', a), A.vars({ F: f, best: b })); for (let k = 1; k < n; k++) { const l = a[n - k], o = f; f += S - n * l; b = Math.max(b, f); A.step(`Rotation ${k}: ${o} + ${S} − ${n} · ${l} = ${f}.`, A.arr(`rotation ${k}`, [...a.slice(n - k), ...a.slice(0, n - k)], { hl: { 0: 'cur' } }), A.vars({ F: f, best: b })); } A.step(`Largest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[4,3,2,6]', () => run([4, 3, 2, 6]));
A.scenario('With negative numbers', '[3,-1,5,0,2]', () => run([3, -1, 5, 0, 2]));
'''),

P(num=3035, slug="maximum-palindromes-after-operations", title="Maximum Palindromes After Operations", diff="Medium", topic="Greedy", cls="MaximumPalindromes",
idea="Letters can move anywhere, so only the number of equal pairs and the word lengths matter.",
vname="Spend pairs on short words",
variants=[dict(
name="Choose words with a knapsack",
idea="Find the largest number of words whose needs fit into the available pairs.",
approach=r'''
**Dynamic programming.** `most[p]` is the largest number of words that can be served with `p` pairs. Each word either costs `length / 2` pairs or is left out. The greedy order makes this table unnecessary, but it proves the same result.

* Time: **O(n · C)** — words times pairs.
* Space: **O(C)** — the table.
''',
tc="n2", sc="n",
java=r'''
public class MaximumPalindromes {

    public int maxPalindromesAfterOperations(String[] words) {
        int[] count = new int[26];
        for (String w : words) for (char c : w.toCharArray()) count[c - 'a']++;
        int pairs = 0;
        for (int c : count) pairs += c / 2;
        int[] most = new int[pairs + 1];
        for (String w : words)
            for (int p = pairs; p >= w.length() / 2; p--) most[p] = Math.max(most[p], most[p - w.length() / 2] + 1);
        return most[pairs];
    }
}
''',
trace=r'''
function run(W) {
  const c = {}; [...W.join('')].forEach(x => (c[x] = (c[x] || 0) + 1)); const P = Object.values(c).reduce((a, x) => a + (x >> 1), 0), m = new Array(P + 1).fill(0); A.step(`All words together have ${P} pairs.`, A.arr('words', W), A.map('letters', c)); W.forEach((w, i) => { const d = w.length >> 1; for (let p = P; p >= d; p--) m[p] = Math.max(m[p], m[p - d] + 1); A.step(`"${w}" costs ${d} pair${d === 1 ? '' : 's'}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.arr('most words with p pairs', m, { hl: { [P]: 'ok' } })); }); A.step(`With all ${P} pairs: ${m[P]} palindromes.`, A.text('Result', m[P], 'ok'));
}
A.scenario('All of them', '["abbb","ba","aa"]', () => run(['abbb', 'ba', 'aa']));
''',
)],
spec=r'''
You may swap any two characters, also between different `words`, any number of times. Return the largest number of words that can be palindromes at the same time.

**Example**
```
["abbb","ba","aa"] → 3
["abc","ab"]       → 2
["cd","ef","a"]    → 1
```

**Constraints**
* `1 <= words.length <= 1000`, `1 <= words[i].length <= 100`
''',
approach=r'''
**Pairs are the resource.** A palindrome of length `L` needs `L / 2` pairs of equal letters; a middle letter can be anything left over. Count the pairs in all words together and serve the shortest words first.

* Time: **O(C + n log n)** — `C` characters, then sorting the lengths.
* Space: **O(n)** — the lengths.
''',
tc="nlogn", sc="n",
java=r'''
public class MaximumPalindromes {

    public int maxPalindromesAfterOperations(String[] words) {
        int[] count = new int[26], need = new int[words.length];
        for (int i = 0; i < words.length; i++) {
            need[i] = words[i].length() / 2;
            for (char c : words[i].toCharArray()) count[c - 'a']++;
        }
        int pairs = 0, made = 0;
        for (int c : count) pairs += c / 2;
        Arrays.sort(need);
        for (int n : need) {
            pairs -= n;
            if (pairs < 0) break;
            made++;
        }
        return made;
    }
}
''',
test=r'''
class MaximumPalindromesTest {

    private final MaximumPalindromes solution = new MaximumPalindromes();

    @Test
    void examples() {
        assertEquals(3, solution.maxPalindromesAfterOperations(new String[]{"abbb","ba","aa"}));
        assertEquals(2, solution.maxPalindromesAfterOperations(new String[]{"abc","ab"}));
        assertEquals(1, solution.maxPalindromesAfterOperations(new String[]{"cd","ef","a"}));
        assertEquals(0, solution.maxPalindromesAfterOperations(new String[]{"ab"}));
    }
}
''',
trace=r'''
function run(W) {
  const c = {}; [...W.join('')].forEach(x => (c[x] = (c[x] || 0) + 1)); let p = Object.values(c).reduce((a, x) => a + (x >> 1), 0), n = 0; A.step('Pool all letters.', A.arr('words', W), A.map('letters', c)); A.step(`They form ${p} pair${p === 1 ? '' : 's'}.`, A.map('letters', c), A.vars({ pairs: p })); const L = W.slice().sort((a, b) => a.length - b.length); for (let i = 0; i < L.length; i++) { const d = L[i].length >> 1; if (d > p) { A.step(`Length ${L[i].length} needs ${d} pair${d > 1 ? 's' : ''}, but only ${p} ${p === 1 ? 'is' : 'are'} left.`, A.arr('words by length', L, { hl: { [i]: 'bad' } }), A.vars({ pairs: p, palindromes: n })); break; } p -= d; n++; A.step(`Length ${L[i].length} needs ${d} pair${d === 1 ? '' : 's'}: possible.`, A.arr('words by length', L, { hl: { [i]: 'ok' } }), A.vars({ pairs: p, palindromes: n })); } A.step(`${n} palindrome${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('All of them', '["abbb","ba","aa"]', () => run(['abbb', 'ba', 'aa']));
A.scenario('Too few pairs', '["cd","ef","a"]', () => run(['cd', 'ef', 'a']));
'''),

P(num=1190, slug="reverse-substrings-between-each-pair-of-parentheses", title="Reverse Substrings Between Each Pair of Parentheses", diff="Medium", topic="Stack", cls="ReverseParentheses",
idea="Jump from each bracket to its partner and turn around: every letter is read once, in the final order.",
vname="Walk through the brackets",
variants=[dict(
name="Reverse with a stack of positions",
idea="At each closing bracket, reverse the part of the output that began at the matching opening one.",
approach=r'''
**Simulate.** Remember the output length at every `(`. At `)`, reverse everything written since then.

* Time: **O(n²)** — deeply nested text is reversed again and again.
* Space: **O(n)** — output and stack.
''',
tc="n2", sc="n",
java=r'''
public class ReverseParentheses {

    public String reverseParentheses(String s) {
        StringBuilder out = new StringBuilder();
        Deque<Integer> starts = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(') starts.push(out.length());
            else if (c == ')') {
                int from = starts.pop();
                String part = new StringBuilder(out.substring(from)).reverse().toString();
                out.replace(from, out.length(), part);
            } else out.append(c);
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  let o = ''; const st = []; A.step('Write letters; reverse at each closing bracket.', A.chars('s', s)); [...s].forEach((c, i) => { let m; if (c === '(') { st.push(o.length); m = `Remember the output length ${o.length}.`; } else if (c === ')') { const f = st.pop(); o = o.slice(0, f) + [...o.slice(f)].reverse().join(''); m = `Reverse everything from ${f} on.`; } else { o += c; m = `Write '${c}'.`; } A.step(m, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('output', o || ' '), A.stack('starts', st)); }); A.step(`Result: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Nested', '"(u(love)i)"', () => run('(u(love)i)'));
''',
)],
spec=r'''
Reverse the text in each pair of matching brackets, from the innermost outwards, and return the result without brackets.

**Example**
```
"(abcd)"        → "dcba"
"(u(love)i)"    → "iloveu"
"(ed(et(oc))el)" → "leetcode"
```

**Constraints**
* `1 <= s.length <= 2000`, brackets are balanced
''',
approach=r'''
**Wormholes.** Reversing a bracketed part means reading it from the other end. Find the partner of every bracket with a stack. Then walk: at a bracket, jump to its partner and change direction; write every letter you pass.

* Time: **O(n)** — each position is visited a constant number of times.
* Space: **O(n)** — partners and stack.
''',
tc="n", sc="n",
java=r'''
public class ReverseParentheses {

    public String reverseParentheses(String s) {
        int n = s.length();
        int[] partner = new int[n];
        Deque<Integer> open = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '(') open.push(i);
            if (s.charAt(i) == ')') {
                partner[i] = open.pop();
                partner[partner[i]] = i;
            }
        }
        StringBuilder out = new StringBuilder();
        for (int i = 0, step = 1; i < n; i += step) {
            if (Character.isLetter(s.charAt(i))) out.append(s.charAt(i));
            else {
                i = partner[i];
                step = -step;
            }
        }
        return out.toString();
    }
}
''',
test=r'''
class ReverseParenthesesTest {

    private final ReverseParentheses solution = new ReverseParentheses();

    @Test
    void examples() {
        assertEquals("dcba", solution.reverseParentheses("(abcd)"));
        assertEquals("iloveu", solution.reverseParentheses("(u(love)i)"));
        assertEquals("leetcode", solution.reverseParentheses("(ed(et(oc))el)"));
        assertEquals("abc", solution.reverseParentheses("abc"));
        assertEquals("abfedcg", solution.reverseParentheses("ab(cdef)g"));
    }
}
''',
trace=r'''
function run(s) {
  const p = {}, st = []; [...s].forEach((c, i) => { if (c === '(') st.push(i); if (c === ')') { const o = st.pop(); p[i] = o; p[o] = i; } }); A.step('Find the partner of every bracket.', A.chars('s', s), A.map('partner', p)); let o = ''; for (let i = 0, d = 1; i < s.length; i += d) { if (p[i] === undefined) { o += s[i]; A.step(`Write '${s[i]}', going ${d > 0 ? 'right' : 'left'}.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.text('result', o)); } else { const j = i; i = p[i]; d = -d; A.step(`Bracket at ${j}: jump to ${i} and turn ${d > 0 ? 'right' : 'left'}.`, A.chars('s', s, { hl: { [j]: 'cur', [i]: 'alt' } }), A.text('result', o)); } } A.step(`Result: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Nested', '"(u(love)i)"', () => run('(u(love)i)'));
A.scenario('Text outside', '"ab(cd)e"', () => run('ab(cd)e'));
'''),

P(num=1290, slug="convert-binary-number-in-a-linked-list-to-integer", title="Convert Binary Number in a Linked List to Integer", diff="Easy", topic="Linked List", cls="BinaryListToInteger",
idea="Each new digit doubles what was read before.",
vname="Shift and add", helpers=["ListNode"],
variants=[dict(
name="Build a string and parse it",
idea="Collect the digits and let the library convert them.",
approach=r'''
**Two steps.** Append each digit to a string, then parse it in base 2.

* Time: **O(n)** — collecting and parsing.
* Space: **O(n)** — the string.
''',
tc="n", sc="n",
java=r'''
public class BinaryListToInteger {

    public int getDecimalValue(ListNode head) {
        StringBuilder bits = new StringBuilder();
        for (ListNode n = head; n != null; n = n.next) bits.append(n.val);
        return Integer.parseInt(bits.toString(), 2);
    }
}
''',
trace=r'''
function run(a) {
  let s = ''; A.step('Collect the digits.', A.list('list', a)); a.forEach((x, i) => { s += x; A.step(`Append ${x}.`, A.list('list', a, { hl: { [i]: 'cur' } }), A.text('bits', s)); }); const w = [...s].flatMap((c, i) => (c === '1' ? [2 ** (s.length - 1 - i)] : [])); A.step(`"${s}" in base 2 is ${w.join(' + ') || 0} = ${parseInt(s, 2)}.`, A.text('Result', parseInt(s, 2), 'ok'));
}
A.scenario('Twenty-two', '[1,0,1,1,0]', () => run([1, 0, 1, 1, 0]));
''',
)],
spec=r'''
A linked list of 0s and 1s is a binary number with the highest digit first. Return its decimal value.

**Example**
```
[1,0,1] → 5
[0]     → 0
```

**Constraints**
* at most 30 nodes
''',
approach=r'''
**Horner's rule.** Start with 0. For every node, shift the value left by one bit and put in the new digit.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BinaryListToInteger {

    public int getDecimalValue(ListNode head) {
        int value = 0;
        for (ListNode n = head; n != null; n = n.next) value = value << 1 | n.val;
        return value;
    }
}
''',
test=r'''
class BinaryListToIntegerTest {

    private final BinaryListToInteger solution = new BinaryListToInteger();

    @Test
    void examples() {
        assertEquals(5, solution.getDecimalValue(ListNode.of(1, 0, 1)));
        assertEquals(0, solution.getDecimalValue(ListNode.of(0)));
        assertEquals(18880, solution.getDecimalValue(ListNode.of(1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0)));
    }
}
''',
trace=r'''
function run(a) {
  let v = 0; A.step('Start with 0.', A.list('list', a), A.vars({ value: 0 })); a.forEach((x, i) => { const o = v; v = v * 2 + x; A.step(`${o} × 2 + ${x} = ${v}.`, A.list('list', a, { hl: { [i]: 'cur' } }), A.vars({ value: v, binary: v.toString(2) })); }); A.step(`Decimal value: ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Five', '[1,0,1]', () => run([1, 0, 1]));
A.scenario('Twenty-two', '[1,0,1,1,0]', () => run([1, 0, 1, 1, 0]));
'''),

P(num=1233, slug="remove-sub-folders-from-the-filesystem", title="Remove Sub-Folders from the Filesystem", diff="Medium", topic="Trie", cls="RemoveSubFolders",
idea="Build a tree of folder names and stop at the first marked folder on each path.",
vname="Trie of folder names",
variants=[dict(
name="Look up all parents",
idea="A folder stays if none of its parent paths is in the set.",
approach=r'''
**Set of paths.** Put all folders in a hash set. For each folder, cut off the last name again and again and look up the shorter path.

* Time: **O(n · L²)** — up to `L` parents, each hashed with up to `L` characters.
* Space: **O(n · L)** — the set.
''',
tc="n2", sc="n",
java=r'''
public class RemoveSubFolders {

    public List<String> removeSubfolders(String[] folder) {
        MyHashSet<String> all = new MyHashSet<>();
        for (String f : folder) all.add(f);
        List<String> out = new ArrayList<>();
        for (String f : folder) {
            boolean inside = false;
            for (int i = f.lastIndexOf('/'); i > 0 && !inside; i = f.lastIndexOf('/', i - 1)) inside = all.contains(f.substring(0, i));
            if (!inside) out.add(f);
        }
        return out;
    }
}
''',
trace=r'''
function run(F) {
  const S = new Set(F), o = []; A.step('Put all folders in a set.', A.hashTable('folders', S)); F.forEach((f, i) => { let p = f, hit = null; const t = []; while ((p = p.slice(0, p.lastIndexOf('/')))) { t.push(p); if (S.has(p)) { hit = p; break; } } if (!hit) o.push(f); A.step(`${f}: ${t.length ? `look up ${t.join(', ')}` : 'it has no parent'}. ${hit ? `${hit} is in the set: remove.` : 'Keep.'}`, A.arr('folder', F, { hl: { [i]: hit ? 'bad' : 'ok' } }), A.arr('answer', o, { noIdx: true })); }); A.step(`${o.length} folders remain.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('LeetCode example', 'five folders', () => run(['/a', '/a/b', '/c/d', '/c/d/e', '/c/f']));
''',
), dict(
name="Sort and compare with the last kept",
idea="After sorting, a parent comes directly before its sub-folders.",
approach=r'''
**Alphabetical order.** Sort the paths. A sub-folder starts with its parent plus `/`, so compare each path only with the last folder kept.

* Time: **O(n log n · L)** — sorting strings of length up to `L`.
* Space: **O(n)** — the answer and the sort buffer.
''',
tc="nlogn", sc="n",
java=r'''
public class RemoveSubFolders {

    public List<String> removeSubfolders(String[] folder) {
        String[] sorted = folder.clone();
        Arrays.sort(sorted);
        List<String> out = new ArrayList<>();
        for (String f : sorted) if (out.isEmpty() || !f.startsWith(out.getLast() + "/")) out.add(f);
        return out;
    }
}
''',
trace=r'''
function run(F) {
  A.step('Unsorted list.', A.arr('folder', F, { noIdx: true })); F = F.slice().sort(); const o = []; A.step('Sort: parents come before their sub-folders.', A.arr('folder', F, { noIdx: true })); F.forEach((f, i) => { const p = o.at(-1), s = p && f.startsWith(p + '/'); if (!s) o.push(f); A.step(s ? `${f} starts with ${p}/: a sub-folder.` : `${f} is ${p ? `not inside ${p}` : 'the first'}: keep it.`, A.arr('folder', F, { noIdx: true, hl: { [i]: s ? 'bad' : 'ok' } }), A.arr('answer', o, { noIdx: true })); }); A.step(`${o.length} folders remain.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('LeetCode example', 'five folders', () => run(['/c/d/e', '/a', '/c/f', '/a/b', '/c/d']));
''',
)],
spec=r'''
Remove every folder that lies inside another folder of the list. Return the remaining ones in any order.

**Example**
```
["/a","/a/b","/c/d","/c/d/e","/c/f"] → ["/a","/c/d","/c/f"]
["/a","/a/b/c","/a/b/d"]             → ["/a"]
["/a/b/c","/a/b/ca","/a/b/d"]        → all three
```

**Constraints**
* up to `4 * 10^4` folders of length up to 100
''',
approach=r'''
**Tree of names.** Insert all paths, one folder name per level, and mark where a listed folder ends. Then walk the tree from the root: when a marked node is reached, add it to the answer and do not go deeper.

* Time: **O(C)** — `C` characters in all paths, expected for the hash maps.
* Space: **O(C)** — the tree.
''',
tc="n", sc="n",
java=r'''
public class RemoveSubFolders {

    private static class Node {
        final MyHashMap<String, Node> children = new MyHashMap<>();
        String path;
    }

    public List<String> removeSubfolders(String[] folder) {
        Node root = new Node();
        for (String f : folder) {
            Node at = root;
            for (String name : f.substring(1).split("/")) at = at.children.computeIfAbsent(name, k -> new Node());
            at.path = f;
        }
        List<String> out = new ArrayList<>();
        collect(root, out);
        return out;
    }

    private void collect(Node node, List<String> out) {
        if (node.path != null) out.add(node.path);
        else for (Node c : node.children.values()) collect(c, out);
    }
}
''',
test=r'''
class RemoveSubFoldersTest {

    private final RemoveSubFolders solution = new RemoveSubFolders();

    private List<String> solve(String... f) {
        List<String> out = new ArrayList<>(solution.removeSubfolders(f));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("/a", "/c/d", "/c/f"), solve("/a", "/a/b", "/c/d", "/c/d/e", "/c/f"));
        assertEquals(List.of("/a"), solve("/a", "/a/b/c", "/a/b/d"));
        assertEquals(List.of("/a/b/c", "/a/b/ca", "/a/b/d"), solve("/a/b/c", "/a/b/ca", "/a/b/d"));
    }
}
''',
trace=r'''
function run(F) {
  const N = [{ id: '/', x: 230, y: 25 }], E = [], has = { '/': 1 }, mk = {}, out = []; const lay = () => { const L = {}; N.slice(1).sort((a, b) => (a.id < b.id ? -1 : 1)).forEach(n => { const d = n.id.split('/').length - 1; L[d] = (L[d] || 0) + 1; n.x = L[d] * 105; n.y = 25 + d * 65; }); }; const V = hl => A.graph('folders', N, E, { hl: { ...mk, ...hl } }); A.step('Insert the paths into a tree of names.', A.arr('folder', F)); F.forEach((f, i) => { let p = ''; for (const n of f.slice(1).split('/')) { const q = `${p}/${n}`; if (!has[q]) { has[q] = 1; N.push({ id: q, label: n }); E.push([p || '/', q]); } p = q; } lay(); mk[f] = 'alt'; A.step(`Insert ${f} and mark its end.`, A.arr('folder', F, { hl: { [i]: 'cur' } }), V({ [f]: 'cur' })); }); const walk = p => { if (mk[p]) { out.push(p); A.step(`${p} is marked: keep it and ignore everything below.`, V({ [p]: 'ok' }), A.arr('answer', out, { noIdx: true })); return; } E.filter(e => e[0] === p).forEach(e => walk(e[1])); }; walk('/'); A.step(`${out.length} folder${out.length > 1 ? 's' : ''} remain.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('LeetCode example', 'five folders', () => run(['/a', '/a/b', '/c/d', '/c/d/e', '/c/f']));
A.scenario('Similar names', '/a/b and /a/bc', () => run(['/a/b', '/a/bc', '/a/b/d']));
'''),

P(num=2466, slug="count-ways-to-build-good-strings", title="Count Ways To Build Good Strings", diff="Medium", topic="1D DP", cls="CountGoodStrings",
idea="A string of length L ends with a block of zeros or a block of ones.",
vname="DP over the length",
variants=[dict(
name="Build every string",
idea="Append both kinds of blocks recursively and count allowed lengths.",
approach=r'''
**Recursion on the length.** From a string of some length, branch into two longer ones; stop beyond `high`.

* Time: **O(2^high)** — two choices per block.
* Space: **O(high)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class CountGoodStrings {

    private int low, high, zero, one;

    public int countGoodStrings(int low, int high, int zero, int one) {
        this.low = low;
        this.high = high;
        this.zero = zero;
        this.one = one;
        return (int) (count(0) % 1_000_000_007);
    }

    private long count(int length) {
        if (length > high) return 0;
        return (length >= low ? 1 : 0) + count(length + zero) + count(length + one);
    }
}
''',
trace=r'''
function run(lo, hi, z, o) {
  let t = 0; const g = []; A.step('Append a block of zeros or of ones.', A.vars({ low: lo, high: hi })); (function f(s) { if (s.length > hi) return; if (s.length >= lo) { t++; g.push(s); } if (s) A.step(`"${s}" has length ${s.length}: ${s.length >= lo ? 'good' : 'too short'}.`, A.chars('string', s), A.arr('good strings', g, { noIdx: true })); f(s + '0'.repeat(z)); f(s + '1'.repeat(o)); })(''); A.step(`${t} good strings.`, A.text('Result', t, 'ok'));
}
A.scenario('Different block sizes', 'low 2, high 3, zero 1, one 2', () => run(2, 3, 1, 2));
''',
)],
spec=r'''
Start with an empty string and repeatedly append either `zero` characters `0` or `one` characters `1`. Return how many different strings of length between `low` and `high` can be built, modulo `10^9 + 7`.

**Example**
```
low = 3, high = 3, zero = 1, one = 1 → 8
low = 2, high = 3, zero = 1, one = 2 → 5
```

**Constraints**
* `1 <= low <= high <= 10^5`, `1 <= zero, one <= low`
''',
approach=r'''
**Look at the last block.** `ways[L] = ways[L - zero] + ways[L - one]`, with `ways[0] = 1`. Both groups differ in the last character, so nothing is counted twice. Add up `ways[L]` for all allowed lengths.

* Time: **O(high)** — one step per length.
* Space: **O(high)** — the table.
''',
tc="n", sc="n",
java=r'''
public class CountGoodStrings {

    public int countGoodStrings(int low, int high, int zero, int one) {
        int mod = 1_000_000_007, total = 0;
        int[] ways = new int[high + 1];
        ways[0] = 1;
        for (int len = 1; len <= high; len++) {
            if (len >= zero) ways[len] += ways[len - zero];
            if (len >= one) ways[len] = (ways[len] + ways[len - one]) % mod;
            if (len >= low) total = (total + ways[len]) % mod;
        }
        return total;
    }
}
''',
test=r'''
class CountGoodStringsTest {

    private final CountGoodStrings solution = new CountGoodStrings();

    @Test
    void examples() {
        assertEquals(8, solution.countGoodStrings(3, 3, 1, 1));
        assertEquals(5, solution.countGoodStrings(2, 3, 1, 2));
        assertEquals(1, solution.countGoodStrings(4, 5, 4, 3));
    }
}
''',
trace=r'''
function run(lo, hi, z, o) {
  const w = [1]; let t = 0; A.step(`Blocks of ${z} zero${z > 1 ? 's' : ''} or ${o} one${o > 1 ? 's' : ''}. The empty string is one way.`, A.arr('ways', w)); for (let L = 1; L <= hi; L++) { const a = w[L - z] || 0, b = w[L - o] || 0; w[L] = a + b; const inn = L >= lo; if (inn) t += w[L]; A.step(`Length ${L}: ${a} end with zeros, ${b} with ones: ${w[L]}${inn ? ', counted' : ', too short to count'}.`, A.arr('ways', w, { hl: { ...(L >= z ? { [L - z]: 'sel' } : {}), ...(L >= o ? { [L - o]: L - o === L - z ? 'sel' : 'alt' } : {}), [L]: inn ? 'ok' : 'cur' } }), A.vars({ total: t })); } A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Different block sizes', 'low 2, high 5, zero 1, one 2', () => run(2, 5, 1, 2));
A.scenario('Single characters', 'low 3, high 3', () => run(3, 3, 1, 1));
'''),

P(num=486, slug="predict-the-winner", title="Predict the Winner", diff="Medium", topic="Multidimensional DP", cls="PredictTheWinner",
idea="Store by how much the player to move can beat the other one on each interval.",
vname="Best score difference",
variants=[dict(
name="Play out all games",
idea="Recursively try both ends for every turn.",
approach=r'''
**Minimax.** The same lead, computed without storing results; intervals are solved many times.

* Time: **O(2^n)** — two choices per turn.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class PredictTheWinner {

    public boolean predictTheWinner(int[] nums) {
        return lead(nums, 0, nums.length - 1) >= 0;
    }

    private int lead(int[] nums, int i, int j) {
        if (i == j) return nums[i];
        return Math.max(nums[i] - lead(nums, i + 1, j), nums[j] - lead(nums, i, j - 1));
    }
}
''',
trace=r'''
function run(a) {
  let c = 0; A.step('Try both ends at every turn.', A.arr('nums', a)); const f = (i, j) => { c++; if (i === j) return a[i]; const l = a[i] - f(i + 1, j), r = a[j] - f(i, j - 1); A.step(`On ${i} to ${j}: taking ${a[i]} leads by ${l}, taking ${a[j]} by ${r}.`, A.arr('nums', a, { range: [i, j], hl: { [l >= r ? i : j]: 'ok' } }), A.vars({ calls: c })); return Math.max(l, r); }; const r = f(0, a.length - 1); A.step(`Lead ${r} after ${c} calls: ${r >= 0 ? 'player 1 does not lose' : 'player 1 loses'}.`, A.text('Result', r >= 0, r >= 0 ? 'ok' : 'bad'));
}
A.scenario('Player 1 wins', '[1,5,233,7]', () => run([1, 5, 233, 7]));
''',
)],
spec=r'''
Two players take turns taking a number from either end of `nums` and adding it to their score; both play as well as possible. Return whether player 1 wins or ties.

**Example**
```
[1,5,2]     → false
[1,5,233,7] → true
```

**Constraints**
* `1 <= nums.length <= 20`
''',
approach=r'''
**One number instead of two scores.** `lead[i][j]` is the best lead of the player to move on `nums[i..j]`. After taking `nums[i]`, the opponent has the lead `lead[i + 1][j]`, so the result is `nums[i] - lead[i + 1][j]`; the same goes for the right end. A single row is enough when `i` goes downwards.

* Time: **O(n²)** — every interval once.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class PredictTheWinner {

    public boolean predictTheWinner(int[] nums) {
        int n = nums.length;
        int[] lead = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            lead[i] = nums[i];
            for (int j = i + 1; j < n; j++) lead[j] = Math.max(nums[i] - lead[j], nums[j] - lead[j - 1]);
        }
        return lead[n - 1] >= 0;
    }
}
''',
test=r'''
class PredictTheWinnerTest {

    private final PredictTheWinner solution = new PredictTheWinner();

    @Test
    void examples() {
        assertFalse(solution.predictTheWinner(new int[]{1, 5, 2}));
        assertTrue(solution.predictTheWinner(new int[]{1, 5, 233, 7}));
        assertTrue(solution.predictTheWinner(new int[]{0}));
        assertTrue(solution.predictTheWinner(new int[]{2, 2}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, d = a.map(() => a.map(() => '')); A.step('How far ahead can the player to move get on each interval?', A.arr('nums', a), A.grid('lead for i..j', d)); for (let i = n - 1; i >= 0; i--) for (let j = i; j < n; j++) { if (i === j) { d[i][j] = a[i]; A.step(`Only ${a[i]} is left: take it.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.grid('lead for i..j', d, { hl: { [`${i},${j}`]: 'cur' } })); continue; } const l = a[i] - d[i + 1][j], r = a[j] - d[i][j - 1]; d[i][j] = Math.max(l, r); A.step(`${i} to ${j}: left gives ${a[i]} − (${d[i + 1][j]}) = ${l}, right ${a[j]} − (${d[i][j - 1]}) = ${r}. Best ${d[i][j]}.`, A.arr('nums', a, { range: [i, j], hl: { [l >= r ? i : j]: 'ok' } }), A.grid('lead for i..j', d, { hl: { [`${i},${j}`]: 'ok', [`${i + 1},${j}`]: 'sel', [`${i},${j - 1}`]: 'sel' } })); } const w = d[0][n - 1] >= 0; A.step(`Player 1 ends with a lead of ${d[0][n - 1]}: ${w ? 'wins or ties' : 'loses'}.`, A.text('Result', w, w ? 'ok' : 'bad'));
}
A.scenario('Player 1 loses', '[1,5,2]', () => run([1, 5, 2]));
A.scenario('Player 1 wins', '[1,5,233,7]', () => run([1, 5, 233, 7]));
'''),

P(num=542, slug="01-matrix", title="01 Matrix", diff="Medium", topic="Graph BFS", cls="ZeroOneMatrix",
idea="The nearest 0 is reached through a neighbour: look up and left first, then down and right.",
vname="Two sweeps",
variants=[dict(
name="Search from each cell",
idea="Run a BFS from every 1 until a 0 is found.",
approach=r'''
**One search per cell.** Simple, but cells far away from any 0 search almost the entire matrix.

* Time: **O((m · n)²)** — a BFS for each cell.
* Space: **O(m · n)** — queue and visited marks.
''',
tc="exp", sc="n2",
java=r'''
public class ZeroOneMatrix {

    public int[][] updateMatrix(int[][] mat) {
        int[][] d = new int[mat.length][mat[0].length];
        for (int r = 0; r < mat.length; r++) for (int c = 0; c < mat[0].length; c++) d[r][c] = nearest(mat, r, c);
        return d;
    }

    private int nearest(int[][] mat, int r0, int c0) {
        boolean[][] seen = new boolean[mat.length][mat[0].length];
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{r0, c0, 0});
        while (true) {
            int[] q = queue.poll();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == mat.length || c == mat[0].length || seen[r][c]) continue;
            if (mat[r][c] == 0) return q[2];
            seen[r][c] = true;
            queue.add(new int[]{r + 1, c, q[2] + 1});
            queue.add(new int[]{r - 1, c, q[2] + 1});
            queue.add(new int[]{r, c + 1, q[2] + 1});
            queue.add(new int[]{r, c - 1, q[2] + 1});
        }
    }
}
''',
trace=r'''
function run(M) {
  const d = M.map(r => r.map(x => (x ? '' : 0))); A.step('Start a search at every 1.', A.grid('mat', M)); M.forEach((r, i) => r.forEach((x, j) => { if (!x) return; const s = { [`${i},${j}`]: 'cur' }; let L = [[i, j]], k = 0; for (; ;) { const z = L.find(([a, b]) => !M[a][b]); if (z) { s[z] = 'ok'; break; } const N = []; L.forEach(([a, b]) => [[a + 1, b], [a - 1, b], [a, b + 1], [a, b - 1]].forEach(q => { if (M[q[0]]?.[q[1]] !== undefined && !s[q]) { s[q] = 'sel'; N.push(q); } })); L = N; k++; } d[i][j] = k; A.step(`From (${i}, ${j}): ${Object.keys(s).length} cells looked at, distance ${k}.`, A.grid('mat', M, { hl: s }), A.grid('distance', d)); })); A.step('Every distance is final.', A.grid('Result', d));
}
A.scenario('Zeros at the top', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]]));
''',
), dict(
name="BFS from all zeros",
idea="Start with every 0 in the queue; the distance grows by one with each ring.",
approach=r'''
**Many sources.** Put all zeros in the queue with distance 0. The first time a cell is reached is along a shortest path to its nearest 0.

* Time: **O(m · n)** — each cell enters the queue once.
* Space: **O(m · n)** — the queue.
''',
tc="n2", sc="n2",
java=r'''
public class ZeroOneMatrix {

    public int[][] updateMatrix(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        int[][] d = new int[m][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                d[r][c] = mat[r][c] == 0 ? 0 : -1;
                if (d[r][c] == 0) queue.add(new int[]{r, c});
            }
        }
        int[] step = {0, 1, 0, -1, 0};
        while (!queue.isEmpty()) {
            int[] q = queue.poll();
            for (int i = 0; i < 4; i++) {
                int r = q[0] + step[i], c = q[1] + step[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || d[r][c] >= 0) continue;
                d[r][c] = d[q[0]][q[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        return d;
    }
}
''',
trace=r'''
function run(M) {
  const d = M.map(r => r.map(x => (x ? '' : 0))); let L = []; M.forEach((r, i) => r.forEach((x, j) => x || L.push([i, j]))); A.step('All zeros start in the queue.', A.grid('distance', d, { hl: Object.fromEntries(L.map(q => [q, 'cur'])) })); for (let k = 1; L.length; k++) { const N = []; L.forEach(([a, b]) => [[a + 1, b], [a - 1, b], [a, b + 1], [a, b - 1]].forEach(q => { if (d[q[0]]?.[q[1]] === '') { d[q[0]][q[1]] = k; N.push(q); } })); A.step(N.length ? `Ring ${k}: ${N.length} cell${N.length > 1 ? 's' : ''}.` : 'Nothing new is reached.', A.grid('distance', d, { hl: Object.fromEntries(N.map(q => [q, 'ok'])) })); L = N; } A.step('Every distance is final.', A.grid('Result', d));
}
A.scenario('One zero in the corner', '3 × 4', () => run([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0]]));
''',
)],
spec=r'''
For each cell of a binary matrix, return the distance to the nearest 0 (moving in four directions).

**Example**
```
[[0,0,0],[0,1,0],[1,1,1]] → [[0,0,0],[0,1,0],[1,2,1]]
```

**Constraints**
* `1 <= m * n <= 10^4`, at least one 0
''',
approach=r'''
**Dynamic programming in two directions.** A shortest way to a 0 never needs to zigzag: some shortest path only uses one vertical and one horizontal direction. The first sweep takes the distance from the upper and left neighbours, the second from the lower and right ones.

* Time: **O(m · n)** — two passes.
* Space: **O(1)** — besides the output.
''',
tc="n2", sc="1",
java=r'''
public class ZeroOneMatrix {

    public int[][] updateMatrix(int[][] mat) {
        int m = mat.length, n = mat[0].length, far = m + n;
        int[][] d = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (mat[r][c] == 0) continue;
                d[r][c] = far;
                if (r > 0) d[r][c] = Math.min(d[r][c], d[r - 1][c] + 1);
                if (c > 0) d[r][c] = Math.min(d[r][c], d[r][c - 1] + 1);
            }
        }
        for (int r = m - 1; r >= 0; r--) {
            for (int c = n - 1; c >= 0; c--) {
                if (r < m - 1) d[r][c] = Math.min(d[r][c], d[r + 1][c] + 1);
                if (c < n - 1) d[r][c] = Math.min(d[r][c], d[r][c + 1] + 1);
            }
        }
        return d;
    }
}
''',
test=r'''
class ZeroOneMatrixTest {

    private final ZeroOneMatrix solution = new ZeroOneMatrix();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}, solution.updateMatrix(new int[][]{{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}));
        assertArrayEquals(new int[][]{{0, 0, 0}, {0, 1, 0}, {1, 2, 1}}, solution.updateMatrix(new int[][]{{0, 0, 0}, {0, 1, 0}, {1, 1, 1}}));
        assertArrayEquals(new int[][]{{4, 3, 2, 1, 0}}, solution.updateMatrix(new int[][]{{1, 1, 1, 1, 0}}));
        assertArrayEquals(new int[][]{{2, 1, 2}, {1, 0, 1}, {2, 1, 2}}, solution.updateMatrix(new int[][]{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}));
    }
}
''',
trace=r'''
function run(M) {
  const m = M.length, n = M[0].length, d = M.map(r => r.map(x => (x ? '∞' : 0))), v = x => (x === '∞' || x === undefined ? 1e9 : x); A.step('Cells with 0 have distance 0.', A.grid('mat', M), A.grid('distance', d)); for (let r = 0; r < m; r++) { const hl = {}; for (let c = 0; c < n; c++) { const b = Math.min(v(d[r - 1]?.[c]), v(d[r][c - 1])) + 1; if (b < v(d[r][c])) { d[r][c] = b; hl[`${r},${c}`] = 'cur'; } } A.step(`Downwards, row ${r}: use the upper and left neighbours.`, A.grid('distance', d, { hl })); } for (let r = m - 1; r >= 0; r--) { const hl = {}; for (let c = n - 1; c >= 0; c--) { const b = Math.min(v(d[r + 1]?.[c]), v(d[r][c + 1])) + 1; if (b < v(d[r][c])) { d[r][c] = b; hl[`${r},${c}`] = 'ok'; } } A.step(`Upwards, row ${r}: use the lower and right neighbours.`, A.grid('distance', d, { hl })); } A.step('Every distance is final.', A.grid('Result', d));
}
A.scenario('Zeros at the top', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]]));
A.scenario('One zero in the corner', '3 × 4', () => run([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0]]));
'''),
]
