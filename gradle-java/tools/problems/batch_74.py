PROBLEMS = [
P(num=1781, slug="sum-of-beauty-of-all-substrings", title="Sum of Beauty of All Substrings", diff="Medium", topic="Counting", cls="SubstringBeauty",
idea="Fix the start, add one letter at a time and keep 26 counters.",
vname="Extend each substring",
variants=[dict(
name="Count every substring again",
idea="Cut out each substring and count its letters from the beginning.",
approach=r'''
**Brute force.** Start and end are fixed first; a third loop counts the letters between them.

* Time: **O(n³)** — `n²` substrings with up to `n` letters.
* Space: **O(1)** — 26 counters.
''',
tc="n3", sc="1",
java=r'''
public class SubstringBeauty {

    public int beautySum(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++)
            for (int j = i; j < s.length(); j++) total += beauty(s, i, j);
        return total;
    }

    private int beauty(String s, int from, int to) {
        int[] count = new int[26];
        for (int i = from; i <= to; i++) count[s.charAt(i) - 'a']++;
        int most = 0, least = s.length();
        for (int c : count) {
            most = Math.max(most, c);
            if (c > 0) least = Math.min(least, c);
        }
        return most - least;
    }
}
''',
trace=r'''
function run(s) {
  let t = 0, w = 0; A.step('Look at every substring by itself.', A.chars('s', s)); for (let i = 0; i < s.length; i++) for (let j = i; j < s.length; j++) { const C = {}; for (const c of s.slice(i, j + 1)) { C[c] = (C[c] || 0) + 1; w++; } const v = Object.values(C), a = Math.max(...v), b = Math.min(...v); t += a - b; A.step(`"${s.slice(i, j + 1)}": ${a} − ${b} = ${a - b}.`, A.chars('s', s, { range: [i, j] }), A.map('count', C), A.vars({ total: t, 'letters counted': w })); } A.step(`Total beauty ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Few repeated letters', '"aabcb"', () => run('aabcb'));
''',
)],
spec=r'''
The beauty of a string is the count of its most frequent letter minus the count of its least frequent letter that occurs. Return the sum of the beauty of all substrings of `s`.

**Example**
```
"aabcb"   → 5
"aabcbaa" → 17
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters
''',
approach=r'''
**Reuse the counters.** Two substrings with the same start differ by one letter only, so one counter changes per step. Afterwards, look at the 26 counters for the largest and the smallest positive one.

* Time: **O(26 · n²)** — a constant amount of work for each substring.
* Space: **O(1)** — 26 counters.
''',
tc="n2", sc="1",
java=r'''
public class SubstringBeauty {

    public int beautySum(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[26];
            for (int j = i; j < s.length(); j++) {
                count[s.charAt(j) - 'a']++;
                int most = 0, least = s.length();
                for (int c : count) {
                    most = Math.max(most, c);
                    if (c > 0) least = Math.min(least, c);
                }
                total += most - least;
            }
        }
        return total;
    }
}
''',
test=r'''
class SubstringBeautyTest {

    private final SubstringBeauty solution = new SubstringBeauty();

    @Test
    void examples() {
        assertEquals(5, solution.beautySum("aabcb"));
        assertEquals(17, solution.beautySum("aabcbaa"));
        assertEquals(0, solution.beautySum("abc"));
    }
}
''',
trace=r'''
function run(s) {
  let t = 0; A.step('Fix a start and extend to the right.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { const C = {}; for (let j = i; j < s.length; j++) { C[s[j]] = (C[s[j]] || 0) + 1; const v = Object.values(C), a = Math.max(...v), b = Math.min(...v); t += a - b; if (j > i + 1) A.step(`"${s.slice(i, j + 1)}": ${a} − ${b} = ${a - b}.`, A.chars('s', s, { range: [i, j], hl: { [j]: 'cur' } }), A.map('count', C, { hl: s[j] }), A.vars({ total: t })); } } A.step(`Total beauty ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Few repeated letters', '"aabcb"', () => run('aabcb'));
A.scenario('Longer string', '"aabcbaa"', () => run('aabcbaa'));
'''),

P(num=1948, slug="delete-duplicate-folders-in-system", title="Delete Duplicate Folders in System", diff="Hard", topic="Trie", cls="DuplicateFolders",
idea="Equal subtrees get the same number, so folders are compared by a single integer.",
vname="Number the shapes",
variants=[dict(
name="Write out whole subtrees",
idea="The key of a folder is the complete text of everything inside.",
approach=r'''
**Serialization.** The text of a folder contains the texts of all subfolders in parentheses. In a deep chain, each level repeats everything below, so the texts can become long.

* Time: **O(L²)** — for deep trees, every level copies the text below it.
* Space: **O(L²)** — all the texts.
''',
tc="n2", sc="n2",
java=r'''
public class DuplicateFolders {

    private static class Folder {
        final TreeMap<String, Folder> children = new TreeMap<>();
        String text = "";
    }

    private final MyHashMap<String, Integer> count = new MyHashMap<>();

    public List<List<String>> deleteDuplicateFolder(List<List<String>> paths) {
        Folder root = new Folder();
        for (List<String> path : paths) {
            Folder folder = root;
            for (String name : path) folder = folder.children.computeIfAbsent(name, k -> new Folder());
        }
        write(root);
        List<List<String>> kept = new ArrayList<>();
        collect(root, new ArrayList<>(), kept);
        return kept;
    }

    private void write(Folder folder) {
        if (folder.children.isEmpty()) return;
        StringBuilder text = new StringBuilder();
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            write(child.getValue());
            text.append(child.getKey()).append('(').append(child.getValue().text).append(')');
        }
        folder.text = text.toString();
        count.merge(folder.text, 1, Integer::sum);
    }

    private void collect(Folder folder, List<String> path, List<List<String>> kept) {
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            if (count.getOrDefault(child.getValue().text, 0) > 1) continue;
            path.add(child.getKey());
            kept.add(new ArrayList<>(path));
            collect(child.getValue(), path, kept);
            path.removeLast();
        }
    }
}
''',
trace=r'''
function run(P) {
  const all = [...P].sort(), S = {}, C = {}; const kids = p => all.filter(q => q.startsWith(p + '/') && !q.slice(p.length + 1).includes('/')), V = h => A.arr('folders', all, { noIdx: true, hl: h }); A.step('The folders with all subfolders.', V({})); const f = p => { const k = kids(p); k.forEach(f); S[p] = k.map(q => `${q.split('/').pop()}(${S[q]})`).join(''); if (S[p]) C[S[p]] = (C[S[p]] || 0) + 1; A.step(S[p] ? `${p} contains ${S[p]}.` : `${p} is empty.`, V({ [all.indexOf(p)]: C[S[p]] > 1 ? 'bad' : 'cur' }), A.map('count of texts', C, { hl: S[p] })); }; all.filter(p => !p.includes('/')).forEach(f); const D = all.filter(p => C[S[p]] > 1), R = all.filter(p => !D.some(d => p === d || p.startsWith(d + '/'))); A.step(D.length ? `Delete ${D.join(', ')} with everything inside.` : 'All texts are different.', V(Object.fromEntries(all.map((p, i) => [i, R.includes(p) ? 'ok' : 'bad'])))); A.step(`${R.length} folder${R.length === 1 ? '' : 's'} remain.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('Two equal folders', '6 folders', () => run(['a', 'c', 'd', 'a/b', 'c/b', 'd/a']));
''',
)],
spec=r'''
Each path is a list of folder names from the root. Two folders are identical if they contain the same non-empty set of identical subfolders (their own names do not matter). All identical folders are marked together with their subfolders and then deleted once. Return the remaining paths in any order.

**Example**
```
[[a],[c],[d],[a,b],[c,b],[d,a]] → [[d],[d,a]]
[[a,b],[c,d],[c],[a]]           → all four paths
```

**Constraints**
* up to `2 * 10^4` paths, each parent folder is also given
''',
approach=r'''
**Bottom up.** Build a tree of folders with sorted children. The shape of a folder is described by the names of its children together with their shape numbers. A map gives equal descriptions the same number. Empty folders have shape 0 and never count as duplicates. Afterwards, walk from the root and skip all folders whose shape occurs more than once.

* Time: **O(L log L)** — `L` is the total length of all paths; the children are kept sorted.
* Space: **O(L)** — tree and descriptions; numbers keep these short.
''',
tc="n", sc="n",
java=r'''
public class DuplicateFolders {

    private static class Folder {
        final TreeMap<String, Folder> children = new TreeMap<>();
        int shape;
    }

    private final MyHashMap<String, Integer> shapes = new MyHashMap<>();
    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();

    public List<List<String>> deleteDuplicateFolder(List<List<String>> paths) {
        Folder root = new Folder();
        for (List<String> path : paths) {
            Folder folder = root;
            for (String name : path) folder = folder.children.computeIfAbsent(name, k -> new Folder());
        }
        number(root);
        List<List<String>> kept = new ArrayList<>();
        collect(root, new ArrayList<>(), kept);
        return kept;
    }

    private void number(Folder folder) {
        if (folder.children.isEmpty()) return;
        StringBuilder key = new StringBuilder();
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            number(child.getValue());
            key.append(child.getKey()).append(child.getValue().shape).append('/');
        }
        shapes.putIfAbsent(key.toString(), shapes.size() + 1);
        folder.shape = shapes.get(key.toString());
        count.merge(folder.shape, 1, Integer::sum);
    }

    private void collect(Folder folder, List<String> path, List<List<String>> kept) {
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            if (count.getOrDefault(child.getValue().shape, 0) > 1) continue;
            path.add(child.getKey());
            kept.add(new ArrayList<>(path));
            collect(child.getValue(), path, kept);
            path.removeLast();
        }
    }
}
''',
test=r'''
class DuplicateFoldersTest {

    private Set<List<String>> kept(String... paths) {
        List<List<String>> in = new ArrayList<>();
        for (String p : paths) in.add(List.of(p.split("/")));
        return new HashSet<>(new DuplicateFolders().deleteDuplicateFolder(in));
    }

    @Test
    void examples() {
        assertEquals(Set.of(List.of("d"), List.of("d", "a")), kept("a", "c", "d", "a/b", "c/b", "d/a"));
        assertEquals(Set.of(List.of("c"), List.of("c", "b"), List.of("a"), List.of("a", "b")), kept("a", "c", "a/b", "c/b", "a/b/x", "a/b/x/y", "w", "w/y"));
        assertEquals(4, kept("a/b", "c/d", "c", "a").size());
    }
}
''',
trace=r'''
function run(P) {
  const all = [...P].sort(), K = {}, N = {}, S = {}, C = {}; const kids = p => all.filter(q => q.startsWith(p + '/') && !q.slice(p.length + 1).includes('/')), V = h => [A.arr('folders', all, { noIdx: true, hl: h }), A.arr('shape', all.map(p => S[p] ?? ''), { noIdx: true, hl: h })]; A.step('The folders with all subfolders.', V({})); const f = p => { const k = kids(p); k.forEach(f); const i = all.indexOf(p); if (!k.length) { S[p] = 0; A.step(`${p} is empty: shape 0.`, V({ [i]: 'cur' }), A.map('shape numbers', K)); return; } const d = k.map(q => q.split('/').pop() + S[q]).join('/'), o = d in K; K[d] ??= Object.keys(K).length + 1; S[p] = K[d]; C[S[p]] = (C[S[p]] || 0) + 1; A.step(`${p} contains ${d.replaceAll('/', ', ')}: ${o ? 'known' : 'new'} shape ${S[p]}.`, V({ [i]: o ? 'bad' : 'cur' }), A.map('shape numbers', K, { hl: d })); }; all.filter(p => !p.includes('/')).forEach(f); const D = all.filter(p => C[S[p]] > 1), R = all.filter(p => !D.some(d => p === d || p.startsWith(d + '/'))); A.step(D.length ? `Shapes that occur more than once: ${D.join(', ')}. Delete them with everything inside.` : 'All shapes are different.', V(Object.fromEntries(all.map((p, i) => [i, R.includes(p) ? 'ok' : 'bad'])))); A.step(`${R.length} folder${R.length === 1 ? '' : 's'} remain.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('Two equal folders', '6 folders', () => run(['a', 'c', 'd', 'a/b', 'c/b', 'd/a']));
A.scenario('Equal folders at different depths', '8 folders', () => run(['a', 'c', 'a/b', 'c/b', 'a/b/x', 'a/b/x/y', 'w', 'w/y']));
'''),

P(num=1461, slug="check-if-a-string-contains-all-binary-codes-of-size-k", title="Check If a String Contains All Binary Codes of Size K", diff="Medium", topic="Bit Manipulation", cls="AllBinaryCodes",
idea="The code in the window is a number; one shift moves the window by one character.",
vname="Rolling number",
variants=[dict(
name="Set of substrings",
idea="Collect all substrings of length k and compare their number with 2^k.",
approach=r'''
**Hash set.** Only binary codes can occur, so it is enough to count the different ones.

* Time: **O(n · k)** — every substring is cut and hashed.
* Space: **O(2^k · k)** — the stored substrings.
''',
tc="n", sc="n",
java=r'''
public class AllBinaryCodes {

    public boolean hasAllCodes(String s, int k) {
        MyHashSet<String> codes = new MyHashSet<>();
        for (int i = 0; i + k <= s.length(); i++) codes.add(s.substring(i, i + k));
        return codes.size() == 1 << k;
    }
}
''',
trace=r'''
function run(s, k) {
  const S = new Set(); A.step(`Collect all substrings of length ${k}.`, A.chars('s', s)); for (let i = 0; i + k <= s.length; i++) { const t = s.slice(i, i + k), n = !S.has(t); S.add(t); A.step(`"${t}" is ${n ? 'new' : 'already in the set'}.`, A.chars('s', s, { range: [i, i + k - 1] }), A.arr('codes', [...S], { noIdx: true, hl: { [[...S].indexOf(t)]: n ? 'ok' : 'sel' } })); } const o = S.size === 1 << k; A.step(`${S.size} different codes, needed: ${1 << k}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('All codes occur', 'k = 2', () => run('00110110', 2));
A.scenario('A code is missing', 'k = 2', () => run('0110', 2));
''',
)],
spec=r'''
Return whether every binary code of length `k` is a substring of the binary string `s`.

**Example**
```
"00110110", k = 2 → true
"0110", k = 1     → true
"0110", k = 2     → false   (00 is missing)
```

**Constraints**
* `1 <= s.length <= 5 * 10^5`, `1 <= k <= 20`
''',
approach=r'''
**Window as an integer.** Shift the number left, add the new bit and cut off everything above `k` bits. Mark the number as seen and count new ones; there are `2^k` in total.

* Time: **O(n + 2^k)** — constant work per character.
* Space: **O(2^k)** — one mark per code. If `2^k > n`, the answer is false anyway.
''',
tc="n", sc="n",
java=r'''
public class AllBinaryCodes {

    public boolean hasAllCodes(String s, int k) {
        int codes = 1 << k, missing = codes, window = 0;
        if (s.length() - k + 1 < codes) return false;
        boolean[] seen = new boolean[codes];
        for (int i = 0; i < s.length(); i++) {
            window = (window << 1 | s.charAt(i) - '0') & codes - 1;
            if (i < k - 1 || seen[window]) continue;
            seen[window] = true;
            if (--missing == 0) return true;
        }
        return false;
    }
}
''',
test=r'''
class AllBinaryCodesTest {

    private final AllBinaryCodes solution = new AllBinaryCodes();

    @Test
    void examples() {
        assertTrue(solution.hasAllCodes("00110110", 2));
        assertTrue(solution.hasAllCodes("0110", 1));
        assertFalse(solution.hasAllCodes("0110", 2));
        assertFalse(solution.hasAllCodes("0", 20));
        assertFalse(solution.hasAllCodes("0000000000", 3));
    }
}
''',
trace=r'''
function run(s, k) {
  const M = 1 << k, S = new Array(M).fill(''); let w = 0, m = M; const V = (i, c) => [A.chars('s', s, { range: [i - k + 1, i], hl: { [i]: 'cur' } }), A.arr('seen', S, { hl: { [w]: c } }), A.vars({ window: w, missing: m })]; A.step(`There are ${M} codes of length ${k}.`, A.chars('s', s), A.arr('seen', S)); for (let i = 0; i < s.length; i++) { w = ((w << 1) | +s[i]) & (M - 1); if (i < k - 1) continue; const n = !S[w]; if (n) { S[w] = '✓'; m--; } A.step(`${s.slice(i - k + 1, i + 1)} is ${w}: ${n ? 'new' : 'already seen'}.`, V(i, n ? 'ok' : 'sel')); if (!m) break; } A.step(m ? `${m} code${m > 1 ? 's are' : ' is'} missing.` : 'All codes were found.', A.arr('seen', S, { hl: Object.fromEntries(S.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.text('Result', !m, m ? 'bad' : 'ok'));
}
A.scenario('All codes occur', 'k = 2', () => run('00110110', 2));
A.scenario('Codes are missing', 'k = 3', () => run('0011010111', 3));
'''),

P(num=473, slug="matchsticks-to-square", title="Matchsticks to Square", diff="Medium", topic="Bit Manipulation", cls="MatchstickSquare",
idea="Fill the sides one after another; the set of used sticks already determines how full the current side is.",
vname="DP over used sticks",
variants=[dict(
name="Try a side for each stick",
idea="Place the longest sticks first and go back when a side becomes too long.",
approach=r'''
**Backtracking.** Long sticks first make wrong ways fail early. If two sides are equally full, trying the second one brings nothing new.

* Time: **O(4^n)** — four sides for each stick, far fewer with the two tricks.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class MatchstickSquare {

    public boolean makesquare(int[] matchsticks) {
        int total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        int[] sorted = matchsticks.clone();
        Arrays.sort(sorted);
        return place(sorted, sorted.length - 1, new int[4], total / 4);
    }

    private boolean place(int[] sticks, int i, int[] sides, int length) {
        if (i < 0) return true; // the total fits, so all sides are full
        for (int s = 0; s < 4; s++) {
            boolean sameAsBefore = false;
            for (int p = 0; p < s; p++) sameAsBefore |= sides[p] == sides[s];
            if (sameAsBefore || sides[s] + sticks[i] > length) continue;
            sides[s] += sticks[i];
            if (place(sticks, i - 1, sides, length)) return true;
            sides[s] -= sticks[i];
        }
        return false;
    }
}
''',
trace=r'''
function run(a) {
  const t = a.reduce((x, y) => x + y), L = t / 4, S = [0, 0, 0, 0], b = a.slice().sort((x, y) => y - x); A.step(`Sort the sticks, longest first. Each side needs ${L}.`, A.arr('sticks', b)); const f = i => { if (i === b.length) return true; for (let s = 0; s < 4; s++) { if (S.indexOf(S[s]) < s || S[s] + b[i] > L) continue; S[s] += b[i]; A.step(`Stick ${b[i]} goes to side ${s}.`, A.arr('sticks', b, { hl: { [i]: 'cur' } }), A.arr('sides', S, { hl: { [s]: S[s] === L ? 'ok' : 'cur' } })); if (f(i + 1)) return true; S[s] -= b[i]; A.step(`Take ${b[i]} back from side ${s}.`, A.arr('sticks', b, { hl: { [i]: 'bad' } }), A.arr('sides', S)); } return false; }; const o = f(0); A.step(o ? 'All sides are full.' : 'No distribution works.', A.arr('sides', S), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('A square', '[1,1,2,2,2]', () => run([1, 1, 2, 2, 2]));
A.scenario('Going back is needed', '[1,1,2,3,3,4,4,2]', () => run([1, 1, 2, 3, 3, 4, 4, 2]));
''',
)],
spec=r'''
All matchsticks must be used exactly once, without breaking, to form one square. Return whether this is possible.

**Example**
```
[1,1,2,2,2] → true
[3,3,3,3,4] → false
```

**Constraints**
* `1 <= n <= 15`, lengths up to `10^8`
''',
approach=r'''
**Bitmask DP.** The sum of the used sticks modulo the side length is the filled part of the current side. `filled[mask]` is this value, or -1 if the set cannot be placed without crossing a corner. From each reachable set, add every stick that still fits.

* Time: **O(n · 2^n)** — `n` sticks for each set.
* Space: **O(2^n)** — one value per set.
''',
tc="exp", sc="exp",
java=r'''
public class MatchstickSquare {

    public boolean makesquare(int[] matchsticks) {
        int n = matchsticks.length, total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        int side = total / 4;
        int[] filled = new int[1 << n];
        Arrays.fill(filled, -1);
        filled[0] = 0;
        for (int mask = 0; mask < 1 << n; mask++) {
            if (filled[mask] < 0) continue;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) == 1 || filled[mask] + matchsticks[i] > side) continue;
                filled[mask | 1 << i] = (filled[mask] + matchsticks[i]) % side;
            }
        }
        return filled[(1 << n) - 1] == 0;
    }
}
''',
test=r'''
class MatchstickSquareTest {

    private final MatchstickSquare solution = new MatchstickSquare();

    @Test
    void examples() {
        assertTrue(solution.makesquare(new int[]{1, 1, 2, 2, 2}));
        assertFalse(solution.makesquare(new int[]{3, 3, 3, 3, 4}));
        assertFalse(solution.makesquare(new int[]{1, 2, 3}));
        assertTrue(solution.makesquare(new int[]{5, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, t = a.reduce((x, y) => x + y), s = t / 4; A.step(`Total length ${t}.`, A.arr('sticks', a)); if (t % 4) { A.step(`${t} is not a multiple of 4.`, A.text('Result', false, 'bad')); return; } const F = { 0: 0 }; let c = 0; A.step(`Each side must have length ${s}.`, A.arr('sticks', a)); for (let m = 0; m < 1 << n; m++) { if (!(m in F)) continue; const N = []; for (let i = 0; i < n; i++) if (!((m >> i) & 1) && F[m] + a[i] <= s) { F[m | (1 << i)] = (F[m] + a[i]) % s; N.push(a[i]); } c++; A.step(`This set fills ${F[m]} of the current side. ${N.length ? `Fitting: ${N.join(', ')}` : m === (1 << n) - 1 ? 'All sticks are used' : 'No other stick fits'}.`, A.arr('sticks', a, { hl: Object.fromEntries(a.map((_, i) => [i, (m >> i) & 1 ? 'ok' : a[i] + F[m] <= s ? 'cur' : ''])) }), A.vars({ filled: F[m], 'reachable sets': Object.keys(F).length })); } const o = F[(1 << n) - 1] === 0; A.step(o ? 'The set of all sticks is reachable.' : 'The set of all sticks is not reachable.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('A square', '[1,1,2,2,2]', () => run([1, 1, 2, 2, 2]));
A.scenario('Sides do not work out', '[3,3,3,3,4]', () => run([3, 3, 3, 3, 4]));
'''),

P(num=1857, slug="largest-color-value-in-a-directed-graph", title="Largest Color Value in a Directed Graph", diff="Hard", topic="Graph General", cls="LargestColorValue",
idea="For each node and color, keep the largest count on any path that ends there.",
vname="Topological order with 26 counters",
variants=[dict(
name="Depth-first search with memory",
idea="The counters of a node follow from those of its successors.",
approach=r'''
**Three states.** A node is new, on the current path, or finished. Meeting a node on the current path again means a cycle. A finished node keeps the largest count of each color on any path that starts there.

* Time: **O(26 · (n + m))** — each edge once.
* Space: **O(26 · n + m)** — counters, lists and up to `n` recursive calls (very deep graphs may need a larger stack).
''',
tc="n", sc="n",
java=r'''
public class LargestColorValue {

    private List<List<Integer>> next;
    private int[][] count;
    private int[] state; // 0 new, 1 on the path, 2 finished

    public int largestPathValue(String colors, int[][] edges) {
        int n = colors.length(), best = 0;
        next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) next.get(e[0]).add(e[1]);
        count = new int[n][26];
        state = new int[n];
        for (int u = 0; u < n; u++) {
            if (!visit(u, colors)) return -1;
            for (int c : count[u]) best = Math.max(best, c);
        }
        return best;
    }

    private boolean visit(int u, String colors) {
        if (state[u] > 0) return state[u] == 2;
        state[u] = 1;
        for (int v : next.get(u)) {
            if (!visit(v, colors)) return false;
            for (int c = 0; c < 26; c++) count[u][c] = Math.max(count[u][c], count[v][c]);
        }
        count[u][colors.charAt(u) - 'a']++;
        state[u] = 2;
        return true;
    }
}
''',
trace=r'''
function run(s, E, P) {
  const n = s.length, K = [...new Set(s)].sort(), C = [...s].map(() => K.map(() => 0)), S = {}; const G = h => A.graph('graph', [...s].map((c, i) => ({ id: i, label: `${i}: ${c}`, x: P[i][0], y: P[i][1] })), E, { directed: true, hl: { ...S, ...h } }), T = () => A.grid(`counts of ${K.join(', ')} per node`, C); A.step('Follow the edges as deep as possible.', G({})); const f = u => { if (S[u]) { if (S[u] === 'sel') A.step(`Node ${u} is already on the current path: cycle.`, G({ [u]: 'bad' })); return S[u] === 'ok'; } S[u] = 'sel'; A.step(`Enter node ${u}.`, G({ [u]: 'cur' }), T()); for (const [a, v] of E) { if (a !== u) continue; if (!f(v)) return false; K.forEach((_, c) => (C[u][c] = Math.max(C[u][c], C[v][c]))); } C[u][K.indexOf(s[u])]++; S[u] = 'ok'; A.step(`Node ${u} is finished: ${K.map((c, k) => `${C[u][k]} ${c}`).join(', ')}.`, G({}), T()); return true; }; for (let u = 0; u < n; u++) if (!f(u)) { A.step('No value exists.', A.text('Result', -1, 'bad')); return; } const b = Math.max(...C.flat()); A.step(`Best value ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two ways from the start', '"abaca"', () => run('abaca', [[0, 1], [0, 2], [2, 3], [3, 4]], [[40, 90], [140, 30], [140, 150], [240, 150], [340, 150]]));
A.scenario('A cycle', '"abaa"', () => run('abaa', [[0, 1], [1, 2], [2, 3], [3, 1]], [[40, 90], [140, 90], [240, 30], [240, 150]]));
''',
)],
spec=r'''
Each node of a directed graph has a color (a letter). The value of a path is the count of its most frequent color. Return the largest value of any path, or `-1` if the graph contains a cycle.

**Example**
```
"abaca", [[0,1],[0,2],[2,3],[3,4]] → 3   (0 → 2 → 3 → 4 has three a)
"a", [[0,0]]                       → -1
```

**Constraints**
* up to `10^5` nodes and edges
''',
approach=r'''
**Kahn's algorithm with DP.** Process a node only when all its predecessors are done. Then its counters are final: add its own color and pass the maximum of each color to all successors. If not all nodes are processed, there is a cycle.

* Time: **O(26 · (n + m))** — 26 counters per edge.
* Space: **O(26 · n + m)** — counters and adjacency lists.
''',
tc="n", sc="n",
java=r'''
public class LargestColorValue {

    public int largestPathValue(String colors, int[][] edges) {
        int n = colors.length(), done = 0, best = 0;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        int[] open = new int[n];
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            open[e[1]]++;
        }
        int[][] count = new int[n][26];
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (open[i] == 0) queue.add(i);
        while (!queue.isEmpty()) {
            int u = queue.poll();
            done++;
            best = Math.max(best, ++count[u][colors.charAt(u) - 'a']);
            for (int v : next.get(u)) {
                for (int c = 0; c < 26; c++) count[v][c] = Math.max(count[v][c], count[u][c]);
                if (--open[v] == 0) queue.add(v);
            }
        }
        return done == n ? best : -1;
    }
}
''',
test=r'''
class LargestColorValueTest {

    private final LargestColorValue solution = new LargestColorValue();

    @Test
    void examples() {
        assertEquals(3, solution.largestPathValue("abaca", new int[][]{{0, 1}, {0, 2}, {2, 3}, {3, 4}}));
        assertEquals(-1, solution.largestPathValue("a", new int[][]{{0, 0}}));
        assertEquals(1, solution.largestPathValue("abc", new int[][]{}));
        assertEquals(2, solution.largestPathValue("aabb", new int[][]{{0, 2}, {1, 2}, {2, 3}}));
        assertEquals(-1, solution.largestPathValue("aaaa", new int[][]{{0, 1}, {1, 2}, {2, 1}, {2, 3}}));
    }
}
''',
trace=r'''
function run(s, E, P) {
  const n = s.length, K = [...new Set(s)].sort(), C = [...s].map(() => K.map(() => 0)), O = [...s].map((_, v) => E.filter(e => e[1] === v).length), q = O.flatMap((x, i) => (x ? [] : [i])), D = {}; let b = 0, d = 0; const G = h => A.graph('graph', [...s].map((c, i) => ({ id: i, label: `${i}: ${c}`, x: P[i][0], y: P[i][1] })), E, { directed: true, hl: { ...D, ...h } }), T = u => A.grid(`counts of ${K.join(', ')} per node`, C, { hl: u < 0 ? {} : Object.fromEntries(K.map((_, k) => [`${u},${k}`, 'cur'])) }); A.step('Nodes without open predecessors can start.', G({}), A.arr('queue', q, { noIdx: true })); while (q.length) { const u = q.shift(); d++; const k = K.indexOf(s[u]); C[u][k]++; b = Math.max(b, C[u][k]); const N = E.filter(e => e[0] === u).map(e => e[1]); for (const v of N) { K.forEach((_, c) => (C[v][c] = Math.max(C[v][c], C[u][c]))); if (!--O[v]) q.push(v); } A.step(`Node ${u}: add its color ${s[u]}${N.length ? ` and pass the counts to ${N.join(', ')}` : ''}.`, G({ [u]: 'cur' }), T(u), A.arr('queue', q, { noIdx: true }), A.vars({ best: b })); D[u] = 'ok'; } A.step(d === n ? `All nodes are done. Best value ${b}.` : 'The other nodes wait for each other: there is a cycle.', G({}), T(-1)); A.step('Finished.', A.text('Result', d === n ? b : -1, d === n ? 'ok' : 'bad'));
}
A.scenario('Two ways from the start', '"abaca"', () => run('abaca', [[0, 1], [0, 2], [2, 3], [3, 4]], [[40, 90], [140, 30], [140, 150], [240, 150], [340, 150]]));
A.scenario('A cycle', '"abaa"', () => run('abaa', [[0, 1], [1, 2], [2, 3], [3, 1]], [[40, 90], [140, 90], [240, 30], [240, 150]]));
'''),

P(num=2302, slug="count-subarrays-with-score-less-than-k", title="Count Subarrays With Score Less Than K", diff="Hard", topic="Sliding Window", cls="ScoreBelowK",
idea="All numbers are positive, so a shorter window always has a lower score.",
vname="Shrink while the score is too high",
variants=[dict(
name="Prefix sums and binary search",
idea="For each end, search the first start whose score is low enough.",
approach=r'''
**Monotone scores.** With a fixed end, the score falls when the start moves to the right. Prefix sums give each score in constant time, so bisection finds the first valid start.

* Time: **O(n log n)** — one search per end.
* Space: **O(n)** — the prefix sums.
''',
tc="nlogn", sc="n",
java=r'''
public class ScoreBelowK {

    public long countSubarrays(int[] nums, long k) {
        long[] prefix = new long[nums.length + 1];
        long total = 0;
        for (int end = 1; end <= nums.length; end++) {
            prefix[end] = prefix[end - 1] + nums[end - 1];
            int lo = 0, hi = end;
            while (lo < hi) {
                int start = (lo + hi) >>> 1;
                if ((prefix[end] - prefix[start]) * (end - start) < k) hi = start;
                else lo = start + 1;
            }
            total += end - lo;
        }
        return total;
    }
}
''',
trace=r'''
function run(a, k) {
  const P = [0]; a.forEach(x => P.push(P.at(-1) + x)); let t = 0; A.step('Prefix sums give the sum of any subarray.', A.arr('nums', a), A.arr('prefix', P)); for (let e = 1; e <= a.length; e++) { let l = 0, h = e; const T = []; while (l < h) { const m = (l + h) >> 1, c = (P[e] - P[m]) * (e - m); T.push(`start ${m} has ${c}`); if (c < k) h = m; else l = m + 1; } t += e - l; A.step(`End ${e - 1}: ${T.join(', ')}. ${e - l ? `Valid from ${l} on` : 'No valid start'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(e - l).keys()].map(i => [l + i, 'ok'])), ...(e - l ? {} : { [e - 1]: 'bad' }) } }), A.arr('prefix', P, { hl: { [e]: 'cur', [l]: 'cur' } }), A.vars({ total: t })); } A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Binary search per end', 'k = 10', () => run([2, 1, 4, 3, 5], 10));
''',
)],
spec=r'''
The score of a subarray is its sum times its length. Return the number of subarrays with a score strictly less than `k`.

**Example**
```
[2,1,4,3,5], k = 10 → 6
[1,1,1], k = 5      → 5
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^15`
''',
approach=r'''
**Longest valid window for each end.** Add the number at the right end, then remove numbers on the left while the score is at least `k`. Every start inside the window gives a valid subarray with this end, so add the window length.

* Time: **O(n)** — each number enters and leaves at most once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ScoreBelowK {

    public long countSubarrays(int[] nums, long k) {
        long sum = 0, total = 0;
        for (int left = 0, right = 0; right < nums.length; right++) {
            sum += nums[right];
            while (sum * (right - left + 1) >= k) sum -= nums[left++];
            total += right - left + 1;
        }
        return total;
    }
}
''',
test=r'''
class ScoreBelowKTest {

    private final ScoreBelowK solution = new ScoreBelowK();

    @Test
    void examples() {
        assertEquals(6L, solution.countSubarrays(new int[]{2, 1, 4, 3, 5}, 10));
        assertEquals(5L, solution.countSubarrays(new int[]{1, 1, 1}, 5));
        assertEquals(0L, solution.countSubarrays(new int[]{3, 4}, 1));
    }
}
''',
trace=r'''
function run(a, k) {
  let l = 0, s = 0, t = 0; const V = (r, c) => [A.arr('nums', a, { range: [l, r], hl: { [r]: c } }), A.vars({ sum: s, length: r - l + 1, score: s * (r - l + 1), total: t })]; A.step(`Scores must be below ${k}.`, A.arr('nums', a)); a.forEach((x, r) => { s += x; const o = s * (r - l + 1) < k; A.step(`Add ${x}: score ${s} · ${r - l + 1} = ${s * (r - l + 1)}${o ? '' : ', too high'}.`, V(r, o ? 'ok' : 'bad')); while (s * (r - l + 1) >= k) { s -= a[l++]; } const n = r - l + 1; t += n; A.step(o ? `${n} subarray${n > 1 ? 's end' : ' ends'} here.` : n ? `Shrink to score ${s} · ${n} = ${s * n}: ${n} subarray${n > 1 ? 's end' : ' ends'} here.` : `${x} alone is already too much.`, V(r, n ? 'ok' : 'bad')); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Window shrinks', 'k = 10', () => run([2, 1, 4, 3, 5], 10));
A.scenario('One number is too large', 'k = 12', () => run([2, 3, 15, 1, 1, 1], 12));
'''),

P(num=2040, slug="kth-smallest-product-of-two-sorted-arrays", title="Kth Smallest Product of Two Sorted Arrays", diff="Hard", topic="Binary Search", cls="KthProduct",
idea="Count how many products are at most v; the smallest v with at least k of them is the answer.",
vname="Search the value",
variants=[dict(
name="Sort all products",
idea="Compute every product and sort.",
approach=r'''
**Brute force.** Simple and correct, but with two large arrays there are billions of products.

* Time: **O(n · m · log(n · m))** — sorting all products.
* Space: **O(n · m)** — all products.
''',
tc="n2", sc="n2",
java=r'''
public class KthProduct {

    public long kthSmallestProduct(int[] nums1, int[] nums2, long k) {
        long[] products = new long[nums1.length * nums2.length];
        int i = 0;
        for (long a : nums1) for (int b : nums2) products[i++] = a * b;
        Arrays.sort(products);
        return products[(int) k - 1];
    }
}
''',
trace=r'''
function run(a, b, k) {
  const P = []; A.step('Compute all products.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { b.forEach(y => P.push(x * y + 0)); A.step(`Products with ${x}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('products', P, { hl: Object.fromEntries(b.map((_, j) => [P.length - 1 - j, 'cur'])) })); }); P.sort((x, y) => x - y); A.step('Sort them.', A.arr('products', P)); A.step(`Number ${k} from the left is ${P[k - 1]}.`, A.arr('products', P, { hl: { [k - 1]: 'ok' } }), A.text('Result', P[k - 1], 'ok'));
}
A.scenario('With a zero', 'k = 6', () => run([-4, -2, 0, 3], [2, 4], 6));
''',
)],
spec=r'''
Both arrays are sorted and may contain negative numbers. Return the `k`-th smallest of all products `nums1[i] * nums2[j]` (`k` starts at 1).

**Example**
```
[2,5], [3,4], k = 2                → 8
[-4,-2,0,3], [2,4], k = 6          → 0
[-2,-1,0,1,2], [-3,-1,2,4,5], k = 3 → -6
```

**Constraints**
* up to `5 * 10^4` numbers each, values from `-10^5` to `10^5`
''',
approach=r'''
**Two nested searches.** The count of products `<= v` never falls when `v` rises, so bisect over `v`. For a fixed number `a`, the products with the sorted `nums2` are sorted too: rising for `a >= 0`, falling for `a < 0`. So a second binary search finds how many of them are at most `v`.

* Time: **O(n · log m · log R)** — `R` is the range of the products, about `2 · 10^10`.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class KthProduct {

    public long kthSmallestProduct(int[] nums1, int[] nums2, long k) {
        long lo = -10_000_000_000L, hi = 10_000_000_000L;
        while (lo < hi) {
            long v = lo + (hi - lo) / 2;
            if (count(nums1, nums2, v) >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }

    private long count(int[] nums1, int[] nums2, long v) {
        long total = 0;
        for (long a : nums1) {
            int lo = 0, hi = nums2.length; // first index where "product <= v" changes
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (a * nums2[mid] <= v == a >= 0) lo = mid + 1;
                else hi = mid;
            }
            total += a >= 0 ? lo : nums2.length - lo;
        }
        return total;
    }
}
''',
test=r'''
class KthProductTest {

    private final KthProduct solution = new KthProduct();

    @Test
    void examples() {
        assertEquals(8L, solution.kthSmallestProduct(new int[]{2, 5}, new int[]{3, 4}, 2));
        assertEquals(0L, solution.kthSmallestProduct(new int[]{-4, -2, 0, 3}, new int[]{2, 4}, 6));
        assertEquals(-6L, solution.kthSmallestProduct(new int[]{-2, -1, 0, 1, 2}, new int[]{-3, -1, 2, 4, 5}, 3));
        assertEquals(10000000000L, solution.kthSmallestProduct(new int[]{-100000, 100000}, new int[]{-100000, 100000}, 4));
    }
}
''',
trace=r'''
function run(a, b, k) {
  const G = a.map(x => b.map(y => x * y + 0)), F = G.flat(); let l = Math.min(...F), h = Math.max(...F); A.step('All products, only shown here for orientation. Rows: nums1, columns: nums2.', A.arr('nums1', a), A.arr('nums2', b), A.grid('products', G)); A.step(`The answer is between ${l} and ${h}.`, A.vars({ lo: l, hi: h, k })); while (l < h) { const v = l + Math.floor((h - l) / 2), H = {}; let c = 0; G.forEach((r, i) => r.forEach((x, j) => { if (x <= v) { c++; H[`${i},${j}`] = 'ok'; } })); const o = c >= k; A.step(`${c} product${c === 1 ? ' is' : 's are'} at most ${v}: ${o ? `enough, the answer is ${v} or lower` : `too few, the answer is higher`}.`, A.grid('products', G, { hl: H }), A.vars({ v, lo: o ? l : v + 1, hi: o ? v : h, k })); if (o) h = v; else l = v + 1; } A.step(`Product number ${k} is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Positive numbers', 'k = 2', () => run([2, 5], [3, 4], 2));
A.scenario('Negative numbers', 'k = 3', () => run([-2, -1, 0, 1, 2], [-3, -1, 2, 4, 5], 3));
'''),

P(num=837, slug="new-21-game", title="New 21 Game", diff="Medium", topic="Sliding Window", cls="TwentyOneGame",
idea="The probability of reaching i points is the average of a window of earlier probabilities.",
vname="Sum of the last probabilities",
variants=[dict(
name="Average over all draws",
idea="Go backwards and try every possible next number.",
approach=r'''
**Direct DP.** `win[p]` is the probability of a good end with `p` points. For `p >= k`, it is 1 or 0. For fewer points, it is the average of the next `maxPts` values.

* Time: **O(k · maxPts)** — all draws for each state.
* Space: **O(k + maxPts)** — all reachable numbers of points.
''',
tc="n2", sc="n",
java=r'''
public class TwentyOneGame {

    public double new21Game(int n, int k, int maxPts) {
        double[] win = new double[k + maxPts];
        for (int p = k; p < win.length; p++) win[p] = p <= n ? 1 : 0;
        for (int p = k - 1; p >= 0; p--) {
            for (int draw = 1; draw <= maxPts; draw++) win[p] += win[p + draw];
            win[p] /= maxPts;
        }
        return win[0];
    }
}
''',
trace=r'''
function run(n, k, m) {
  const W = new Array(k + m).fill(0), f = x => +x.toFixed(3); for (let p = k; p < k + m; p++) W[p] = p <= n ? 1 : 0; const S = i => W.map((x, p) => (p < i ? '' : f(x))); A.step(`From ${k} points on, the game is over: good up to ${n}.`, A.arr('win', S(k), { hl: Object.fromEntries(W.flatMap((x, p) => (p < k ? [] : [[p, x ? 'ok' : 'bad']]))) })); for (let p = k - 1; p >= 0; p--) { for (let d = 1; d <= m; d++) W[p] += W[p + d]; const s = f(W[p]); W[p] /= m; A.step(`${p} points: ${s} / ${m} = ${f(W[p])}.`, A.arr('win', S(p), { range: [p + 1, p + m], hl: { [p]: 'cur' } })); } A.step(`Probability ${f(W[0])}.`, A.text('Result', f(W[0]), 'ok'));
}
A.scenario('Short game', 'n = 7, k = 5, maxPts = 4', () => run(7, 5, 4));
''',
)],
spec=r'''
Alice starts with 0 points and draws numbers from `1` to `maxPts`, all equally likely, while she has fewer than `k` points. Return the probability that she ends with at most `n` points.

**Example**
```
n = 10, k = 1, maxPts = 10  → 1.0
n = 6, k = 1, maxPts = 10   → 0.6
n = 21, k = 17, maxPts = 10 → 0.73278
```

**Constraints**
* `0 <= k <= n <= 10^4`, `1 <= maxPts <= 10^4`
''',
approach=r'''
**Forward DP with a window.** `reach[i]` is the probability of having exactly `i` points at some time. It is the sum of `reach[j]` for all `j < k` from which one draw leads to `i`, divided by `maxPts`. From `i` to `i + 1`, this window gains one value and loses one. The end states are `k … n`.

* Time: **O(n)** — constant work per number of points.
* Space: **O(n)** — the probabilities.
''',
tc="n", sc="n",
java=r'''
public class TwentyOneGame {

    public double new21Game(int n, int k, int maxPts) {
        if (k == 0) return 1;
        double[] reach = new double[n + 1];
        reach[0] = 1;
        double window = 1, result = 0;
        for (int i = 1; i <= n; i++) {
            reach[i] = window / maxPts;
            if (i < k) window += reach[i];
            else result += reach[i];
            if (i >= maxPts && i - maxPts < k) window -= reach[i - maxPts];
        }
        return result;
    }
}
''',
test=r'''
class TwentyOneGameTest {

    private final TwentyOneGame solution = new TwentyOneGame();

    @Test
    void examples() {
        assertEquals(1.0, solution.new21Game(10, 1, 10), 1e-5);
        assertEquals(0.6, solution.new21Game(6, 1, 10), 1e-5);
        assertEquals(0.73278, solution.new21Game(21, 17, 10), 1e-5);
        assertEquals(1.0, solution.new21Game(0, 0, 1), 1e-5);
    }
}
''',
trace=r'''
function run(n, k, m) {
  const R = new Array(n + 1).fill(''), f = x => +x.toFixed(3); const Q = [1]; let w = 1, r = 0; R[0] = 1; A.step(`Alice draws while she has fewer than ${k} points. She starts with 0.`, A.arr('reach', R, { hl: { 0: 'ok' } }), A.vars({ window: 1 })); for (let i = 1; i <= n; i++) { const a = Math.max(0, i - m), b = Math.min(k, i) - 1; Q[i] = w / m; R[i] = f(Q[i]); if (i < k) w += Q[i]; else r += Q[i]; const W = f(Q.slice(a, b + 1).reduce((x, y) => x + y, 0)); A.step(`${i} points: from ${a === b ? a : `${a} to ${b}`}, ${W} / ${m} = ${R[i]}.${i >= k ? ' Alice stops here.' : ''}`, A.arr('reach', R, { range: [a, b], hl: { [i]: i < k ? 'cur' : 'ok' } }), A.vars({ result: f(r) })); if (i >= m && i - m < k) w -= Q[i - m]; } A.step(`Probability ${f(r)}.`, A.text('Result', f(r), 'ok'));
}
A.scenario('Short game', 'n = 7, k = 5, maxPts = 4', () => run(7, 5, 4));
A.scenario('One draw', 'n = 6, k = 1, maxPts = 10', () => run(6, 1, 10));
'''),

P(num=1000, slug="minimum-cost-to-merge-stones", title="Minimum Cost to Merge Stones", diff="Hard", topic="Multidimensional DP", cls="MergeStones",
idea="For each interval, the number of piles that remain is fixed; only the cost must be minimized.",
vname="Merge as far as possible",
variants=[dict(
name="Number of piles as a state",
idea="Ask for the cost to turn an interval into exactly m piles.",
approach=r'''
**Recursion with memory.** One pile: first make `k` piles, then merge them. Several piles: the left part becomes one pile, the rest `m - 1` piles. This follows the rules directly, with one dimension more.

* Time: **O(n³)** — `n² · k` states with `n / k` split positions.
* Space: **O(n² · k)** — the memory.
''',
tc="n3", sc="n3",
java=r'''
public class MergeStones {

    private static final int NONE = 1_000_000;
    private int[] prefix;
    private Integer[][][] memo;
    private int k;

    public int mergeStones(int[] stones, int k) {
        int n = stones.length;
        this.k = k;
        prefix = new int[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + stones[i];
        memo = new Integer[n][n][k + 1];
        int cost = piles(0, n - 1, 1);
        return cost >= NONE ? -1 : cost;
    }

    private int piles(int i, int j, int m) {
        if (i == j) return m == 1 ? 0 : NONE;
        if (m > j - i + 1) return NONE;
        if (memo[i][j][m] != null) return memo[i][j][m];
        int best = NONE;
        if (m == 1) best = Math.min(NONE, piles(i, j, k) + prefix[j + 1] - prefix[i]);
        else for (int mid = i; mid < j; mid += k - 1) best = Math.min(best, piles(i, mid, 1) + piles(mid + 1, j, m - 1));
        return memo[i][j][m] = best;
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, M = {}, N = 1e6, P = [0]; a.forEach(x => P.push(P.at(-1) + x)); A.step(`Cost to turn piles 0 to ${n - 1} into one pile?`, A.arr('stones', a)); const f = (i, j, m) => { if (i === j) return m === 1 ? 0 : N; if (m > j - i + 1) return N; const q = `${i}–${j} into ${m}`; if (q in M) return M[q]; let b = N; if (m === 1) b = Math.min(N, f(i, j, k) + P[j + 1] - P[i]); else for (let c = i; c < j; c += k - 1) b = Math.min(b, f(i, c, 1) + f(c + 1, j, m - 1)); M[q] = b; if (b < N) A.step(m === 1 ? `Piles ${i} to ${j}: ${k} piles cost ${b - P[j + 1] + P[i]}, the merge ${P[j + 1] - P[i]}, together ${b}.` : `Piles ${i} to ${j} into ${m} piles: ${b}.`, A.arr('stones', a, { range: [i, j] }), A.map('memory', Object.fromEntries(Object.entries(M).filter(e => e[1] < N)), { hl: q })); return b; }; const r = f(0, n - 1, 1); A.step(r < N ? `Lowest cost ${r}.` : 'Impossible.', A.text('Result', r < N ? r : -1, r < N ? 'ok' : 'bad'));
}
A.scenario('Groups of three', 'k = 3', () => run([3, 5, 1, 2, 6], 3));
''',
)],
spec=r'''
One move merges exactly `k` neighbouring piles into one and costs the number of stones in them. Return the lowest total cost to get a single pile, or `-1`.

**Example**
```
[3,2,4,1], k = 2   → 20
[3,2,4,1], k = 3   → -1
[3,5,1,2,6], k = 3 → 25
```

**Constraints**
* up to `30` piles, `2 <= k <= 30`
''',
approach=r'''
**Interval DP.** Each move removes `k - 1` piles, so one pile is possible only if `(n - 1) % (k - 1) == 0`. `cost[i][j]` is the lowest cost to reduce the interval as far as possible. Split it so that the left part becomes exactly one pile: its length is 1, k, 2k-1, …. If the whole interval can become one pile, add one last merge with the sum of all its stones.

* Time: **O(n³ / k)** — intervals times split positions.
* Space: **O(n²)** — the table.
''',
tc="n3", sc="n2",
java=r'''
public class MergeStones {

    public int mergeStones(int[] stones, int k) {
        int n = stones.length;
        if ((n - 1) % (k - 1) != 0) return -1;
        int[] prefix = new int[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + stones[i];
        int[][] cost = new int[n][n];
        for (int width = k - 1; width < n; width++) {
            for (int i = 0; i + width < n; i++) {
                int j = i + width;
                cost[i][j] = Integer.MAX_VALUE;
                for (int mid = i; mid < j; mid += k - 1) cost[i][j] = Math.min(cost[i][j], cost[i][mid] + cost[mid + 1][j]);
                if (width % (k - 1) == 0) cost[i][j] += prefix[j + 1] - prefix[i];
            }
        }
        return cost[0][n - 1];
    }
}
''',
test=r'''
class MergeStonesTest {

    private final MergeStones solution = new MergeStones();

    @Test
    void examples() {
        assertEquals(20, solution.mergeStones(new int[]{3, 2, 4, 1}, 2));
        assertEquals(-1, solution.mergeStones(new int[]{3, 2, 4, 1}, 3));
        assertEquals(25, solution.mergeStones(new int[]{3, 5, 1, 2, 6}, 3));
        assertEquals(0, solution.mergeStones(new int[]{7}, 5));
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length; A.step(`Merge ${k} neighbouring piles per move.`, A.arr('stones', a)); if ((n - 1) % (k - 1)) { A.step(`Each move removes ${k - 1} piles, but ${n - 1} must disappear.`, A.arr('stones', a)); for (let m = n; m >= 1; m -= k - 1) A.step(`${m} piles${m < k ? ': no further move is possible' : ''}.`, A.vars({ piles: m, k })); A.step('One pile is impossible.', A.text('Result', -1, 'bad')); return; } const C = a.map(() => a.map(() => 0)), S = () => C.map((r, i) => r.map((x, j) => (j < i ? '' : x))); for (let w = k - 1; w < n; w++) for (let i = 0; i + w < n; i++) { const j = i + w; let b = Infinity, y = i; for (let m = i; m < j; m += k - 1) if (C[i][m] + C[m + 1][j] < b) { b = C[i][m] + C[m + 1][j]; y = m; } const s = w % (k - 1) ? 0 : a.slice(i, j + 1).reduce((x, z) => x + z); C[i][j] = b + s; A.step(`Piles ${i} to ${j}: split after ${y}, ${C[i][y]} + ${C[y + 1][j]}${s ? `, plus the last merge ${s}` : ', no complete merge'} = ${C[i][j]}.`, A.arr('stones', a, { range: [i, j] }), A.grid('cost', S(), { hl: { [`${i},${j}`]: 'cur', [`${i},${y}`]: 'ok', [`${y + 1},${j}`]: 'ok' } })); } A.step(`Lowest cost ${C[0][n - 1]}.`, A.text('Result', C[0][n - 1], 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([3, 2, 4, 1], 2));
A.scenario('Groups of three', 'k = 3', () => run([3, 5, 1, 2, 6], 3));
A.scenario('Number of piles does not fit', 'k = 3', () => run([3, 2, 4, 1], 3));
'''),

P(num=2866, slug="beautiful-towers-ii", title="Beautiful Towers II", diff="Medium", topic="Monotonic Stack", cls="BeautifulTowers",
idea="Compute the best rising part for every peak from the left and from the right.",
vname="Best slope from both sides",
variants=[dict(
name="Try every peak",
idea="Go down from each possible peak to both sides.",
approach=r'''
**Brute force.** For a fixed peak, every tower gets the smallest limit between itself and the peak.

* Time: **O(n²)** — `n` peaks with `n` towers each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BeautifulTowers {

    public long maximumSumOfHeights(List<Integer> maxHeights) {
        int n = maxHeights.size();
        long best = 0;
        for (int peak = 0; peak < n; peak++) {
            long sum = maxHeights.get(peak);
            for (int i = peak - 1, h = maxHeights.get(peak); i >= 0; i--) sum += h = Math.min(h, maxHeights.get(i));
            for (int i = peak + 1, h = maxHeights.get(peak); i < n; i++) sum += h = Math.min(h, maxHeights.get(i));
            best = Math.max(best, sum);
        }
        return best;
    }
}
''',
trace=r'''
function run(h) {
  let b = 0; A.step('Try each tower as the peak.', A.arr('max heights', h)); h.forEach((x, p) => { const H = h.slice(); for (let i = p - 1; i >= 0; i--) H[i] = Math.min(h[i], H[i + 1]); for (let i = p + 1; i < h.length; i++) H[i] = Math.min(h[i], H[i - 1]); const s = H.reduce((a, c) => a + c); b = Math.max(b, s); A.step(`Peak ${p}: sum ${s}.`, A.arr('max heights', h, { hl: { [p]: 'cur' } }), A.arr('towers', H, { hl: { [p]: s === b ? 'ok' : 'cur' } }), A.vars({ best: b })); }); A.step(`Best sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('High peak in the middle', '6 towers', () => run([6, 5, 3, 9, 2, 7]));
''',
)],
spec=r'''
Build `n` towers with heights between 1 and `maxHeights[i]`. They must form a mountain: never falling up to a peak, never rising after it. Return the largest possible sum of heights.

**Example**
```
[5,3,4,1,1]   → 13   (5,3,3,1,1)
[6,5,3,9,2,7] → 22   (3,3,3,9,2,2)
[3,2,5,5,2,3] → 18   (2,2,5,5,2,2)
```

**Constraints**
* up to `10^5` towers, heights up to `10^9`
''',
approach=r'''
**Monotonic stack.** With the peak at `i`, all towers to the left up to the last lower one have height `h[i]`; from there on, the best slope of that lower tower is already known. The stack finds the last lower tower. Do the same from the right and add both, minus the peak that is counted twice.

* Time: **O(n)** — every index is pushed and popped once per direction.
* Space: **O(n)** — stack and sums.
''',
tc="n", sc="n",
java=r'''
public class BeautifulTowers {

    public long maximumSumOfHeights(List<Integer> maxHeights) {
        int n = maxHeights.size();
        long[] left = slopes(maxHeights), right = slopes(maxHeights.reversed());
        long best = 0;
        for (int i = 0; i < n; i++) best = Math.max(best, left[i] + right[n - 1 - i] - maxHeights.get(i));
        return best;
    }

    private long[] slopes(List<Integer> list) {
        int n = list.size();
        int[] h = list.stream().mapToInt(Integer::intValue).toArray();
        long[] sum = new long[n];
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!stack.isEmpty() && h[stack.peek()] >= h[i]) stack.pop();
            int lower = stack.isEmpty() ? -1 : stack.peek();
            sum[i] = (long) (i - lower) * h[i] + (lower < 0 ? 0 : sum[lower]);
            stack.push(i);
        }
        return sum;
    }
}
''',
test=r'''
class BeautifulTowersTest {

    private final BeautifulTowers solution = new BeautifulTowers();

    @Test
    void examples() {
        assertEquals(13L, solution.maximumSumOfHeights(List.of(5, 3, 4, 1, 1)));
        assertEquals(22L, solution.maximumSumOfHeights(List.of(6, 5, 3, 9, 2, 7)));
        assertEquals(18L, solution.maximumSumOfHeights(List.of(3, 2, 5, 5, 2, 3)));
        assertEquals(3000000000L, solution.maximumSumOfHeights(List.of(1000000000, 1000000000, 1000000000)));
    }
}
''',
trace=r'''
function run(h) {
  const n = h.length, L = h.map(() => ''), R = h.map(() => ''); A.step('How much is possible up to each peak, seen from the left?', A.arr('max heights', h)); const f = (S, d) => { const s = []; for (let q = 0; q < n; q++) { const i = d > 0 ? q : n - 1 - q; while (s.length && h[s.at(-1)] >= h[i]) s.pop(); const l = s.length ? s.at(-1) : d > 0 ? -1 : n, w = Math.abs(i - l); S[i] = w * h[i] + (s.length ? S[l] : 0); A.step(`Peak ${i} from the ${d > 0 ? 'left' : 'right'}: ${w} tower${w > 1 ? 's' : ''} of height ${h[i]}${s.length ? ` plus ${S[l]} from index ${l}` : ''} = ${S[i]}.`, A.arr('max heights', h, { hl: { [i]: 'cur', ...(s.length ? { [l]: 'ok' } : {}) } }), A.arr('from the left', L), A.arr('from the right', R)); s.push(i); } }; f(L, 1); f(R, -1); const T = h.map((x, i) => L[i] + R[i] - x), b = Math.max(...T), p = T.indexOf(b), H = h.slice(); for (let i = p - 1; i >= 0; i--) H[i] = Math.min(h[i], H[i + 1]); for (let i = p + 1; i < n; i++) H[i] = Math.min(h[i], H[i - 1]); A.step('Left + right − peak for every index.', A.arr('total', T, { hl: { [p]: 'ok' } })); A.step(`Peak ${p} is best: ${b}.`, A.arr('towers', H, { hl: { [p]: 'ok' } }), A.text('Result', b, 'ok'));
}
A.scenario('High peak in the middle', '6 towers', () => run([6, 5, 3, 9, 2, 7]));
A.scenario('Flat top', '6 towers', () => run([3, 2, 5, 5, 2, 3]));
'''),

P(num=1092, slug="shortest-common-supersequence", title="Shortest Common Supersequence", diff="Hard", topic="Multidimensional DP", cls="ShortestSupersequence",
idea="Fill the table of longest common subsequences and walk back through it.",
vname="Common letters once",
variants=[dict(
name="Store the strings themselves",
idea="Keep the shortest supersequence of every pair of prefixes.",
approach=r'''
**DP on strings.** For equal last letters, append it to the result of both shorter prefixes. Otherwise, append one of the two last letters to the shorter candidate. No way back is needed, but every step copies a string.

* Time: **O(n · m · (n + m))** — copying strings.
* Space: **O(m · (n + m))** — two rows of strings.
''',
tc="n3", sc="n2",
java=r'''
public class ShortestSupersequence {

    public String shortestCommonSupersequence(String str1, String str2) {
        int m = str2.length();
        String[] above = new String[m + 1];
        for (int j = 0; j <= m; j++) above[j] = str2.substring(0, j);
        for (int i = 1; i <= str1.length(); i++) {
            String[] row = new String[m + 1];
            row[0] = str1.substring(0, i);
            for (int j = 1; j <= m; j++) {
                char a = str1.charAt(i - 1), b = str2.charAt(j - 1);
                if (a == b) row[j] = above[j - 1] + a;
                else row[j] = above[j].length() <= row[j - 1].length() ? above[j] + a : row[j - 1] + b;
            }
            above = row;
        }
        return above[m];
    }
}
''',
trace=r'''
function run(p, q) {
  const n = p.length, m = q.length, D = [...Array(n + 1)].map((_, i) => [...Array(m + 1)].map((_, j) => (i ? (j ? '' : p.slice(0, i)) : q.slice(0, j)))); A.step('If one prefix is empty, the other one is the result.', A.chars('str1', p), A.chars('str2', q), A.grid('supersequences', D)); for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++) { const a = p[i - 1], b = q[j - 1]; let f, t; if (a === b) { f = [i - 1, j - 1]; t = `Equal letter ${a}`; D[i][j] = D[i - 1][j - 1] + a; } else if (D[i - 1][j].length <= D[i][j - 1].length) { f = [i - 1, j]; t = `Append ${a}`; D[i][j] = D[i - 1][j] + a; } else { f = [i, j - 1]; t = `Append ${b}`; D[i][j] = D[i][j - 1] + b; } A.step(`${t}: ${D[i][j]}.`, A.grid('supersequences', D, { hl: { [f.join()]: 'ok', [`${i},${j}`]: 'cur' } })); } A.step(`${D[n][m].length} letters.`, A.text('Result', D[n][m], 'ok'));
}
A.scenario('Two common letters', '"abac" and "cab"', () => run('abac', 'cab'));
''',
)],
spec=r'''
Return a shortest string that has both `str1` and `str2` as subsequences. Any one is accepted.

**Example**
```
"abac", "cab"          → "cabac"
"aaaaaaaa", "aaaaaaaa" → "aaaaaaaa"
```

**Constraints**
* up to `1000` letters each
''',
approach=r'''
**LCS and reconstruction.** Letters of a longest common subsequence are written once, all others separately. Walk back from the lower right corner: on equal letters, write one and go diagonally; otherwise, go to the larger neighbour and write the letter that is left behind. At a border, the rest of the other string follows.

* Time: **O(n · m)** — the table; the way back takes `n + m` steps.
* Space: **O(n · m)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class ShortestSupersequence {

    public String shortestCommonSupersequence(String str1, String str2) {
        int i = str1.length(), j = str2.length();
        int[][] lcs = new int[i + 1][j + 1];
        for (int a = 1; a <= i; a++)
            for (int b = 1; b <= j; b++)
                lcs[a][b] = str1.charAt(a - 1) == str2.charAt(b - 1) ? lcs[a - 1][b - 1] + 1 : Math.max(lcs[a - 1][b], lcs[a][b - 1]);
        StringBuilder out = new StringBuilder();
        while (i > 0 && j > 0) {
            if (str1.charAt(i - 1) == str2.charAt(j - 1)) {
                out.append(str1.charAt(--i));
                j--;
            } else if (lcs[i - 1][j] >= lcs[i][j - 1]) out.append(str1.charAt(--i));
            else out.append(str2.charAt(--j));
        }
        return str1.substring(0, i) + str2.substring(0, j) + out.reverse();
    }
}
''',
test=r'''
class ShortestSupersequenceTest {

    private final ShortestSupersequence solution = new ShortestSupersequence();

    private void check(int length, String a, String b) {
        String s = solution.shortestCommonSupersequence(a, b);
        assertEquals(length, s.length());
        assertTrue(contains(s, a) && contains(s, b));
    }

    private boolean contains(String s, String part) {
        int i = 0;
        for (char c : s.toCharArray()) if (i < part.length() && part.charAt(i) == c) i++;
        return i == part.length();
    }

    @Test
    void examples() {
        check(5, "abac", "cab");
        check(8, "aaaaaaaa", "aaaaaaaa");
        check(6, "abc", "xyz");
        check(7, "banana", "ananas");
    }
}
''',
trace=r'''
function run(p, q) {
  const n = p.length, m = q.length, L = [...Array(n + 1)].map(() => new Array(m + 1).fill(0)); A.step('Rows: prefixes of the first string, columns: prefixes of the second.', A.chars('str1', p), A.chars('str2', q)); for (let a = 1; a <= n; a++) { for (let b = 1; b <= m; b++) L[a][b] = p[a - 1] === q[b - 1] ? L[a - 1][b - 1] + 1 : Math.max(L[a - 1][b], L[a][b - 1]); A.step(`Longest common subsequences up to the ${p[a - 1]} at index ${a - 1}.`, A.grid('lcs', L, { hl: Object.fromEntries(L[a].map((_, b) => [`${a},${b}`, 'cur'])) })); } let i = n, j = m, o = ''; const T = {}; while (i && j) { const k = `${i},${j}`; T[k] = 'sel'; let t; if (p[i - 1] === q[j - 1]) { o = p[i - 1] + o; T[k] = 'ok'; t = `Both have ${p[i - 1]}: write it once.`; i--; j--; } else if (L[i - 1][j] >= L[i][j - 1]) { o = p[--i] + o; t = `Write ${p[i]} of the first string and go up.`; } else { o = q[--j] + o; t = `Write ${q[j]} of the second string and go left.`; } A.step(t, A.grid('lcs', L, { hl: { ...T, [k]: T[k] === 'ok' ? 'ok' : 'cur' } }), A.chars('result so far', o, { hl: { 0: 'cur' } })); } const r = p.slice(0, i) + q.slice(0, j); o = r + o; A.step(r ? `The rest "${r}" stands in front.` : 'Both strings are used up.', A.chars('result so far', o)); A.step(`${o.length} letters.`, A.text('Result', o, 'ok'));
}
A.scenario('Two common letters', '"abac" and "cab"', () => run('abac', 'cab'));
A.scenario('Similar words', '"banana" and "ananas"', () => run('banana', 'ananas'));
'''),

P(num=1334, slug="find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance", title="Find the City With the Smallest Number of Neighbors at a Threshold Distance", diff="Medium", topic="Shortest Path", cls="CityWithFewestNeighbors",
idea="Compute all distances by allowing one more intermediate city at a time.",
vname="Floyd–Warshall",
variants=[dict(
name="Dijkstra from each city",
idea="Search from every city and stop at the threshold.",
approach=r'''
**Priority queue.** Always take the nearest city that is still open. Distances above the threshold are never needed, so these ways are not followed. This is good for sparse graphs or small thresholds.

* Time: **O(n · m · log n)** — one search per city; O(n³ log n) if all pairs are connected.
* Space: **O(n + m)** — lists, distances and queue; with many roads O(n²).
''',
tc="n3", sc="n2",
java=r'''
public class CityWithFewestNeighbors {

    public int findTheCity(int n, int[][] edges, int distanceThreshold) {
        List<List<int[]>> roads = new ArrayList<>();
        for (int i = 0; i < n; i++) roads.add(new ArrayList<>());
        for (int[] e : edges) {
            roads.get(e[0]).add(new int[]{e[1], e[2]});
            roads.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int best = -1, fewest = n;
        for (int i = 0; i < n; i++) {
            int near = reachable(roads, i, distanceThreshold);
            if (near <= fewest) {
                fewest = near;
                best = i;
            }
        }
        return best;
    }

    private int reachable(List<List<int[]>> roads, int start, int limit) {
        boolean[] done = new boolean[roads.size()];
        PriorityQueue<int[]> queue = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        queue.add(new int[]{start, 0});
        int found = -1; // the start itself does not count
        while (!queue.isEmpty()) {
            int[] top = queue.poll();
            if (done[top[0]]) continue;
            done[top[0]] = true;
            found++;
            for (int[] road : roads.get(top[0])) if (!done[road[0]] && top[1] + road[1] <= limit) queue.add(new int[]{road[0], top[1] + road[1]});
        }
        return found;
    }
}
''',
trace=r'''
function run(n, E, t, P) {
  const N = P.map(([x, y], i) => ({ id: i, x, y })), C = new Array(n).fill(''); A.step(`Search from every city, up to distance ${t}.`, A.graph('cities', N, E)); for (let s = 0; s < n; s++) { const D = {}, q = [[0, s]]; while (q.length) { q.sort((a, b) => a[0] - b[0]); const [d, u] = q.shift(); if (u in D) continue; D[u] = d; for (const [a, b, w] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && !(v in D) && d + w <= t) q.push([d + w, v]); } A.step(`From ${s}: city ${u} at distance ${d}.`, A.graph('cities', N, E, { hl: { ...Object.fromEntries(Object.keys(D).map(k => [k, 'ok'])), [u]: 'cur' } }), A.arr('open: distance to city', q.map(e => `${e[0]} to ${e[1]}`), { noIdx: true }), A.arr('cities in reach', C)); } C[s] = Object.keys(D).length - 1; } const m = Math.min(...C), b = C.lastIndexOf(m); A.step(`City ${b} reaches only ${m}.`, A.arr('cities in reach', C, { hl: { [b]: 'ok' } }), A.text('Result', b, 'ok'));
}
A.scenario('Four cities', 'threshold 4', () => run(4, [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], 4, [[40, 40], [180, 40], [180, 170], [320, 105]]));
''',
)],
spec=r'''
The cities `0 … n-1` are connected by roads with lengths. Return the city from which the fewest other cities can be reached within `distanceThreshold`; on a tie, the largest number.

**Example**
```
n = 4, [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], threshold 4 → 3
```

**Constraints**
* `2 <= n <= 100`
''',
approach=r'''
**All pairs.** After step `k`, `d[i][j]` is the shortest way that uses only the cities `0 … k` in between. A new way consists of `i → k` and `k → j`. Afterwards, count the entries of each row within the threshold; `<=` keeps the largest number on ties.

* Time: **O(n³)** — three loops.
* Space: **O(n²)** — the distances.
''',
tc="n3", sc="n2",
java=r'''
public class CityWithFewestNeighbors {

    public int findTheCity(int n, int[][] edges, int distanceThreshold) {
        int[][] d = new int[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(d[i], 1_000_000_000);
            d[i][i] = 0;
        }
        for (int[] e : edges) d[e[0]][e[1]] = d[e[1]][e[0]] = e[2];
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++) d[i][j] = Math.min(d[i][j], d[i][k] + d[k][j]);
        int best = -1, fewest = n;
        for (int i = 0; i < n; i++) {
            int near = 0;
            for (int j = 0; j < n; j++) if (i != j && d[i][j] <= distanceThreshold) near++;
            if (near <= fewest) {
                fewest = near;
                best = i;
            }
        }
        return best;
    }
}
''',
test=r'''
class CityWithFewestNeighborsTest {

    private final CityWithFewestNeighbors solution = new CityWithFewestNeighbors();

    @Test
    void examples() {
        assertEquals(3, solution.findTheCity(4, new int[][]{{0, 1, 3}, {1, 2, 1}, {1, 3, 4}, {2, 3, 1}}, 4));
        assertEquals(0, solution.findTheCity(5, new int[][]{{0, 1, 2}, {0, 4, 8}, {1, 2, 3}, {1, 4, 2}, {2, 3, 1}, {3, 4, 1}}, 2));
        assertEquals(2, solution.findTheCity(3, new int[][]{{0, 1, 1}}, 5));
    }
}
''',
trace=r'''
function run(n, E, t, P) {
  const D = [...Array(n)].map((_, i) => [...Array(n)].map((_, j) => (i === j ? 0 : Infinity))), S = () => D.map(r => r.map(x => (x === Infinity ? '∞' : x))), N = P.map(([x, y], i) => ({ id: i, x, y })), G = h => A.graph('cities', N, E, { hl: h }); E.forEach(([a, b, w]) => (D[a][b] = D[b][a] = w)); A.step('Only direct roads at first.', G({}), A.grid('distance', S())); for (let k = 0; k < n; k++) { const h = {}; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (D[i][k] + D[k][j] < D[i][j]) { D[i][j] = D[i][k] + D[k][j]; h[`${i},${j}`] = 'ok'; } const c = Object.keys(h).length / 2; A.step(`Allow ways through city ${k}: ${c ? `${c} pair${c > 1 ? 's' : ''} get closer` : 'no improvement'}.`, G({ [k]: 'cur' }), A.grid('distance', S(), { hl: h })); } const C = D.map((r, i) => r.filter((x, j) => i !== j && x <= t).length), m = Math.min(...C), b = C.lastIndexOf(m); const h = {}; D.forEach((r, i) => r.forEach((x, j) => { if (i !== j && x <= t) h[`${i},${j}`] = 'ok'; })); A.step(`Distances up to ${t} count.`, A.grid('distance', S(), { hl: h }), A.arr('cities in reach', C, { hl: { [b]: 'cur' } })); A.step(`City ${b} reaches only ${m}.`, G({ [b]: 'ok' }), A.text('Result', b, 'ok'));
}
A.scenario('Four cities', 'threshold 4', () => run(4, [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], 4, [[40, 40], [180, 40], [180, 170], [320, 105]]));
A.scenario('Five cities', 'threshold 2', () => run(5, [[0, 1, 2], [0, 4, 8], [1, 2, 3], [1, 4, 2], [2, 3, 1], [3, 4, 1]], 2, [[40, 105], [150, 30], [300, 30], [300, 180], [150, 180]]));
'''),

P(num=1920, slug="build-array-from-permutation", title="Build Array from Permutation", diff="Easy", topic="Array", cls="ArrayFromPermutation",
idea="All values are below n, so each cell can hold the old and the new value at the same time.",
vname="Two values in one cell",
variants=[dict(
name="New array",
idea="Read twice and write the result into a second array.",
approach=r'''
**Direct translation.** The input stays unchanged, so nothing can be overwritten too early.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result array.
''',
tc="n", sc="n",
java=r'''
public class ArrayFromPermutation {

    public int[] buildArray(int[] nums) {
        int[] ans = new int[nums.length];
        for (int i = 0; i < nums.length; i++) ans[i] = nums[nums[i]];
        return ans;
    }
}
''',
trace=r'''
function run(a) {
  const R = a.map(() => ''); A.step('Follow each value once more.', A.arr('nums', a)); a.forEach((x, i) => { R[i] = a[x]; A.step(`nums[${i}] = ${x}, nums[${x}] = ${a[x]}.`, A.arr('nums', a, { hl: { [x]: 'alt', [i]: 'cur' } }), A.arr('ans', R, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Mixed permutation', '6 numbers', () => run([0, 2, 1, 5, 3, 4]));
''',
)],
spec=r'''
`nums` is a permutation of `0 … n-1`. Return the array with `ans[i] = nums[nums[i]]`.

**Example**
```
[0,2,1,5,3,4] → [0,1,2,4,5,3]
[5,0,1,2,3,4] → [4,5,0,1,2,3]
```

**Constraints**
* `1 <= n <= 1000`; follow-up: no extra array
''',
approach=r'''
**Encoding.** Store `old + n · new`. The old value is the remainder modulo `n`, also after a cell was changed. In a second pass, dividing by `n` leaves the new value.

* Time: **O(n)** — two passes.
* Space: **O(1)** — the input array is changed.
''',
tc="n", sc="1",
java=r'''
public class ArrayFromPermutation {

    public int[] buildArray(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) nums[i] += n * (nums[nums[i]] % n);
        for (int i = 0; i < n; i++) nums[i] /= n;
        return nums;
    }
}
''',
test=r'''
class ArrayFromPermutationTest {

    private final ArrayFromPermutation solution = new ArrayFromPermutation();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 1, 2, 4, 5, 3}, solution.buildArray(new int[]{0, 2, 1, 5, 3, 4}));
        assertArrayEquals(new int[]{4, 5, 0, 1, 2, 3}, solution.buildArray(new int[]{5, 0, 1, 2, 3, 4}));
        assertArrayEquals(new int[]{0}, solution.buildArray(new int[]{0}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length; a = a.slice(); A.step(`Every value is below ${n}.`, A.arr('nums', a)); for (let i = 0; i < n; i++) { const o = a[i], j = o, v = a[j] % n; a[i] += n * v; A.step(`Index ${i}: the new value is ${v}, from index ${j}. Store ${o} + ${n} · ${v} = ${a[i]}.`, A.arr('nums', a, { hl: { [j]: 'alt', [i]: 'cur' } })); } const b = a.map(x => Math.floor(x / n)); A.step(`Divide everything by ${n}.`, A.arr('nums', b)); A.step('Done.', A.arr('Result', b, { hl: Object.fromEntries(b.map((_, i) => [i, 'ok'])) }));
}
A.scenario('Mixed permutation', '6 numbers', () => run([0, 2, 1, 5, 3, 4]));
A.scenario('Rotation', '5 numbers', () => run([4, 0, 1, 2, 3]));
'''),

P(num=3414, slug="maximum-score-of-non-overlapping-intervals", title="Maximum Score of Non-overlapping Intervals", diff="Hard", topic="Dynamic Programming", cls="FourIntervals",
idea="Sort by the end; each interval is skipped or added to the best choice that ends before it starts.",
vname="Best choice for each number of intervals",
variants=[dict(
name="Try all choices",
idea="Go through all sets of at most four compatible intervals.",
approach=r'''
**Backtracking in index order.** Indices are chosen in rising order, so sets appear in lexicographic order. Only a strictly larger weight replaces the best one, so ties keep the smaller array.

* Time: **O(n⁴)** — all sets of up to four intervals.
* Space: **O(1)** — at most four indices on the way.
''',
tc="exp", sc="1",
java=r'''
public class FourIntervals {

    private long bestWeight;
    private int[] best;

    public int[] maximumWeight(List<List<Integer>> intervals) {
        bestWeight = 0;
        best = new int[0];
        choose(intervals, 0, new ArrayList<>(), 0);
        return best;
    }

    private void choose(List<List<Integer>> intervals, int from, List<Integer> picks, long weight) {
        if (weight > bestWeight) {
            bestWeight = weight;
            best = picks.stream().mapToInt(Integer::intValue).toArray();
        }
        if (picks.size() == 4) return;
        for (int i = from; i < intervals.size(); i++) {
            List<Integer> next = intervals.get(i);
            boolean free = true;
            for (int p : picks) free &= intervals.get(p).get(1) < next.get(0) || next.get(1) < intervals.get(p).get(0);
            if (!free) continue;
            picks.add(i);
            choose(intervals, i + 1, picks, weight + next.get(2));
            picks.removeLast();
        }
    }
}
''',
trace=r'''
function run(I) {
  let b = 0, r = []; const L = I.map(x => `${x[0]}–${x[1]}: ${x[2]}`), P = []; A.step('Choose indices in rising order.', A.arr('from–to: weight', L)); const f = (k, w) => { if (P.length) { const n = w > b; if (n) { b = w; r = P.slice(); } A.step(`Indices ${P.join(', ')}: weight ${w}${n ? ', the best so far' : ''}.`, A.arr('from–to: weight', L, { hl: Object.fromEntries(P.map(p => [p, n ? 'ok' : 'cur'])) }), A.vars({ best: b })); } if (P.length === 4) return; for (let i = k; i < I.length; i++) { if (!P.every(p => I[p][1] < I[i][0] || I[i][1] < I[p][0])) continue; P.push(i); f(i + 1, w + I[i][2]); P.pop(); } }; f(0, 0); A.step(`Weight ${b}.`, A.arr('Result', r, { noIdx: true }));
}
A.scenario('Two intervals are best', '6 intervals', () => run([[1, 3, 2], [4, 5, 2], [1, 5, 5], [6, 9, 3], [6, 7, 1], [8, 9, 1]]));
''',
)],
spec=r'''
Each interval is `[left, right, weight]`. Choose at most 4 intervals that do not share any point, with the largest total weight. Return their indices as the lexicographically smallest sorted array.

**Example**
```
[[1,3,2],[4,5,2],[1,5,5],[6,9,3],[6,7,1],[8,9,1]] → [2,3]
```

**Constraints**
* up to `5 * 10^4` intervals
''',
approach=r'''
**Weighted interval scheduling.** `best[c][i]` is the best choice of up to `c` intervals among the first `i`, sorted by right end. Taking interval `i` allows only intervals that end before its left end; binary search finds how many these are. A choice stores its weight and sorted indices, so ties are decided by comparing the index arrays. A better partial choice stays better after adding the same index, so this is safe.

* Time: **O(n log n)** — sorting and one search per interval; four layers of constant size.
* Space: **O(n)** — four choices per interval.
''',
tc="nlogn", sc="n",
java=r'''
public class FourIntervals {

    private record Choice(long weight, int[] picks) {
        Choice add(int index, int w) {
            int[] more = Arrays.copyOf(picks, picks.length + 1);
            more[picks.length] = index;
            Arrays.sort(more);
            return new Choice(weight + w, more);
        }

        boolean beats(Choice o) {
            return weight != o.weight ? weight > o.weight : Arrays.compare(picks, o.picks) < 0;
        }
    }

    public int[] maximumWeight(List<List<Integer>> intervals) {
        int n = intervals.size();
        Integer[] order = new Integer[n];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> intervals.get(i).get(1)));
        Choice[][] best = new Choice[5][n + 1];
        for (Choice[] row : best) Arrays.fill(row, new Choice(0, new int[0]));
        for (int i = 0; i < n; i++) {
            List<Integer> interval = intervals.get(order[i]);
            int lo = 0, hi = i; // number of intervals that end before this one starts
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (intervals.get(order[mid]).get(1) < interval.get(0)) lo = mid + 1;
                else hi = mid;
            }
            for (int c = 1; c <= 4; c++) {
                Choice take = best[c - 1][lo].add(order[i], interval.get(2));
                best[c][i + 1] = take.beats(best[c][i]) ? take : best[c][i];
            }
        }
        return best[4][n].picks;
    }
}
''',
test=r'''
class FourIntervalsTest {

    private final FourIntervals solution = new FourIntervals();

    private int[] choose(int[][] intervals) {
        List<List<Integer>> in = new ArrayList<>();
        for (int[] x : intervals) in.add(List.of(x[0], x[1], x[2]));
        return solution.maximumWeight(in);
    }

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 3}, choose(new int[][]{{1, 3, 2}, {4, 5, 2}, {1, 5, 5}, {6, 9, 3}, {6, 7, 1}, {8, 9, 1}}));
        assertArrayEquals(new int[]{1, 3, 5, 6}, choose(new int[][]{{5, 8, 1}, {6, 7, 7}, {4, 7, 3}, {9, 10, 6}, {7, 8, 2}, {11, 14, 3}, {3, 5, 5}}));
        assertArrayEquals(new int[]{0}, choose(new int[][]{{1, 5, 4}, {5, 9, 4}}));
    }
}
''',
trace=r'''
function run(I) {
  const n = I.length, O = I.map((_, i) => i).sort((a, b) => I[a][1] - I[b][1]), L = O.map(i => `${I[i][0]}–${I[i][1]}: ${I[i][2]}`), B = [...Array(5)].map(() => [...Array(n + 1)].map(() => [0, []])); const c = (x, y) => { if (x[0] !== y[0]) return x[0] > y[0]; for (let i = 0; ; i++) { if (i === x[1].length) return i < y[1].length; if (i === y[1].length) return false; if (x[1][i] !== y[1][i]) return x[1][i] < y[1][i]; } }; const S = u => [1, 2, 3, 4].map(k => B[k].map((x, i) => (i > u ? '' : x[0]))); A.step('Sort the intervals by their right end.', A.arr('from–to: weight', L, { noIdx: true }), A.arr('index', O, { noIdx: true })); O.forEach((p, i) => { const q = O.filter((o, j) => j < i && I[o][1] < I[p][0]).length, h = {}; for (let k = 1; k <= 4; k++) { const t = [B[k - 1][q][0] + I[p][2], [...B[k - 1][q][1], p].sort((a, b) => a - b)]; const w = c(t, B[k][i]); B[k][i + 1] = w ? t : B[k][i]; h[`${k - 1},${i + 1}`] = w ? 'ok' : 'sel'; } A.step(`Interval ${p}: ${q} earlier interval${q === 1 ? '' : 's'} can stand before it. Best choice so far: ${B[4][i + 1][1].join(', ')}.`, A.arr('from–to: weight', L, { noIdx: true, hl: { ...Object.fromEntries([...Array(q).keys()].map(j => [j, 'ok'])), [i]: 'cur' } }), A.grid('weight with up to 1, 2, 3, 4 intervals', S(i + 1), { hl: h })); }); const r = B[4][n]; A.step(`Weight ${r[0]}.`, A.arr('from–to: weight', L, { noIdx: true, hl: Object.fromEntries(O.flatMap((p, i) => (r[1].includes(p) ? [[i, 'ok']] : []))) })); A.step('Chosen indices.', A.arr('Result', r[1], { noIdx: true }));
}
A.scenario('Two intervals are best', '6 intervals', () => run([[1, 3, 2], [4, 5, 2], [1, 5, 5], [6, 9, 3], [6, 7, 1], [8, 9, 1]]));
A.scenario('Four intervals are best', '7 intervals', () => run([[5, 8, 1], [6, 7, 7], [4, 7, 3], [9, 10, 6], [7, 8, 2], [11, 14, 3], [3, 5, 5]]));
'''),

P(num=1606, slug="find-servers-that-handled-most-number-of-requests", title="Find Servers That Handled Most Number of Requests", diff="Hard", topic="Heap", cls="BusiestServers",
idea="A heap releases finished servers; a sorted set finds the next free one in the circle.",
vname="Sorted set and heap",
variants=[dict(
name="Ask one server after another",
idea="Store when each server becomes free and walk around the circle.",
approach=r'''
**Simulation.** One array holds the end times. For each request, look at up to `k` servers.

* Time: **O(n · k)** — in the worst case, all servers are asked for every request.
* Space: **O(k)** — end times and counters.
''',
tc="n2", sc="n",
java=r'''
public class BusiestServers {

    public List<Integer> busiestServers(int k, int[] arrival, int[] load) {
        int[] freeAt = new int[k], handled = new int[k];
        int most = 0;
        for (int i = 0; i < arrival.length; i++) {
            for (int step = 0; step < k; step++) {
                int s = (i + step) % k;
                if (freeAt[s] > arrival[i]) continue;
                freeAt[s] = arrival[i] + load[i];
                most = Math.max(most, ++handled[s]);
                break;
            }
        }
        List<Integer> out = new ArrayList<>();
        for (int s = 0; s < k; s++) if (handled[s] == most) out.add(s);
        return out;
    }
}
''',
trace=r'''
function run(k, a, l) {
  const F = new Array(k).fill(0), H = new Array(k).fill(0); A.step('All servers are free from the beginning.', A.arr('free at', F), A.arr('handled', H)); a.forEach((t, i) => { const h = {}; let s = -1; for (let q = 0; q < k; q++) { const x = (i + q) % k; if (F[x] <= t) { s = x; break; } h[x] = 'bad'; } if (s >= 0) { F[s] = t + l[i]; H[s]++; h[s] = 'ok'; } A.step(`Time ${t}, request ${i}: ${s < 0 ? 'nobody is free, dropped' : `server ${s} takes it until ${F[s]}`}.`, A.arr('free at', F, { hl: h }), A.arr('handled', H, { hl: s < 0 ? {} : { [s]: 'cur' } })); }); const m = Math.max(...H), o = H.flatMap((x, i) => (x === m ? [i] : [])); A.step('Busiest servers.', A.arr('handled', H, { hl: Object.fromEntries(o.map(i => [i, 'ok'])) }), A.arr('Result', o, { noIdx: true }));
}
A.scenario('One request is dropped', '3 servers', () => run(3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3]));
''',
)],
spec=r'''
Request `i` arrives at `arrival[i]` and takes `load[i]`. It goes to server `i % k` if this one is free, otherwise to the next free one in circular order; if all are busy, it is dropped. Return all servers that handled the most requests, in any order.

**Example**
```
k = 3, arrival = [1,2,3,4,5], load = [5,2,3,3,3] → [1]
k = 3, arrival = [1,2,3], load = [10,12,11]      → [0,1,2]
```

**Constraints**
* up to `10^5` servers and requests, arrival strictly increasing
''',
approach=r'''
**Two structures.** Busy servers lie in a heap by their end time. Before each request, all servers that have finished return to the sorted set of free ones. There, `ceiling(i % k)` is the next free server; if there is none, the circle continues with the smallest.

* Time: **O((n + k) log k)** — every request moves one server between the two structures.
* Space: **O(k)** — each server is in one of them.
''',
tc="nlogn", sc="n",
java=r'''
public class BusiestServers {

    public List<Integer> busiestServers(int k, int[] arrival, int[] load) {
        TreeSet<Integer> free = new TreeSet<>();
        for (int s = 0; s < k; s++) free.add(s);
        PriorityQueue<int[]> busy = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        int[] handled = new int[k];
        int most = 0;
        for (int i = 0; i < arrival.length; i++) {
            while (!busy.isEmpty() && busy.peek()[0] <= arrival[i]) free.add(busy.poll()[1]);
            if (free.isEmpty()) continue;
            Integer server = free.ceiling(i % k);
            if (server == null) server = free.first();
            free.remove(server);
            busy.add(new int[]{arrival[i] + load[i], server});
            most = Math.max(most, ++handled[server]);
        }
        List<Integer> out = new ArrayList<>();
        for (int s = 0; s < k; s++) if (handled[s] == most) out.add(s);
        return out;
    }
}
''',
test=r'''
class BusiestServersTest {

    private final BusiestServers solution = new BusiestServers();

    @Test
    void examples() {
        assertEquals(List.of(1), solution.busiestServers(3, new int[]{1, 2, 3, 4, 5}, new int[]{5, 2, 3, 3, 3}));
        assertEquals(List.of(0), solution.busiestServers(3, new int[]{1, 2, 3, 4}, new int[]{1, 2, 1, 2}));
        assertEquals(List.of(0, 1, 2), solution.busiestServers(3, new int[]{1, 2, 3}, new int[]{10, 12, 11}));
        assertEquals(List.of(1), solution.busiestServers(3, new int[]{1, 2, 3, 4, 8, 9, 10}, new int[]{5, 2, 10, 3, 1, 2, 2}));
    }
}
''',
trace=r'''
function run(k, a, l) {
  const F = new Set([...Array(k).keys()]), H = new Array(k).fill(0); let B = []; const V = h => [A.arr('free', [...F].sort((x, y) => x - y), { noIdx: true }), A.arr('busy: end, server', B.map(b => `${b[0]}, ${b[1]}`), { noIdx: true }), A.arr('handled', H, { hl: h })]; A.step('All servers are free.', V({})); a.forEach((t, i) => { B.sort((x, y) => x[0] - y[0]); const R = []; while (B.length && B[0][0] <= t) { const b = B.shift(); F.add(b[1]); R.push(b[1]); } const r = R.length ? `Time ${t}: server${R.length > 1 ? 's' : ''} ${R.join(', ')} finished. ` : `Time ${t}: `; if (!F.size) { A.step(`${r}All servers are busy, request ${i} is dropped.`, V({})); return; } const f = [...F].sort((x, y) => x - y), w = i % k, s = f.find(x => x >= w) ?? f[0]; F.delete(s); B.push([t + l[i], s]); B.sort((x, y) => x[0] - y[0]); H[s]++; A.step(`${r}Request ${i} wants server ${w}${s === w ? '' : ` and gets ${s}`}, busy until ${t + l[i]}.`, V({ [s]: 'cur' })); }); const m = Math.max(...H), o = H.flatMap((x, i) => (x === m ? [i] : [])); A.step(`At most ${m} request${m > 1 ? 's' : ''} per server.`, A.arr('handled', H, { hl: Object.fromEntries(o.map(i => [i, 'ok'])) })); A.step('Busiest servers.', A.arr('Result', o, { noIdx: true }));
}
A.scenario('One request is dropped', '3 servers', () => run(3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3]));
A.scenario('Taking the next free server', '3 servers', () => run(3, [1, 2, 3, 4, 8, 9, 10], [5, 2, 10, 3, 1, 2, 2]));
'''),

P(num=1039, slug="minimum-score-triangulation-of-polygon", title="Minimum Score Triangulation of Polygon", diff="Medium", topic="Multidimensional DP", cls="PolygonTriangulation",
idea="The edge from i to j belongs to exactly one triangle; choose its third corner.",
vname="The triangle on each edge",
variants=[dict(
name="Plain recursion",
idea="Try each third corner and solve both remaining parts again and again.",
approach=r'''
**The same recursion without a table.** Equal parts are solved many times; only good for understanding the idea.

* Time: **O(3^n)** — every part is recomputed for each surrounding part.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class PolygonTriangulation {

    public int minScoreTriangulation(int[] values) {
        return cost(values, 0, values.length - 1);
    }

    private int cost(int[] v, int i, int j) {
        if (j - i < 2) return 0;
        int best = Integer.MAX_VALUE;
        for (int k = i + 1; k < j; k++) best = Math.min(best, cost(v, i, k) + cost(v, k, j) + v[i] * v[k] * v[j]);
        return best;
    }
}
''',
trace=r'''
function run(v) {
  const n = v.length; let c = 0; A.step('Lowest cost for the whole polygon?', A.arr('values', v)); const f = (i, j, d) => { if (j - i < 2) return 0; c++; let b = Infinity, y; for (let k = i + 1; k < j; k++) { const x = f(i, k, d + 1) + f(k, j, d + 1) + v[i] * v[k] * v[j]; if (x < b) { b = x; y = k; } } A.step(`Corners ${i} to ${j}: best third corner ${y}, cost ${b}.`, A.arr('values', v, { range: [i, j], hl: { [i]: 'cur', [j]: 'cur', [y]: 'ok' } }), A.vars({ depth: d, 'computed parts': c })); return b; }; const r = f(0, n - 1, 0); A.step(`Lowest cost ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five corners', '[3,7,4,5,2]', () => run([3, 7, 4, 5, 2]));
''',
)],
spec=r'''
A convex polygon has a value at each corner. Divide it into triangles; each one costs the product of its three corner values. Return the lowest total cost.

**Example**
```
[1,2,3]       → 6
[3,7,4,5]     → 144
[1,3,1,4,1,5] → 13
```

**Constraints**
* `3 <= n <= 50`
''',
approach=r'''
**Interval DP.** `cost[i][j]` is the lowest cost for the part of the polygon between the corners `i` and `j`. The triangle with the side `i–j` has a third corner `k` in between and leaves two smaller parts. Neighbouring corners cost nothing.

* Time: **O(n³)** — `n²` parts with up to `n` corners.
* Space: **O(n²)** — the table.
''',
tc="n3", sc="n2",
java=r'''
public class PolygonTriangulation {

    public int minScoreTriangulation(int[] values) {
        int n = values.length;
        int[][] cost = new int[n][n];
        for (int i = n - 3; i >= 0; i--) {
            for (int j = i + 2; j < n; j++) {
                cost[i][j] = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++)
                    cost[i][j] = Math.min(cost[i][j], cost[i][k] + cost[k][j] + values[i] * values[k] * values[j]);
            }
        }
        return cost[0][n - 1];
    }
}
''',
test=r'''
class PolygonTriangulationTest {

    private final PolygonTriangulation solution = new PolygonTriangulation();

    @Test
    void examples() {
        assertEquals(6, solution.minScoreTriangulation(new int[]{1, 2, 3}));
        assertEquals(144, solution.minScoreTriangulation(new int[]{3, 7, 4, 5}));
        assertEquals(13, solution.minScoreTriangulation(new int[]{1, 3, 1, 4, 1, 5}));
    }
}
''',
trace=r'''
function run(v) {
  const n = v.length, C = v.map(() => v.map(() => 0)), K = {}, P = v.map((x, i) => ({ id: i, label: x, x: Math.round(130 + 95 * Math.sin(2 * Math.PI * i / n)), y: Math.round(125 - 95 * Math.cos(2 * Math.PI * i / n)) })), R = v.map((_, i) => [i, (i + 1) % n]); const S = () => C.map((r, i) => r.map((x, j) => (j < i ? '' : x))); A.step('The corners of the polygon with their values.', A.graph('polygon', P, R)); for (let i = n - 3; i >= 0; i--) for (let j = i + 2; j < n; j++) { let b = Infinity, y; for (let k = i + 1; k < j; k++) { const c = C[i][k] + C[k][j] + v[i] * v[k] * v[j]; if (c < b) { b = c; y = k; } } C[i][j] = b; K[`${i},${j}`] = y; A.step(`Corners ${i} to ${j}: triangle with corner ${y}, ${v[i]} · ${v[y]} · ${v[j]} = ${v[i] * v[y] * v[j]}${b > v[i] * v[y] * v[j] ? `, with the rest ${b}` : ''}.`, A.graph('polygon', P, [...R, [i, j], [i, y], [y, j]].filter((e, q, a) => a.findIndex(f => f.slice().sort().join() === e.slice().sort().join()) === q), { hl: { [i]: 'cur', [j]: 'cur', [y]: 'ok' } }), A.grid('cost', S(), { hl: { [`${i},${j}`]: 'cur' } })); } const D = []; (function f(i, j) { if (j - i < 2) return; const k = K[`${i},${j}`]; if (j - i < n - 1) D.push([i, j]); f(i, k); f(k, j); })(0, n - 1); A.step('The best division.', A.graph('polygon', P, [...R, ...D])); A.step(`Lowest cost ${C[0][n - 1]}.`, A.text('Result', C[0][n - 1], 'ok'));
}
A.scenario('Four corners', '[3,7,4,5]', () => run([3, 7, 4, 5]));
A.scenario('Six corners', '[1,3,1,4,1,5]', () => run([1, 3, 1, 4, 1, 5]));
'''),

P(num=811, slug="subdomain-visit-count", title="Subdomain Visit Count", diff="Medium", topic="Hash Map", cls="SubdomainVisits",
idea="A visit counts for the domain itself and for each part after a dot.",
vname="Count every suffix",
variants=[dict(
name="Trie from right to left",
idea="Store the parts of the domains in a tree, beginning with the last one.",
approach=r'''
**Tree of parts.** `com` is a child of the root, `leetcode` a child of `com`, and so on. Each node on the way gets the count; a common ending is stored only once.

* Time: **O(L)** — each part once.
* Space: **O(L)** — the nodes.
''',
tc="n", sc="n",
java=r'''
public class SubdomainVisits {

    private static class Node {
        final TreeMap<String, Node> children = new TreeMap<>();
        int visits;
    }

    public List<String> subdomainVisits(String[] cpdomains) {
        Node root = new Node();
        for (String entry : cpdomains) {
            String[] parts = entry.split("[ .]");
            Node node = root;
            for (int i = parts.length - 1; i > 0; i--) {
                node = node.children.computeIfAbsent(parts[i], k -> new Node());
                node.visits += Integer.parseInt(parts[0]);
            }
        }
        List<String> out = new ArrayList<>();
        collect(root, "", out);
        return out;
    }

    private void collect(Node node, String domain, List<String> out) {
        for (Map.Entry<String, Node> child : node.children.entrySet()) {
            String name = child.getKey() + domain;
            out.add(child.getValue().visits + " " + name);
            collect(child.getValue(), "." + name, out);
        }
    }
}
''',
trace=r'''
function run(P) {
  const N = [{ id: 'root', label: '·', x: 230, y: 30 }], E = [], X = { com: [140, 110], org: [370, 110], 'mail.com': [70, 190], 'yahoo.com': [230, 190], 'wiki.org': [370, 190], 'google.mail.com': [40, 270], 'intel.mail.com': [150, 270] }, V = {}; const G = h => A.graph('trie', N.map(n => ({ ...n, label: n.id in V ? `${n.label} ${V[n.id]}` : n.label })), E, { directed: true, hl: h }); A.step('The root stands for the end of every domain.', G({}), A.arr('entries', P, { noIdx: true })); P.forEach((e, i) => { const [c, d] = e.split(' '), p = d.split('.'); let u = 'root'; for (let k = p.length - 1; k >= 0; k--) { const t = p.slice(k).join('.'); if (!(t in V)) { V[t] = 0; N.push({ id: t, label: p[k], x: X[t][0], y: X[t][1] }); E.push([u, t]); } V[t] += +c; A.step(`${t}: add ${c}, now ${V[t]}.`, G({ [t]: 'cur' }), A.arr('entries', P, { noIdx: true, hl: { [i]: 'cur' } })); u = t; } }); A.step(`${N.length - 1} domains.`, A.arr('Result', Object.entries(V).map(([k, v]) => `${v} ${k}`), { noIdx: true }));
}
A.scenario('Shared parents', '4 entries', () => run(['900 google.mail.com', '50 yahoo.com', '1 intel.mail.com', '5 wiki.org']));
''',
)],
spec=r'''
Each entry is `"count domain"`. A visit to `discuss.leetcode.com` also counts for `leetcode.com` and `com`. Return the total counts of all domains in the same format, in any order.

**Example**
```
["9001 discuss.leetcode.com"] → ["9001 discuss.leetcode.com","9001 leetcode.com","9001 com"]
```

**Constraints**
* up to `100` entries with two or three parts
''',
approach=r'''
**Hash map from domain to count.** Read the number, then cut off the first part of the domain again and again until no dot is left. Add the number for each remaining text.

* Time: **O(L)** — total length of all entries; a domain has at most three parts.
* Space: **O(L)** — the map.
''',
tc="n", sc="n",
java=r'''
public class SubdomainVisits {

    public List<String> subdomainVisits(String[] cpdomains) {
        MyHashMap<String, Integer> visits = new MyHashMap<>();
        for (String entry : cpdomains) {
            int space = entry.indexOf(' '), count = Integer.parseInt(entry.substring(0, space));
            for (int cut = space; cut >= 0; cut = entry.indexOf('.', cut + 1)) visits.merge(entry.substring(cut + 1), count, Integer::sum);
        }
        List<String> out = new ArrayList<>();
        for (String domain : visits.keys()) out.add(visits.get(domain) + " " + domain);
        return out;
    }
}
''',
test=r'''
class SubdomainVisitsTest {

    private final SubdomainVisits solution = new SubdomainVisits();

    private Set<String> visits(String... in) {
        List<String> out = solution.subdomainVisits(in);
        Set<String> set = new HashSet<>(out);
        assertEquals(out.size(), set.size());
        return set;
    }

    @Test
    void examples() {
        assertEquals(Set.of("9001 leetcode.com", "9001 discuss.leetcode.com", "9001 com"), visits("9001 discuss.leetcode.com"));
        assertEquals(Set.of("901 mail.com", "50 yahoo.com", "900 google.mail.com", "5 wiki.org", "5 org", "1 intel.mail.com", "951 com"), visits("900 google.mail.com", "50 yahoo.com", "1 intel.mail.com", "5 wiki.org"));
    }
}
''',
trace=r'''
function run(P) {
  const M = {}; A.step('Read the entries one by one.', A.arr('entries', P, { noIdx: true })); P.forEach((e, i) => { const [c, d] = e.split(' '), p = d.split('.'); for (let k = 0; k < p.length; k++) { const t = p.slice(k).join('.'); M[t] = (M[t] || 0) + +c; A.step(`Add ${c} to ${t}.`, A.arr('entries', P, { noIdx: true, hl: { [i]: 'cur' } }), A.map('visits', M, { hl: t })); } }); A.step(`${Object.keys(M).length} domains.`, A.arr('Result', Object.entries(M).map(([k, v]) => `${v} ${k}`), { noIdx: true }));
}
A.scenario('One long domain', '1 entry', () => run(['9001 discuss.leetcode.com']));
A.scenario('Shared parents', '4 entries', () => run(['900 google.mail.com', '50 yahoo.com', '1 intel.mail.com', '5 wiki.org']));
'''),

P(num=1723, slug="find-minimum-time-to-finish-all-jobs", title="Find Minimum Time to Finish All Jobs", diff="Hard", topic="Bit Manipulation", cls="FinishAllJobs",
idea="For each set of jobs, the last worker takes some subset and the others share the rest.",
vname="Split off one worker's jobs",
variants=[dict(
name="Assign job by job",
idea="Give each job to every worker and stop when the time is not better than the best one.",
approach=r'''
**Backtracking with a bound.** Long jobs first. A worker with the same time as an earlier one brings nothing new. Ways that already reach the best known time are cut off.

* Time: **O(k^n)** — in the worst case; the bounds remove most of it.
* Space: **O(n + k)** — recursion depth and times.
''',
tc="exp", sc="n",
java=r'''
public class FinishAllJobs {

    private int best;

    public int minimumTimeRequired(int[] jobs, int k) {
        int[] sorted = jobs.clone();
        Arrays.sort(sorted);
        best = Integer.MAX_VALUE;
        assign(sorted, sorted.length - 1, new int[k], 0);
        return best;
    }

    private void assign(int[] jobs, int i, int[] time, int max) {
        if (max >= best) return;
        if (i < 0) {
            best = max;
            return;
        }
        for (int w = 0; w < time.length; w++) {
            boolean sameAsBefore = false;
            for (int p = 0; p < w; p++) sameAsBefore |= time[p] == time[w];
            if (sameAsBefore) continue;
            time[w] += jobs[i];
            assign(jobs, i - 1, time, Math.max(max, time[w]));
            time[w] -= jobs[i];
        }
    }
}
''',
trace=r'''
function run(J, k) {
  const j = J.slice().sort((a, b) => b - a), T = new Array(k).fill(0); let b = Infinity; A.step('Longest jobs first.', A.arr('jobs', j), A.arr('workers', T)); const f = (i, m) => { if (i === j.length) { b = m; A.step(`All jobs are assigned: new best time ${m}.`, A.arr('workers', T, { hl: Object.fromEntries(T.map((x, w) => [w, 'ok'])) }), A.vars({ best: b })); return; } for (let w = 0; w < k; w++) { if (T.indexOf(T[w]) < w) continue; T[w] += j[i]; const n = Math.max(m, T[w]), c = n >= b; A.step(`Job ${j[i]} to worker ${w}${c ? `: ${n} is not better than ${b}, stop` : ''}.`, A.arr('jobs', j, { hl: { [i]: 'cur' } }), A.arr('workers', T, { hl: { [w]: c ? 'bad' : 'cur' } }), A.vars({ best: b === Infinity ? '–' : b })); if (!c) f(i + 1, n); T[w] -= j[i]; } }; f(0, 0); A.step(`Best time ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two workers', 'k = 2', () => run([1, 2, 4, 7, 8], 2));
A.scenario('One job each', 'k = 3', () => run([3, 2, 3], 3));
''',
)],
spec=r'''
Assign each job to exactly one of `k` workers. Return the smallest possible maximum working time of a worker.

**Example**
```
[3,2,3], k = 3     → 3
[1,2,4,7,8], k = 2 → 11   (1+2+8 and 4+7)
```

**Constraints**
* `1 <= k <= n <= 12`
''',
approach=r'''
**DP over subsets.** `time[mask]` is the best maximum for the jobs in `mask` with the workers so far. One more worker takes a subset `mine` of `mask`; the result is the larger one of `sum[mine]` and `time[mask - mine]` before. `(mine - 1) & mask` goes through all subsets. Going through the masks downwards allows one single table.

* Time: **O(k · 3^n)** — each job is outside, with this worker, or with the others.
* Space: **O(2^n)** — sums and times.
''',
tc="exp", sc="exp",
java=r'''
public class FinishAllJobs {

    public int minimumTimeRequired(int[] jobs, int k) {
        int all = 1 << jobs.length;
        int[] sum = new int[all];
        for (int mask = 1; mask < all; mask++) {
            int low = Integer.numberOfTrailingZeros(mask);
            sum[mask] = sum[mask & mask - 1] + jobs[low];
        }
        int[] time = sum.clone(); // one worker does everything
        for (int worker = 2; worker <= k; worker++) {
            for (int mask = all - 1; mask > 0; mask--)
                for (int mine = mask; mine > 0; mine = mine - 1 & mask) time[mask] = Math.min(time[mask], Math.max(sum[mine], time[mask ^ mine]));
        }
        return time[all - 1];
    }
}
''',
test=r'''
class FinishAllJobsTest {

    private final FinishAllJobs solution = new FinishAllJobs();

    @Test
    void examples() {
        assertEquals(3, solution.minimumTimeRequired(new int[]{3, 2, 3}, 3));
        assertEquals(11, solution.minimumTimeRequired(new int[]{1, 2, 4, 7, 8}, 2));
        assertEquals(10, solution.minimumTimeRequired(new int[]{10}, 1));
        assertEquals(12, solution.minimumTimeRequired(new int[]{5, 5, 4, 4, 4}, 2));
    }
}
''',
trace=r'''
function run(J, k) {
  const n = J.length, F = 1 << n, N = m => J.filter((_, i) => (m >> i) & 1), S = [...Array(F).keys()].map(m => N(m).reduce((a, b) => a + b, 0)); let T = S.slice(); const lab = m => (m ? N(m).join('+') : '–'), V = h => A.map('best time per set', Object.fromEntries([...Array(F).keys()].slice(1).map(m => [J.map((x, i) => ((m >> i) & 1 ? x : '·')).join(' '), T[m]])), { hl: h }), K = m => J.map((x, i) => ((m >> i) & 1 ? x : '·')).join(' '); A.step('One worker needs the sum of every set.', A.arr('jobs', J), V()); for (let w = 2; w <= k; w++) { for (let m = F - 1; m; m--) { let y = 0; for (let s = m; s; s = (s - 1) & m) { const c = Math.max(S[s], T[m ^ s]); if (c < T[m]) { T[m] = c; y = s; } } if (N(m).length > 1) A.step(y ? `${w} workers, jobs ${lab(m)}: the last one takes ${lab(y)}, the others ${lab(m ^ y)}. Time ${T[m]}.` : `${w} workers, jobs ${lab(m)}: no improvement, time ${T[m]}.`, A.arr('jobs', J, { hl: Object.fromEntries(J.map((_, i) => [i, (y >> i) & 1 ? 'alt' : (m >> i) & 1 ? 'ok' : ''])) }), V(K(m))); } } A.step(`Best time ${T[F - 1]}.`, A.text('Result', T[F - 1], 'ok'));
}
A.scenario('One job each', 'k = 3', () => run([3, 2, 3], 3));
A.scenario('Two workers', 'k = 2', () => run([1, 4, 7, 8], 2));
'''),

P(num=1863, slug="sum-of-all-subset-xor-totals", title="Sum of All Subset XOR Totals", diff="Easy", topic="Bit Manipulation", cls="SubsetXorTotals",
idea="If any number has a bit, exactly half of all subsets have it in their XOR.",
vname="Each bit counts in half of the subsets",
variants=[dict(
name="Take or leave",
idea="Build all subsets recursively and pass their XOR along.",
approach=r'''
**Recursion.** At each number, the subset splits into one with and one without it. At the end, the XOR of the subset is the result of this branch.

* Time: **O(2^n)** — one leaf per subset.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class SubsetXorTotals {

    public int subsetXORSum(int[] nums) {
        return sum(nums, 0, 0);
    }

    private int sum(int[] nums, int i, int xor) {
        if (i == nums.length) return xor;
        return sum(nums, i + 1, xor) + sum(nums, i + 1, xor ^ nums[i]);
    }
}
''',
trace=r'''
function run(a) {
  let t = 0; const C = []; A.step('Leave or take every number.', A.arr('nums', a)); const f = (i, x) => { if (i === a.length) { t += x; const S = a.filter((_, j) => C[j]); A.step(S.length ? `Subset ${S.join(', ')}: XOR ${x}.` : 'Empty subset: 0.', A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, C[j] ? 'ok' : ''])) }), A.vars({ xor: x, total: t })); return; } C[i] = false; f(i + 1, x); C[i] = true; f(i + 1, x ^ a[i]); C[i] = false; }; f(0, 0); A.step(`Total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three numbers', '[5,1,6]', () => run([5, 1, 6]));
''',
)],
spec=r'''
Return the sum of the XOR of all subsets of `nums`. The empty subset gives 0; equal subsets from different places count separately.

**Example**
```
[1,3]         → 6    (0 + 1 + 3 + 2)
[5,1,6]       → 28
[3,4,5,6,7,8] → 480
```

**Constraints**
* `1 <= nums.length <= 12`
''',
approach=r'''
**Pair up the subsets.** Take one number with the bit. Every subset without it has a partner with it, and exactly one of the two has the bit in its XOR. So each bit that occurs contributes its value `2^(n-1)` times. The occurring bits together are the OR of all numbers.

* Time: **O(n)** — one pass for the OR.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SubsetXorTotals {

    public int subsetXORSum(int[] nums) {
        int bits = 0;
        for (int x : nums) bits |= x;
        return bits << nums.length - 1;
    }
}
''',
test=r'''
class SubsetXorTotalsTest {

    private final SubsetXorTotals solution = new SubsetXorTotals();

    @Test
    void examples() {
        assertEquals(6, solution.subsetXORSum(new int[]{1, 3}));
        assertEquals(28, solution.subsetXORSum(new int[]{5, 1, 6}));
        assertEquals(480, solution.subsetXORSum(new int[]{3, 4, 5, 6, 7, 8}));
        assertEquals(7, solution.subsetXORSum(new int[]{7}));
    }
}
''',
trace=r'''
function run(a) {
  const W = 4, B = x => [...x.toString(2).padStart(W, '0')]; let o = 0; A.step('Which bits occur at all?', A.arr('nums', a), A.grid('in binary', a.map(B))); a.forEach((x, i) => { o |= x; A.step(`OR with ${x}: ${o}.`, A.grid('in binary', a.map(B), { hl: Object.fromEntries(B(x).flatMap((c, j) => (c === '1' ? [[`${i},${j}`, 'ok']] : []))) }), A.chars('bits so far', B(o)), A.vars({ or: o })); }); const n = a.length, r = o << (n - 1); A.step(`There are ${1 << n} subsets. Each bit is set in the XOR of ${1 << (n - 1)}.`, A.vars({ or: o, 'half of the subsets': 1 << (n - 1) })); A.step(`${o} · ${1 << (n - 1)} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Three numbers', '[5,1,6]', () => run([5, 1, 6]));
A.scenario('Six numbers', '[3,4,5,6,7,8]', () => run([3, 4, 5, 6, 7, 8]));
'''),

P(num=2441, slug="largest-positive-integer-that-exists-with-its-negative", title="Largest Positive Integer That Exists With Its Negative", diff="Easy", topic="Arrays & Hashing", cls="LargestWithNegative",
idea="When a number arrives, check whether its opposite was already seen.",
vname="Set of seen numbers",
variants=[dict(
name="Compare all pairs",
idea="Test each pair for a sum of 0.",
approach=r'''
**Brute force.** Two numbers are opposite if their sum is 0; a 0 does not occur.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LargestWithNegative {

    public int findMaxK(int[] nums) {
        int best = -1;
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < i; j++) if (nums[i] + nums[j] == 0) best = Math.max(best, Math.abs(nums[i]));
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = -1; A.step('Compare each pair.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) for (let j = 0; j < i; j++) { const o = a[i] + a[j] === 0; if (o) b = Math.max(b, Math.abs(a[i])); A.step(`${a[j]} and ${a[i]}: ${o ? 'opposite' : 'not opposite'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(b < 0 ? 'No such pair.' : `Largest pair: ${b} and −${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('One pair', '4 numbers', () => run([-1, 2, -3, 3]));
''',
), dict(
name="Sort and close in",
idea="Compare the smallest and the largest number and move the one that is too far out.",
approach=r'''
**Two pointers.** If the sum is negative, the left number has no partner; if it is positive, the right one has none. The first hit has the largest absolute value.

* Time: **O(n log n)** — sorting; the pointers take O(n).
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class LargestWithNegative {

    public int findMaxK(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int left = 0, right = sorted.length - 1;
        while (left < right) {
            int sum = sorted[left] + sorted[right];
            if (sum == 0) return sorted[right];
            if (sum < 0) left++;
            else right--;
        }
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  A.step('The numbers.', A.arr('nums', a)); const s = a.slice().sort((x, y) => x - y); let l = 0, r = s.length - 1; A.step('Sort them.', A.arr('sorted', s)); while (l < r) { const t = s[l] + s[r]; A.step(`${s[l]} + ${s[r]} = ${t}: ${t ? (t < 0 ? `${s[l]} has no partner` : `${s[r]} has no partner`) : 'found'}.`, A.arr('sorted', s, { range: [l, r], hl: { [l]: t ? (t < 0 ? 'bad' : 'cur') : 'ok', [r]: t ? (t > 0 ? 'bad' : 'cur') : 'ok' } })); if (!t) { A.step(`Largest pair: ${s[r]}.`, A.text('Result', s[r], 'ok')); return; } if (t < 0) l++; else r--; } A.step('No such pair.', A.text('Result', -1, 'bad'));
}
A.scenario('Two pairs', '6 numbers', () => run([-1, 10, 6, 7, -7, 1]));
A.scenario('No pair', '6 numbers', () => run([-10, 8, 6, 7, -2, -3]));
''',
)],
spec=r'''
Return the largest positive `k` for which both `k` and `-k` are in `nums`, or `-1`. There is no 0 in the array.

**Example**
```
[-1,2,-3,3]      → 3
[-1,10,6,7,-7,1] → 7
[-10,8,6,7,-2,-3] → -1
```

**Constraints**
* up to `1000` numbers from `-1000` to `1000`
''',
approach=r'''
**One pass.** The later one of the two finds the earlier one in the set. The answer is the largest absolute value among all hits.

* Time: **O(n)** — one lookup per number.
* Space: **O(n)** — the set.
''',
tc="n", sc="n",
java=r'''
public class LargestWithNegative {

    public int findMaxK(int[] nums) {
        MyHashSet<Integer> seen = new MyHashSet<>();
        int best = -1;
        for (int x : nums) {
            if (seen.contains(-x)) best = Math.max(best, Math.abs(x));
            seen.add(x);
        }
        return best;
    }
}
''',
test=r'''
class LargestWithNegativeTest {

    private final LargestWithNegative solution = new LargestWithNegative();

    @Test
    void examples() {
        assertEquals(3, solution.findMaxK(new int[]{-1, 2, -3, 3}));
        assertEquals(7, solution.findMaxK(new int[]{-1, 10, 6, 7, -7, 1}));
        assertEquals(-1, solution.findMaxK(new int[]{-10, 8, 6, 7, -2, -3}));
        assertEquals(1, solution.findMaxK(new int[]{1, 1, -1}));
    }
}
''',
trace=r'''
function run(a) {
  const S = new Set(); let b = -1; A.step('Look for the opposite of each number.', A.arr('nums', a)); a.forEach((x, i) => { const o = S.has(-x); if (o) b = Math.max(b, Math.abs(x)); S.add(x); A.step(`${x}: ${-x} ${o ? 'was already seen' : 'was not seen yet'}.`, A.arr('nums', a, { hl: { ...(o ? { [a.indexOf(-x)]: 'ok' } : {}), [i]: o ? 'ok' : 'cur' } }), A.hashTable('seen', S, { hl: o ? -x : x }), A.vars({ best: b })); }); A.step(b < 0 ? 'No such pair.' : `Largest pair: ${b} and −${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two pairs', '6 numbers', () => run([-1, 10, 6, 7, -7, 1]));
A.scenario('No pair', '6 numbers', () => run([-10, 8, 6, 7, -2, -3]));
'''),
]
