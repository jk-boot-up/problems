PROBLEMS = [
P(num=609, slug="find-duplicate-file-in-system", title="Find Duplicate File in System", diff="Medium", topic="Hashmap", cls="DuplicateFiles",
idea="Use the content of a file as the key and collect all paths with this key.",
vname="Group paths by content",
variants=[dict(
name="Compare all files",
idea="Compare each file with all later ones that are not grouped yet.",
approach=r'''
**Brute force.** Parse all files first. For each file without a group, collect every later file with the same content.

* Time: **O(f² · c)** — `f` files with contents of length `c`.
* Space: **O(n)** — the parsed files.
''',
tc="n2", sc="n",
java=r'''
public class DuplicateFiles {

    public List<List<String>> findDuplicate(String[] paths) {
        List<String[]> files = new ArrayList<>(); // path and content
        for (String line : paths) {
            String[] parts = line.split(" ");
            for (int i = 1; i < parts.length; i++) {
                int open = parts[i].indexOf('(');
                files.add(new String[]{parts[0] + "/" + parts[i].substring(0, open), parts[i].substring(open)});
            }
        }
        boolean[] done = new boolean[files.size()];
        List<List<String>> groups = new ArrayList<>();
        for (int i = 0; i < done.length; i++) {
            if (done[i]) continue;
            List<String> same = new ArrayList<>(List.of(files.get(i)[0]));
            for (int j = i + 1; j < done.length; j++) {
                if (!files.get(i)[1].equals(files.get(j)[1])) continue;
                same.add(files.get(j)[0]);
                done[j] = true;
            }
            if (same.size() > 1) groups.add(same);
        }
        return groups;
    }
}
''',
trace=r'''
function run(P) {
  const F = P.flatMap(l => { const [d, ...f] = l.split(' '); return f.map(x => { const [n, c] = x.slice(0, -1).split('('); return [`${d}/${n}`, c]; }); }), L = F.map(f => `${f[0]}: ${f[1]}`), D = {}, g = []; A.step('List all files with their contents.', A.arr('files', L, { noIdx: true })); F.forEach((f, i) => { if (D[i]) { A.step(`${f[0]} already belongs to a group.`, A.arr('files', L, { noIdx: true, hl: { [i]: 'alt' } })); return; } const s = F.map((x, j) => j).filter(j => j > i && F[j][1] === f[1]); s.forEach(j => (D[j] = 1)); if (s.length) g.push([i, ...s].map(j => F[j][0]).join(', ')); A.step(`${f[0]}: ${s.length ? `same content as ${s.map(j => F[j][0]).join(', ')}` : 'no later file is equal'}.`, A.arr('files', L, { noIdx: true, hl: { [i]: 'cur', ...Object.fromEntries(s.map(j => [j, 'ok'])) } })); }); A.step('All files are compared.', A.arr('Result', g, { noIdx: true }));
}
A.scenario('Two groups', '3 directories', () => run(['root/a 1.txt(abcd) 2.txt(efgh)', 'root/c 3.txt(abcd)', 'root/c/d 4.txt(efgh)']));
''',
)],
spec=r'''
Each entry of `paths` has the form `"dir name1(content1) name2(content2) …"`. Return all groups of at least two files with the same content, as full paths, in any order.

**Example**
```
["root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)", "root/c/d 4.txt(efgh)"]
→ [["root/a/2.txt","root/c/d/4.txt"], ["root/a/1.txt","root/c/3.txt"]]
```

**Constraints**
* up to `5 * 10^5` characters in total
''',
approach=r'''
**Content as key.** Split each line at the spaces; the first part is the directory. For every file, cut out the name and the content between the brackets. Append the path to the list of this content. Lists with two or more paths are the answer.

* Time: **O(n)** — `n` is the total number of characters.
* Space: **O(n)** — contents and paths.
''',
tc="n", sc="n",
java=r'''
public class DuplicateFiles {

    public List<List<String>> findDuplicate(String[] paths) {
        MyHashMap<String, List<String>> byContent = new MyHashMap<>();
        for (String line : paths) {
            String[] parts = line.split(" ");
            for (int i = 1; i < parts.length; i++) {
                int open = parts[i].indexOf('(');
                String content = parts[i].substring(open + 1, parts[i].length() - 1);
                byContent.computeIfAbsent(content, k -> new ArrayList<>()).add(parts[0] + "/" + parts[i].substring(0, open));
            }
        }
        List<List<String>> groups = new ArrayList<>();
        for (List<String> files : byContent.values()) if (files.size() > 1) groups.add(files);
        return groups;
    }
}
''',
test=r'''
class DuplicateFilesTest {

    private final DuplicateFiles solution = new DuplicateFiles();

    private Set<Set<String>> solve(String... p) {
        Set<Set<String>> out = new TreeSet<>(Comparator.comparing(Object::toString));
        for (List<String> g : solution.findDuplicate(p)) out.add(new TreeSet<>(g));
        return out;
    }

    @Test
    void examples() {
        assertEquals("[[root/4.txt, root/a/2.txt, root/c/d/4.txt], [root/a/1.txt, root/c/3.txt]]", solve("root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)", "root/c/d 4.txt(efgh)", "root 4.txt(efgh)").toString());
        assertEquals("[]", solve("root/a 1.txt(x)", "root/b 1.txt(y)").toString());
    }
}
''',
trace=r'''
function run(P) {
  const m = {}; A.step('Each line is a directory with its files.', A.arr('paths', P, { noIdx: true })); P.forEach((l, i) => { const [d, ...f] = l.split(' '); f.forEach(x => { const [n, c] = x.slice(0, -1).split('('); (m[c] ||= []).push(`${d}/${n}`); A.step(`${d}/${n} contains "${c}".`, A.arr('paths', P, { noIdx: true, hl: { [i]: 'cur' } }), A.map('files by content', Object.fromEntries(Object.entries(m).map(([k, v]) => [k, v.join(', ')])), { hl: c })); }); }); const g = Object.values(m).filter(v => v.length > 1); A.step(`${g.length} group${g.length === 1 ? '' : 's'} with at least two files.`, A.arr('Result', g.map(v => v.join(', ')), { noIdx: true }));
}
A.scenario('Two groups', '3 directories', () => run(['root/a 1.txt(abcd) 2.txt(efgh)', 'root/c 3.txt(abcd)', 'root/c/d 4.txt(efgh)']));
A.scenario('One unique file', '2 directories', () => run(['home a.txt(hi) b.txt(yo)', 'home/x c.txt(hi) d.txt(hi)']));
'''),

P(num=1603, slug="design-parking-system", title="Design Parking System", diff="Easy", topic="Design", cls="ParkingSystem",
idea="Store the free places in an array indexed by the car type.",
vname="One counter per size",
variants=[dict(
name="Keep the parked cars",
idea="Store every parked car and count those of the same type each time.",
approach=r'''
**Recompute the state.** A list holds the parked cars. For each new car, count the cars of its type and compare with the capacity.

* Time: **O(n)** — per call, `n` parked cars.
* Space: **O(n)** — the list.
''',
tc="n", sc="n",
java=r'''
public class ParkingSystem {

    private final int[] capacity;
    private final List<Integer> parked = new ArrayList<>();

    public ParkingSystem(int big, int medium, int small) {
        capacity = new int[]{0, big, medium, small};
    }

    public boolean addCar(int carType) {
        int same = 0;
        for (int car : parked) if (car == carType) same++;
        if (same == capacity[carType]) return false;
        parked.add(carType);
        return true;
    }
}
''',
trace=r'''
function run(f, C) {
  const P = []; A.step('Keep a list of parked cars (1 big, 2 medium, 3 small).', A.arr('capacity', f, { noIdx: true }), A.arr('parked', P)); C.forEach(c => { const s = P.filter(x => x === c).length, ok = s < f[c - 1]; const hl = Object.fromEntries(P.map((x, i) => [i, x === c ? 'cur' : ''])); if (ok) { P.push(c); hl[P.length - 1] = 'ok'; } A.step(`Type ${c}: ${s} of ${f[c - 1]} places taken. ${ok ? 'Park it.' : 'Full.'}`, A.arr('capacity', f, { noIdx: true, hl: { [c - 1]: 'cur' } }), A.arr('parked', P, { hl })); });
}
A.scenario('No small places', '(1, 1, 0)', () => run([1, 1, 0], [1, 2, 3, 1]));
''',
)],
spec=r'''
A parking lot has `big`, `medium` and `small` places. `addCar(type)` (1 big, 2 medium, 3 small) parks a car in a place of its own size and returns true, or returns false if none is free.

**Example**
```
ParkingSystem(1, 1, 0): addCar(1) → true, addCar(2) → true, addCar(3) → false, addCar(1) → false
```

**Constraints**
* `0 <= places <= 1000`, up to `1000` calls
''',
approach=r'''
**Count down.** The car type is the index into an array of free places. If the counter is positive, lower it and return true.

* Time: **O(1)** — per call.
* Space: **O(1)** — three counters.
''',
tc="1", sc="1",
java=r'''
public class ParkingSystem {

    private final int[] free;

    public ParkingSystem(int big, int medium, int small) {
        free = new int[]{0, big, medium, small};
    }

    public boolean addCar(int carType) {
        if (free[carType] == 0) return false;
        free[carType]--;
        return true;
    }
}
''',
test=r'''
class ParkingSystemTest {

    @Test
    void examples() {
        ParkingSystem p = new ParkingSystem(1, 1, 0);
        assertTrue(p.addCar(1));
        assertTrue(p.addCar(2));
        assertFalse(p.addCar(3));
        assertFalse(p.addCar(1));
    }
}
''',
trace=r'''
function run(f, C) {
  const N = ['big', 'medium', 'small'], g = f.slice(); const V = hl => A.arr('free: big, medium, small', g, { noIdx: true, hl }); A.step('One counter per size.', V({})); C.forEach(c => { const ok = g[c - 1] > 0; if (ok) g[c - 1]--; A.step(`A ${N[c - 1]} car: ${ok ? `parked, ${g[c - 1]} left` : 'no place is free'}.`, V({ [c - 1]: ok ? 'ok' : 'bad' }), A.text('Result', ok, ok ? 'ok' : 'bad')); });
}
A.scenario('No small places', '(1, 1, 0)', () => run([1, 1, 0], [1, 2, 3, 1]));
A.scenario('Two medium places', '(0, 2, 1)', () => run([0, 2, 1], [2, 2, 2, 3]));
'''),

P(num=1352, slug="product-of-the-last-k-numbers", title="Product of the Last K Numbers", diff="Medium", topic="Design", cls="ProductOfNumbers",
idea="A quotient of two prefix products gives any product; a zero wipes out everything before it.",
vname="Prefix products that restart at 0",
variants=[dict(
name="Multiply on demand",
idea="Store the numbers and multiply the last k for each question.",
approach=r'''
**Direct solution.** `add` is a list append; `getProduct` multiplies `k` numbers.

* Time: **O(k)** — per question; adding is O(1).
* Space: **O(n)** — the numbers.
''',
tc="n", sc="n",
java=r'''
public class ProductOfNumbers {

    private final List<Integer> numbers = new ArrayList<>();

    public void add(int num) {
        numbers.add(num);
    }

    public int getProduct(int k) {
        int product = 1;
        for (int i = numbers.size() - k; i < numbers.size(); i++) product *= numbers.get(i);
        return product;
    }
}
''',
trace=r'''
function run(a, k) {
  A.step('The numbers so far.', A.arr('numbers', a)); let p = 1; for (let i = a.length - k; i < a.length; i++) { p *= a[i]; A.step(`Multiply by ${a[i]}: ${p}.`, A.arr('numbers', a, { range: [a.length - k, a.length - 1], hl: { [i]: 'cur' } }), A.vars({ product: p })); } A.step(`getProduct(${k}) = ${p}.`, A.text('Result', p, 'ok'));
}
A.scenario('Last three numbers', '3, 0, 2, 5, 4', () => run([3, 0, 2, 5, 4], 3));
''',
)],
spec=r'''
`add(num)` appends a number to a stream. `getProduct(k)` returns the product of the last `k` numbers.

**Example**
```
add 3, 0, 2, 5, 4: getProduct(2) → 20, getProduct(3) → 40, getProduct(4) → 0
add 8:             getProduct(2) → 32
```

**Constraints**
* `0 <= num <= 100`, up to `4 * 10^4` calls, products fit in an `int`
''',
approach=r'''
**Prefix products.** Each entry is the product of all numbers since the last zero, with a 1 in front. The product of the last `k` is the last entry divided by the one `k` places earlier. A zero clears the list; if `k` reaches back to or beyond it, the product is 0.

* Time: **O(1)** — per call.
* Space: **O(n)** — the prefix products.
''',
tc="1", sc="n",
java=r'''
public class ProductOfNumbers {

    private final List<Integer> prefix = new ArrayList<>(List.of(1));

    public void add(int num) {
        if (num == 0) {
            prefix.clear();
            prefix.add(1);
        } else prefix.add(prefix.getLast() * num);
    }

    public int getProduct(int k) {
        int n = prefix.size();
        return k >= n ? 0 : prefix.getLast() / prefix.get(n - 1 - k);
    }
}
''',
test=r'''
class ProductOfNumbersTest {

    @Test
    void examples() {
        ProductOfNumbers p = new ProductOfNumbers();
        for (int x : new int[]{3, 0, 2, 5, 4}) p.add(x);
        assertEquals(20, p.getProduct(2));
        assertEquals(40, p.getProduct(3));
        assertEquals(0, p.getProduct(4));
        p.add(8);
        assertEquals(32, p.getProduct(2));
    }
}
''',
trace=r'''
function run(ops) {
  let p = [1]; A.step('Start with the empty product 1.', A.arr('prefix products', p)); const S = []; for (const [o, x] of ops) { if (o === 'add') { S.push(x); if (!x) p = [1]; else p.push(p.at(-1) * x); A.step(x ? `add(${x}): the new prefix product is ${p.at(-1)}.` : 'add(0): start again.', A.arr('stream', S, { hl: { [S.length - 1]: 'cur' } }), A.arr('prefix products', p, { hl: { [p.length - 1]: 'cur' } })); } else { const n = p.length, z = x >= n, r = z ? 0 : p[n - 1] / p[n - 1 - x]; A.step(z ? `getProduct(${x}): a zero is among them, so 0.` : `getProduct(${x}) = ${p[n - 1]} / ${p[n - 1 - x]} = ${r}.`, A.arr('stream', S, { range: [S.length - x, S.length - 1] }), A.arr('prefix products', p, { hl: z ? {} : { [n - 1]: 'ok', [n - 1 - x]: 'alt' } }), A.text('Result', r, 'ok')); } }
}
A.scenario('A zero in the stream', '3, 0, 2, 5, 4', () => run([['add', 3], ['add', 0], ['add', 2], ['add', 5], ['add', 4], ['get', 2], ['get', 3], ['get', 4], ['add', 8], ['get', 2]]));
A.scenario('Without zeros', '2, 3, 7', () => run([['add', 2], ['add', 3], ['add', 7], ['get', 1], ['get', 3]]));
'''),

P(num=3208, slug="alternating-groups-ii", title="Alternating Groups II", diff="Medium", topic="Sliding Window", cls="AlternatingGroups",
idea="Walk around the circle and count each position where the current run has at least k tiles.",
vname="Length of the alternating run",
variants=[dict(
name="Check every group",
idea="Test the k tiles from each start.",
approach=r'''
**Brute force.** For each start, compare all neighbours inside the group.

* Time: **O(n · k)** — up to `k - 1` comparisons per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class AlternatingGroups {

    public int numberOfAlternatingGroups(int[] colors, int k) {
        int n = colors.length, groups = 0;
        for (int i = 0; i < n; i++) {
            int length = 1;
            while (length < k && colors[(i + length) % n] != colors[(i + length - 1) % n]) length++;
            if (length == k) groups++;
        }
        return groups;
    }
}
''',
trace=r'''
function run(c, k) {
  const n = c.length; let g = 0; A.step(`Check ${k} tiles from every start.`, A.arr('tiles', c)); for (let i = 0; i < n; i++) { let l = 1; while (l < k && c[(i + l) % n] !== c[(i + l - 1) % n]) l++; const ok = l === k; if (ok) g++; const hl = {}; for (let j = 0; j < l; j++) hl[(i + j) % n] = ok ? 'ok' : 'sel'; if (!ok) hl[(i + l) % n] = 'bad'; A.step(`From ${i}: ${ok ? 'all neighbours differ' : `equal neighbours after ${l} tile${l > 1 ? 's' : ''}`}.`, A.arr('tiles', c, { hl }), A.vars({ groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Across the border', '[0,1,0,1,0], k = 3', () => run([0, 1, 0, 1, 0], 3));
''',
)],
spec=r'''
`colors` is a circle of red (0) and blue (1) tiles. Count the groups of `k` neighbouring tiles whose colours alternate.

**Example**
```
[0,1,0,1,0], k = 3     → 3
[0,1,0,0,1,0,1], k = 6 → 2
[1,1,0,1], k = 4       → 0
```

**Constraints**
* `3 <= k <= colors.length <= 10^5`
''',
approach=r'''
**One run counter.** Go `k - 1` tiles beyond the end, so that groups across the border are complete. If a tile differs from the one before, the run grows, otherwise it restarts at 1. Whenever it is at least `k`, one group ends here.

* Time: **O(n + k)** — one pass around the circle and a bit more.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class AlternatingGroups {

    public int numberOfAlternatingGroups(int[] colors, int k) {
        int n = colors.length, run = 1, groups = 0;
        for (int i = 1; i < n + k - 1; i++) {
            run = colors[i % n] != colors[(i - 1) % n] ? run + 1 : 1;
            if (run >= k) groups++;
        }
        return groups;
    }
}
''',
test=r'''
class AlternatingGroupsTest {

    private final AlternatingGroups solution = new AlternatingGroups();

    @Test
    void examples() {
        assertEquals(3, solution.numberOfAlternatingGroups(new int[]{0, 1, 0, 1, 0}, 3));
        assertEquals(2, solution.numberOfAlternatingGroups(new int[]{0, 1, 0, 0, 1, 0, 1}, 6));
        assertEquals(0, solution.numberOfAlternatingGroups(new int[]{1, 1, 0, 1}, 4));
        assertEquals(4, solution.numberOfAlternatingGroups(new int[]{0, 1, 0, 1}, 3));
    }
}
''',
trace=r'''
function run(c, k) {
  const n = c.length, e = [...c, ...c.slice(0, k - 1)]; let r = 1, g = 0; A.step(`Repeat the first ${k - 1} tiles at the end to close the circle.`, A.arr('tiles', e, { range: [0, n - 1] })); for (let i = 1; i < e.length; i++) { r = e[i] !== e[i - 1] ? r + 1 : 1; if (r >= k) g++; A.step(e[i] === e[i - 1] ? 'Same colour as before: the run restarts.' : `The colour changes: run of ${r}${r >= k ? `, a group of ${k} ends here` : ''}.`, A.arr('tiles', e, { range: [i - Math.min(r, k) + 1, i], hl: { [i]: r >= k ? 'ok' : 'cur' } }), A.vars({ run: r, groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Across the border', '[0,1,0,1,0], k = 3', () => run([0, 1, 0, 1, 0], 3));
A.scenario('Long groups', '[0,1,0,0,1,0,1], k = 6', () => run([0, 1, 0, 0, 1, 0, 1], 6));
'''),

P(num=921, slug="minimum-add-to-make-parentheses-valid", title="Minimum Add to Make Parentheses Valid", diff="Medium", topic="Greedy", cls="MinAddParentheses",
idea="Count open brackets; a closing one without a partner needs a new opening one.",
vname="Balance counter",
variants=[dict(
name="Stack of unmatched brackets",
idea="Cancel matching pairs on a stack; what is left needs one partner each.",
approach=r'''
**Stack.** Push every bracket; if a `)` meets a `(` on top, remove the pair instead. The size of the stack at the end is the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class MinAddParentheses {

    public int minAddToMakeValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == ')' && !stack.isEmpty() && stack.peek() == '(') stack.pop();
            else stack.push(c);
        }
        return stack.size();
    }
}
''',
trace=r'''
function run(s) {
  const t = []; A.step('Remove matching pairs with a stack.', A.chars('s', s), A.stack('stack', t)); [...s].forEach((c, i) => { const m = c === ')' && t.at(-1) === '('; if (m) t.pop(); else t.push(c); A.step(m ? 'This ) matches the ( on top: remove both.' : `Push ${c}.`, A.chars('s', s, { hl: { [i]: m ? 'ok' : 'cur' } }), A.stack('stack', t)); }); A.step(`${t.length} brackets have no partner.`, A.text('Result', t.length, 'ok'));
}
A.scenario('Both kinds missing', '"()))(("', () => run('()))(('));
''',
)],
spec=r'''
Return the fewest parentheses that must be inserted to make `s` valid.

**Example**
```
"())" → 1
"(((" → 3
```

**Constraints**
* `1 <= s.length <= 1000`, only `(` and `)`
''',
approach=r'''
**Two needs.** `open` counts opening brackets still waiting. A `)` closes one of them; if there is none, one `(` must be added. At the end, each waiting bracket needs a `)`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinAddParentheses {

    public int minAddToMakeValid(String s) {
        int open = 0, added = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') open++;
            else if (open > 0) open--;
            else added++;
        }
        return added + open;
    }
}
''',
test=r'''
class MinAddParenthesesTest {

    private final MinAddParentheses solution = new MinAddParentheses();

    @Test
    void examples() {
        assertEquals(1, solution.minAddToMakeValid("())"));
        assertEquals(3, solution.minAddToMakeValid("((("));
        assertEquals(4, solution.minAddToMakeValid("()))(("));
        assertEquals(0, solution.minAddToMakeValid("(())"));
    }
}
''',
trace=r'''
function run(s) {
  let o = 0, a = 0; A.step('Count the open brackets.', A.chars('s', s)); [...s].forEach((c, i) => { let t; if (c === '(') { o++; t = 'One more is open.'; } else if (o) { o--; t = 'It closes an open one.'; } else { a++; t = 'Nothing is open: one ( must be added.'; } A.step(t, A.chars('s', s, { hl: { [i]: t[0] === 'N' ? 'bad' : 'cur' } }), A.vars({ open: o, added: a })); }); A.step(`${a} added + ${o} still open = ${a + o}.`, A.text('Result', a + o, 'ok'));
}
A.scenario('Both kinds missing', '"()))(("', () => run('()))(('));
A.scenario('One closing too many', '"())"', () => run('())'));
'''),

P(num=1323, slug="maximum-69-number", title="Maximum 69 Number", diff="Easy", topic="Greedy", cls="Maximum69Number",
idea="The leftmost 6 has the largest place value; turning it into 9 adds the most.",
vname="Raise the first 6",
variants=[dict(
name="Replace in the string",
idea="Convert to text and replace the first 6.",
approach=r'''
**Library call.** `replaceFirst` changes only the leftmost 6.

* Time: **O(log n)** — the number of digits.
* Space: **O(log n)** — the text.
''',
tc="logn", sc="logn",
java=r'''
public class Maximum69Number {

    public int maximum69Number(int num) {
        return Integer.parseInt(String.valueOf(num).replaceFirst("6", "9"));
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n), k = s.indexOf('6'); A.step('Write the number as text.', A.chars('num', s)); for (let i = 0; i < s.length; i++) { A.step(s[i] === '6' ? `The first 6 is at ${i}.` : `Position ${i} is 9: go on.`, A.chars('num', s, { hl: { [i]: s[i] === '6' ? 'ok' : 'cur' } })); if (i === k) break; } const r = s.replace('6', '9'); A.step(k < 0 ? 'No 6 found.' : 'Replace it by 9.', A.chars('new', r, { hl: k < 0 ? {} : { [k]: 'ok' } })); A.step(`Result: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Six after a nine', 'num = 9669', () => run(9669));
''',
)],
spec=r'''
`num` consists of the digits 6 and 9. Change at most one digit (6 to 9 or 9 to 6) to get the largest number.

**Example**
```
9669 → 9969
9996 → 9999
9999 → 9999
```

**Constraints**
* `1 <= num <= 10^4`
''',
approach=r'''
**Arithmetic only.** Go through the digits from the right and remember the place value of the last 6 seen: it is the leftmost one. Adding 3 times this value turns it into 9. If there is no 6, the value stays 0.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class Maximum69Number {

    public int maximum69Number(int num) {
        int place = 0;
        for (int p = 1, rest = num; rest > 0; p *= 10, rest /= 10) if (rest % 10 == 6) place = p;
        return num + 3 * place;
    }
}
''',
test=r'''
class Maximum69NumberTest {

    private final Maximum69Number solution = new Maximum69Number();

    @Test
    void examples() {
        assertEquals(9969, solution.maximum69Number(9669));
        assertEquals(9999, solution.maximum69Number(9996));
        assertEquals(9999, solution.maximum69Number(9999));
        assertEquals(9, solution.maximum69Number(6));
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n); let q = 0, p = 1; A.step('Look for the leftmost 6, going from right to left.', A.chars('num', s)); for (let i = s.length - 1; i >= 0; i--, p *= 10) { const six = s[i] === '6'; if (six) q = p; A.step(six ? `A 6 with place value ${p}: remember it.` : 'A 9: nothing to gain.', A.chars('num', s, { hl: { [i]: six ? 'ok' : 'cur' } }), A.vars({ place: q })); } A.step(q ? `Add 3 × ${q}: ${n + 3 * q}.` : 'There is no 6: keep the number.', A.text('Result', n + 3 * q, 'ok'));
}
A.scenario('Two sixes', 'num = 9669', () => run(9669));
A.scenario('No six', 'num = 9999', () => run(9999));
'''),

P(num=441, slug="arranging-coins", title="Arranging Coins", diff="Easy", topic="Math", cls="ArrangingCoins",
idea="k complete rows need k(k + 1)/2 coins, so k follows from a square root.",
vname="Solve the quadratic equation",
variants=[dict(
name="Build row by row",
idea="Take away 1, 2, 3 … coins as long as possible.",
approach=r'''
**Simulation.** Subtract the size of the next row while enough coins are left.

* Time: **O(√n)** — the number of rows.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ArrangingCoins {

    public int arrangeCoins(int n) {
        int row = 0;
        while (n > row) n -= ++row;
        return row;
    }
}
''',
trace=r'''
function run(n) {
  let k = 0; const R = []; A.step(`Start with ${n} coins.`, A.vars({ coins: n })); while (n > k) { n -= ++k; R.push(k); A.step(`Row ${k} uses ${k} coin${k > 1 ? 's' : ''}; ${n} left.`, A.arr('rows', R, { hl: { [k - 1]: 'ok' }, noIdx: true }), A.vars({ coins: n })); } A.step(`Row ${k + 1} is not possible. ${k} complete rows.`, A.text('Result', k, 'ok'));
}
A.scenario('Coins left over', 'n = 8', () => run(8));
''',
), dict(
name="Binary search",
idea="The number of needed coins grows with k, so search for the last k that fits.",
approach=r'''
**Search the answer.** Halve the range of `k` and compare `k(k + 1) / 2` with `n`, using `long`.

* Time: **O(log n)** — halving.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class ArrangingCoins {

    public int arrangeCoins(int n) {
        long lo = 1, hi = n;
        while (lo < hi) {
            long mid = (lo + hi + 1) >>> 1;
            if (mid * (mid + 1) / 2 <= n) lo = mid;
            else hi = mid - 1;
        }
        return (int) lo;
    }
}
''',
trace=r'''
function run(n) {
  let l = 1, h = n; const a = [...Array(n).keys()].map(i => i + 1); A.step('Search the last k whose staircase fits.', A.arr('k', a, { noIdx: true })); while (l < h) { const m = (l + h + 1) >> 1, c = m * (m + 1) / 2, ok = c <= n; A.step(`k = ${m} needs ${c} coins: ${ok ? 'fits' : 'too many'}.`, A.arr('k', a, { noIdx: true, range: [l - 1, h - 1], hl: { [m - 1]: ok ? 'ok' : 'bad' } })); if (ok) l = m; else h = m - 1; } A.step(`${l} complete rows.`, A.text('Result', l, 'ok'));
}
A.scenario('Coins left over', 'n = 8', () => run(8));
''',
)],
spec=r'''
Build a staircase from `n` coins in which row `i` has `i` coins. Return the number of complete rows.

**Example**
```
5 → 2
8 → 3
```

**Constraints**
* `1 <= n <= 2^31 - 1`
''',
approach=r'''
**Closed form.** The largest `k` with `k(k + 1) / 2 <= n` is `(√(8n + 1) - 1) / 2`, rounded down. `double` is exact enough for this range.

* Time: **O(1)** — one square root.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ArrangingCoins {

    public int arrangeCoins(int n) {
        return (int) ((Math.sqrt(8.0 * n + 1) - 1) / 2);
    }
}
''',
test=r'''
class ArrangingCoinsTest {

    private final ArrangingCoins solution = new ArrangingCoins();

    @Test
    void examples() {
        assertEquals(2, solution.arrangeCoins(5));
        assertEquals(3, solution.arrangeCoins(8));
        assertEquals(1, solution.arrangeCoins(1));
        assertEquals(65535, solution.arrangeCoins(2147483647));
        assertEquals(4, solution.arrangeCoins(10));
    }
}
''',
trace=r'''
function run(n) {
  A.step(`Find the largest k with k(k + 1)/2 ≤ ${n}.`, A.vars({ n })); const r = Math.sqrt(8 * n + 1); A.step(`√(8 · ${n} + 1) = √${8 * n + 1} ≈ ${r.toFixed(2)}.`, A.vars({ root: r.toFixed(2) })); const k = Math.floor((r - 1) / 2); A.step(`(${r.toFixed(2)} − 1) / 2 ≈ ${((r - 1) / 2).toFixed(2)}, rounded down: ${k}.`, A.vars({ k })); const l = n - k * (k + 1) / 2, R = [...Array(k + (l ? 1 : 0)).keys()].map(i => [...Array(k + 1).keys()].map(j => (j < (i < k ? i + 1 : l) ? '●' : ''))); A.step(`The staircase: ${k} complete rows${l ? ` and ${l} coin${l > 1 ? 's' : ''} left over` : ''}.`, A.grid('coins', R, { hl: Object.fromEntries(R.flatMap((x, i) => x.map((c, j) => [`${i},${j}`, c ? (i < k ? 'ok' : 'bad') : '']))) })); A.step(`${k} complete rows.`, A.text('Result', k, 'ok'));
}
A.scenario('Coins left over', 'n = 8', () => run(8));
A.scenario('Exact staircase', 'n = 10', () => run(10));
'''),

P(num=2592, slug="maximize-greatness-of-an-array", title="Maximize Greatness of an Array", diff="Medium", topic="Two Pointers", cls="MaximizeGreatness",
idea="In sorted order, every number beats the smallest one that has not been beaten yet.",
vname="Beat the smallest open value",
variants=[dict(
name="The largest frequency",
idea="Only equal values stand in the way: the answer is n minus the largest count.",
approach=r'''
**Counting argument.** In sorted order, pair each number with the one `m` places later, where `m` is the largest number of equal values. That one is always larger, which gives `n - m` pairs. More is impossible: the `m` equal numbers need `m` chains, each of which ends in one unbeaten number.

* Time: **O(n)** — one pass with a hash map.
* Space: **O(n)** — the counts.
''',
tc="n", sc="n",
java=r'''
public class MaximizeGreatness {

    public int maximizeGreatness(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int most = 0;
        for (int x : nums) most = Math.max(most, count.merge(x, 1, Integer::sum));
        return nums.length - most;
    }
}
''',
trace=r'''
function run(a) {
  const c = new Map(); let m = 0; A.step('Count equal values.', A.arr('nums', a)); a.forEach((x, i) => { c.set(x, (c.get(x) || 0) + 1); m = Math.max(m, c.get(x)); A.step(`${x} seen ${c.get(x)} time${c.get(x) > 1 ? 's' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('count', c, { hl: x }), A.vars({ most: m })); }); const s = a.slice().sort((x, y) => x - y); A.step(`Sorted, each number is beaten by the one ${m} places later.`, A.arr('nums', s), A.arr('partner', s.map((_, i) => s[i + m] ?? '–'))); A.step(`${a.length} − ${m} = ${a.length - m}.`, A.text('Result', a.length - m, 'ok'));
}
A.scenario('Repeated values', '[1,3,5,2,1,3,1]', () => run([1, 3, 5, 2, 1, 3, 1]));
''',
)],
spec=r'''
Rearrange `nums` into `perm`. The greatness is the number of indices with `perm[i] > nums[i]`. Return the largest possible greatness.

**Example**
```
[1,3,5,2,1,3,1] → 4
[1,2,3,4]       → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Greedy matching.** Sort. `beaten` points to the smallest value without a larger partner. Go through all values: if one is larger than `nums[beaten]`, match them and move the pointer. Using a larger number than necessary would never help.

* Time: **O(n log n)** — sorting; the matching is one pass.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MaximizeGreatness {

    public int maximizeGreatness(int[] nums) {
        Arrays.sort(nums);
        int beaten = 0;
        for (int x : nums) if (x > nums[beaten]) beaten++;
        return beaten;
    }
}
''',
test=r'''
class MaximizeGreatnessTest {

    private final MaximizeGreatness solution = new MaximizeGreatness();

    @Test
    void examples() {
        assertEquals(4, solution.maximizeGreatness(new int[]{1, 3, 5, 2, 1, 3, 1}));
        assertEquals(3, solution.maximizeGreatness(new int[]{1, 2, 3, 4}));
        assertEquals(0, solution.maximizeGreatness(new int[]{5, 5, 5}));
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let b = 0; A.step('Sort the numbers.', A.arr('nums', a)); a.forEach((x, i) => { const w = x > a[b]; A.step(w ? `${x} beats ${a[b]} at ${b}: move the pointer.` : `${x} does not beat ${a[b]}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(b).keys()].map(k => [k, 'sel'])), [b]: w ? 'ok' : 'alt', [i]: 'cur' } }), A.vars({ beaten: b + (w ? 1 : 0) })); if (w) b++; }); A.step(`Greatness ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Repeated values', '[1,3,5,2,1,3,1]', () => run([1, 3, 5, 2, 1, 3, 1]));
A.scenario('Different values', '[1,2,3,4]', () => run([1, 2, 3, 4]));
'''),

P(num=1518, slug="water-bottles", title="Water Bottles", diff="Easy", topic="Math", cls="WaterBottles",
idea="An exchange takes x empty bottles and gives one back later, so the number of exchanges is a division.",
vname="Each exchange costs x − 1 bottles",
variants=[dict(
name="Simulate the exchanges",
idea="Exchange as many empty bottles as possible in each round.",
approach=r'''
**Rounds.** In each round, `empty / x` new bottles are drunk; they and the remainder are the empty bottles of the next round.

* Time: **O(log n)** — the number of empty bottles shrinks by a factor each round.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class WaterBottles {

    public int numWaterBottles(int numBottles, int numExchange) {
        int drunk = numBottles, empty = numBottles;
        while (empty >= numExchange) {
            int full = empty / numExchange;
            drunk += full;
            empty = empty % numExchange + full;
        }
        return drunk;
    }
}
''',
trace=r'''
function run(n, x) {
  let d = n, e = n; A.step(`Drink all ${n} bottles.`, A.vars({ drunk: d, empty: e })); while (e >= x) { const f = Math.floor(e / x), r = e % x; A.step(`${e} empty bottles give ${f} full one${f > 1 ? 's' : ''}; ${r} stay${r === 1 ? 's' : ''} over.`, A.vars({ full: f, over: r })); d += f; e = r + f; A.step('Drink them.', A.vars({ drunk: d, empty: e })); } A.step(`${e} empty bottle${e > 1 ? 's are' : ' is'} not enough. Total ${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Fifteen bottles', '15 bottles, exchange 4', () => run(15, 4));
''',
)],
spec=r'''
You have `numBottles` full bottles. `numExchange` empty ones can be exchanged for a full one. Return how many bottles you can drink.

**Example**
```
9, 3  → 13
15, 4 → 19
```

**Constraints**
* `1 <= numBottles <= 100`, `2 <= numExchange <= 100`
''',
approach=r'''
**Net loss per exchange.** After drinking the new bottle, you have it empty again, so each exchange loses `x - 1` bottles. You can go on while at least `x` are left, which means that at least one always remains: `(n - 1) / (x - 1)` exchanges.

* Time: **O(1)** — one division.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class WaterBottles {

    public int numWaterBottles(int numBottles, int numExchange) {
        return numBottles + (numBottles - 1) / (numExchange - 1);
    }
}
''',
test=r'''
class WaterBottlesTest {

    private final WaterBottles solution = new WaterBottles();

    @Test
    void examples() {
        assertEquals(13, solution.numWaterBottles(9, 3));
        assertEquals(19, solution.numWaterBottles(15, 4));
        assertEquals(1, solution.numWaterBottles(1, 2));
        assertEquals(3, solution.numWaterBottles(2, 2));
    }
}
''',
trace=r'''
function run(n, x) {
  A.step(`Drink all ${n} bottles.`, A.vars({ drunk: n, empty: n })); let e = n, d = n, k = 0; while (e >= x) { e -= x - 1; d++; k++; A.step(`Exchange ${x} empty ones, drink the new one, and keep it empty: ${x - 1} fewer.`, A.vars({ drunk: d, empty: e, exchanges: k })); } A.step(`The number of exchanges is (${n} − 1) / (${x} − 1), rounded down: ${k}.`, A.vars({ exchanges: k })); A.step(`${n} + ${k} = ${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Nine bottles', '9 bottles, exchange 3', () => run(9, 3));
A.scenario('Fifteen bottles', '15 bottles, exchange 4', () => run(15, 4));
'''),

P(num=1526, slug="minimum-number-of-increments-on-subarrays-to-form-a-target-array", title="Minimum Number of Increments on Subarrays to Form a Target Array", diff="Hard", topic="Greedy", cls="MinIncrementsOnSubarrays",
idea="Operations continue from one element to the next; only a rise needs new ones.",
vname="Sum of all rises",
variants=[dict(
name="Divide at the minimum",
idea="Raise the whole range to its smallest value, then solve the parts between the minima.",
approach=r'''
**Recursion.** A range needs `min - base` operations as a whole. The minimum splits it into two parts that start from this level. For sorted input, each split removes one element only.

* Time: **O(n²)** — a scan per split in the worst case.
* Space: **O(n)** — recursion depth.
''',
tc="n2", sc="n",
java=r'''
public class MinIncrementsOnSubarrays {

    public int minNumberOperations(int[] target) {
        return solve(target, 0, target.length, 0);
    }

    private int solve(int[] a, int from, int to, int base) {
        if (from >= to) return 0;
        int low = from;
        for (int i = from; i < to; i++) if (a[i] < a[low]) low = i;
        return a[low] - base + solve(a, from, low, a[low]) + solve(a, low + 1, to, a[low]);
    }
}
''',
trace=r'''
function run(a) {
  let s = 0; const cur = a.map(() => 0); A.step('Raise each range to its minimum.', A.arr('target', a), A.arr('current', cur)); (function f(l, r, b) { if (l >= r) return; let m = l; for (let i = l; i < r; i++) if (a[i] < a[m]) m = i; const d = a[m] - b; s += d; for (let i = l; i < r; i++) cur[i] = a[m]; A.step(`Range ${l} to ${r - 1}: minimum ${a[m]}, ${d} operation${d === 1 ? '' : 's'}.`, A.arr('target', a, { range: [l, r - 1], hl: { [m]: 'ok' } }), A.arr('current', cur, { range: [l, r - 1] }), A.vars({ operations: s })); f(l, m, a[m]); f(m + 1, r, a[m]); })(0, a.length, 0); A.step(`${s} operations.`, A.text('Result', s, 'ok'));
}
A.scenario('Two hills', '[3,1,5,4,2]', () => run([3, 1, 5, 4, 2]));
''',
)],
spec=r'''
Starting from zeros, one operation adds 1 to every element of a chosen subarray. Return the fewest operations that produce `target`.

**Example**
```
[1,2,3,2,1] → 3
[3,1,1,2]   → 4
[3,1,5,4,2] → 7
```

**Constraints**
* `1 <= target.length <= 10^5`, values up to `10^5`
''',
approach=r'''
**Count the starts.** At element `i`, `target[i]` operations are active. All that were active at `i - 1` can go on for free. If the target is higher, exactly the difference must start here; if lower, some just end.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinIncrementsOnSubarrays {

    public int minNumberOperations(int[] target) {
        int operations = target[0];
        for (int i = 1; i < target.length; i++) operations += Math.max(0, target[i] - target[i - 1]);
        return operations;
    }
}
''',
test=r'''
class MinIncrementsOnSubarraysTest {

    private final MinIncrementsOnSubarrays solution = new MinIncrementsOnSubarrays();

    @Test
    void examples() {
        assertEquals(3, solution.minNumberOperations(new int[]{1, 2, 3, 2, 1}));
        assertEquals(4, solution.minNumberOperations(new int[]{3, 1, 1, 2}));
        assertEquals(7, solution.minNumberOperations(new int[]{3, 1, 5, 4, 2}));
        assertEquals(1, solution.minNumberOperations(new int[]{1, 1, 1, 1}));
    }
}
''',
trace=r'''
function run(a) {
  const H = Math.max(...a), G = [...Array(H).keys()].map(r => a.map(x => (x >= H - r ? '■' : ''))); let s = 0; A.step('Draw the target as columns. Each horizontal bar is one operation.', A.grid('target', G), A.arr('target', a)); a.forEach((x, i) => { const p = i ? a[i - 1] : 0, d = Math.max(0, x - p); s += d; const hl = {}; for (let h = p + 1; h <= x; h++) hl[`${H - h},${i}`] = 'ok'; A.step(d ? `From ${p} to ${x}: ${d} new bar${d > 1 ? 's' : ''} start${d > 1 ? '' : 's'}.` : `From ${p} to ${x}: nothing new.`, A.grid('target', G, { hl }), A.vars({ operations: s })); }); A.step(`${s} operations.`, A.text('Result', s, 'ok'));
}
A.scenario('One hill', '[1,2,3,2,1]', () => run([1, 2, 3, 2, 1]));
A.scenario('Two hills', '[3,1,5,4,2]', () => run([3, 1, 5, 4, 2]));
'''),

P(num=3005, slug="count-elements-with-maximum-frequency", title="Count Elements With Maximum Frequency", diff="Easy", topic="Counting", cls="MaxFrequencyElements",
idea="When a count reaches a new maximum, restart the total; when it ties, add it.",
vname="Update the total while counting",
variants=[dict(
name="Count first, then add",
idea="Build the counts, find the largest, and add up all equal ones.",
approach=r'''
**Two passes.** The hash map holds the counts. A pass over the counts finds the maximum, another one adds the counts that equal it.

* Time: **O(n)** — counting and two passes.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class MaxFrequencyElements {

    public int maxFrequencyElements(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : nums) count.merge(x, 1, Integer::sum);
        int most = 0, total = 0;
        for (int c : count.values()) most = Math.max(most, c);
        for (int c : count.values()) if (c == most) total += c;
        return total;
    }
}
''',
trace=r'''
function run(a) {
  const c = new Map(); A.step('Count all values.', A.arr('nums', a)); a.forEach(x => c.set(x, (c.get(x) || 0) + 1)); A.step('The counts.', A.hashTable('count', c)); const m = Math.max(...c.values()); A.step(`The highest is ${m}.`, A.hashTable('count', c), A.vars({ highest: m })); let t = 0; c.forEach((v, k) => { if (v === m) { t += v; A.step(`${k} has this frequency: add ${v}.`, A.hashTable('count', c, { hl: k }), A.vars({ total: t })); } }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1,4]', () => run([1, 2, 2, 3, 1, 4]));
''',
)],
spec=r'''
Return the sum of the frequencies of all values that have the highest frequency in `nums`.

**Example**
```
[1,2,2,3,1,4] → 4   (1 and 2 occur twice each)
[1,2,3,4,5]   → 5
```

**Constraints**
* `1 <= nums.length <= 100`, `1 <= nums[i] <= 100`
''',
approach=r'''
**One pass.** Count in an array. A count larger than `most` starts a new total; a count equal to `most` adds one more value of this frequency.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 101 counters.
''',
tc="n", sc="1",
java=r'''
public class MaxFrequencyElements {

    public int maxFrequencyElements(int[] nums) {
        int[] count = new int[101];
        int most = 0, total = 0;
        for (int x : nums) {
            int c = ++count[x];
            if (c > most) {
                most = c;
                total = c;
            } else if (c == most) total += c;
        }
        return total;
    }
}
''',
test=r'''
class MaxFrequencyElementsTest {

    private final MaxFrequencyElements solution = new MaxFrequencyElements();

    @Test
    void examples() {
        assertEquals(4, solution.maxFrequencyElements(new int[]{1, 2, 2, 3, 1, 4}));
        assertEquals(5, solution.maxFrequencyElements(new int[]{1, 2, 3, 4, 5}));
        assertEquals(3, solution.maxFrequencyElements(new int[]{7, 7, 7, 1}));
    }
}
''',
trace=r'''
function run(a) {
  const c = {}; let m = 0, t = 0; A.step('Count and keep the total for the highest frequency.', A.arr('nums', a)); a.forEach((x, i) => { c[x] = (c[x] || 0) + 1; let s; if (c[x] > m) { m = t = c[x]; s = 'a new highest frequency, restart the total'; } else if (c[x] === m) { t += m; s = 'ties the highest, add it'; } else s = 'below the highest'; A.step(`${x} has the count ${c[x]}: ${s}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map('count', c, { hl: String(x) }), A.vars({ highest: m, total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1,4]', () => run([1, 2, 2, 3, 1, 4]));
A.scenario('One value leads', '[7,7,1,7]', () => run([7, 7, 1, 7]));
'''),

P(num=3090, slug="maximum-length-substring-with-two-occurrences", title="Maximum Length Substring With Two Occurrences", diff="Easy", topic="Sliding Window", cls="MaxLengthTwoOccurrences",
idea="Extend the window to the right; if the new letter is there three times, move the left end.",
vname="Shrink when a letter occurs three times",
variants=[dict(
name="Extend from every start",
idea="Start at each index and stop at the first letter that occurs a third time.",
approach=r'''
**Brute force.** Fresh counters for each start.

* Time: **O(n²)** — formally; since a window has at most 52 letters, each start stops early.
* Space: **O(1)** — 26 counters.
''',
tc="n2", sc="1",
java=r'''
public class MaxLengthTwoOccurrences {

    public int maximumLengthSubstring(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[26];
            int j = i;
            while (j < s.length() && ++count[s.charAt(j) - 'a'] <= 2) j++;
            best = Math.max(best, j - i);
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  let b = 0; A.step('Extend from every start.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { const c = {}; let j = i; while (j < s.length && (c[s[j]] = (c[s[j]] || 0) + 1) <= 2) j++; b = Math.max(b, j - i); A.step(`From ${i}: "${s.slice(i, j)}", ${j < s.length ? `then a third ${s[j]}` : 'up to the end'}.`, A.chars('s', s, { range: [i, j - 1], hl: j < s.length ? { [j]: 'bad' } : {} }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Many b', '"bcbbbcba"', () => run('bcbbbcba'));
''',
)],
spec=r'''
Return the length of the longest substring in which each letter occurs at most twice.

**Example**
```
"bcbbbcba" → 4   ("bcba")
"aaaa"     → 2
```

**Constraints**
* `2 <= s.length <= 100`, lowercase letters
''',
approach=r'''
**Sliding window.** Only the letter just added can break the rule. Drop letters on the left until its count is 2 again.

* Time: **O(n)** — both ends only move forward.
* Space: **O(1)** — 26 counters.
''',
tc="n", sc="1",
java=r'''
public class MaxLengthTwoOccurrences {

    public int maximumLengthSubstring(String s) {
        int[] count = new int[26];
        int best = 0;
        for (int from = 0, to = 0; to < s.length(); to++) {
            int c = s.charAt(to) - 'a';
            count[c]++;
            while (count[c] > 2) count[s.charAt(from++) - 'a']--;
            best = Math.max(best, to - from + 1);
        }
        return best;
    }
}
''',
test=r'''
class MaxLengthTwoOccurrencesTest {

    private final MaxLengthTwoOccurrences solution = new MaxLengthTwoOccurrences();

    @Test
    void examples() {
        assertEquals(4, solution.maximumLengthSubstring("bcbbbcba"));
        assertEquals(2, solution.maximumLengthSubstring("aaaa"));
        assertEquals(6, solution.maximumLengthSubstring("abcabc"));
    }
}
''',
trace=r'''
function run(s) {
  let f = 0, b = 0; const c = {}; A.step('Extend the window letter by letter.', A.chars('s', s)); for (let t = 0; t < s.length; t++) { const x = s[t], o = f; c[x] = (c[x] || 0) + 1; while (c[x] > 2) c[s[f++]]--; b = Math.max(b, t - f + 1); A.step(f > o ? `A third ${x}: drop ${f - o} letter${f - o > 1 ? 's' : ''} on the left.` : `${x} occurs ${c[x]} time${c[x] > 1 ? 's' : ''}: fine.`, A.chars('s', s, { range: [f, t], hl: { [t]: f > o ? 'bad' : 'cur' } }), A.map('count', Object.fromEntries(Object.entries(c).filter(e => e[1]))), A.vars({ length: t - f + 1, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Many b', '"bcbbbcba"', () => run('bcbbbcba'));
A.scenario('Only one letter', '"aaaa"', () => run('aaaa'));
'''),

P(num=1160, slug="find-words-that-can-be-formed-by-characters", title="Find Words That Can Be Formed by Characters", diff="Easy", topic="Counting", cls="WordsFromCharacters",
idea="A word is good if no letter occurs more often in it than in chars.",
vname="Compare letter counts",
variants=[dict(
name="Cross out letters",
idea="Take the letters of each word out of a copy of chars, one after the other.",
approach=r'''
**Direct simulation.** For each letter, search it in the remaining supply and delete it. If it is not found, the word is not good.

* Time: **O(n · m)** — a search in `chars` (length `m`) for each of `n` letters.
* Space: **O(m)** — the copy.
''',
tc="n2", sc="n",
java=r'''
public class WordsFromCharacters {

    public int countCharacters(String[] words, String chars) {
        int total = 0;
        for (String word : words) {
            StringBuilder left = new StringBuilder(chars);
            boolean good = true;
            for (int i = 0; i < word.length() && good; i++) {
                int at = left.indexOf(word.substring(i, i + 1));
                if (at < 0) good = false;
                else left.deleteCharAt(at);
            }
            if (good) total += word.length();
        }
        return total;
    }
}
''',
trace=r'''
function run(W, ch) {
  let t = 0; A.step('Cross out the letters of each word.', A.chars('chars', ch)); W.forEach(w => { const u = {}; let bad = ''; for (const c of w) { let k = -1; for (let i = 0; i < ch.length; i++) if (ch[i] === c && !u[i]) { k = i; break; } if (k < 0) { bad = c; break; } u[k] = 'ok'; } if (!bad) t += w.length; A.step(bad ? `"${w}": no ${bad} is left.` : `"${w}" is good: add ${w.length}.`, A.chars('chars', ch, { hl: u }), A.vars({ total: t })); }); A.step(`Total length: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two good words', '"atach"', () => run(['cat', 'bt', 'hat', 'tree'], 'atach'));
''',
)],
spec=r'''
A word is good if it can be written with the letters of `chars`, using each at most once per word. Return the sum of the lengths of all good words.

**Example**
```
["cat","bt","hat","tree"], "atach"                → 6
["hello","world","leetcode"], "welldonehoneyr"    → 10
```

**Constraints**
* up to `1000` words with up to `100` letters
''',
approach=r'''
**Counting.** Count the letters of `chars` once. For each word, count its letters and stop as soon as one count is larger than the supply.

* Time: **O(n)** — `n` is the total number of letters.
* Space: **O(1)** — 26 counters each.
''',
tc="n", sc="1",
java=r'''
public class WordsFromCharacters {

    public int countCharacters(String[] words, String chars) {
        int[] supply = new int[26];
        for (char c : chars.toCharArray()) supply[c - 'a']++;
        int total = 0;
        for (String word : words) {
            int[] used = new int[26];
            boolean good = true;
            for (char c : word.toCharArray()) good &= ++used[c - 'a'] <= supply[c - 'a'];
            if (good) total += word.length();
        }
        return total;
    }
}
''',
test=r'''
class WordsFromCharactersTest {

    private final WordsFromCharacters solution = new WordsFromCharacters();

    @Test
    void examples() {
        assertEquals(6, solution.countCharacters(new String[]{"cat","bt","hat","tree"}, "atach"));
        assertEquals(10, solution.countCharacters(new String[]{"hello","world","leetcode"}, "welldonehoneyr"));
        assertEquals(0, solution.countCharacters(new String[]{"aa"}, "a"));
    }
}
''',
trace=r'''
function run(W, ch) {
  const N = s => [...s].reduce((o, c) => ((o[c] = (o[c] || 0) + 1), o), {}), S = N(ch); let t = 0; A.step('Count the letters in the supply.', A.chars('chars', ch), A.map('supply', S)); W.forEach((w, i) => { const u = N(w), m = Object.keys(u).filter(c => u[c] > (S[c] || 0)); if (!m.length) t += w.length; A.step(m.length ? `"${w}": not enough ${m.join(', ')}.` : `"${w}" is good: add ${w.length}.`, A.arr('words', W, { noIdx: true, hl: { [i]: m.length ? 'bad' : 'ok' } }), A.map('needed', u), A.map('supply', S), A.vars({ total: t })); }); A.step(`Total length: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two good words', '"atach"', () => run(['cat', 'bt', 'hat', 'tree'], 'atach'));
A.scenario('Longer words', '"welldonehoneyr"', () => run(['hello', 'world', 'leetcode'], 'welldonehoneyr'));
'''),

P(num=2954, slug="count-the-number-of-infection-sequences", title="Count the Number of Infection Sequences", diff="Hard", topic="Math", cls="InfectionSequences",
idea="Interleave the gaps with a multinomial coefficient; an inner gap can be filled from both ends.",
vname="Mix the gaps, double the inner ones",
variants=[dict(
name="Binomials with Pascal's triangle",
idea="Merge the gaps one after the other; each merge is a binomial coefficient.",
approach=r'''
**No modular division.** Going through the gaps, the places for a gap of length `g` among all `t` steps so far, itself included, can be chosen in `C(t, g)` ways. Each row of Pascal's triangle needs only additions. Gaps are processed in order, so the row number `t` only grows.

* Time: **O(n²)** — up to `n` rows of the triangle.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class InfectionSequences {

    public int numberOfSequence(int n, int[] sick) {
        int mod = 1_000_000_007, row = 0;
        long[] choose = new long[n + 1];
        choose[0] = 1;
        long ways = 1;
        for (int i = 0; i <= sick.length; i++) {
            int from = i == 0 ? 0 : sick[i - 1] + 1, to = i == sick.length ? n : sick[i], gap = to - from;
            for (int target = row + gap; row < target; row++)
                for (int j = row + 1; j > 0; j--) choose[j] = (choose[j] + choose[j - 1]) % mod;
            ways = ways * choose[gap] % mod;
            if (i > 0 && i < sick.length)
                for (int k = 1; k < gap; k++) ways = ways * 2 % mod;
        }
        return (int) ways;
    }
}
''',
trace=r'''
function run(n, s) {
  const C = (a, b) => { let r = 1; for (let i = 1; i <= b; i++) r = r * (a - b + i) / i; return Math.round(r); }, L = [...Array(n).keys()].map(i => (s.includes(i) ? '✕' : '')); let t = 0, w = 1; A.step('Merge the gaps one by one.', A.arr('line', L), A.vars({ ways: 1 })); for (let i = 0; i <= s.length; i++) { const a = i ? s[i - 1] + 1 : 0, b = i === s.length ? n : s[i], g = b - a; if (!g) { A.step('An empty gap: nothing changes.', A.arr('line', L)); continue; } t += g; const c = C(t, g); w *= c; A.step(`Gap of ${g}: choose its places among ${t} steps, C(${t}, ${g}) = ${c}.`, A.arr('line', L, { range: [a, b - 1] }), A.vars({ steps: t, ways: w })); if (i && i < s.length && g > 1) { w *= 2 ** (g - 1); A.step(`It can be filled from both ends: times 2^${g - 1}.`, A.arr('line', L, { range: [a, b - 1] }), A.vars({ steps: t, ways: w })); } } A.step(`${w} sequences.`, A.text('Result', w, 'ok'));
}
A.scenario('Three gaps', 'n = 7, sick = [1,4]', () => run(7, [1, 4]));
''',
)],
spec=r'''
`n` people stand in a line; those at the sorted positions `sick` are infected. In each step, one healthy person next to an infected one is infected. Return the number of different orders, modulo `10^9 + 7`.

**Example**
```
n = 5, sick = [0,4] → 4
n = 4, sick = [1]   → 3
```

**Constraints**
* `2 <= n <= 10^5`
''',
approach=r'''
**Gaps are independent.** A gap at the border can be filled in only one order. A gap of length `g` between two infected people offers a choice of end each time except the last: `2^(g - 1)` orders. The steps of different gaps can be mixed freely: `healthy! / (g1! · g2! · …)`. Divide by using modular inverses of the factorials.

* Time: **O(n)** — factorials and one pass over the gaps.
* Space: **O(n)** — factorial tables.
''',
tc="n", sc="n",
java=r'''
public class InfectionSequences {

    private static final long MOD = 1_000_000_007;

    public int numberOfSequence(int n, int[] sick) {
        long[] factorial = new long[n + 1], inverse = new long[n + 1];
        factorial[0] = 1;
        for (int i = 1; i <= n; i++) factorial[i] = factorial[i - 1] * i % MOD;
        inverse[n] = power(factorial[n], MOD - 2);
        for (int i = n; i > 0; i--) inverse[i - 1] = inverse[i] * i % MOD;
        long ways = factorial[n - sick.length];
        ways = ways * inverse[sick[0]] % MOD * inverse[n - 1 - sick[sick.length - 1]] % MOD;
        for (int i = 1; i < sick.length; i++) {
            int gap = sick[i] - sick[i - 1] - 1;
            if (gap > 0) ways = ways * inverse[gap] % MOD * power(2, gap - 1) % MOD;
        }
        return (int) ways;
    }

    private long power(long base, long exponent) {
        long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
}
''',
test=r'''
class InfectionSequencesTest {

    private final InfectionSequences solution = new InfectionSequences();

    @Test
    void examples() {
        assertEquals(4, solution.numberOfSequence(5, new int[]{0, 4}));
        assertEquals(3, solution.numberOfSequence(4, new int[]{1}));
        assertEquals(1, solution.numberOfSequence(3, new int[]{0}));
        assertEquals(60, solution.numberOfSequence(7, new int[]{1, 4}));
    }
}
''',
trace=r'''
function run(n, s) {
  const F = k => (k < 2 ? 1 : k * F(k - 1)), L = [...Array(n).keys()].map(i => (s.includes(i) ? '✕' : '')); A.step('✕ marks the infected people.', A.arr('line', L)); const h = n - s.length; let w = F(h); A.step(`${h} healthy people: ${h}! = ${w} orders without any rules.`, A.arr('line', L), A.vars({ ways: w })); const g = [[0, s[0] - 1, true], ...s.slice(1).map((x, i) => [s[i] + 1, x - 1, false]), [s.at(-1) + 1, n - 1, true]].filter(x => x[1] >= x[0]); g.forEach(([a, b, e]) => { const k = b - a + 1; w = w / F(k) * (e ? 1 : 2 ** (k - 1)); A.step(e ? `Gap of ${k} at the border: only one order. Divide by ${k}!.` : `Gap of ${k} between two infected people: divide by ${k}!, times 2^${k - 1} orders.`, A.arr('line', L, { range: [a, b] }), A.vars({ ways: w })); }); A.step(`${w} sequences.`, A.text('Result', w, 'ok'));
}
A.scenario('Gap between two', 'n = 5, sick = [0,4]', () => run(5, [0, 4]));
A.scenario('Three gaps', 'n = 7, sick = [1,4]', () => run(7, [1, 4]));
'''),

P(num=2560, slug="house-robber-iv", title="House Robber IV", diff="Medium", topic="Binary Search", cls="HouseRobberFour",
idea="For a given limit, greedily rob every allowed house; find the smallest limit that reaches k.",
vname="Search the capability",
variants=[dict(
name="DP over houses and count",
idea="Compute the smallest capability for every number of houses.",
approach=r'''
**Rob or skip.** `best[j]` for the first `i` houses is the smaller of skipping house `i`, and robbing it: the larger of its amount and `best[j - 1]` two houses earlier.

* Time: **O(n · k)** — each house and count.
* Space: **O(k)** — three rows.
''',
tc="n2", sc="n",
java=r'''
public class HouseRobberFour {

    public int minCapability(int[] nums, int k) {
        int none = Integer.MAX_VALUE;
        int[] before = new int[k + 1], last = new int[k + 1];
        Arrays.fill(before, 1, k + 1, none);
        Arrays.fill(last, 1, k + 1, none);
        for (int x : nums) {
            int[] now = new int[k + 1];
            for (int j = 1; j <= k; j++) now[j] = Math.min(last[j], Math.max(x, before[j - 1]));
            before = last;
            last = now;
        }
        return last[k];
    }
}
''',
trace=r'''
function run(a, k) {
  let p = [0, ...new Array(k).fill(Infinity)], l = p.slice(); const S = r => r.map(x => (x === Infinity ? '–' : x)); A.step('Column j holds the smallest capability for j houses.', A.arr('nums', a), A.arr('best', S(l))); a.forEach((x, i) => { const n = [0]; for (let j = 1; j <= k; j++) n[j] = Math.min(l[j], Math.max(x, p[j - 1])); const ch = Object.fromEntries(n.map((v, j) => [j, v !== l[j] ? 'ok' : ''])); A.step(`House ${i} with ${x}: rob it on top of the row two houses back, or skip it.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('two houses back', S(p)), A.arr('best', S(n), { hl: ch })); p = l; l = n; }); A.step(`Smallest capability: ${l[k]}.`, A.text('Result', l[k], 'ok'));
}
A.scenario('Cheap houses at the ends', '[2,7,9,3,1], k = 2', () => run([2, 7, 9, 3, 1], 2));
''',
)],
spec=r'''
A robber never robs two neighbouring houses and takes at least `k` houses. The capability is the largest amount taken from a single house. Return the smallest possible capability.

**Example**
```
[2,3,5,9], k = 2   → 5
[2,7,9,3,1], k = 2 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`, `k <= (n + 1) / 2`
''',
approach=r'''
**Binary search on the answer.** With a limit `c`, take each house with `nums[i] <= c` as early as possible and skip the next one; this gives the most houses. More limit never means fewer houses, so search for the smallest `c` that allows `k`.

* Time: **O(n log V)** — `V` is the largest amount.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class HouseRobberFour {

    public int minCapability(int[] nums, int k) {
        int lo = 1, hi = 0;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2, houses = 0;
            for (int i = 0; i < nums.length; i++) {
                if (nums[i] > mid) continue;
                houses++;
                i++; // skip the neighbour
            }
            if (houses >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
test=r'''
class HouseRobberFourTest {

    private final HouseRobberFour solution = new HouseRobberFour();

    @Test
    void examples() {
        assertEquals(5, solution.minCapability(new int[]{2, 3, 5, 9}, 2));
        assertEquals(2, solution.minCapability(new int[]{2, 7, 9, 3, 1}, 2));
        assertEquals(9, solution.minCapability(new int[]{9, 9, 9}, 1));
        assertEquals(4, solution.minCapability(new int[]{4, 1, 3, 1, 2}, 3));
    }
}
''',
trace=r'''
function run(a, k) {
  let lo = 1, hi = Math.max(...a); A.step(`Search the smallest limit that allows ${k} houses.`, A.arr('nums', a), A.vars({ low: lo, high: hi })); while (lo < hi) { const m = (lo + hi) >> 1, hl = {}; let c = 0; for (let i = 0; i < a.length; i++) if (a[i] <= m) { hl[i] = 'ok'; c++; i++; } A.step(`Limit ${m}: ${c} house${c === 1 ? '' : 's'}. ${c >= k ? 'Enough: try less.' : 'Too few: allow more.'}`, A.arr('nums', a, { hl }), A.vars({ low: lo, high: hi })); if (c >= k) hi = m; else lo = m + 1; } A.step(`Smallest capability: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Rising amounts', '[2,3,5,9], k = 2', () => run([2, 3, 5, 9], 2));
A.scenario('Cheap houses at the ends', '[2,7,9,3,1], k = 2', () => run([2, 7, 9, 3, 1], 2));
'''),

P(num=1834, slug="single-threaded-cpu", title="Single-Threaded CPU", diff="Medium", topic="Heap", cls="SingleThreadedCpu",
idea="Tasks enter a heap when they arrive; the CPU always takes the shortest one.",
vname="Sort by arrival, heap by duration",
variants=[dict(
name="Scan all tasks each time",
idea="For each free moment, look through all open tasks for the best one.",
approach=r'''
**Simulation without a heap.** Among the unfinished tasks that have arrived, choose the shortest. If there is none, jump to the earliest arrival.

* Time: **O(n²)** — up to two scans per task.
* Space: **O(n)** — marks and the result.
''',
tc="n2", sc="n",
java=r'''
public class SingleThreadedCpu {

    public int[] getOrder(int[][] tasks) {
        int n = tasks.length;
        int[] order = new int[n];
        boolean[] done = new boolean[n];
        long time = 0;
        for (int k = 0; k < n; ) {
            int best = -1, earliest = Integer.MAX_VALUE;
            for (int i = 0; i < n; i++) {
                if (done[i]) continue;
                earliest = Math.min(earliest, tasks[i][0]);
                if (tasks[i][0] <= time && (best < 0 || tasks[i][1] < tasks[best][1])) best = i;
            }
            if (best < 0) {
                time = earliest;
                continue;
            }
            done[best] = true;
            order[k++] = best;
            time += tasks[best][1];
        }
        return order;
    }
}
''',
trace=r'''
function run(T) {
  const D = {}, o = [], L = T.map((t, i) => `task ${i}: from ${t[0]}, takes ${t[1]}`); let t = 0; A.step('Scan all tasks whenever the CPU is free.', A.arr('tasks', L, { noIdx: true }), A.vars({ time: 0 })); while (o.length < T.length) { let b = -1, e = Infinity; const hl = {}; T.forEach((x, i) => { if (D[i]) { hl[i] = 'sel'; return; } e = Math.min(e, x[0]); if (x[0] <= t) { hl[i] = 'cur'; if (b < 0 || x[1] < T[b][1]) b = i; } }); if (b < 0) { t = e; A.step(`Nothing is available: jump to ${t}.`, A.arr('tasks', L, { noIdx: true, hl }), A.vars({ time: t })); continue; } hl[b] = 'ok'; D[b] = 1; o.push(b); t += T[b][1]; A.step(`The shortest available is task ${b}: it runs until ${t}.`, A.arr('tasks', L, { noIdx: true, hl }), A.vars({ time: t })); } A.step('All tasks are done.', A.arr('Result', o));
}
A.scenario('Tasks arrive one by one', '4 tasks', () => run([[1, 2], [2, 4], [3, 2], [4, 1]]));
''',
)],
spec=r'''
`tasks[i] = [enqueueTime, processingTime]`. An idle CPU takes the available task with the shortest processing time (lowest index on ties) and finishes it without a break. Return the processing order.

**Example**
```
[[1,2],[2,4],[3,2],[4,1]]          → [0,2,3,1]
[[7,10],[7,12],[7,5],[7,4],[7,2]]  → [4,3,2,0,1]
```

**Constraints**
* `1 <= n <= 10^5`, times up to `10^9`
''',
approach=r'''
**Two orders.** Sort the indices by arrival. At the current time, move all arrived tasks into a heap ordered by duration and index. If the heap is empty, jump to the next arrival. Otherwise run the top task and advance the time (as `long`).

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.
''',
tc="nlogn", sc="n",
java=r'''
public class SingleThreadedCpu {

    public int[] getOrder(int[][] tasks) {
        int n = tasks.length, next = 0;
        Integer[] byArrival = new Integer[n];
        for (int i = 0; i < n; i++) byArrival[i] = i;
        Arrays.sort(byArrival, Comparator.comparingInt(i -> tasks[i][0]));
        PriorityQueue<Integer> ready = new PriorityQueue<>((a, b) -> tasks[a][1] != tasks[b][1] ? Integer.compare(tasks[a][1], tasks[b][1]) : Integer.compare(a, b));
        int[] order = new int[n];
        long time = 0;
        for (int done = 0; done < n; ) {
            while (next < n && tasks[byArrival[next]][0] <= time) ready.add(byArrival[next++]);
            if (ready.isEmpty()) {
                time = tasks[byArrival[next]][0];
                continue;
            }
            int task = ready.poll();
            order[done++] = task;
            time += tasks[task][1];
        }
        return order;
    }
}
''',
test=r'''
class SingleThreadedCpuTest {

    private final SingleThreadedCpu solution = new SingleThreadedCpu();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 2, 3, 1}, solution.getOrder(new int[][]{{1, 2}, {2, 4}, {3, 2}, {4, 1}}));
        assertArrayEquals(new int[]{4, 3, 2, 0, 1}, solution.getOrder(new int[][]{{7, 10}, {7, 12}, {7, 5}, {7, 4}, {7, 2}}));
        assertArrayEquals(new int[]{1, 0}, solution.getOrder(new int[][]{{20, 1}, {1, 2}}));
    }
}
''',
trace=r'''
function run(T) {
  const n = T.length, B = [...Array(n).keys()].sort((a, b) => T[a][0] - T[b][0] || a - b), L = T.map((t, i) => `task ${i}: from ${t[0]}, takes ${t[1]}`), o = []; let q = [], t = 0, k = 0; const V = h => [A.arr('tasks', L, { noIdx: true, hl: { ...Object.fromEntries(o.map(i => [i, 'sel'])), ...h } }), A.arr('ready, shortest first', q.map(i => `task ${i} (${T[i][1]})`), { noIdx: true }), A.vars({ time: t })]; A.step('Nothing is running yet.', V({})); while (o.length < n) { const nw = []; while (k < n && T[B[k]][0] <= t) nw.push(B[k++]); q.push(...nw); q.sort((a, b) => T[a][1] - T[b][1] || a - b); if (!q.length) { t = T[B[k]][0]; A.step(`Idle: jump to time ${t}.`, V({})); continue; } if (nw.length) A.step(`Arrived by time ${t}: ${nw.map(i => `task ${i}`).join(', ')}.`, V(Object.fromEntries(nw.map(i => [i, 'cur'])))); const x = q.shift(); o.push(x); t += T[x][1]; A.step(`Run task ${x} until ${t}.`, V({ [x]: 'ok' })); } A.step('All tasks are done.', A.arr('Result', o));
}
A.scenario('Tasks arrive one by one', '4 tasks', () => run([[1, 2], [2, 4], [3, 2], [4, 1]]));
A.scenario('Idle time in between', '3 tasks', () => run([[1, 2], [9, 5], [9, 3]]));
'''),

P(num=2101, slug="detonate-the-maximum-bombs", title="Detonate the Maximum Bombs", diff="Medium", topic="Graph DFS", cls="DetonateBombs",
idea="Draw an edge from a bomb to all bombs in its range and count how many can be reached.",
vname="DFS from every bomb",
variants=[dict(
name="Transitive closure",
idea="Compute for all pairs whether one bomb finally sets off the other.",
approach=r'''
**Warshall's algorithm.** Start with the direct edges. For every middle bomb `m`, a bomb that reaches `m` also reaches everything `m` reaches. At the end, count the entries in each row.

* Time: **O(n³)** — three nested loops.
* Space: **O(n²)** — the matrix.
''',
tc="n3", sc="n2",
java=r'''
public class DetonateBombs {

    public int maximumDetonation(int[][] bombs) {
        int n = bombs.length, best = 0;
        boolean[][] reach = new boolean[n][n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1], r = bombs[i][2];
                reach[i][j] = dx * dx + dy * dy <= r * r;
            }
        }
        for (int m = 0; m < n; m++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n && reach[i][m]; j++) reach[i][j] |= reach[m][j];
        for (boolean[] row : reach) {
            int count = 0;
            for (boolean b : row) if (b) count++;
            best = Math.max(best, count);
        }
        return best;
    }
}
''',
trace=r'''
function run(B) {
  const n = B.length, R = B.map(a => B.map(b => ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= a[2] ** 2 ? 1 : 0))); A.step('Row i, column j: does bomb i reach bomb j directly?', A.grid('reach', R)); for (let m = 0; m < n; m++) { const hl = {}; for (let i = 0; i < n; i++) if (R[i][m]) for (let j = 0; j < n; j++) if (R[m][j] && !R[i][j]) { R[i][j] = 1; hl[`${i},${j}`] = 'ok'; } A.step(`Through bomb ${m}: ${Object.keys(hl).length || 'no'} new connection${Object.keys(hl).length === 1 ? '' : 's'}.`, A.grid('reach', R, { hl })); } const c = R.map(r => r.reduce((a, b) => a + b)), b = Math.max(...c); A.step('Count the ones in each row.', A.grid('reach', R), A.arr('bombs per start', c, { hl: { [c.indexOf(b)]: 'ok' } })); A.step(`At most ${b} bombs.`, A.text('Result', b, 'ok'));
}
A.scenario('Chain of five', '5 bombs', () => run([[1, 2, 3], [2, 3, 1], [3, 4, 2], [4, 5, 3], [5, 6, 4]]));
''',
)],
spec=r'''
`bombs[i] = [x, y, r]`. A detonating bomb sets off every bomb whose centre is within its radius, and those go on in the same way. Return the most bombs that detonate if you start one.

**Example**
```
[[2,1,3],[6,1,4]]                            → 2
[[1,1,5],[10,10,5]]                          → 1
[[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]]    → 5
```

**Constraints**
* up to `100` bombs, values up to `10^5`
''',
approach=r'''
**Directed reachability.** Bomb `a` reaches `b` if `dx² + dy² <= r²` (as `long`, without roots). This need not hold the other way round, so groups of a union find would be wrong. Run a search from each bomb and take the largest number of visited bombs.

* Time: **O(n³)** — `n` searches, each testing all pairs.
* Space: **O(n)** — visited marks and recursion.
''',
tc="n3", sc="n",
java=r'''
public class DetonateBombs {

    public int maximumDetonation(int[][] bombs) {
        int best = 0;
        for (int i = 0; i < bombs.length; i++) best = Math.max(best, detonate(bombs, i, new boolean[bombs.length]));
        return best;
    }

    private int detonate(int[][] bombs, int i, boolean[] gone) {
        gone[i] = true;
        int count = 1;
        for (int j = 0; j < bombs.length; j++) if (!gone[j] && reaches(bombs[i], bombs[j])) count += detonate(bombs, j, gone);
        return count;
    }

    private boolean reaches(int[] a, int[] b) {
        long dx = a[0] - b[0], dy = a[1] - b[1], r = a[2];
        return dx * dx + dy * dy <= r * r;
    }
}
''',
test=r'''
class DetonateBombsTest {

    private final DetonateBombs solution = new DetonateBombs();

    @Test
    void examples() {
        assertEquals(2, solution.maximumDetonation(new int[][]{{2, 1, 3}, {6, 1, 4}}));
        assertEquals(1, solution.maximumDetonation(new int[][]{{1, 1, 5}, {10, 10, 5}}));
        assertEquals(5, solution.maximumDetonation(new int[][]{{1, 2, 3}, {2, 3, 1}, {3, 4, 2}, {4, 5, 3}, {5, 6, 4}}));
        assertEquals(1, solution.maximumDetonation(new int[][]{{1, 1, 100000}, {100000, 100000, 1}}));
    }
}
''',
trace=r'''
function run(B) {
  const n = B.length, X = B.map(b => b[0]), Y = B.map(b => b[1]), sc = (v, a, s) => { const l = Math.min(...a), h = Math.max(...a); return Math.round(50 + (h > l ? (v - l) / (h - l) : 0.5) * s); }; const N = B.map((b, i) => ({ id: i, label: `${i} r${b[2]}`, x: sc(b[0], X, 330), y: sc(b[1], Y, 200) })), E = []; B.forEach((a, i) => B.forEach((b, j) => { if (i !== j && (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= a[2] ** 2) E.push([i, j]); })); let m = 0; A.step('An arrow leads to every bomb in range. r is the radius.', A.graph('bombs', N, E, { directed: true })); for (let i = 0; i < n; i++) { const s = new Set(), f = u => { s.add(u); E.forEach(([a, b]) => { if (a === u && !s.has(b)) f(b); }); }; f(i); const w = s.size > m; m = Math.max(m, s.size); A.step(`Start with bomb ${i}: ${s.size} detonate${s.size === 1 ? 's' : ''}${w ? ', the most so far' : ''}.`, A.graph('bombs', N, E, { directed: true, hl: { ...Object.fromEntries([...s].map(x => [x, 'ok'])), [i]: 'cur' } }), A.vars({ best: m })); } A.step(`At most ${m} bombs.`, A.text('Result', m, 'ok'));
}
A.scenario('Chain of five', '5 bombs', () => run([[1, 2, 3], [2, 3, 1], [3, 4, 2], [4, 5, 3], [5, 6, 4]]));
A.scenario('One direction only', '3 bombs', () => run([[2, 1, 3], [6, 1, 4], [12, 4, 2]]));
'''),

P(num=953, slug="verifying-an-alien-dictionary", title="Verifying an Alien Dictionary", diff="Easy", topic="Strings", cls="AlienDictionary",
idea="Store the place of each letter in the alien alphabet and compare each word with the next.",
vname="Compare neighbours by rank",
variants=[dict(
name="Translate and compare",
idea="Replace each letter by the normal letter of the same rank; then ordinary string comparison works.",
approach=r'''
**Reuse the normal order.** After the translation, `compareTo` gives the alien order, including the rule for beginnings.

* Time: **O(n)** — translating and comparing all letters.
* Space: **O(n)** — the translated words.
''',
tc="n", sc="n",
java=r'''
public class AlienDictionary {

    public boolean isAlienSorted(String[] words, String order) {
        String last = "";
        for (String word : words) {
            StringBuilder b = new StringBuilder();
            for (char c : word.toCharArray()) b.append((char) ('a' + order.indexOf(c)));
            String now = b.toString();
            if (last.compareTo(now) > 0) return false;
            last = now;
        }
        return true;
    }
}
''',
trace=r'''
function run(W, o) {
  const T = []; A.step('Translate each letter to the normal letter of the same rank.', A.chars('order', o), A.chars('normal', 'abcdefghijklmnopqrstuvwxyz')); for (const w of W) { T.push([...w].map(c => String.fromCharCode(97 + o.indexOf(c))).join('')); const k = T.length - 1, bad = k && T[k - 1] > T[k]; A.step(`"${w}" becomes "${T[k]}"${k ? `: ${bad ? 'smaller than' : 'not smaller than'} the word before` : ''}.`, A.arr('words', W, { noIdx: true, hl: { [k]: 'cur' } }), A.arr('translated', T, { noIdx: true, hl: { [k]: bad ? 'bad' : 'ok' } })); if (bad) { A.step('Not sorted.', A.text('Result', false, 'bad')); return; } } A.step('Sorted.', A.text('Result', true, 'ok'));
}
A.scenario('Wrong letter order', '"word", "world", "row"', () => run(['word', 'world', 'row'], 'worldabcefghijkmnpqstuvxyz'));
''',
)],
spec=r'''
Return whether `words` are sorted according to the alphabet `order`. A word that is the beginning of another one comes first.

**Example**
```
["hello","leetcode"], "hlabcdefgijkmnopqrstuvwxyz"   → true
["word","world","row"], "worldabcefghijkmnpqstuvxyz" → false
["apple","app"], normal alphabet                     → false
```

**Constraints**
* up to `100` words with up to `20` letters
''',
approach=r'''
**First difference decides.** `rank[c]` is the position of letter `c`. For two neighbouring words, find the first index where they differ and compare the ranks. If there is none, the first word must not be longer. Neighbours are enough because the order is transitive.

* Time: **O(n)** — `n` is the total number of letters.
* Space: **O(1)** — 26 ranks.
''',
tc="n", sc="1",
java=r'''
public class AlienDictionary {

    public boolean isAlienSorted(String[] words, String order) {
        int[] rank = new int[26];
        for (int i = 0; i < 26; i++) rank[order.charAt(i) - 'a'] = i;
        for (int w = 1; w < words.length; w++) {
            String a = words[w - 1], b = words[w];
            int i = 0;
            while (i < a.length() && i < b.length() && a.charAt(i) == b.charAt(i)) i++;
            if (i == a.length()) continue;
            if (i == b.length() || rank[a.charAt(i) - 'a'] > rank[b.charAt(i) - 'a']) return false;
        }
        return true;
    }
}
''',
test=r'''
class AlienDictionaryTest {

    private final AlienDictionary solution = new AlienDictionary();

    @Test
    void examples() {
        assertTrue(solution.isAlienSorted(new String[]{"hello","leetcode"}, "hlabcdefgijkmnopqrstuvwxyz"));
        assertFalse(solution.isAlienSorted(new String[]{"word","world","row"}, "worldabcefghijkmnpqstuvxyz"));
        assertFalse(solution.isAlienSorted(new String[]{"apple","app"}, "abcdefghijklmnopqrstuvwxyz"));
        assertTrue(solution.isAlienSorted(new String[]{"app","apple"}, "abcdefghijklmnopqrstuvwxyz"));
    }
}
''',
trace=r'''
function run(W, o) {
  A.step('The alien alphabet gives each letter a rank.', A.chars('order', o), A.arr('words', W, { noIdx: true })); for (let w = 1; w < W.length; w++) { const a = W[w - 1], b = W[w]; let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++; A.step(`Compare "${a}" and "${b}": ${i ? `the first ${i} letter${i > 1 ? 's are' : ' is'} equal` : 'they differ at once'}.`, A.chars('first', a, { hl: i < a.length ? { [i]: 'cur' } : {} }), A.chars('second', b, { hl: i < b.length ? { [i]: 'cur' } : {} })); if (i === a.length) { A.step(`"${a}" is the beginning of "${b}": right order.`, A.arr('words', W, { noIdx: true, hl: { [w - 1]: 'ok', [w]: 'ok' } })); continue; } const bad = i === b.length || o.indexOf(a[i]) > o.indexOf(b[i]); A.step(i === b.length ? `"${b}" is shorter and must come first.` : `${a[i]} has rank ${o.indexOf(a[i])}, ${b[i]} has rank ${o.indexOf(b[i])}: ${bad ? 'wrong order' : 'right order'}.`, A.chars('order', o, { hl: i === b.length ? {} : { [o.indexOf(a[i])]: bad ? 'bad' : 'ok', [o.indexOf(b[i])]: bad ? 'bad' : 'ok' } })); if (bad) { A.step('Not sorted.', A.text('Result', false, 'bad')); return; } } A.step('All neighbours are in order.', A.text('Result', true, 'ok'));
}
A.scenario('Sorted words', '"hello", "leetcode"', () => run(['hello', 'leetcode'], 'hlabcdefgijkmnopqrstuvwxyz'));
A.scenario('Wrong letter order', '"word", "world", "row"', () => run(['word', 'world', 'row'], 'worldabcefghijkmnpqstuvxyz'));
'''),

P(num=729, slug="my-calendar-i", title="My Calendar I", diff="Medium", topic="Design", cls="MyCalendar",
idea="Only the events directly before and after the new one can overlap with it.",
vname="Neighbours in a sorted map",
variants=[dict(
name="Check all bookings",
idea="Compare the new event with every booked one.",
approach=r'''
**Overlap test.** Two half-open intervals overlap exactly if each starts before the other ends.

* Time: **O(n)** — per booking.
* Space: **O(n)** — the bookings.
''',
tc="n", sc="n",
java=r'''
public class MyCalendar {

    private final List<int[]> events = new ArrayList<>();

    public boolean book(int startTime, int endTime) {
        for (int[] e : events) if (startTime < e[1] && e[0] < endTime) return false;
        events.add(new int[]{startTime, endTime});
        return true;
    }
}
''',
trace=r'''
function run(B) {
  const E = []; A.step('Compare each request with all bookings.', A.arr('bookings', [])); for (const [s, e] of B) { const k = E.findIndex(x => s < x[1] && x[0] < e); if (k < 0) E.push([s, e]); A.step(k < 0 ? `book(${s}, ${e}): no overlap, add it.` : `book(${s}, ${e}): overlaps with ${E[k].join('–')}.`, A.arr('bookings', E.map(x => x.join('–')), { noIdx: true, hl: { [k < 0 ? E.length - 1 : k]: k < 0 ? 'ok' : 'bad' } }), A.text('Result', k < 0, k < 0 ? 'ok' : 'bad')); }
}
A.scenario('Touching is allowed', '4 requests', () => run([[10, 20], [15, 25], [20, 30], [5, 10]]));
''',
)],
spec=r'''
`book(start, end)` adds the half-open event `[start, end)` and returns true if it overlaps with no earlier booking; otherwise it returns false and adds nothing.

**Example**
```
book(10, 20) → true, book(15, 25) → false, book(20, 30) → true
```

**Constraints**
* `0 <= start < end <= 10^9`, up to `1000` calls
''',
approach=r'''
**Sorted by start.** A `TreeMap` maps start to end. The event with the largest start not after the new one must have ended by `start`; the next event must not begin before `end`. As booked events never overlap, no other one can be a problem.

* Time: **O(log n)** — per booking.
* Space: **O(n)** — the bookings.
''',
tc="logn", sc="n",
java=r'''
public class MyCalendar {

    private final TreeMap<Integer, Integer> events = new TreeMap<>();

    public boolean book(int startTime, int endTime) {
        Map.Entry<Integer, Integer> before = events.floorEntry(startTime);
        Integer after = events.ceilingKey(startTime);
        if (before != null && before.getValue() > startTime || after != null && after < endTime) return false;
        events.put(startTime, endTime);
        return true;
    }
}
''',
test=r'''
class MyCalendarTest {

    @Test
    void examples() {
        MyCalendar c = new MyCalendar();
        assertTrue(c.book(10, 20));
        assertFalse(c.book(15, 25));
        assertTrue(c.book(20, 30));
        assertFalse(c.book(5, 40));
        assertFalse(c.book(22, 25));
        assertTrue(c.book(5, 10));
    }
}
''',
trace=r'''
function run(B) {
  const E = []; A.step('Keep the bookings sorted by start.', A.arr('bookings', [])); for (const [s, e] of B) { const p = E.filter(x => x[0] <= s).at(-1), n = E.find(x => x[0] >= s), bad = (p && p[1] > s) || (n && n[0] < e), i = E.indexOf(p), j = E.indexOf(n); const hl = {}; if (p) hl[i] = p[1] > s ? 'bad' : 'cur'; if (n) hl[j] = n[0] < e ? 'bad' : 'cur'; A.step(`book(${s}, ${e}): ${p ? `before it ${p.join('–')}` : 'nothing before'}, ${n ? `after it ${n.join('–')}` : 'nothing after'}. ${bad ? 'Overlap: false.' : 'No overlap: true.'}`, A.arr('bookings', E.map(x => x.join('–')), { noIdx: true, hl }), A.text('Result', !bad, bad ? 'bad' : 'ok')); if (!bad) { E.push([s, e]); E.sort((a, b) => a[0] - b[0]); } } A.step(`${E.length} bookings are in the calendar.`, A.arr('bookings', E.map(x => x.join('–')), { noIdx: true }));
}
A.scenario('Touching is allowed', '4 requests', () => run([[10, 20], [15, 25], [20, 30], [5, 10]]));
A.scenario('A request around another', '4 requests', () => run([[20, 25], [10, 40], [30, 35], [25, 30]]));
'''),

P(num=2009, slug="minimum-number-of-operations-to-make-array-continuous", title="Minimum Number of Operations to Make Array Continuous", diff="Hard", topic="Sliding Window", cls="MakeArrayContinuous",
idea="Among the sorted different values, find the window of width n that contains the most.",
vname="Keep as many values as possible",
variants=[dict(
name="Try every start",
idea="For each value as the smallest, count the different values in its block.",
approach=r'''
**Brute force.** Put the values into a set. For each different value `x`, count how many others lie in `[x, x + n - 1]`.

* Time: **O(n²)** — all pairs of values.
* Space: **O(n)** — the set.
''',
tc="n2", sc="n",
java=r'''
public class MakeArrayContinuous {

    public int minOperations(int[] nums) {
        MyHashSet<Integer> values = new MyHashSet<>();
        for (int x : nums) values.add(x);
        int keep = 0;
        for (int x : values) {
            int inside = 0;
            for (int y : values) if (y >= x && y - x < nums.length) inside++;
            keep = Math.max(keep, inside);
        }
        return nums.length - keep;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, u = [...new Set(a)]; let k = 0; A.step(`Different values. Try each as the start of a block of ${n}.`, A.arr('values', u)); u.forEach((x, i) => { const o = u.map(y => y >= x && y < x + n), c = o.filter(Boolean).length; k = Math.max(k, c); A.step(`Block ${x} to ${x + n - 1}: ${c} value${c > 1 ? 's' : ''} inside.`, A.arr('values', u, { hl: { ...Object.fromEntries(o.map((b, j) => [j, b ? 'ok' : ''])), [i]: 'cur' } }), A.vars({ keep: k })); }); A.step(`Replace ${n} − ${k} = ${n - k}.`, A.text('Result', n - k, 'ok'));
}
A.scenario('One gap', '[1,2,3,5,6]', () => run([1, 2, 3, 5, 6]));
''',
)],
spec=r'''
In one operation, replace any element by any integer. `nums` is continuous if all elements are different and `max - min == n - 1`. Return the fewest operations.

**Example**
```
[4,2,5,3]        → 0
[1,2,3,5,6]      → 1
[1,10,100,1000]  → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`
''',
approach=r'''
**Fix the smallest kept value.** The result is a block of `n` consecutive integers. If it starts at `x`, all different values in `[x, x + n - 1]` can stay, and every other element must be replaced. Sort, remove duplicates, and slide a window to find the largest number of values that can stay.

* Time: **O(n log n)** — sorting; the window is linear.
* Space: **O(1)** — besides sorting; duplicates are removed in place.
''',
tc="nlogn", sc="n",
java=r'''
public class MakeArrayContinuous {

    public int minOperations(int[] nums) {
        int n = nums.length, m = 1, keep = 0;
        Arrays.sort(nums);
        for (int i = 1; i < n; i++) if (nums[i] != nums[i - 1]) nums[m++] = nums[i];
        for (int from = 0, to = 0; to < m; to++) {
            while (nums[to] - nums[from] >= n) from++;
            keep = Math.max(keep, to - from + 1);
        }
        return n - keep;
    }
}
''',
test=r'''
class MakeArrayContinuousTest {

    private final MakeArrayContinuous solution = new MakeArrayContinuous();

    @Test
    void examples() {
        assertEquals(0, solution.minOperations(new int[]{4, 2, 5, 3}));
        assertEquals(1, solution.minOperations(new int[]{1, 2, 3, 5, 6}));
        assertEquals(3, solution.minOperations(new int[]{1, 10, 100, 1000}));
        assertEquals(2, solution.minOperations(new int[]{7, 7, 7}));
        assertEquals(0, solution.minOperations(new int[]{5}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, u = [...new Set(a)].sort((x, y) => x - y); let f = 0, k = 0; A.step('Start with the array.', A.arr('nums', a)); A.step('Sort it and remove duplicates.', A.arr('values', u)); u.forEach((x, t) => { while (x - u[f] >= n) f++; k = Math.max(k, t - f + 1); A.step(`Values from ${u[f]} to ${x} fit into a block of ${n}: ${t - f + 1} can stay.`, A.arr('values', u, { range: [f, t], hl: { [t]: 'cur' } }), A.vars({ keep: k })); }); A.step(`Replace ${n} − ${k} = ${n - k}.`, A.text('Result', n - k, 'ok'));
}
A.scenario('One gap', '[1,2,3,5,6]', () => run([1, 2, 3, 5, 6]));
A.scenario('With duplicates', '[8,5,9,9,8,4]', () => run([8, 5, 9, 9, 8, 4]));
'''),
]
