PROBLEMS = [
P(num=1689, slug="partitioning-into-minimum-number-of-deci-binary-numbers", title="Partitioning Into Minimum Number Of Deci-Binary Numbers", diff="Medium", topic="Greedy", cls="DeciBinaryPartition",
idea="Each deci-binary number adds at most 1 to every place, so the largest digit decides.",
vname="Largest digit",
variants=[dict(
name="Subtract the numbers really",
idea="Take away one deci-binary number after the other until 0 is left.",
approach=r'''
**Simulation.** In each round, subtract 1 from every digit that is not 0. This is the largest deci-binary number that fits below the rest.

* Time: **O(n)** — at most nine rounds over all digits.
* Space: **O(n)** — the digits.
''',
tc="n", sc="n",
java=r'''
public class DeciBinaryPartition {

    public int minPartitions(String n) {
        char[] digits = n.toCharArray();
        int count = 0;
        while (true) {
            boolean changed = false;
            for (int i = 0; i < digits.length; i++) {
                if (digits[i] == '0') continue;
                digits[i]--;
                changed = true;
            }
            if (!changed) return count;
            count++;
        }
    }
}
''',
trace=r'''
function run(s) {
  let d = [...s].map(Number), c = 0; A.step('Subtract 1 wherever it is possible.', A.arr('rest', d, { noIdx: true })); while (d.some(x => x)) { const p = d.map(x => (x ? 1 : 0)); d = d.map(x => Math.max(0, x - 1)); c++; A.step(`Subtract ${+p.join('')}.`, A.arr('number', p, { noIdx: true, hl: Object.fromEntries(p.map((x, i) => [i, x ? 'ok' : ''])) }), A.arr('rest', d, { noIdx: true }), A.vars({ count: c })); } A.step('Nothing is left.', A.arr('rest', d, { noIdx: true })); A.step(`${c} numbers.`, A.text('Result', c, 'ok'));
}
A.scenario('Two digits', '"32"', () => run('32'));
A.scenario('Five digits', '"42531"', () => run('42531'));
''',
)],
spec=r'''
A deci-binary number has only the digits 0 and 1 and no leading zeros. Return the smallest count of such numbers with the sum `n` (given as text).

**Example**
```
"32"    → 3   (10 + 11 + 11)
"82734" → 8
```

**Constraints**
* up to `10^5` digits
''',
approach=r'''
**Lower limit that is reached.** A digit `d` needs at least `d` numbers with a 1 in this place. With as many numbers as the largest digit, all places can be filled independently: number `i` has a 1 wherever the digit is at least `i`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DeciBinaryPartition {

    public int minPartitions(String n) {
        int largest = 0;
        for (char c : n.toCharArray()) largest = Math.max(largest, c - '0');
        return largest;
    }
}
''',
test=r'''
class DeciBinaryPartitionTest {

    private final DeciBinaryPartition solution = new DeciBinaryPartition();

    @Test
    void examples() {
        assertEquals(3, solution.minPartitions("32"));
        assertEquals(8, solution.minPartitions("82734"));
        assertEquals(9, solution.minPartitions("27346209830709182346"));
    }
}
''',
trace=r'''
function run(s) {
  let m = 0; A.step('Search the largest digit.', A.chars('n', s)); [...s].forEach((c, i) => { const b = +c > m; m = Math.max(m, +c); A.step(`${c}: ${b ? 'a new maximum' : 'not larger'}.`, A.chars('n', s, { hl: { [i]: b ? 'ok' : 'cur' } }), A.vars({ largest: m })); }); const G = [...Array(m).keys()].map(i => [...s].map(c => (+c > i ? 1 : 0))); A.step(`These ${m} numbers have the sum ${s}.`, A.grid('deci-binary numbers', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, 'ok']] : [])))) })); A.step(`${m} numbers.`, A.text('Result', m, 'ok'));
}
A.scenario('Two digits', '"32"', () => run('32'));
A.scenario('Five digits', '"42531"', () => run('42531'));
'''),

P(num=3318, slug="find-x-sum-of-all-k-long-subarrays-i", title="Find X-Sum of All K-Long Subarrays I", diff="Easy", topic="Sliding Window", cls="WindowXSum",
idea="One set holds the x most important values with their sum, the other one holds the rest.",
vname="Two sorted sets",
variants=[dict(
name="Count every window",
idea="Count and sort the values of each window from the beginning.",
approach=r'''
**Direct simulation.** Values are at most 50, so an array counts them. Then take the most important value `x` times.

* Time: **O(n · (k + 50 · x))** — each window is counted, and the maximum is searched `x` times.
* Space: **O(1)** — 51 counters per window.
''',
tc="n2", sc="1",
java=r'''
public class WindowXSum {

    public int[] findXSum(int[] nums, int k, int x) {
        int[] out = new int[nums.length - k + 1];
        for (int start = 0; start < out.length; start++) {
            int[] count = new int[51];
            for (int i = start; i < start + k; i++) count[nums[i]]++;
            for (int taken = 0; taken < x; taken++) {
                int best = 0;
                for (int v = 1; v <= 50; v++) if (count[v] >= count[best]) best = v;
                out[start] += count[best] * best;
                count[best] = 0;
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(a, k, x) {
  const R = []; A.step(`Windows of length ${k}, the ${x} most important value${x > 1 ? 's' : ''} count.`, A.arr('nums', a)); for (let s = 0; s + k <= a.length; s++) { const C = {}; a.slice(s, s + k).forEach(v => (C[v] = (C[v] || 0) + 1)); A.step(`Count the window from ${s}.`, A.arr('nums', a, { range: [s, s + k - 1] }), A.map('count', C)); const P = Object.entries(C).map(([v, c]) => [c, +v]).sort((p, q) => q[0] - p[0] || q[1] - p[1]).slice(0, x), t = P.reduce((p, [c, v]) => p + c * v, 0); R.push(t); A.step(`Take ${P.map(([c, v]) => `${c} × ${v}`).join(' + ')} = ${t}.`, A.arr('nums', a, { range: [s, s + k - 1], hl: Object.fromEntries(a.flatMap((v, i) => (i >= s && i < s + k && P.some(p => p[1] === v) ? [[i, 'ok']] : []))) }), A.arr('answers', R)); } A.step('All windows.', A.arr('Result', R));
}
A.scenario('Two values count', 'k = 6, x = 2', () => run([1, 1, 2, 2, 3, 4, 2, 3], 6, 2));
''',
)],
spec=r'''
For the x-sum of an array, keep only all occurrences of its `x` most frequent values (for equal counts, the larger value is more important) and add them up. Return the x-sum of every subarray of length `k`.

**Example**
```
[1,1,2,2,3,4,2,3], k = 6, x = 2 → [6,10,12]
[3,8,7,8,7,5], k = 2, x = 2     → [11,15,15,15,12]
```

**Constraints**
* `1 <= n <= 50`, values up to `50`, `1 <= x <= k <= n`
''',
approach=r'''
**Update instead of recounting.** When the window moves, only the counts of two values change. Remove the pair (count, value) from its set, put it back with the new count, and repair the border: the top set has at most `x` pairs, and none in the other set is more important. The sum of the top set is kept up to date. This also works for the large version of the problem.

* Time: **O(n log k)** — a constant number of set operations per step.
* Space: **O(k)** — the pairs of one window.
''',
tc="nlogn", sc="n",
java=r'''
public class WindowXSum {

    private static final Comparator<int[]> ORDER = (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]);
    private TreeSet<int[]> top, rest; // {count, value}
    private int sum, x;

    public int[] findXSum(int[] nums, int k, int x) {
        this.x = x;
        top = new TreeSet<>(ORDER);
        rest = new TreeSet<>(ORDER);
        sum = 0;
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int[] out = new int[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            change(count, nums[i], 1);
            if (i >= k) change(count, nums[i - k], -1);
            if (i >= k - 1) out[i - k + 1] = sum;
        }
        return out;
    }

    private void change(MyHashMap<Integer, Integer> count, int value, int by) {
        int old = count.getOrDefault(value, 0);
        int[] pair = {old, value};
        if (top.remove(pair)) sum -= old * value;
        else rest.remove(pair);
        count.put(value, old + by);
        if (old + by > 0) rest.add(new int[]{old + by, value});
        if (top.size() < x && !rest.isEmpty()) raise();
        if (!rest.isEmpty() && ORDER.compare(rest.last(), top.first()) > 0) {
            int[] weakest = top.pollFirst();
            sum -= weakest[0] * weakest[1];
            raise();
            rest.add(weakest);
        }
    }

    private void raise() {
        int[] best = rest.pollLast();
        sum += best[0] * best[1];
        top.add(best);
    }
}
''',
test=r'''
class WindowXSumTest {

    private final WindowXSum solution = new WindowXSum();

    @Test
    void examples() {
        assertArrayEquals(new int[]{6, 10, 12}, solution.findXSum(new int[]{1, 1, 2, 2, 3, 4, 2, 3}, 6, 2));
        assertArrayEquals(new int[]{11, 15, 15, 15, 12}, solution.findXSum(new int[]{3, 8, 7, 8, 7, 5}, 2, 2));
        assertArrayEquals(new int[]{5}, solution.findXSum(new int[]{5}, 1, 1));
        assertArrayEquals(new int[]{4, 3, 5}, solution.findXSum(new int[]{2, 2, 1, 3, 5}, 3, 1));
    }
}
''',
trace=r'''
function run(a, k, x) {
  const C = {}, R = []; const V = () => { const P = Object.entries(C).filter(e => e[1]).map(([v, c]) => [c, +v]).sort((p, q) => q[0] - p[0] || q[1] - p[1]); return [P.slice(0, x), P.slice(x)]; }, F = P => P.map(([c, v]) => `${c} × ${v}`); A.step(`Windows of length ${k}, the ${x} most important value${x > 1 ? 's' : ''} count.`, A.arr('nums', a)); a.forEach((v, i) => { C[v] = (C[v] || 0) + 1; if (i >= k) C[a[i - k]]--; const [t, r] = V(), s = t.reduce((p, [c, w]) => p + c * w, 0), f = i >= k - 1; if (f) R.push(s); A.step(`${v} enters${i >= k ? `, ${a[i - k]} leaves` : ''}. ${f ? `x-sum ${s}` : 'The window is not full yet'}.`, A.arr('nums', a, { range: [Math.max(0, i - k + 1), i], hl: { [i]: 'ok', [i >= k ? i - k : -1]: 'bad' } }), A.arr('top set', F(t), { noIdx: true, hl: Object.fromEntries(t.map((_, j) => [j, 'ok'])) }), A.arr('other set', F(r), { noIdx: true }), A.vars({ sum: s })); }); A.step('All windows.', A.arr('Result', R));
}
A.scenario('Two values count', 'k = 6, x = 2', () => run([1, 1, 2, 2, 3, 4, 2, 3], 6, 2));
A.scenario('Only one value counts', 'k = 3, x = 1', () => run([2, 2, 1, 3, 5], 3, 1));
'''),

P(num=1979, slug="find-greatest-common-divisor-of-array", title="Find Greatest Common Divisor of Array", diff="Easy", topic="Number Theory", cls="GcdOfArray",
idea="Find the smallest and the largest number, then compute their greatest common divisor.",
vname="Euclid with minimum and maximum",
variants=[dict(
name="Count down",
idea="Test all possible divisors from the smallest number down.",
approach=r'''
**Brute force.** A common divisor cannot be larger than the smaller number. 1 always fits.

* Time: **O(n + V)** — up to `V` divisors, the smallest number.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class GcdOfArray {

    public int findGCD(int[] nums) {
        int min = Arrays.stream(nums).min().getAsInt();
        int max = Arrays.stream(nums).max().getAsInt();
        int divisor = min;
        while (min % divisor != 0 || max % divisor != 0) divisor--;
        return divisor;
    }
}
''',
trace=r'''
function run(a) {
  const m = Math.min(...a), M = Math.max(...a); A.step(`Smallest ${m}, largest ${M}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'ok', [a.indexOf(M)]: 'alt' } })); for (let d = m; d; d--) { const o = m % d === 0 && M % d === 0; A.step(`${d}: ${m} mod ${d} = ${m % d}, ${M} mod ${d} = ${M % d}.`, A.vars({ divisor: d, 'divides both': o })); if (o) { A.step('This is the largest common divisor.', A.vars({ gcd: d })); A.step(`${d}.`, A.text('Result', d, 'ok')); return; } } }
A.scenario('Common divisor', '[9,12,15]', () => run([9, 12, 15]));
A.scenario('No common divisor', '[7,5,6,8,3]', () => run([7, 5, 6, 8, 3]));
''',
)],
spec=r'''
Return the greatest common divisor of the smallest and the largest number of the array.

**Example**
```
[2,5,6,9,10] → 2
[7,5,6,8,3]  → 1
[3,3]        → 3
```

**Constraints**
* up to `1000` numbers up to `1000`
''',
approach=r'''
**Euclid's algorithm.** `gcd(a, b) = gcd(b, a mod b)`, until the second number is 0. All other numbers of the array do not matter.

* Time: **O(n + log V)** — one pass, then a few divisions.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class GcdOfArray {

    public int findGCD(int[] nums) {
        int min = nums[0], max = nums[0];
        for (int x : nums) {
            min = Math.min(min, x);
            max = Math.max(max, x);
        }
        while (min > 0) {
            int rest = max % min;
            max = min;
            min = rest;
        }
        return max;
    }
}
''',
test=r'''
class GcdOfArrayTest {

    private final GcdOfArray solution = new GcdOfArray();

    @Test
    void examples() {
        assertEquals(2, solution.findGCD(new int[]{2, 5, 6, 9, 10}));
        assertEquals(1, solution.findGCD(new int[]{7, 5, 6, 8, 3}));
        assertEquals(3, solution.findGCD(new int[]{3, 3}));
    }
}
''',
trace=r'''
function run(a) {
  let m = Math.min(...a), M = Math.max(...a); A.step('Only the smallest and the largest number matter.', A.arr('nums', a)); A.step(`Smallest ${m}, largest ${M}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'ok', [a.indexOf(M)]: 'alt' } })); while (m) { const r = M % m; A.step(`${M} mod ${m} = ${r}.`, A.vars({ a: M, b: m, remainder: r })); M = m; m = r; } A.step(`The remainder is 0, so ${M} divides both.`, A.vars({ gcd: M })); A.step(`${M}.`, A.text('Result', M, 'ok'));
}
A.scenario('Common divisor', '[18,24,30,42]', () => run([18, 24, 30, 42]));
A.scenario('No common divisor', '[7,5,6,8,3]', () => run([7, 5, 6, 8, 3]));
'''),

P(num=916, slug="word-subsets", title="Word Subsets", diff="Medium", topic="Counting", cls="UniversalWords",
idea="Being a superset of every word is the same as being a superset of the letterwise maximum.",
vname="Combine all requirements",
variants=[dict(
name="Test every pair",
idea="Compare each word with each requirement separately.",
approach=r'''
**Brute force.** The counters of `a` are computed once, those of `b` for each pair.

* Time: **O(n · m · 26)** — all pairs of words.
* Space: **O(1)** — 26 counters each.
''',
tc="n2", sc="1",
java=r'''
public class UniversalWords {

    public List<String> wordSubsets(String[] words1, String[] words2) {
        List<String> out = new ArrayList<>();
        for (String a : words1) {
            boolean universal = true;
            for (int i = 0; i < words2.length && universal; i++) universal = isSubset(words2[i], a);
            if (universal) out.add(a);
        }
        return out;
    }

    private boolean isSubset(String b, String a) {
        int[] count = new int[26];
        for (char c : a.toCharArray()) count[c - 'a']++;
        for (char c : b.toCharArray()) if (--count[c - 'a'] < 0) return false;
        return true;
    }
}
''',
trace=r'''
function run(P, Q) {
  const R = [], S = (b, a) => { const m = {}; [...a].forEach(c => (m[c] = (m[c] || 0) + 1)); return [...b].every(c => m[c]-- > 0); }; A.step('Test each word against every requirement.', A.arr('words1', P), A.arr('words2', Q)); P.forEach((a, i) => { let u = true; for (let j = 0; j < Q.length && u; j++) { u = S(Q[j], a); A.step(`Is ${Q[j]} a subset of ${a}? ${u ? 'Yes' : 'No'}.`, A.arr('words1', P, { hl: { [i]: 'cur' } }), A.arr('words2', Q, { hl: { [j]: u ? 'ok' : 'bad' } }), A.arr('universal', R, { noIdx: true })); } if (u) R.push(a); }); A.step(`${R.length} universal word${R.length === 1 ? '' : 's'}.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('A letter is needed twice', 'words2 = [c, cc, b]', () => run(['acaac', 'cccbb', 'aacbb', 'caacc', 'bcbbb'], ['c', 'cc', 'b']));
''',
)],
spec=r'''
`b` is a subset of `a` if every letter occurs in `a` at least as often as in `b`. Return all words of `words1` for which every word of `words2` is a subset.

**Example**
```
["amazon","apple","facebook","google","leetcode"], ["e","o"]   → ["facebook","google","leetcode"]
["amazon","apple","facebook","google","leetcode"], ["lc","eo"] → ["leetcode"]
```

**Constraints**
* up to `10^4` words with up to `10` letters each
''',
approach=r'''
**Maximum per letter.** If one word needs two `c` and another one needs one `c`, then two are enough for both. So compute the largest demand for each letter over all words in `words2`, and compare each word of `words1` only with it.

* Time: **O(L)** — total length of all words, plus 26 comparisons per word.
* Space: **O(1)** — 26 counters.
''',
tc="n", sc="1",
java=r'''
public class UniversalWords {

    public List<String> wordSubsets(String[] words1, String[] words2) {
        int[] needed = new int[26];
        for (String b : words2) {
            int[] count = count(b);
            for (int c = 0; c < 26; c++) needed[c] = Math.max(needed[c], count[c]);
        }
        List<String> out = new ArrayList<>();
        for (String a : words1) if (covers(count(a), needed)) out.add(a);
        return out;
    }

    private int[] count(String word) {
        int[] count = new int[26];
        for (char c : word.toCharArray()) count[c - 'a']++;
        return count;
    }

    private boolean covers(int[] count, int[] needed) {
        for (int c = 0; c < 26; c++) if (count[c] < needed[c]) return false;
        return true;
    }
}
''',
test=r'''
class UniversalWordsTest {

    private final UniversalWords solution = new UniversalWords();

    @Test
    void examples() {
        assertEquals(List.of("facebook", "google", "leetcode"), solution.wordSubsets(new String[]{"amazon","apple","facebook","google","leetcode"}, new String[]{"e","o"}));
        assertEquals(List.of("leetcode"), solution.wordSubsets(new String[]{"amazon","apple","facebook","google","leetcode"}, new String[]{"lc","eo"}));
        assertEquals(List.of("cccbb"), solution.wordSubsets(new String[]{"acaac","cccbb","aacbb","caacc","bcbbb"}, new String[]{"c","cc","b"}));
    }
}
''',
trace=r'''
function run(P, Q) {
  const C = w => { const m = {}; [...w].forEach(c => (m[c] = (m[c] || 0) + 1)); return m; }, N = {}, R = []; A.step('First combine all demands.', A.arr('words2', Q)); Q.forEach((w, i) => { Object.entries(C(w)).forEach(([c, n]) => (N[c] = Math.max(N[c] || 0, n))); A.step(`${w}: raise the demand where necessary.`, A.arr('words2', Q, { hl: { [i]: 'cur' } }), A.map('needed', N)); }); P.forEach((w, i) => { const m = C(w), b = Object.keys(N).find(c => (m[c] || 0) < N[c]); if (!b) R.push(w); A.step(b ? `${w} has ${m[b] || 0} × ${b}, but needs ${N[b]}.` : `${w} covers everything.`, A.arr('words1', P, { hl: { [i]: b ? 'bad' : 'ok' } }), A.map('needed', N, { hl: b }), A.arr('universal', R, { noIdx: true })); }); A.step(`${R.length} universal word${R.length === 1 ? '' : 's'}.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('Two letters needed', 'words2 = [e, o]', () => run(['amazon', 'apple', 'facebook', 'google', 'leetcode'], ['e', 'o']));
A.scenario('A letter is needed twice', 'words2 = [c, cc, b]', () => run(['acaac', 'cccbb', 'aacbb', 'caacc', 'bcbbb'], ['c', 'cc', 'b']));
'''),

P(num=3474, slug="lexicographically-smallest-generated-string", title="Lexicographically Smallest Generated String", diff="Hard", topic="Greedy", cls="GeneratedString",
idea="Write all forced letters, fill the rest with a, and change one letter where a forbidden match remains.",
vname="Fill, then repair",
variants=[dict(
name="Letter by letter with going back",
idea="Try a first at each place and check every part as soon as it is complete.",
approach=r'''
**Backtracking.** Letters after `b` are only necessary where `str2` is forced. So at each place, try `a`, `b` and the forced letter, in order. When a part of length `m` is complete, it must fit to its `T` or `F`. The first complete word is the smallest one.

* Time: **O(3^(n+m))** — in the worst case.
* Space: **O(n + m)** — the word and the recursion.
''',
tc="exp", sc="n",
java=r'''
public class GeneratedString {

    public String generateString(String str1, String str2) {
        StringBuilder word = new StringBuilder();
        return extend(word, str1, str2) ? word.toString() : "";
    }

    private boolean extend(StringBuilder word, String str1, String str2) {
        int place = word.length(), m = str2.length();
        if (place >= m) {
            int i = place - m;
            if (word.substring(i).equals(str2) != (str1.charAt(i) == 'T')) return false;
        }
        if (place == str1.length() + m - 1) return true;
        TreeSet<Character> letters = new TreeSet<>(List.of('a', 'b'));
        for (int i = Math.max(0, place - m + 1); i <= Math.min(place, str1.length() - 1); i++)
            if (str1.charAt(i) == 'T') letters.add(str2.charAt(place - i));
        for (char c : letters) {
            word.append(c);
            if (extend(word, str1, str2)) return true;
            word.setLength(place);
        }
        return false;
    }
}
''',
trace=r'''
function run(p, q) {
  const n = p.length, m = q.length; let W = ''; A.step('Try the smallest letter first at each place.', A.chars('str1', p), A.chars('str2', q)); const f = () => { const l = W.length; if (l >= m) { const i = l - m, o = (W.slice(i) === q) === (p[i] === 'T'); A.step(`Part from ${i}: ${W.slice(i)} ${W.slice(i) === q ? 'equals' : 'differs from'} ${q}, and str1 says ${p[i]}: ${o ? 'fine' : 'go back'}.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, l - 1], hl: { [l - 1]: o ? 'ok' : 'bad' } })); if (!o) return false; } if (l === n + m - 1) return true; const L = new Set(['a', 'b']); for (let i = Math.max(0, l - m + 1); i <= Math.min(l, n - 1); i++) if (p[i] === 'T') L.add(q[l - i]); for (const c of [...L].sort()) { W += c; if (f()) return true; W = W.slice(0, l); } return false; }; const r = f(); A.step(r ? `${W}.` : 'No word can be generated.', A.text('Result', r ? W : '""', r ? 'ok' : 'bad'));
}
A.scenario('All places are forced', '"TFTF" and "ab"', () => run('TFTF', 'ab'));
A.scenario('Free places need a repair', '"TFFF" and "aa"', () => run('TFFF', 'aa'));
''',
)],
spec=r'''
`str1` has length `n`, `str2` length `m`. A word of length `n + m - 1` is generated if, for every index `i`: with `str1[i] = 'T'`, the part of length `m` from `i` equals `str2`; with `'F'`, it does not. Return the lexicographically smallest generated word, or `""`.

**Example**
```
"TFTF", "ab"  → "ababa"
"TFTF", "abc" → ""
"F", "d"      → "a"
```

**Constraints**
* `1 <= n <= 10^4`, `1 <= m <= 500`
''',
approach=r'''
**Three steps.** First write `str2` at every `T`; a contradiction means no solution. All other places are free and get `a`. Then test every `F` from left to right: if its part equals `str2`, one free letter must become `b`. The last free place in the part changes the word the least. If there is no free place, there is no solution.

* Time: **O(n · m)** — each part is compared once.
* Space: **O(n + m)** — the word and the marks.
''',
tc="n2", sc="n",
java=r'''
public class GeneratedString {

    public String generateString(String str1, String str2) {
        int n = str1.length(), m = str2.length();
        char[] word = new char[n + m - 1];
        for (int i = 0; i < n; i++) {
            if (str1.charAt(i) == 'F') continue;
            for (int j = 0; j < m; j++) {
                if (word[i + j] != 0 && word[i + j] != str2.charAt(j)) return "";
                word[i + j] = str2.charAt(j);
            }
        }
        boolean[] free = new boolean[word.length];
        for (int i = 0; i < word.length; i++) {
            free[i] = word[i] == 0;
            if (free[i]) word[i] = 'a';
        }
        for (int i = 0; i < n; i++) {
            if (str1.charAt(i) == 'T' || !new String(word, i, m).equals(str2)) continue;
            int j = i + m - 1;
            while (j >= i && !free[j]) j--;
            if (j < i) return "";
            word[j] = 'b';
            free[j] = false;
        }
        return new String(word);
    }
}
''',
test=r'''
class GeneratedStringTest {

    private final GeneratedString solution = new GeneratedString();

    @Test
    void examples() {
        assertEquals("ababa", solution.generateString("TFTF", "ab"));
        assertEquals("", solution.generateString("TFTF", "abc"));
        assertEquals("a", solution.generateString("F", "d"));
        assertEquals("bb", solution.generateString("FF", "a"));
        assertEquals("baaba", solution.generateString("FTFF", "aa"));
    }
}
''',
trace=r'''
function run(p, q) {
  const n = p.length, m = q.length, W = new Array(n + m - 1).fill(''), H = {}; A.step('Write the second string at every T.', A.chars('str1', p), A.chars('str2', q), A.chars('word', W)); for (let i = 0; i < n; i++) { if (p[i] === 'F') continue; let c = -1; for (let j = 0; j < m; j++) { if (W[i + j] && W[i + j] !== q[j]) { c = i + j; break; } W[i + j] = q[j]; H[i + j] = 'sel'; } A.step(c < 0 ? `T at ${i}: write ${q}.` : `T at ${i}: place ${c} already holds ${W[c]}. Contradiction.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, i + m - 1], hl: { ...H, [c]: 'bad' } })); if (c >= 0) { A.step('No word can be generated.', A.text('Result', '""', 'bad')); return; } } const F = W.map(x => !x); W.forEach((x, i) => { if (!x) { W[i] = 'a'; H[i] = 'alt'; } }); A.step('Free places get an a.', A.chars('word', W, { hl: H })); for (let i = 0; i < n; i++) { if (p[i] === 'T') continue; const e = W.slice(i, i + m).join('') === q; if (!e) { A.step(`F at ${i}: ${W.slice(i, i + m).join('')} is different from ${q}.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, i + m - 1], hl: H })); continue; } let j = i + m - 1; while (j >= i && !F[j]) j--; if (j < i) { A.step(`F at ${i}: the part equals ${q}, and no place is free.`, A.chars('word', W, { range: [i, i + m - 1], hl: H })); A.step('No word can be generated.', A.text('Result', '""', 'bad')); return; } W[j] = 'b'; F[j] = false; H[j] = 'ok'; A.step(`F at ${i}: the part equals ${q}. Change the last free place ${j} to b.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, i + m - 1], hl: H })); } A.step(`${W.join('')}.`, A.text('Result', W.join(''), 'ok'));
}
A.scenario('All places are forced', '"TFTF" and "ab"', () => run('TFTF', 'ab'));
A.scenario('Free places need a repair', '"TFFF" and "aa"', () => run('TFFF', 'aa'));
A.scenario('Contradiction', '"TFTF" and "abc"', () => run('TFTF', 'abc'));
'''),

P(num=1716, slug="calculate-money-in-leetcode-bank", title="Calculate Money in Leetcode Bank", diff="Easy", topic="Math", cls="LeetcodeBank",
idea="Full weeks form an arithmetic sequence, and so do the remaining days.",
vname="Sums of weeks and days",
variants=[dict(
name="Day by day",
idea="Add the amount of each day.",
approach=r'''
**Simulation.** Day `i` (counted from 0) brings `i / 7 + i % 7 + 1` dollars.

* Time: **O(n)** — one step per day.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LeetcodeBank {

    public int totalMoney(int n) {
        int total = 0;
        for (int day = 0; day < n; day++) total += day / 7 + day % 7 + 1;
        return total;
    }
}
''',
trace=r'''
function run(n) {
  let t = 0; const N = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], D = []; A.step('Add the amount of each day.', A.vars({ total: 0 })); for (let i = 0; i < n; i++) { const x = Math.floor(i / 7) + i % 7 + 1; t += x; D.push(x); A.step(`${N[i % 7]} of week ${Math.floor(i / 7) + 1}: ${x}.`, A.arr('dollars', D, { hl: { [i]: 'cur' } }), A.vars({ total: t })); } A.step(`${t} dollars.`, A.text('Result', t, 'ok'));
}
A.scenario('One week and three days', 'n = 10', () => run(10));
''',
)],
spec=r'''
On the first Monday, 1 dollar is saved. Each day until Sunday, it is 1 dollar more than the day before; each Monday, 1 dollar more than the last Monday. Return the total after `n` days.

**Example**
```
n = 4  → 10   (1 + 2 + 3 + 4)
n = 10 → 37   (28 + 2 + 3 + 4)
n = 20 → 96
```

**Constraints**
* `1 <= n <= 1000`
''',
approach=r'''
**Two formulas.** The first week gives 28, each further week 7 more: `w` weeks give `28w + 7 · w(w-1)/2`. The remaining `d` days begin with `w + 1` and give `d(w+1) + d(d-1)/2`.

* Time: **O(1)** — two arithmetic series with direct formulas.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class LeetcodeBank {

    public int totalMoney(int n) {
        int w = n / 7, d = n % 7;
        return 28 * w + 7 * w * (w - 1) / 2 + d * (w + 1) + d * (d - 1) / 2;
    }
}
''',
test=r'''
class LeetcodeBankTest {

    private final LeetcodeBank solution = new LeetcodeBank();

    @Test
    void examples() {
        assertEquals(10, solution.totalMoney(4));
        assertEquals(37, solution.totalMoney(10));
        assertEquals(96, solution.totalMoney(20));
        assertEquals(28, solution.totalMoney(7));
    }
}
''',
trace=r'''
function run(n) {
  const w = Math.floor(n / 7), d = n % 7, G = [...Array(Math.ceil(n / 7)).keys()].map(r => [...Array(7).keys()].map(c => (7 * r + c < n ? r + c + 1 : ''))), H = (a, b, k) => Object.fromEntries([...Array(b - a).keys()].map(i => [`${Math.floor((a + i) / 7)},${(a + i) % 7}`, k])); A.step('One row per week, from Monday to Sunday.', A.grid('dollars', G)); A.step(`${w} full week${w === 1 ? '' : 's'} and ${d} more day${d === 1 ? '' : 's'}.`, A.grid('dollars', G, { hl: { ...H(0, 7 * w, 'ok'), ...H(7 * w, n, 'alt') } })); const a = 28 * w + 7 * w * (w - 1) / 2, b = d * (w + 1) + d * (d - 1) / 2; A.step(`Full weeks: 28 · ${w} + 7 · ${w * (w - 1) / 2} = ${a}.`, A.arr('week sums', [...Array(w).keys()].map(i => 28 + 7 * i)), A.vars({ weeks: a })); A.step(`Remaining days: ${d} · ${w + 1} + ${d * (d - 1) / 2} = ${b}.`, A.arr('days', [...Array(d).keys()].map(i => w + 1 + i)), A.vars({ weeks: a, days: b })); A.step(`${a} + ${b} = ${a + b}.`, A.text('Result', a + b, 'ok'));
}
A.scenario('Two weeks and six days', 'n = 20', () => run(20));
A.scenario('One week and three days', 'n = 10', () => run(10));
'''),

P(num=1443, slug="minimum-time-to-collect-all-apples-in-a-tree", title="Minimum Time to Collect All Apples in a Tree", diff="Medium", topic="Tree", cls="CollectApples",
idea="Each edge on the way from an apple to the root is used twice, but counted only once per direction.",
vname="Climb up from each apple",
variants=[dict(
name="Ask every subtree",
idea="A subtree costs its own time, plus 2 for the edge if it is needed at all.",
approach=r'''
**Depth-first search.** Each call returns the time inside the subtree. If this is more than 0 or the child holds an apple, the way to the child is necessary: add 2.

* Time: **O(n)** — each node once.
* Space: **O(n)** — lists and recursion depth (a chain of `10^5` nodes may need a larger stack).
''',
tc="n", sc="n",
java=r'''
public class CollectApples {

    public int minTime(int n, int[][] edges, List<Boolean> hasApple) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        return time(graph, hasApple, 0, -1);
    }

    private int time(List<List<Integer>> graph, List<Boolean> hasApple, int node, int parent) {
        int total = 0;
        for (int child : graph.get(node)) {
            if (child == parent) continue;
            int inside = time(graph, hasApple, child, node);
            if (inside > 0 || hasApple.get(child)) total += inside + 2;
        }
        return total;
    }
}
''',
trace=r'''
function run(P, E, H) {
  const N = P.map(([x, y], i) => ({ id: i, label: H.includes(i) ? `${i} ●` : i, x, y })), D = {}; A.step('Ask each subtree for its time.', A.graph('tree (● = apple)', N, E)); const f = (u, p) => { let t = 0; const T = []; for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v < 0 || v === p) continue; const x = f(v, u); if (x || H.includes(v)) { t += x + 2; T.push(`${x} + 2 for ${v}`); } } D[u] = t || H.includes(u) ? 'ok' : 'sel'; A.step(`Node ${u}: ${T.length ? `${T.join(', ')}, together ${t}` : H.includes(u) ? 'an apple, nothing below' : 'nothing below'}.`, A.graph('tree (● = apple)', N, E, { hl: { ...D, [u]: 'cur' } }), A.vars({ time: t })); return t; }; const r = f(0, -1); A.step(`${r} seconds.`, A.text('Result', r, 'ok'));
}
A.scenario('Three apples', '7 nodes', () => run([[180, 30], [90, 110], [270, 110], [230, 190], [40, 190], [140, 190], [320, 190]], [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], [2, 4, 5]));
''',
)],
spec=r'''
A tree has the nodes `0 … n-1`; some hold an apple. Walking over an edge takes one second. Return the smallest time to collect all apples, beginning and ending at node 0.

**Example**
```
n = 7, [[0,1],[0,2],[1,4],[1,5],[2,3],[2,6]], apples at 2, 4, 5 → 8
the same tree with apples at 2, 5 → 6
no apples → 0
```

**Constraints**
* up to `10^5` nodes
''',
approach=r'''
**Mark the needed nodes.** A breadth-first search gives the parent of each node. From every apple, go up until a node is reached that is already marked. Each newly marked node stands for the edge to its parent, which costs 2 seconds. No recursion, so deep trees are no problem.

* Time: **O(n)** — every node is marked at most once.
* Space: **O(n)** — lists, parents and marks.
''',
tc="n", sc="n",
java=r'''
public class CollectApples {

    public int minTime(int n, int[][] edges, List<Boolean> hasApple) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        int[] parent = new int[n];
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        while (!queue.isEmpty()) {
            int u = queue.poll();
            for (int v : graph.get(u)) {
                if (v == parent[u]) continue;
                parent[v] = u;
                queue.add(v);
            }
        }
        boolean[] marked = new boolean[n];
        marked[0] = true;
        int time = 0;
        for (int i = 0; i < n; i++) {
            if (!hasApple.get(i)) continue;
            for (int u = i; !marked[u]; u = parent[u]) {
                marked[u] = true;
                time += 2;
            }
        }
        return time;
    }
}
''',
test=r'''
class CollectApplesTest {

    private final CollectApples solution = new CollectApples();

    @Test
    void examples() {
        assertEquals(8, solution.minTime(7, new int[][]{{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}}, List.of(false, false, true, false, true, true, false)));
        assertEquals(6, solution.minTime(7, new int[][]{{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}}, List.of(false, false, true, false, false, true, false)));
        assertEquals(0, solution.minTime(7, new int[][]{{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}}, List.of(false, false, false, false, false, false, false)));
        assertEquals(4, solution.minTime(4, new int[][]{{0, 2}, {0, 3}, {1, 2}}, List.of(false, true, false, false)));
    }
}
''',
trace=r'''
function run(P, E, H) {
  const n = P.length, p = [0], q = [0], M = { 0: 'ok' }, N = P.map(([x, y], i) => ({ id: i, label: H.includes(i) ? `${i} ●` : i, x, y })); let t = 0; for (const u of q) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && p[v] === undefined) { p[v] = u; q.push(v); } } const G = h => A.graph('tree (● = apple)', N, E, { hl: { ...M, ...h } }); A.step('Nodes with an apple are marked with a dot.', G({})); A.step('A search from node 0 finds all parents.', A.arr('parent', p)); for (const i of H) { if (M[i]) A.step(`Node ${i} is already on a way.`, G({}), A.vars({ time: t })); for (let u = i; !M[u]; u = p[u]) { t += 2; A.step(`From node ${u} up to ${p[u]}: 2 more seconds.`, G({ [u]: 'cur' }), A.vars({ time: t })); M[u] = 'ok'; } } A.step(H.length ? 'All apples can be reached on the marked nodes.' : 'There is nothing to collect.', G({}), A.vars({ time: t })); A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Three apples', '7 nodes', () => run([[180, 30], [90, 110], [270, 110], [230, 190], [40, 190], [140, 190], [320, 190]], [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], [2, 4, 5]));
A.scenario('Two apples', '7 nodes', () => run([[180, 30], [90, 110], [270, 110], [230, 190], [40, 190], [140, 190], [320, 190]], [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], [2, 5]));
'''),

P(num=2530, slug="maximal-score-after-applying-k-operations", title="Maximal Score After Applying K Operations", diff="Medium", topic="Heap", cls="ScoreAfterOperations",
idea="A max-heap returns the largest number and takes back a third of it.",
vname="Always take the maximum",
variants=[dict(
name="Search the maximum",
idea="Look through the whole array for each operation.",
approach=r'''
**Without a heap.** The same greedy choice with a linear search; the array is changed.

* Time: **O(n · k)** — one pass per operation.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ScoreAfterOperations {

    public long maxKelements(int[] nums, int k) {
        long score = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < nums.length; i++) if (nums[i] > nums[best]) best = i;
            score += nums[best];
            nums[best] = (nums[best] + 2) / 3;
        }
        return score;
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice(); let s = 0; A.step('Search the largest number in each round.', A.arr('nums', a)); for (let i = 1; i <= k; i++) { const b = a.indexOf(Math.max(...a)), x = a[b]; s += x; a[b] = Math.floor((x + 2) / 3); A.step(`The largest is ${x} at index ${b}. Replace it by ${a[b]}.`, A.arr('nums', a, { hl: { [b]: 'ok' } }), A.vars({ operation: i, score: s })); } A.step(`Score ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One large number', 'k = 3', () => run([1, 10, 3, 3, 3], 3));
''',
)],
spec=r'''
One operation chooses a number `x`, adds it to the score and replaces it by `ceil(x / 3)`. Return the largest score after exactly `k` operations.

**Example**
```
[10,10,10,10,10], k = 5 → 50
[1,10,3,3,3], k = 3     → 17   (10 + 4 + 3)
```

**Constraints**
* up to `10^5` numbers and operations, values up to `10^9`
''',
approach=r'''
**Greedy.** Taking the largest number now is never worse, since a smaller one stays available. `ceil(x / 3)` is `(x + 2) / 3` with whole numbers.

* Time: **O(n + k log n)** — one removal and one insertion per operation.
* Space: **O(n)** — the heap.
''',
tc="nlogn", sc="n",
java=r'''
public class ScoreAfterOperations {

    public long maxKelements(int[] nums, int k) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.reverseOrder());
        for (int x : nums) heap.add(x);
        long score = 0;
        while (k-- > 0) {
            int x = heap.poll();
            score += x;
            heap.add((x + 2) / 3);
        }
        return score;
    }
}
''',
test=r'''
class ScoreAfterOperationsTest {

    private final ScoreAfterOperations solution = new ScoreAfterOperations();

    @Test
    void examples() {
        assertEquals(50L, solution.maxKelements(new int[]{10, 10, 10, 10, 10}, 5));
        assertEquals(17L, solution.maxKelements(new int[]{1, 10, 3, 3, 3}, 3));
        assertEquals(7L, solution.maxKelements(new int[]{4}, 3));
    }
}
''',
trace=r'''
function run(a, k) {
  const H = a.slice().sort((x, y) => y - x); let s = 0; A.step('Put all numbers into a max-heap.', A.arr('heap', H, { noIdx: true })); for (let i = 1; i <= k; i++) { const x = H.shift(), y = Math.floor((x + 2) / 3); s += x; H.push(y); H.sort((p, q) => q - p); A.step(`Take ${x}, put back ${y}.`, A.arr('heap', H, { noIdx: true, hl: { [H.indexOf(y)]: 'ok' } }), A.vars({ operation: i, score: s })); } A.step(`Score ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One large number', 'k = 3', () => run([1, 10, 3, 3, 3], 3));
A.scenario('Several rounds', 'k = 6', () => run([30, 14, 9], 6));
'''),

P(num=3499, slug="maximize-active-section-with-trade-i", title="Maximize Active Section with Trade I", diff="Medium", topic="Enumeration", cls="ActiveSectionTrade",
idea="A trade fills two neighbouring blocks of zeros, and the ones between them come back.",
vname="Two neighbouring gaps",
variants=[dict(
name="List of all blocks",
idea="Store the lengths of the zero blocks, then test each neighbouring pair.",
approach=r'''
**Two steps.** Splitting at the ones gives the zero blocks; empty parts between neighbouring ones are ignored.

* Time: **O(n)** — splitting and one pass.
* Space: **O(n)** — the blocks.
''',
tc="n", sc="n",
java=r'''
public class ActiveSectionTrade {

    public int maxActiveSectionsAfterTrade(String s) {
        List<Integer> gaps = new ArrayList<>();
        int zeros = 0, gain = 0;
        for (String part : s.split("1")) {
            if (part.isEmpty()) continue;
            gaps.add(part.length());
            zeros += part.length();
        }
        for (int i = 1; i < gaps.size(); i++) gain = Math.max(gain, gaps.get(i - 1) + gaps.get(i));
        return s.length() - zeros + gain;
    }
}
''',
trace=r'''
function run(s) {
  const G = [...s.matchAll(/0+/g)].map(m => [m.index, m[0].length]), L = G.map(x => x[1]), o = [...s].filter(c => c === '1').length; let g = 0; A.step('The string.', A.chars('s', s)); A.step('Collect the lengths of all zero blocks.', A.chars('s', s, { hl: Object.fromEntries([...s].map((c, i) => [i, c === '0' ? 'alt' : ''])) }), A.arr('gaps', L), A.vars({ ones: o })); for (let i = 1; i < L.length; i++) { const x = L[i - 1] + L[i]; g = Math.max(g, x); A.step(`${L[i - 1]} + ${L[i]} = ${x}.`, A.chars('s', s, { range: [G[i - 1][0], G[i][0] + L[i] - 1] }), A.arr('gaps', L, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ gain: g })); } if (L.length < 2) A.step('There is no neighbouring pair.', A.arr('gaps', L)); A.step(`Largest gain ${g}.`, A.vars({ ones: o, gain: g })); A.step(`${o} + ${g} = ${o + g}.`, A.text('Result', o + g, 'ok'));
}
A.scenario('Three gaps', '"0100110001"', () => run('0100110001'));
A.scenario('Only one gap', '"1001"', () => run('1001'));
''',
)],
spec=r'''
`1` is an active section. One trade first turns a block of ones that is surrounded by zeros into zeros, then a block of zeros that is surrounded by ones into ones. For the borders, imagine an additional `1` at both ends. Return the largest number of active sections after at most one trade.

**Example**
```
"01"      → 1
"0100"    → 4
"1000100" → 7
"01010"   → 4
```

**Constraints**
* `1 <= s.length <= 10^5`
''',
approach=r'''
**Effect of a trade.** Removing a block of ones joins the zero blocks on both sides. Filling this joined block gives back the ones and adds both zero blocks. So the gain is the sum of two neighbouring zero blocks; without two of them, no trade is possible.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ActiveSectionTrade {

    public int maxActiveSectionsAfterTrade(String s) {
        int ones = 0, before = 0, gain = 0;
        for (int i = 0, j = 0; i < s.length(); i = j) {
            while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;
            if (s.charAt(i) == '1') {
                ones += j - i;
                continue;
            }
            if (before > 0) gain = Math.max(gain, before + j - i);
            before = j - i;
        }
        return ones + gain;
    }
}
''',
test=r'''
class ActiveSectionTradeTest {

    private final ActiveSectionTrade solution = new ActiveSectionTrade();

    @Test
    void examples() {
        assertEquals(1, solution.maxActiveSectionsAfterTrade("01"));
        assertEquals(4, solution.maxActiveSectionsAfterTrade("0100"));
        assertEquals(7, solution.maxActiveSectionsAfterTrade("1000100"));
        assertEquals(4, solution.maxActiveSectionsAfterTrade("01010"));
        assertEquals(0, solution.maxActiveSectionsAfterTrade("000"));
    }
}
''',
trace=r'''
function run(s) {
  let o = 0, b = 0, g = 0, B = -1, y = null; A.step('Go through the blocks of equal characters.', A.chars('s', s)); for (let i = 0, j = 0; i < s.length; i = j) { while (j < s.length && s[j] === s[i]) j++; const l = j - i; let t; if (s[i] === '1') { o += l; t = `${l} one${l > 1 ? 's' : ''}`; } else { t = `${l} zero${l > 1 ? 's' : ''}${b ? `; with the ${b} before: gain ${b + l}` : ', no block before'}`; if (b && b + l > g) { g = b + l; y = [B, j - 1]; } b = l; B = i; } A.step(`Block ${i} to ${j - 1}: ${t}.`, A.chars('s', s, { range: [i, j - 1], hl: Object.fromEntries([...Array(l).keys()].map(k => [i + k, s[i] === '1' ? 'ok' : 'alt'])) }), A.vars({ ones: o, gain: g })); } if (y) A.step('The best trade makes this part completely active.', A.chars('after the trade', [...s].map((c, i) => (i >= y[0] && i <= y[1] ? '1' : c)), { range: y, hl: Object.fromEntries([...Array(y[1] - y[0] + 1).keys()].map(i => [y[0] + i, 'ok'])) })); else A.step('There are no two blocks of zeros: no trade is possible.', A.chars('s', s)); A.step(`${o} + ${g} = ${o + g}.`, A.text('Result', o + g, 'ok'));
}
A.scenario('Three gaps', '"0100110001"', () => run('0100110001'));
A.scenario('Only one gap', '"1001"', () => run('1001'));
'''),

P(num=1975, slug="maximum-matrix-sum", title="Maximum Matrix Sum", diff="Medium", topic="Matrix", cls="MaximumMatrixSum",
idea="Minus signs can be moved anywhere and removed in pairs, so at most one remains.",
vname="Parity of the negative numbers",
variants=[dict(
name="Best sums for both parities",
idea="For each number, choose its sign and keep the best sum with an even and an odd count of changes.",
approach=r'''
**DP with two states.** The operations can change exactly the sets of even size. So go through all numbers, keep or change each sign, and remember the best sum for an even and for an odd number of changes. The even one is the answer.

* Time: **O(n²)** — constant work per number.
* Space: **O(1)** — two values.
''',
tc="n2", sc="1",
java=r'''
public class MaximumMatrixSum {

    public long maxMatrixSum(int[][] matrix) {
        long even = 0, odd = Long.MIN_VALUE / 2;
        for (int[] row : matrix) {
            for (int x : row) {
                long nextEven = Math.max(even + x, odd - x);
                odd = Math.max(odd + x, even - x);
                even = nextEven;
            }
        }
        return even;
    }
}
''',
trace=r'''
function run(M) {
  let e = 0, o = -Infinity; const f = x => (x === -Infinity ? '–' : x); A.step('No number yet: an odd count is impossible.', A.grid('matrix', M), A.vars({ even: 0, odd: '–' })); M.forEach((r, i) => r.forEach((x, j) => { const a = Math.max(e + x, o - x), b = Math.max(o + x, e - x), t = e + x >= o - x; A.step(`${x}: even count ${t ? `keeps it, ${f(e)} + (${x})` : `changes it, ${f(o)} − (${x})`} = ${a}.`, A.grid('matrix', M, { hl: { [`${i},${j}`]: 'cur' } }), A.vars({ even: a, odd: b })); e = a; o = b; })); A.step(`Best sum with an even count: ${e}.`, A.text('Result', e, 'ok'));
}
A.scenario('Odd count', '3 × 3', () => run([[1, 2, 3], [-1, -2, -3], [1, 2, 3]]));
''',
)],
spec=r'''
One operation multiplies two neighbouring numbers of the matrix by `-1`. Return the largest possible sum after any number of operations.

**Example**
```
[[1,-1],[-1,1]]              → 4
[[1,2,3],[-1,-2,-3],[1,2,3]] → 16
```

**Constraints**
* `2 <= n <= 250`, values from `-10^5` to `10^5`
''',
approach=r'''
**Invariant.** A chain of operations changes the sign of any two numbers. So with an even count of negative numbers, all become positive. With an odd count, one minus sign remains; put it on the number with the smallest absolute value. This costs twice its value. A 0 takes the sign for free, and the formula covers this too.

* Time: **O(n²)** — each number once.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumMatrixSum {

    public long maxMatrixSum(int[][] matrix) {
        long sum = 0;
        int smallest = Integer.MAX_VALUE, negative = 0;
        for (int[] row : matrix) {
            for (int x : row) {
                sum += Math.abs(x);
                smallest = Math.min(smallest, Math.abs(x));
                if (x < 0) negative++;
            }
        }
        return negative % 2 == 0 ? sum : sum - 2L * smallest;
    }
}
''',
test=r'''
class MaximumMatrixSumTest {

    private final MaximumMatrixSum solution = new MaximumMatrixSum();

    @Test
    void examples() {
        assertEquals(4L, solution.maxMatrixSum(new int[][]{{1, -1}, {-1, 1}}));
        assertEquals(16L, solution.maxMatrixSum(new int[][]{{1, 2, 3}, {-1, -2, -3}, {1, 2, 3}}));
        assertEquals(6L, solution.maxMatrixSum(new int[][]{{-1, 0}, {2, 3}}));
    }
}
''',
trace=r'''
function run(M) {
  let s = 0, m = Infinity, c = 0, y; const D = {}; A.step('Add up the absolute values and count the minus signs.', A.grid('matrix', M)); M.forEach((r, i) => r.forEach((x, j) => { const a = Math.abs(x); s += a; if (a < m) { m = a; y = `${i},${j}`; } if (x < 0) { c++; D[`${i},${j}`] = 'bad'; } A.step(`${x}: absolute value ${a}${x < 0 ? ', negative' : ''}.`, A.grid('matrix', M, { hl: { ...D, [`${i},${j}`]: 'cur' } }), A.vars({ sum: s, smallest: m, negative: c })); })); const o = c % 2, r = s - (o ? 2 * m : 0); A.step(o ? `${c} is odd: one minus sign remains, best on ${m}.` : `${c} is even: all signs disappear.`, A.grid('after the operations', M.map((q, i) => q.map((x, j) => (o && `${i},${j}` === y ? -Math.abs(x) + 0 : Math.abs(x)))), { hl: o ? { [y]: 'bad' } : {} })); A.step(o ? `${s} − 2 · ${m} = ${r}.` : `${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Odd count', '3 × 3', () => run([[1, 2, 3], [-1, -2, -3], [1, 2, 3]]));
A.scenario('Even count', '2 × 2', () => run([[1, -1], [-1, 1]]));
'''),

P(num=2574, slug="left-and-right-sum-differences", title="Left and Right Sum Differences", diff="Easy", topic="Prefix Sum", cls="LeftRightDifferences",
idea="Going one step further moves a number from the right sum to the left sum.",
vname="One running difference",
variants=[dict(
name="Two arrays",
idea="Compute all left sums and all right sums separately.",
approach=r'''
**Definition as code.** `left[i] = left[i-1] + nums[i-1]`, and the same from the right.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
''',
tc="n", sc="n",
java=r'''
public class LeftRightDifferences {

    public int[] leftRightDifference(int[] nums) {
        int n = nums.length;
        int[] left = new int[n], right = new int[n], out = new int[n];
        for (int i = 1; i < n; i++) left[i] = left[i - 1] + nums[i - 1];
        for (int i = n - 2; i >= 0; i--) right[i] = right[i + 1] + nums[i + 1];
        for (int i = 0; i < n; i++) out[i] = Math.abs(left[i] - right[i]);
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, L = a.map(() => 0), R = a.map(() => 0); A.step('First the left sums.', A.arr('nums', a), A.arr('left', L)); for (let i = 1; i < n; i++) { L[i] = L[i - 1] + a[i - 1]; A.step(`Left of ${i}: ${L[i]}.`, A.arr('nums', a, { range: [0, i - 1] }), A.arr('left', L, { hl: { [i]: 'ok' } })); } for (let i = n - 2; i >= 0; i--) { R[i] = R[i + 1] + a[i + 1]; A.step(`Right of ${i}: ${R[i]}.`, A.arr('nums', a, { range: [i + 1, n - 1] }), A.arr('right', R, { hl: { [i]: 'ok' } })); } A.step('Subtract both.', A.arr('left', L), A.arr('right', R), A.arr('Result', L.map((x, i) => Math.abs(x - R[i]))));
}
A.scenario('Four numbers', '[10,4,8,3]', () => run([10, 4, 8, 3]));
''',
)],
spec=r'''
`leftSum[i]` is the sum of all numbers left of `i`, `rightSum[i]` the sum of all to its right. Return `|leftSum[i] - rightSum[i]|` for each index.

**Example**
```
[10,4,8,3] → [15,1,11,22]
[1]        → [0]
```

**Constraints**
* up to `1000` numbers
''',
approach=r'''
**Two sums.** At first, everything is on the right. At index `i`, remove the number from the right sum, write the difference, then add it to the left sum.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class LeftRightDifferences {

    public int[] leftRightDifference(int[] nums) {
        int left = 0, right = 0;
        for (int x : nums) right += x;
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            right -= nums[i];
            out[i] = Math.abs(left - right);
            left += nums[i];
        }
        return out;
    }
}
''',
test=r'''
class LeftRightDifferencesTest {

    private final LeftRightDifferences solution = new LeftRightDifferences();

    @Test
    void examples() {
        assertArrayEquals(new int[]{15, 1, 11, 22}, solution.leftRightDifference(new int[]{10, 4, 8, 3}));
        assertArrayEquals(new int[]{0}, solution.leftRightDifference(new int[]{1}));
    }
}
''',
trace=r'''
function run(a) {
  let l = 0, r = a.reduce((x, y) => x + y); const R = a.map(() => ''); A.step(`The total is ${r}.`, A.arr('nums', a), A.vars({ left: l, right: r })); a.forEach((x, i) => { r -= x; R[i] = Math.abs(l - r); A.step(`Index ${i}: |${l} − ${r}| = ${R[i]}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, j < i ? 'ok' : j > i ? 'alt' : 'cur'])) }), A.arr('out', R, { hl: { [i]: 'ok' } }), A.vars({ left: l, right: r })); l += x; }); A.step('All differences.', A.arr('Result', R));
}
A.scenario('Four numbers', '[10,4,8,3]', () => run([10, 4, 8, 3]));
A.scenario('Six numbers', '[2,7,1,5,3,6]', () => run([2, 7, 1, 5, 3, 6]));
'''),

P(num=2608, slug="shortest-cycle-in-a-graph", title="Shortest Cycle in a Graph", diff="Hard", topic="Graph BFS", cls="ShortestCycle",
idea="When the search meets an already visited vertex on another way, it has found a cycle.",
vname="Breadth-first search from each vertex",
variants=[dict(
name="Leave out each edge",
idea="The shortest cycle through an edge is this edge plus the shortest other way between its ends.",
approach=r'''
**One edge after the other.** Ignore the edge `(a, b)` and search the shortest way from `a` to `b`. Together with the edge, it forms a cycle.

* Time: **O(m · (n + m))** — one search per edge.
* Space: **O(n + m)** — lists, distances and queue.
''',
tc="n2", sc="n",
java=r'''
public class ShortestCycle {

    public int findShortestCycle(int n, int[][] edges) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        int best = Integer.MAX_VALUE;
        for (int[] e : edges) {
            int way = distance(graph, e[0], e[1]);
            if (way > 0) best = Math.min(best, way + 1);
        }
        return best == Integer.MAX_VALUE ? -1 : best;
    }

    private int distance(List<List<Integer>> graph, int a, int b) {
        int[] dist = new int[graph.size()];
        Arrays.fill(dist, -1);
        dist[a] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(a));
        while (!queue.isEmpty()) {
            int u = queue.poll();
            for (int v : graph.get(u)) {
                if (dist[v] >= 0 || u == a && v == b) continue; // the edge itself is not allowed
                dist[v] = dist[u] + 1;
                queue.add(v);
            }
        }
        return dist[b];
    }
}
''',
trace=r'''
function run(P, E) {
  let b = Infinity; const N = P.map(([x, y], i) => ({ id: i, x, y })); A.step('Leave out one edge at a time.', A.graph('graph', N, E)); E.forEach(([a, c], i) => { const R = E.filter((_, j) => j !== i), D = { [a]: 0 }, p = {}, Q = [a]; for (const u of Q) for (const [x, y] of R) { const v = x === u ? y : y === u ? x : -1; if (v >= 0 && !(v in D)) { D[v] = D[u] + 1; p[v] = u; Q.push(v); } } const o = c in D, H = {}; if (o) { b = Math.min(b, D[c] + 1); for (let u = c; u !== undefined; u = p[u]) H[u] = 'ok'; } A.step(`Without ${a}–${c}: ${o ? `another way of length ${D[c]}, cycle ${D[c] + 1}` : 'no other way'}.`, A.graph('graph', N, R, { hl: { ...H, [a]: 'cur', [c]: 'cur' } }), A.vars({ best: b === Infinity ? '–' : b })); }); A.step(b < Infinity ? `The shortest cycle has length ${b}.` : 'There is no cycle.', A.text('Result', b < Infinity ? b : -1, b < Infinity ? 'ok' : 'bad'));
}
A.scenario('Two cycles', '7 vertices', () => run([[50, 50], [130, 50], [90, 130], [200, 50], [290, 50], [290, 140], [200, 140]], [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 6], [6, 3]]));
''',
)],
spec=r'''
Return the length of the shortest cycle in an undirected graph, or `-1` if there is none.

**Example**
```
n = 7, [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]] → 3
n = 4, [[0,1],[0,2]]                               → -1
```

**Constraints**
* up to `1000` vertices and edges
''',
approach=r'''
**Two ways meet.** During a search from `s`, let `u` see a visited vertex `v` that is not its parent. Then both ways from `s` together with this edge have the length `dist[u] + dist[v] + 1`. This is never shorter than a real cycle, and for a start on the shortest cycle, it is exactly its length.

* Time: **O(n · (n + m))** — one search per vertex.
* Space: **O(n + m)** — lists, distances and queue.
''',
tc="n2", sc="n",
java=r'''
public class ShortestCycle {

    public int findShortestCycle(int n, int[][] edges) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        int best = Integer.MAX_VALUE;
        for (int s = 0; s < n; s++) {
            int[] dist = new int[n], parent = new int[n];
            Arrays.fill(dist, -1);
            dist[s] = 0;
            parent[s] = -1;
            Deque<Integer> queue = new ArrayDeque<>(List.of(s));
            while (!queue.isEmpty()) {
                int u = queue.poll();
                for (int v : graph.get(u)) {
                    if (dist[v] < 0) {
                        dist[v] = dist[u] + 1;
                        parent[v] = u;
                        queue.add(v);
                    } else if (v != parent[u]) best = Math.min(best, dist[u] + dist[v] + 1);
                }
            }
        }
        return best == Integer.MAX_VALUE ? -1 : best;
    }
}
''',
test=r'''
class ShortestCycleTest {

    private final ShortestCycle solution = new ShortestCycle();

    @Test
    void examples() {
        assertEquals(3, solution.findShortestCycle(7, new int[][]{{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 5}, {5, 6}, {6, 3}}));
        assertEquals(-1, solution.findShortestCycle(4, new int[][]{{0, 1}, {0, 2}}));
        assertEquals(4, solution.findShortestCycle(6, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 0}, {1, 4}}));
    }
}
''',
trace=r'''
function run(P, E) {
  const n = P.length; let b = Infinity; const G = (D, h) => A.graph('vertex: distance', P.map(([x, y], i) => ({ id: i, label: D && D[i] >= 0 ? `${i}: ${D[i]}` : i, x, y })), E, { hl: h }); A.step('Search from every vertex.', G()); for (let s = 0; s < n; s++) { const D = new Array(n).fill(-1), Q = [s], p = [], H = { [s]: 'cur' }; D[s] = 0; p[s] = -1; let c = Infinity, w = null; for (const u of Q) for (const [x, y] of E) { const v = x === u ? y : y === u ? x : -1; if (v < 0) continue; if (D[v] < 0) { D[v] = D[u] + 1; p[v] = u; Q.push(v); H[v] = 'sel'; } else if (v !== p[u] && D[u] + D[v] + 1 < c) { c = D[u] + D[v] + 1; w = [u, v]; } } b = Math.min(b, c); if (w) { H[w[0]] = H[w[1]] = 'ok'; H[s] = 'cur'; } A.step(w ? `Start ${s}: ${w[0]} and ${w[1]} meet, ${D[w[0]]} + ${D[w[1]]} + 1 = ${c}.` : `Start ${s}: no two ways meet.`, G(D, H), A.vars({ best: b === Infinity ? '–' : b })); } A.step(b < Infinity ? `The shortest cycle has length ${b}.` : 'There is no cycle.', A.text('Result', b < Infinity ? b : -1, b < Infinity ? 'ok' : 'bad'));
}
A.scenario('Two cycles', '7 vertices', () => run([[50, 50], [130, 50], [90, 130], [200, 50], [290, 50], [290, 140], [200, 140]], [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 6], [6, 3]]));
A.scenario('No cycle', '4 vertices', () => run([[150, 40], [60, 130], [150, 130], [240, 130]], [[0, 1], [0, 2], [0, 3]]));
'''),

P(num=1550, slug="three-consecutive-odds", title="Three Consecutive Odds", diff="Easy", topic="Array", cls="ThreeOdds",
idea="An odd number extends the run, an even one ends it.",
vname="Count the current run",
variants=[dict(
name="Test each group of three",
idea="Look at the last bit of three neighbours at once.",
approach=r'''
**Bitwise AND.** The product of three numbers is odd only if all are odd; the AND of their last bits says the same without large numbers.

* Time: **O(n)** — one test per start.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ThreeOdds {

    public boolean threeConsecutiveOdds(int[] arr) {
        for (int i = 2; i < arr.length; i++) if ((arr[i - 2] & arr[i - 1] & arr[i] & 1) == 1) return true;
        return false;
    }
}
''',
trace=r'''
function run(a) {
  A.step('Test all groups of three neighbours.', A.arr('arr', a)); for (let i = 2; i < a.length; i++) { const b = [i - 2, i - 1, i].map(j => a[j] & 1), o = b[0] & b[1] & b[2]; A.step(`Last bits ${b.join(', ')}: ${o ? 'all odd' : 'not all odd'}.`, A.arr('arr', a, { range: [i - 2, i], hl: Object.fromEntries(b.map((x, k) => [i - 2 + k, x ? 'ok' : 'bad'])) }), A.vars({ and: o })); if (o) { A.step('Found.', A.text('Result', true, 'ok')); return; } } A.step('No group fits.', A.vars({ groups: Math.max(0, a.length - 2) })); A.step('Not found.', A.text('Result', false, 'bad'));
}
A.scenario('Found late', '9 numbers', () => run([1, 2, 34, 3, 4, 5, 7, 23, 12]));
A.scenario('Not found', '4 numbers', () => run([2, 6, 4, 1]));
''',
)],
spec=r'''
Return whether the array contains three consecutive odd numbers.

**Example**
```
[2,6,4,1]                → false
[1,2,34,3,4,5,7,23,12]   → true   (5, 7, 23)
```

**Constraints**
* up to `1000` numbers
''',
approach=r'''
**One counter.** Stop as soon as the run has length 3.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ThreeOdds {

    public boolean threeConsecutiveOdds(int[] arr) {
        int run = 0;
        for (int x : arr) {
            run = x % 2 == 1 ? run + 1 : 0;
            if (run == 3) return true;
        }
        return false;
    }
}
''',
test=r'''
class ThreeOddsTest {

    private final ThreeOdds solution = new ThreeOdds();

    @Test
    void examples() {
        assertFalse(solution.threeConsecutiveOdds(new int[]{2, 6, 4, 1}));
        assertTrue(solution.threeConsecutiveOdds(new int[]{1, 2, 34, 3, 4, 5, 7, 23, 12}));
        assertFalse(solution.threeConsecutiveOdds(new int[]{1, 1}));
    }
}
''',
trace=r'''
function run(a) {
  let r = 0; A.step('Count odd numbers in a row.', A.arr('arr', a), A.vars({ run: 0 })); for (let i = 0; i < a.length; i++) { const o = a[i] % 2; r = o ? r + 1 : 0; A.step(`${a[i]} is ${o ? `odd: run ${r}` : 'even: start again'}.`, A.arr('arr', a, { hl: { ...Object.fromEntries([...Array(r).keys()].map(k => [i - k, 'ok'])), ...(o ? {} : { [i]: 'bad' }) } }), A.vars({ run: r })); if (r === 3) { A.step('Three in a row.', A.text('Result', true, 'ok')); return; } } A.step('There are no three in a row.', A.text('Result', false, 'bad'));
}
A.scenario('Found late', '9 numbers', () => run([1, 2, 34, 3, 4, 5, 7, 23, 12]));
A.scenario('Not found', '4 numbers', () => run([2, 6, 4, 1]));
'''),

P(num=3234, slug="count-the-number-of-substrings-with-dominant-ones", title="Count the Number of Substrings With Dominant Ones", diff="Medium", topic="Enumeration", cls="DominantOnes",
idea="A dominant substring has few zeros, so for each end only about √n groups of starts are possible.",
vname="Jump from zero to zero",
variants=[dict(
name="Count every substring",
idea="Extend from each start and keep both counts.",
approach=r'''
**Brute force.** One more character changes only one of the two counts.

* Time: **O(n²)** — all substrings.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class DominantOnes {

    public int numberOfSubstrings(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            long zeros = 0, ones = 0;
            for (int j = i; j < s.length(); j++) {
                if (s.charAt(j) == '0') zeros++;
                else ones++;
                if (ones >= zeros * zeros) total++;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(s) {
  let t = 0; A.step('Extend from each start.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { let z = 0, o = 0; for (let j = i; j < s.length; j++) { if (s[j] === '0') z++; else o++; const g = o >= z * z; if (g) t++; A.step(`${s.slice(i, j + 1)}: ${o} one${o === 1 ? '' : 's'}, ${z}² = ${z * z}: ${g ? 'good' : 'not enough'}.`, A.chars('s', s, { range: [i, j], hl: { [j]: g ? 'ok' : 'bad' } }), A.vars({ total: t })); } } A.step(`${t} substrings.`, A.text('Result', t, 'ok'));
}
A.scenario('Zeros first', '"00011"', () => run('00011'));
''',
)],
spec=r'''
A binary string has dominant ones if its number of ones is at least the square of its number of zeros. Return how many substrings have dominant ones.

**Example**
```
"00011"  → 5
"101101" → 16
```

**Constraints**
* `1 <= s.length <= 4 * 10^4`
''',
approach=r'''
**Group the starts by the number of zeros.** For a fixed end, go to the left from zero to zero. All starts between two zeros have the same number of zeros, and one more 1 for each step to the left. With `z` zeros, the longest one has `ones` ones; exactly `ones - z² + 1` of these starts are good, but not more than the group has. As soon as `z²` is larger than the length, stop.

* Time: **O(n · √n)** — at most `√n` jumps per end.
* Space: **O(n)** — the previous zero of each index.
''',
tc="n2", sc="n",
java=r'''
public class DominantOnes {

    public int numberOfSubstrings(String s) {
        int n = s.length(), total = 0;
        int[] before = new int[n + 1]; // places from 1 on: the last zero before this place, or 0
        for (int i = 1; i <= n; i++) before[i] = i == 1 || s.charAt(i - 2) == '0' ? i - 1 : before[i - 1];
        for (int end = 1; end <= n; end++) {
            int zeros = s.charAt(end - 1) == '0' ? 1 : 0;
            for (int start = end; start > 0 && zeros * zeros <= n; start = before[start], zeros++) {
                int ones = end - before[start] - zeros;
                if (ones >= zeros * zeros) total += Math.min(start - before[start], ones - zeros * zeros + 1);
            }
        }
        return total;
    }
}
''',
test=r'''
class DominantOnesTest {

    private final DominantOnes solution = new DominantOnes();

    @Test
    void examples() {
        assertEquals(5, solution.numberOfSubstrings("00011"));
        assertEquals(16, solution.numberOfSubstrings("101101"));
        assertEquals(0, solution.numberOfSubstrings("0"));
        assertEquals(10, solution.numberOfSubstrings("1111"));
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length; let t = 0; A.step('Fix the end and go left from zero to zero.', A.chars('s', s)); for (let e = 0; e < n; e++) { let z = s[e] === '0' ? 1 : 0; for (let p = e; p >= 0 && z * z <= n; z++) { let b = p - 1; while (b >= 0 && s[b] === '1') b--; const o = e - b - z, c = o >= z * z ? Math.min(p - b, o - z * z + 1) : 0; t += c; A.step(`End ${e}, starts ${b + 1} to ${p}, ${z} zero${z === 1 ? '' : 's'}, up to ${o} one${o === 1 ? '' : 's'}: ${c} good.`, A.chars('s', s, { range: [b + 1, e], hl: { ...Object.fromEntries([...Array(p - b).keys()].map(k => [b + 1 + k, k < c ? 'ok' : 'bad'])), [e]: 'cur' } }), A.vars({ total: t })); p = b; } } A.step(`${t} substrings.`, A.text('Result', t, 'ok'));
}
A.scenario('Many ones', '"101101"', () => run('101101'));
A.scenario('Zeros first', '"00011"', () => run('00011'));
'''),

P(num=1557, slug="minimum-number-of-vertices-to-reach-all-nodes", title="Minimum Number of Vertices to Reach All Nodes", diff="Medium", topic="Graph", cls="VerticesToReachAll",
idea="A vertex with an incoming edge can be reached from others; one without must be chosen.",
vname="Vertices without incoming edges",
variants=[dict(
name="Search an incoming edge",
idea="Go through all edges for each vertex.",
approach=r'''
**Without marks.** Stop as soon as an edge to this vertex is found.

* Time: **O(n · m)** — all edges for each vertex.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class VerticesToReachAll {

    public List<Integer> findSmallestSetOfVertices(int n, List<List<Integer>> edges) {
        List<Integer> out = new ArrayList<>();
        for (int v = 0; v < n; v++) {
            boolean reached = false;
            for (List<Integer> e : edges) {
                if (e.get(1) != v) continue;
                reached = true;
                break;
            }
            if (!reached) out.add(v);
        }
        return out;
    }
}
''',
trace=r'''
function run(P, E) {
  const N = P.map(([x, y], i) => ({ id: i, x, y })), L = E.map(e => e.join('→')), O = [], H = {}; A.step('Search an incoming edge for each vertex.', A.graph('graph', N, E, { directed: true }), A.arr('edges', L, { noIdx: true })); P.forEach((_, v) => { const i = E.findIndex(e => e[1] === v); if (i < 0) O.push(v); H[v] = i < 0 ? 'ok' : 'sel'; A.step(i < 0 ? `Nobody leads to ${v}: choose it.` : `${v} is reached from ${E[i][0]}.`, A.graph('graph', N, E, { directed: true, hl: { ...H, [v]: i < 0 ? 'ok' : 'cur' } }), A.arr('edges', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('chosen', O, { noIdx: true })); }); A.step(`${O.length} vertices.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two starts', '6 vertices', () => run([[50, 60], [50, 160], [160, 60], [360, 60], [260, 60], [160, 160]], [[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]));
''',
)],
spec=r'''
In a directed graph without cycles, return the smallest set of vertices from which all vertices can be reached, in any order.

**Example**
```
n = 6, [[0,1],[0,2],[2,5],[3,4],[4,2]] → [0,3]
n = 5, [[0,1],[2,1],[3,1],[1,4],[2,4]] → [0,2,3]
```

**Constraints**
* up to `10^5` vertices and edges
''',
approach=r'''
**Go backwards.** From any vertex, follow incoming edges backwards. Without cycles, this ends at a vertex without incoming edges, so these vertices are enough. Each of them is also necessary, because nobody else reaches it.

* Time: **O(n + m)** — one pass over the edges, one over the vertices.
* Space: **O(n)** — a mark per vertex.
''',
tc="n", sc="n",
java=r'''
public class VerticesToReachAll {

    public List<Integer> findSmallestSetOfVertices(int n, List<List<Integer>> edges) {
        boolean[] reached = new boolean[n];
        for (List<Integer> e : edges) reached[e.get(1)] = true;
        List<Integer> out = new ArrayList<>();
        for (int v = 0; v < n; v++) if (!reached[v]) out.add(v);
        return out;
    }
}
''',
test=r'''
class VerticesToReachAllTest {

    private final VerticesToReachAll solution = new VerticesToReachAll();

    @Test
    void examples() {
        assertEquals(List.of(0, 3), solution.findSmallestSetOfVertices(6, List.of(List.of(0, 1), List.of(0, 2), List.of(2, 5), List.of(3, 4), List.of(4, 2))));
        assertEquals(List.of(0, 2, 3), solution.findSmallestSetOfVertices(5, List.of(List.of(0, 1), List.of(2, 1), List.of(3, 1), List.of(1, 4), List.of(2, 4))));
    }
}
''',
trace=r'''
function run(P, E) {
  const n = P.length, R = new Array(n).fill(''), N = P.map(([x, y], i) => ({ id: i, x, y })), H = {}; A.step('Mark every vertex with an incoming edge.', A.graph('graph', N, E, { directed: true }), A.arr('reached', R)); E.forEach(([a, b]) => { R[b] = '✓'; H[b] = 'sel'; A.step(`Edge ${a} → ${b}: ${b} is reached.`, A.graph('graph', N, E, { directed: true, hl: { ...H, [b]: 'cur' } }), A.arr('reached', R, { hl: { [b]: 'cur' } })); }); const O = R.flatMap((x, i) => (x ? [] : [i])); A.step(`Without a mark: ${O.join(', ')}.`, A.graph('graph', N, E, { directed: true, hl: { ...H, ...Object.fromEntries(O.map(i => [i, 'ok'])) } }), A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two starts', '6 vertices', () => run([[50, 60], [50, 160], [160, 60], [360, 60], [260, 60], [160, 160]], [[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]));
A.scenario('Three starts', '5 vertices', () => run([[40, 60], [160, 60], [160, 170], [40, 170], [290, 115]], [[0, 1], [2, 1], [3, 1], [1, 4], [2, 4]]));
'''),

P(num=2958, slug="length-of-longest-subarray-with-at-most-k-frequency", title="Length of Longest Subarray With at Most K Frequency", diff="Medium", topic="Sliding Window", cls="AtMostKFrequency",
idea="Only the number that was just added can occur too often.",
vname="Shrink until the count fits",
variants=[dict(
name="Extend from each start",
idea="Go to the right from every start until a number occurs too often.",
approach=r'''
**Brute force.** Begin with an empty map for each start.

* Time: **O(n²)** — all starts with up to `n` steps.
* Space: **O(n)** — the map.
''',
tc="n2", sc="n",
java=r'''
public class AtMostKFrequency {

    public int maxSubarrayLength(int[] nums, int k) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            MyHashMap<Integer, Integer> count = new MyHashMap<>();
            int j = i;
            while (j < nums.length && count.merge(nums[j], 1, Integer::sum) <= k) j++;
            best = Math.max(best, j - i);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = 0; A.step(`Each number at most ${k} time${k > 1 ? 's' : ''}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const C = {}; let j = i; while (j < a.length && (C[a[j]] = (C[a[j]] || 0) + 1) <= k) j++; b = Math.max(b, j - i); A.step(`Start ${i}: ${j - i} number${j - i === 1 ? '' : 's'}${j < a.length ? `, then ${a[j]} occurs too often` : ' to the end'}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: 'cur', [j]: 'bad' } }), A.map('count', C), A.vars({ best: b })); } A.step(`Longest good subarray: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Every number twice', 'k = 2', () => run([1, 2, 3, 1, 2, 3, 1, 2], 2));
''',
)],
spec=r'''
A subarray is good if no number occurs in it more than `k` times. Return the length of the longest good subarray.

**Example**
```
[1,2,3,1,2,3,1,2], k = 2 → 6
[1,2,1,2,1,2,1,2], k = 1 → 2
[5,5,5,5,5,5,5], k = 4   → 4
```

**Constraints**
* up to `10^5` numbers up to `10^9`
''',
approach=r'''
**Window with counters.** Add the number at the right end. If its count is now `k + 1`, remove numbers at the left until one copy of it has left the window. Then the window is good again.

* Time: **O(n)** — each number enters and leaves at most once.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class AtMostKFrequency {

    public int maxSubarrayLength(int[] nums, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int best = 0;
        for (int left = 0, right = 0; right < nums.length; right++) {
            count.merge(nums[right], 1, Integer::sum);
            while (count.get(nums[right]) > k) count.merge(nums[left++], -1, Integer::sum);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
test=r'''
class AtMostKFrequencyTest {

    private final AtMostKFrequency solution = new AtMostKFrequency();

    @Test
    void examples() {
        assertEquals(6, solution.maxSubarrayLength(new int[]{1, 2, 3, 1, 2, 3, 1, 2}, 2));
        assertEquals(2, solution.maxSubarrayLength(new int[]{1, 2, 1, 2, 1, 2, 1, 2}, 1));
        assertEquals(4, solution.maxSubarrayLength(new int[]{5, 5, 5, 5, 5, 5, 5}, 4));
    }
}
''',
trace=r'''
function run(a, k) {
  const C = {}; let l = 0, b = 0; A.step(`Each number at most ${k} time${k > 1 ? 's' : ''}.`, A.arr('nums', a)); a.forEach((x, r) => { C[x] = (C[x] || 0) + 1; const s = l; while (C[x] > k) C[a[l++]]--; b = Math.max(b, r - l + 1); A.step(l > s ? `${x} occurs too often: move the left end to ${l}.` : `Add ${x}.`, A.arr('nums', a, { range: [l, r], hl: { ...Object.fromEntries([...Array(l - s).keys()].map(i => [s + i, 'bad'])), [r]: 'ok' } }), A.map('count', C, { hl: x }), A.vars({ length: r - l + 1, best: b })); }); A.step(`Longest good subarray: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Every number twice', 'k = 2', () => run([1, 2, 3, 1, 2, 3, 1, 2], 2));
A.scenario('One frequent number', 'k = 1', () => run([4, 1, 4, 4, 2, 3, 4], 1));
'''),

P(num=2468, slug="split-message-based-on-limit", title="Split Message Based on Limit", diff="Hard", topic="Enumeration", cls="SplitMessage",
idea="For a given number of parts, the space for the message is easy to compute; take the smallest number that is enough.",
vname="Find the number of parts first",
variants=[dict(
name="Really split every time",
idea="Cut the message for 1, 2, 3, … parts until everything fits.",
approach=r'''
**Simulation.** For each number of parts, add up the space part by part. No formula is needed, but the work is repeated.

* Time: **O(n²)** — up to `n` attempts with up to `n` parts.
* Space: **O(n)** — the parts.
''',
tc="n2", sc="n",
java=r'''
public class SplitMessage {

    public String[] splitMessage(String message, int limit) {
        for (int parts = 1; parts <= message.length(); parts++) {
            List<String> out = new ArrayList<>();
            int from = 0;
            for (int i = 1; i <= parts; i++) {
                String suffix = "<" + i + "/" + parts + ">";
                int space = limit - suffix.length();
                if (space <= 0) return new String[0];
                int to = Math.min(message.length(), from + space);
                out.add(message.substring(from, to) + suffix);
                from = to;
            }
            if (from == message.length()) return out.toArray(new String[0]);
        }
        return new String[0];
    }
}
''',
trace=r'''
function run(m, l) {
  A.step(`Try 1, 2, 3, … parts of length ${l}.`, A.chars('message', m)); for (let b = 1; b <= m.length; b++) { const R = []; let f = 0; for (let i = 1; i <= b; i++) { const s = `<${i}/${b}>`, t = Math.min(m.length, f + l - s.length); R.push(m.slice(f, t) + s); f = t; } const o = f === m.length; A.step(`${b} part${b > 1 ? 's' : ''}: ${o ? 'everything fits' : `${m.length - f} characters are left over`}.`, A.chars('message', m, { hl: Object.fromEntries([...m].map((_, i) => [i, i < f ? 'ok' : 'bad'])) }), A.arr('parts', R)); if (o) { A.step(`${b} parts.`, A.arr('Result', R)); return; } } }
A.scenario('Several parts', 'limit = 9', () => run('hello my friend', 9));
''',
)],
spec=r'''
Split `message` into parts with the suffix `<a/b>` (part `a` of `b`). All parts have exactly the length `limit`, only the last one may be shorter. Use as few parts as possible; return an empty array if it is impossible.

**Example**
```
"short message", limit = 15 → ["short mess<1/2>","age<2/2>"]
```

**Constraints**
* up to `10^4` letters and spaces, `1 <= limit <= 10^4`
''',
approach=r'''
**Count digits.** With `b` parts, all suffixes together take `3b` characters for `<`, `/`, `>`, then `b · len(b)` for the totals, and the digits of all numbers 1 to `b`. The last sum grows with `b`. The parts are enough if `b · limit` minus these characters is at least the message length. If not even one character fits beside `<b/b>`, stop. Then cut the message.

* Time: **O(n)** — at most `n` tests, then one pass.
* Space: **O(n)** — the parts.
''',
tc="n", sc="n",
java=r'''
public class SplitMessage {

    public String[] splitMessage(String message, int limit) {
        int parts = 0, digits = 0; // digits of all numbers 1 .. parts
        while (true) {
            parts++;
            int length = String.valueOf(parts).length();
            digits += length;
            if (3 + 2 * length >= limit) return new String[0];
            if (parts * (limit - 3 - length) - digits >= message.length()) break;
        }
        String[] out = new String[parts];
        for (int i = 1, from = 0; i <= parts; i++) {
            String suffix = "<" + i + "/" + parts + ">";
            int to = Math.min(message.length(), from + limit - suffix.length());
            out[i - 1] = message.substring(from, to) + suffix;
            from = to;
        }
        return out;
    }
}
''',
test=r'''
class SplitMessageTest {

    private final SplitMessage solution = new SplitMessage();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"short mess<1/2>","age<2/2>"}, solution.splitMessage("short message", 15));
        assertArrayEquals(new String[]{"thi<1/14>","s i<2/14>","s r<3/14>","eal<4/14>","ly <5/14>","a v<6/14>","ery<7/14>"," aw<8/14>","eso<9/14>","me<10/14>"," m<11/14>","es<12/14>","sa<13/14>","ge<14/14>"}, solution.splitMessage("this is really a very awesome message", 9));
        assertArrayEquals(new String[]{}, solution.splitMessage("abc", 5));
        assertArrayEquals(new String[]{"hi<1/1>"}, solution.splitMessage("hi", 7));
    }
}
''',
trace=r'''
function run(m, l) {
  let b = 0, d = 0; A.step(`${m.length} characters, parts of length ${l}.`, A.chars('message', m)); for (;;) { b++; const g = String(b).length; d += g; if (3 + 2 * g >= l) { A.step(`${b} parts: the suffix <${b}/${b}> alone already fills ${l} characters.`, A.vars({ parts: b })); A.step('No larger number helps.', A.vars({ 'suffix length': 3 + 2 * g, limit: l })); A.step('Impossible.', A.vars({ parts: 'none' })); A.step('Empty answer.', A.text('Result', '[]', 'bad')); return; } const s = b * (l - 3 - g) - d, o = s >= m.length; A.step(`${b} part${b > 1 ? 's' : ''}: ${b} · ${l} − ${3 * b} − ${b * g} − ${d} = ${s} characters of space, ${o ? 'enough' : 'too few'}.`, A.vars({ parts: b, space: s, needed: m.length })); if (o) break; } const R = []; for (let i = 1, f = 0; i <= b; i++) { const s = `<${i}/${b}>`, t = Math.min(m.length, f + l - s.length); R.push(m.slice(f, t) + s); A.step(`Part ${i}: ${t - f} characters and ${s}.`, A.chars('message', m, { range: [f, t - 1] }), A.arr('parts', R)); f = t; } A.step(`${b} part${b > 1 ? 's' : ''}.`, A.arr('Result', R));
}
A.scenario('Several parts', 'limit = 9', () => run('hello my friend', 9));
A.scenario('Two parts', 'limit = 15', () => run('short message', 15));
A.scenario('Suffix is too long', 'limit = 5', () => run('abc', 5));
'''),

P(num=1878, slug="get-biggest-three-rhombus-sums-in-a-grid", title="Get Biggest Three Rhombus Sums in a Grid", diff="Medium", topic="Prefix Sum", cls="BiggestRhombusSums",
idea="With sums along both diagonal directions, each side of a rhombus takes one subtraction.",
vname="Diagonal prefix sums",
variants=[dict(
name="Walk around each rhombus",
idea="Add up the border cell by cell.",
approach=r'''
**Brute force.** Begin at the top corner and walk along the four sides.

* Time: **O(m · n · min(m, n)²)** — the border length grows with the size: a fourth power for a square grid.
* Space: **O(1)** — the three best sums.
''',
tc="exp", sc="1",
java=r'''
public class BiggestRhombusSums {

    public int[] getBiggestThree(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        TreeSet<Integer> best = new TreeSet<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                for (int s = 0; s <= Math.min(Math.min(r, m - 1 - r), Math.min(c, n - 1 - c)); s++) {
                    int sum = s == 0 ? grid[r][c] : 0;
                    for (int i = 0; i < s; i++)
                        sum += grid[r - s + i][c + i] + grid[r + i][c + s - i] + grid[r + s - i][c - i] + grid[r - i][c - s + i];
                    best.add(sum);
                    if (best.size() > 3) best.pollFirst();
                }
            }
        }
        return best.descendingSet().stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length; let B = [], w = 0; A.step('Test every center and size.', A.grid('grid', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) for (let s = 0; s <= Math.min(r, m - 1 - r, c, n - 1 - c); s++) { const K = s ? [] : [[r, c]]; for (let i = 0; i < s; i++) K.push([r - s + i, c + i], [r + i, c + s - i], [r + s - i, c - i], [r - i, c - s + i]); const x = K.reduce((t, [a, b]) => t + G[a][b], 0); w += K.length; B = [...new Set([...B, x])].sort((a, b) => b - a).slice(0, 3); A.step(`Center (${r}, ${c}), size ${s}: ${x}.`, A.grid('grid', G, { hl: Object.fromEntries(K.map(k => [k.join(), 'ok'])) }), A.arr('three largest', B), A.vars({ 'cells read': w })); } A.step('All rhombuses are tested.', A.arr('Result', B));
}
A.scenario('Nine cells', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
''',
)],
spec=r'''
A rhombus is a square turned by 45 degrees with its corners in cells of the grid; its sum contains only the border. A single cell is a rhombus of size 0. Return the three largest different sums in descending order, or all if there are fewer.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [20,9,8]
[[7,7,7]]                 → [7]
```

**Constraints**
* up to `50 × 50` values
''',
approach=r'''
**Two prefix tables.** `down[r][c]` adds the values along the diagonal to the lower right up to this cell, `up[r][c]` along the diagonal to the lower left. A rhombus with center `(r, c)` and size `s` has four sides; subtract the corners that are counted twice. A sorted set keeps the three largest different sums.

* Time: **O(m · n · min(m, n))** — constant work for each center and size.
* Space: **O(m · n)** — two tables.
''',
tc="n3", sc="n2",
java=r'''
public class BiggestRhombusSums {

    public int[] getBiggestThree(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] down = new int[m + 1][n + 2], up = new int[m + 1][n + 2];
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                down[r][c] = down[r - 1][c - 1] + grid[r - 1][c - 1];
                up[r][c] = up[r - 1][c + 1] + grid[r - 1][c - 1];
            }
        }
        TreeSet<Integer> best = new TreeSet<>();
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                add(best, grid[r - 1][c - 1]);
                for (int s = 1; s < Math.min(Math.min(r, m - r + 1), Math.min(c, n - c + 1)); s++) {
                    int sum = down[r][c + s] - down[r - s][c]       // top to right, without the top
                            + down[r + s][c] - down[r][c - s]       // left to bottom, without the left
                            + up[r][c - s] - up[r - s][c]           // top to left, without the top
                            + up[r + s][c] - up[r][c + s]           // right to bottom, without the right
                            + grid[r - s - 1][c - 1] - grid[r + s - 1][c - 1];
                    add(best, sum);
                }
            }
        }
        return best.descendingSet().stream().mapToInt(Integer::intValue).toArray();
    }

    private void add(TreeSet<Integer> best, int sum) {
        best.add(sum);
        if (best.size() > 3) best.pollFirst();
    }
}
''',
test=r'''
class BiggestRhombusSumsTest {

    private final BiggestRhombusSums solution = new BiggestRhombusSums();

    @Test
    void examples() {
        assertArrayEquals(new int[]{228, 216, 211}, solution.getBiggestThree(new int[][]{{3, 4, 5, 1, 3}, {3, 3, 4, 2, 3}, {20, 30, 200, 40, 10}, {1, 5, 5, 4, 1}, {4, 3, 2, 2, 5}}));
        assertArrayEquals(new int[]{20, 9, 8}, solution.getBiggestThree(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
        assertArrayEquals(new int[]{7}, solution.getBiggestThree(new int[][]{{7, 7, 7}}));
    }
}
''',
trace=r'''
function run(G) {
  const m = G.length, n = G[0].length, g = (T, r, c) => T[r]?.[c] ?? 0, D = G.map(() => []), U = G.map(() => []); let B = []; for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { D[r][c] = g(D, r - 1, c - 1) + G[r][c]; } for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) U[r][c] = g(U, r - 1, c + 1) + G[r][c]; A.step('The grid.', A.grid('grid', G)); A.step('Sums along both diagonal directions, from the top.', A.grid('to the lower right', D), A.grid('to the lower left', U)); const add = x => { B = [...new Set([...B, x])].sort((a, b) => b - a).slice(0, 3); }; G.flat().forEach(add); A.step('All single cells are rhombuses.', A.arr('three largest', B)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) for (let s = 1; s <= Math.min(r, m - 1 - r, c, n - 1 - c); s++) { const h = {}; for (let i = 0; i < s; i++) { h[`${r - s + i},${c + i}`] = 'ok'; h[`${r + i},${c + s - i}`] = 'ok'; h[`${r + s - i},${c - i}`] = 'ok'; h[`${r - i},${c - s + i}`] = 'ok'; } const x = Object.keys(h).reduce((t, k) => { const [a, b] = k.split(','); return t + G[a][b]; }, 0); add(x); A.step(`Center (${r}, ${c}), size ${s}: sides ${g(D, r, c + s) - g(D, r - s - 1, c - 1)}, ${g(D, r + s, c) - g(D, r - 1, c - s - 1)}, ${g(U, r, c - s) - g(U, r - s - 1, c + 1)}, ${g(U, r + s, c) - g(U, r - 1, c + s + 1)} without double corners: ${x}.`, A.grid('grid', G, { hl: { ...h, [`${r},${c}`]: 'cur' } }), A.arr('three largest', B)); } A.step('All rhombuses are tested.', A.arr('Result', B));
}
A.scenario('Nine cells', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Two sizes', '5 × 5', () => run([[3, 4, 5, 1, 3], [3, 3, 4, 2, 3], [20, 30, 200, 40, 10], [1, 5, 5, 4, 1], [4, 3, 2, 2, 5]]));
'''),

P(num=2028, slug="find-missing-observations", title="Find Missing Observations", diff="Medium", topic="Math", cls="MissingRolls",
idea="The missing sum is known; divide it by n and hand out the remainder.",
vname="Distribute evenly",
variants=[dict(
name="Largest value first",
idea="Give each roll as much as possible while leaving at least 1 for all others.",
approach=r'''
**Greedy.** With `left` rolls still to come after this one, take `min(6, missing - left)`. If the value is below 1 or something remains at the end, there is no solution.

* Time: **O(n + m)** — one pass over each part.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class MissingRolls {

    public int[] missingRolls(int[] rolls, int mean, int n) {
        int missing = mean * (n + rolls.length);
        for (int r : rolls) missing -= r;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            out[i] = Math.min(6, missing - (n - 1 - i));
            if (out[i] < 1) return new int[0];
            missing -= out[i];
        }
        return missing == 0 ? out : new int[0];
    }
}
''',
trace=r'''
function run(a, k, n) {
  let m = k * (n + a.length) - a.reduce((x, y) => x + y); const R = []; A.step(`The missing rolls must have the sum ${m}.`, A.arr('rolls', a), A.vars({ missing: m })); for (let i = 0; i < n; i++) { const v = Math.min(6, m - (n - 1 - i)); A.step(`Roll ${i}: ${m} minus 1 for each of the ${n - 1 - i} others allows ${m - (n - 1 - i)}, so take ${v}.`, A.arr('missing rolls', [...R, v], { hl: { [i]: v < 1 ? 'bad' : 'ok' } }), A.vars({ missing: m - v })); if (v < 1) { m = -1; break; } R.push(v); m -= v; } A.step(m ? (m > 0 ? `${m} cannot be distributed.` : 'There is not enough for everybody.') : 'Everything is distributed.', A.arr('Result', m ? [] : R, { noIdx: !!m }));
}
A.scenario('With a remainder', 'mean = 3, n = 4', () => run([1, 5, 6], 3, 4));
A.scenario('Not possible', 'mean = 6, n = 4', () => run([1, 2, 3, 4], 6, 4));
''',
)],
spec=r'''
Of `n + m` dice rolls, only the `m` values in `rolls` are known, and the average `mean` of all of them. Return `n` possible values from 1 to 6 for the missing rolls, or an empty array if there are none.

**Example**
```
[3,2,4,3], mean = 4, n = 2 → [6,6]
[1,5,6], mean = 3, n = 4   → [2,3,2,2]
[1,2,3,4], mean = 6, n = 4 → []
```

**Constraints**
* `1 <= n, m <= 10^5`
''',
approach=r'''
**Limits of the sum.** The missing rolls must add up to `mean · (n + m) - sum`. This is possible exactly if the value is between `n` and `6n`. Then every roll gets the quotient, and the first `remainder` rolls get one more.

* Time: **O(n + m)** — one pass over each part.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class MissingRolls {

    public int[] missingRolls(int[] rolls, int mean, int n) {
        int missing = mean * (n + rolls.length);
        for (int r : rolls) missing -= r;
        if (missing < n || missing > 6 * n) return new int[0];
        int[] out = new int[n];
        for (int i = 0; i < n; i++) out[i] = missing / n + (i < missing % n ? 1 : 0);
        return out;
    }
}
''',
test=r'''
class MissingRollsTest {

    private final MissingRolls solution = new MissingRolls();

    private void check(int[] rolls, int mean, int n) {
        int[] found = solution.missingRolls(rolls, mean, n);
        assertEquals(n, found.length);
        int sum = 0;
        for (int r : rolls) sum += r;
        for (int r : found) {
            assertTrue(r >= 1 && r <= 6);
            sum += r;
        }
        assertEquals(mean * (n + rolls.length), sum);
    }

    @Test
    void examples() {
        assertArrayEquals(new int[]{6, 6}, solution.missingRolls(new int[]{3, 2, 4, 3}, 4, 2));
        check(new int[]{1, 5, 6}, 3, 4);
        assertArrayEquals(new int[]{}, solution.missingRolls(new int[]{1, 2, 3, 4}, 6, 4));
        assertArrayEquals(new int[]{}, solution.missingRolls(new int[]{6, 6, 6}, 3, 1));
    }
}
''',
trace=r'''
function run(a, k, n) {
  const s = a.reduce((x, y) => x + y), t = k * (n + a.length), m = t - s; A.step(`${a.length} known rolls with the sum ${s}.`, A.arr('rolls', a)); A.step(`All ${n + a.length} rolls together: ${k} · ${n + a.length} = ${t}. Missing: ${m}.`, A.vars({ total: t, known: s, missing: m })); const o = m >= n && m <= 6 * n; A.step(`${n} rolls can have a sum from ${n} to ${6 * n}: ${m} is ${o ? 'possible' : 'not possible'}.`, A.vars({ lowest: n, highest: 6 * n, missing: m })); if (!o) { A.step('There is no solution.', A.vars({ rolls: 'none' })); A.step('Empty array.', A.text('Result', '[]', 'bad')); return; } const q = Math.floor(m / n), r = m % n; A.step(`Everyone gets ${q}, and ${r} remain${r === 1 ? 's' : ''}.`, A.arr('missing rolls', new Array(n).fill(q))); const R = [...Array(n).keys()].map(i => q + (i < r ? 1 : 0)); A.step(r ? `One more for the first ${r}.` : 'Nothing is left to distribute.', A.arr('missing rolls', R, { hl: Object.fromEntries([...Array(r).keys()].map(i => [i, 'ok'])) })); A.step('Done.', A.arr('Result', R));
}
A.scenario('With a remainder', 'mean = 3, n = 4', () => run([1, 5, 6], 3, 4));
A.scenario('Not possible', 'mean = 6, n = 4', () => run([1, 2, 3, 4], 6, 4));
'''),

P(num=3304, slug="find-the-k-th-character-in-string-game-i", title="Find the K-th Character in String Game I", diff="Easy", topic="Bit Manipulation", cls="StringGameCharacter",
idea="Each set bit of k − 1 means one jump from the second half to the first, which costs one letter.",
vname="Count the ones",
variants=[dict(
name="Build the string",
idea="Double the string until it is long enough.",
approach=r'''
**Simulation.** The length doubles with each operation, so at most `2k` letters are written.

* Time: **O(k)** — the last doubling dominates.
* Space: **O(k)** — the string.
''',
tc="n", sc="n",
java=r'''
public class StringGameCharacter {

    public char kthCharacter(int k) {
        StringBuilder word = new StringBuilder("a");
        while (word.length() < k) {
            for (int i = 0, n = word.length(); i < n; i++) {
                char c = word.charAt(i);
                word.append(c == 'z' ? 'a' : (char) (c + 1));
            }
        }
        return word.charAt(k - 1);
    }
}
''',
trace=r'''
function run(k) {
  let w = 'a'; A.step(`Double the string until it has ${k} letters.`, A.chars('word', w)); while (w.length < k) { const n = w.length, t = [...w].map(c => (c === 'z' ? 'a' : String.fromCharCode(c.charCodeAt(0) + 1))).join(''); w += t; A.step(`Append ${t}.`, A.chars('word', w, { range: [n, 2 * n - 1] }), A.vars({ length: w.length })); } A.step(`Letter number ${k}.`, A.chars('word', w, { hl: { [k - 1]: 'ok' } })); A.step(`${w[k - 1]}.`, A.text('Result', w[k - 1], 'ok'));
}
A.scenario('Four operations', 'k = 10', () => run(10));
A.scenario('Three operations', 'k = 5', () => run(5));
''',
)],
spec=r'''
Begin with `"a"`. In each operation, append the string in which every letter is replaced by its successor (`z` by `a`): `a`, `ab`, `abbc`, … Return the `k`-th letter, counted from 1.

**Example**
```
k = 5  → 'b'
k = 10 → 'c'
```

**Constraints**
* `1 <= k <= 500`
''',
approach=r'''
**Binary positions.** Count positions from 0. In a string of length `2^b`, position `p` in the second half is the successor of position `p - 2^(b-1)`. This removes the highest bit and adds 1 to the letter. So the letter is `a` plus the number of set bits of `k - 1`.

* Time: **O(log k)** — one step per bit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class StringGameCharacter {

    public char kthCharacter(int k) {
        return (char) ('a' + Integer.bitCount(k - 1) % 26);
    }
}
''',
test=r'''
class StringGameCharacterTest {

    private final StringGameCharacter solution = new StringGameCharacter();

    @Test
    void examples() {
        assertEquals('b', solution.kthCharacter(5));
        assertEquals('c', solution.kthCharacter(10));
        assertEquals('a', solution.kthCharacter(1));
        assertEquals('i', solution.kthCharacter(256));
    }
}
''',
trace=r'''
function run(k) {
  let p = k - 1, c = 0; const W = Math.max(1, p.toString(2).length), B = [...p.toString(2)]; A.step(`Position ${p} from 0, in binary ${p.toString(2)}.`, A.chars('position in binary', B)); for (let b = W - 1; b >= 0; b--) { const o = (p >> b) & 1; if (o) c++; A.step(o ? `Bit ${1 << b} is set: position ${p % (1 << (b + 1))} is in the second half of ${1 << (b + 1)}. One letter further.` : `Bit ${1 << b} is not set: first half, same letter.`, A.chars('position in binary', B, { hl: { [W - 1 - b]: o ? 'ok' : 'sel' } }), A.vars({ position: p % (1 << b), letter: String.fromCharCode(97 + c % 26) })); } const r = String.fromCharCode(97 + c % 26); A.step(`${c} set bit${c === 1 ? '' : 's'}: a + ${c} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two set bits', 'k = 10', () => run(10));
A.scenario('Many set bits', 'k = 24', () => run(24));
'''),
]
