PROBLEMS = [
P(num=868, slug="binary-gap", title="Binary Gap", diff="Easy", topic="Bit Manipulation", cls="BinaryGap",
idea="Remove the lowest set bit again and again and compare neighbouring positions.",
vname="Jump from one bit to the next",
variants=[dict(
name="Check every bit",
idea="Shift through all bits and remember the position of the last 1.",
approach=r'''
**Bit by bit.** For each position, if the bit is set, compare with the last set position.

* Time: **O(log n)** — every bit once, also the zeros.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class BinaryGap {

    public int binaryGap(int n) {
        int best = 0, last = -1;
        for (int at = 0; at < 31; at++) {
            if ((n >> at & 1) == 0) continue;
            if (last >= 0) best = Math.max(best, at - last);
            last = at;
        }
        return best;
    }
}
''',
trace=r'''
function run(n) {
  const b = n.toString(2), L = b.length; let last = -1, best = 0; A.step('Look at every bit, from the right.', A.chars('binary', b)); for (let p = 0; p < L; p++) { const one = b[L - 1 - p] === '1'; let s = `Bit ${p} is 0.`; if (one) { s = last < 0 ? `Bit ${p} is the first 1.` : `Bit ${p} is 1: distance ${p - last}.`; if (last >= 0) best = Math.max(best, p - last); last = p; } A.step(s, A.chars('binary', b, { hl: { [L - 1 - p]: one ? 'ok' : 'cur' } }), A.vars({ 'last 1 at': last < 0 ? '–' : last, best })); } A.step(`Longest distance: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Several ones', 'n = 22', () => run(22));
''',
)],
spec=r'''
Return the longest distance between two adjacent 1s in the binary form of `n`, or 0 if there are fewer than two. Only 0s may lie between adjacent 1s.

**Example**
```
22 (10110) → 2
8 (1000)   → 0
5 (101)    → 2
```

**Constraints**
* `1 <= n <= 10^9`
''',
approach=r'''
**Trailing zeros.** `n & (n - 1)` clears the lowest 1. After that, the number of trailing zeros is the position of the next one. The difference of two positions is their distance.

* Time: **O(log n)** — one step per set bit.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class BinaryGap {

    public int binaryGap(int n) {
        int best = 0, last = Integer.numberOfTrailingZeros(n);
        for (n &= n - 1; n != 0; n &= n - 1) {
            int at = Integer.numberOfTrailingZeros(n);
            best = Math.max(best, at - last);
            last = at;
        }
        return best;
    }
}
''',
test=r'''
class BinaryGapTest {

    private final BinaryGap solution = new BinaryGap();

    @Test
    void examples() {
        assertEquals(2, solution.binaryGap(22));
        assertEquals(0, solution.binaryGap(8));
        assertEquals(2, solution.binaryGap(5));
        assertEquals(1, solution.binaryGap(6));
    }
}
''',
trace=r'''
function run(n) {
  const b = n.toString(2), L = b.length; let last = -1, best = 0; A.step(`${n} in binary. Go from the lowest 1 upwards.`, A.chars('binary', b)); for (let p = 0; p < L; p++) { if (b[L - 1 - p] === '0') continue; const d = last < 0 ? 0 : p - last; best = Math.max(best, d); A.step(last < 0 ? `The lowest 1 is at bit ${p}.` : `The next 1 is at bit ${p}: distance ${d}.`, A.chars('binary', b, { hl: { [L - 1 - p]: 'cur', ...(last >= 0 ? { [L - 1 - last]: 'ok' } : {}) } }), A.vars({ best })); last = p; } A.step('No 1 is left.', A.chars('binary', b), A.vars({ best })); A.step(`Longest distance: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Several ones', 'n = 22', () => run(22));
A.scenario('A wide gap', 'n = 145', () => run(145));
'''),

P(num=1052, slug="grumpy-bookstore-owner", title="Grumpy Bookstore Owner", diff="Medium", topic="Sliding Window", cls="GrumpyBookstoreOwner",
idea="Customers in calm minutes are always satisfied; the window should win back as many of the others as possible.",
vname="Slide over the lost customers",
variants=[dict(
name="Try every window",
idea="Count the satisfied customers for every start of the calm period.",
approach=r'''
**Brute force.** For each start, a customer counts if the minute is calm or lies in the window.

* Time: **O(n²)** — `n` starts, `n` minutes each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class GrumpyBookstoreOwner {

    public int maxSatisfied(int[] customers, int[] grumpy, int minutes) {
        int best = 0;
        for (int from = 0; from + minutes <= customers.length; from++) {
            int sum = 0;
            for (int i = 0; i < customers.length; i++)
                if (grumpy[i] == 0 || i >= from && i < from + minutes) sum += customers[i];
            best = Math.max(best, sum);
        }
        return best;
    }
}
''',
trace=r'''
function run(c, g, m) {
  let b = 0; A.step('Try every start of the calm period.', A.arr('customers', c), A.arr('grumpy', g)); for (let f = 0; f + m <= c.length; f++) { const ok = c.map((_, i) => !g[i] || (i >= f && i < f + m)), s = c.reduce((t, x, i) => t + (ok[i] ? x : 0), 0); b = Math.max(b, s); A.step(`Calm in minutes ${f} to ${f + m - 1}: ${s} satisfied.`, A.arr('customers', c, { range: [f, f + m - 1], hl: Object.fromEntries(ok.map((o, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ best: b })); } A.step(`Best: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Save the last minutes', '3 minutes', () => run([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3));
''',
)],
spec=r'''
In minute `i`, `customers[i]` people visit. They are unsatisfied if `grumpy[i] == 1`. Once, the owner can stay calm for `minutes` consecutive minutes. Return the largest number of satisfied customers.

**Example**
```
customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], minutes = 3 → 16
customers = [1], grumpy = [0], minutes = 1                             → 1
```

**Constraints**
* `1 <= minutes <= n <= 2 * 10^4`
''',
approach=r'''
**Separate the two groups.** Sum the customers of calm minutes. For grumpy minutes, slide a window of the given length and find the largest number of customers it can save.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class GrumpyBookstoreOwner {

    public int maxSatisfied(int[] customers, int[] grumpy, int minutes) {
        int calm = 0, saved = 0, best = 0;
        for (int i = 0; i < customers.length; i++) {
            if (grumpy[i] == 0) calm += customers[i];
            else saved += customers[i];
            if (i >= minutes && grumpy[i - minutes] == 1) saved -= customers[i - minutes];
            best = Math.max(best, saved);
        }
        return calm + best;
    }
}
''',
test=r'''
class GrumpyBookstoreOwnerTest {

    private final GrumpyBookstoreOwner solution = new GrumpyBookstoreOwner();

    @Test
    void examples() {
        assertEquals(16, solution.maxSatisfied(new int[]{1, 0, 1, 2, 1, 1, 7, 5}, new int[]{0, 1, 0, 1, 0, 1, 0, 1}, 3));
        assertEquals(1, solution.maxSatisfied(new int[]{1}, new int[]{0}, 1));
        assertEquals(9, solution.maxSatisfied(new int[]{4, 5}, new int[]{1, 1}, 2));
        assertEquals(5, solution.maxSatisfied(new int[]{4, 5}, new int[]{1, 1}, 1));
    }
}
''',
trace=r'''
function run(c, g, m) {
  let calm = 0, s = 0, b = 0; const hl = () => Object.fromEntries(g.map((x, i) => [i, x ? 'bad' : 'ok'])); A.step('Green minutes are calm, red ones grumpy.', A.arr('customers', c, { hl: hl() })); c.forEach((x, i) => { if (g[i]) s += x; else calm += x; if (i >= m && g[i - m]) s -= c[i - m]; b = Math.max(b, s); A.step(`Minute ${i}: ${g[i] ? `${x} could be saved` : `${x} satisfied anyway`}. The window saves ${s}.`, A.arr('customers', c, { hl: hl(), range: [Math.max(0, i - m + 1), i] }), A.vars({ calm, window: s, best: b })); }); A.step(`${calm} + ${b} = ${calm + b}.`, A.text('Result', calm + b, 'ok'));
}
A.scenario('Save the last minutes', '3 minutes', () => run([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3));
A.scenario('Best window in the middle', '2 minutes', () => run([2, 6, 5, 1, 3], [0, 1, 1, 0, 1], 2));
'''),

P(num=2115, slug="find-all-possible-recipes-from-given-supplies", title="Find All Possible Recipes from Given Supplies", diff="Medium", topic="Graph BFS", cls="RecipesFromSupplies",
idea="Treat supplies as finished; every finished item brings the recipes that need it one step closer.",
vname="Topological order",
variants=[dict(
name="Repeat until nothing changes",
idea="Go over all recipes again and again and make whatever is possible.",
approach=r'''
**Rounds.** Keep a set of available items. In each round, make every recipe whose ingredients are all available. Stop when a round adds nothing.

* Time: **O(R · E)** — at most `R` rounds over all ingredient entries.
* Space: **O(R + S)** — the available items.
''',
tc="n2", sc="n",
java=r'''
public class RecipesFromSupplies {

    public List<String> findAllRecipes(String[] recipes, List<List<String>> ingredients, String[] supplies) {
        MyHashSet<String> have = new MyHashSet<>();
        for (String s : supplies) have.add(s);
        List<String> made = new ArrayList<>();
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int i = 0; i < recipes.length; i++) {
                if (have.contains(recipes[i])) continue;
                boolean all = true;
                for (String s : ingredients.get(i)) all &= have.contains(s);
                if (!all) continue;
                have.add(recipes[i]);
                made.add(recipes[i]);
                changed = true;
            }
        }
        return made;
    }
}
''',
trace=r'''
function run(R, I, S) {
  const H = S.slice(), made = []; const L = R.map((r, i) => `${r}: ${I[i].join(', ')}`); A.step('Check all recipes in rounds.', A.arr('recipes', L, { noIdx: true }), A.arr('available', H, { noIdx: true })); for (let ch = true, k = 1; ch; k++) { ch = false; R.forEach((r, i) => { if (H.includes(r)) return; const x = I[i].filter(s => !H.includes(s)); if (!x.length) { H.push(r); made.push(r); ch = true; } A.step(`Round ${k}, ${r}: ${x.length ? `${x.join(', ')} missing` : 'everything is there, make it'}.`, A.arr('recipes', L, { noIdx: true, hl: { [i]: x.length ? 'bad' : 'ok' } }), A.arr('available', H, { noIdx: true })); }); if (!ch) A.step(`Round ${k} adds nothing: stop.`, A.arr('available', H, { noIdx: true })); } A.step(`${made.length} recipes can be made.`, A.arr('Result', made, { noIdx: true }));
}
A.scenario('Unlucky order', 'burger, sandwich, bread', () => run(['burger', 'sandwich', 'bread'], [['sandwich', 'meat'], ['bread', 'meat'], ['yeast', 'flour']], ['yeast', 'flour', 'meat']));
''',
)],
spec=r'''
`recipes[i]` needs all of `ingredients[i]`, which may be supplies or other recipes. Supplies are unlimited. Return all recipes that can be made, in any order.

**Example**
```
recipes = ["bread","sandwich"], ingredients = [["yeast","flour"],["bread","meat"]],
supplies = ["yeast","flour","meat"] → ["bread","sandwich"]
```

**Constraints**
* up to `100` recipes, with up to `100` ingredients each; recipes may depend on each other in a circle
''',
approach=r'''
**Count what is missing.** Each recipe stores how many ingredients are missing, and each ingredient lists its recipes. Put the supplies into a queue. Taking an item out lowers the count of all recipes that use it; at 0 the recipe is made and joins the queue. Recipes in a circle never reach 0.

* Time: **O(R + E + S)** — recipes, all ingredient entries, and supplies.
* Space: **O(R + E + S)** — lists, counts and queue.
''',
tc="n", sc="n",
java=r'''
public class RecipesFromSupplies {

    public List<String> findAllRecipes(String[] recipes, List<List<String>> ingredients, String[] supplies) {
        MyHashMap<String, List<Integer>> usedBy = new MyHashMap<>();
        int[] missing = new int[recipes.length];
        for (int i = 0; i < recipes.length; i++) {
            missing[i] = ingredients.get(i).size();
            for (String s : ingredients.get(i)) usedBy.computeIfAbsent(s, k -> new ArrayList<>()).add(i);
        }
        Deque<String> ready = new ArrayDeque<>(Arrays.asList(supplies));
        List<String> made = new ArrayList<>();
        while (!ready.isEmpty()) {
            for (int i : usedBy.getOrDefault(ready.poll(), List.of())) {
                if (--missing[i] > 0) continue;
                made.add(recipes[i]);
                ready.add(recipes[i]);
            }
        }
        return made;
    }
}
''',
test=r'''
class RecipesFromSuppliesTest {

    private final RecipesFromSupplies solution = new RecipesFromSupplies();

    private List<String> solve(String[] r, List<List<String>> i, String... s) {
        List<String> out = new ArrayList<>(solution.findAllRecipes(r, i, s));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("bread"), solve(new String[]{"bread"}, List.of(List.of("yeast","flour")), "yeast","flour","corn"));
        assertEquals(List.of("bread","burger","sandwich"), solve(new String[]{"bread","sandwich","burger"}, List.of(List.of("yeast","flour"), List.of("bread","meat"), List.of("sandwich","meat","bread")), "yeast","flour","meat"));
        assertEquals(List.of(), solve(new String[]{"a","b"}, List.of(List.of("b"), List.of("a")), "c"));
        assertEquals(List.of("a"), solve(new String[]{"a","b"}, List.of(List.of("c"), List.of("a","d")), "c"));
    }
}
''',
trace=r'''
function run(R, I, S) {
  const m = I.map(x => x.length), Q = S.slice(), made = []; const V = (h, q) => [A.arr('recipes', R.map((r, i) => `${r}: ${I[i].join(', ')}`), { noIdx: true, hl: h }), A.arr('missing', m, { hl: h }), A.arr('ready', Q, { noIdx: true })]; A.step('All supplies are ready. Count the missing ingredients.', V({})); while (Q.length) { const x = Q.shift(), h = {}, n = []; I.forEach((l, i) => { if (!l.includes(x)) return; m[i]--; h[i] = 'cur'; if (!m[i]) { h[i] = 'ok'; Q.push(R[i]); made.push(R[i]); n.push(R[i]); } }); A.step(`Take ${x}: ${Object.keys(h).length ? `used by ${Object.keys(h).map(i => R[i]).join(', ')}` : 'no recipe needs it'}${n.length ? `. Now ${n.join(', ')} can be made` : ''}.`, V(h)); } A.step(`${made.length} recipes can be made.`, A.arr('Result', made, { noIdx: true }));
}
A.scenario('Recipes build on each other', 'bread, sandwich, burger', () => run(['bread', 'sandwich', 'burger'], [['yeast', 'flour'], ['bread', 'meat'], ['sandwich', 'meat']], ['yeast', 'flour', 'meat']));
A.scenario('A circle', 'two recipes need each other', () => run(['soup', 'stock', 'tea'], [['stock'], ['soup'], ['water', 'leaves']], ['water', 'leaves']));
'''),

P(num=2086, slug="minimum-number-of-food-buckets-to-feed-the-hamsters", title="Minimum Number of Food Buckets to Feed the Hamsters", diff="Medium", topic="Greedy", cls="HamsterFoodBuckets",
idea="From left to right, a hungry hamster gets its bucket on the right, where the next one can share it.",
vname="Prefer the bucket on the right",
variants=[dict(
name="Count patterns",
idea="Two hamsters around one gap share a bucket; every other hamster needs its own.",
approach=r'''
**String replacement.** Every bucket feeds one hamster or, in the pattern `H.H`, two. Replacing `H.H` from left to right finds the most disjoint pairs. The impossible cases are `HHH`, `HH` at a border, and a lone `H`.

* Time: **O(n)** — a few passes.
* Space: **O(n)** — the changed string.
''',
tc="n", sc="n",
java=r'''
public class HamsterFoodBuckets {

    public int minimumBuckets(String hamsters) {
        String s = "H" + hamsters + "H"; // a border is like a hamster
        if (s.contains("HHH")) return -1;
        String shared = hamsters.replace("H.H", "B");
        int buckets = 0;
        for (char c : shared.toCharArray()) if (c != '.') buckets++;
        return buckets;
    }
}
''',
trace=r'''
function run(s) {
  const e = 'H' + s + 'H'; A.step('Treat both borders like hamsters.', A.chars('with borders', e)); const k = e.indexOf('HHH'); A.step(k >= 0 ? 'HHH: the middle one has no free place.' : 'There is no HHH, so every hamster has a free place.', A.chars('with borders', e, { hl: k >= 0 ? { [k]: 'bad', [k + 1]: 'bad', [k + 2]: 'bad' } : {} })); if (k >= 0) { A.step('Impossible.', A.text('Result', -1, 'bad')); return; } const t = s.replaceAll('H.H', 'B'); const hl = {}; for (let i = 0; i < s.length; i++) if (s.startsWith('H.H', i)) { hl[i] = hl[i + 1] = hl[i + 2] = 'ok'; i += 2; } A.step('Every H.H needs only one bucket.', A.chars('row', s, { hl })); const n = [...t].filter(c => c !== '.').length; A.step('Replace these patterns by B. Each B and each H left costs one bucket.', A.chars('replaced', t, { hl: Object.fromEntries([...t].map((c, i) => [i, c === 'B' ? 'ok' : c === 'H' ? 'cur' : ''])) })); A.step(`${n} buckets.`, A.text('Result', n, 'ok'));
}
A.scenario('Sharing buckets', '".H.H..HH."', () => run('.H.H..HH.'));
''',
)],
spec=r'''
In a row, `H` is a hamster and `.` an empty place where a food bucket may stand. A hamster is fed if a bucket stands directly next to it. Return the fewest buckets that feed all, or -1.

**Example**
```
"H..H"  → 2
".H.H." → 1
".HHH." → -1
```

**Constraints**
* `1 <= hamsters.length <= 10^5`
''',
approach=r'''
**Share with the next hamster.** A bucket to the right of a hamster at `i` also feeds a hamster at `i + 2`, so after placing it, those three places are done. If the right side is not empty, the left side must be used; if that is not empty either, it is impossible.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class HamsterFoodBuckets {

    public int minimumBuckets(String hamsters) {
        int buckets = 0, n = hamsters.length();
        for (int i = 0; i < n; i++) {
            if (hamsters.charAt(i) == '.') continue;
            if (i + 1 < n && hamsters.charAt(i + 1) == '.') i += 2; // also feeds a hamster at i + 2
            else if (i == 0 || hamsters.charAt(i - 1) == 'H') return -1;
            buckets++;
        }
        return buckets;
    }
}
''',
test=r'''
class HamsterFoodBucketsTest {

    private final HamsterFoodBuckets solution = new HamsterFoodBuckets();

    @Test
    void examples() {
        assertEquals(2, solution.minimumBuckets("H..H"));
        assertEquals(1, solution.minimumBuckets(".H.H."));
        assertEquals(-1, solution.minimumBuckets(".HHH."));
        assertEquals(-1, solution.minimumBuckets("H"));
        assertEquals(0, solution.minimumBuckets("..."));
        assertEquals(3, solution.minimumBuckets(".HH.H.H.H.."));
    }
}
''',
trace=r'''
function run(s) {
  const r = [...s]; let n = 0; A.step('Go from left to right. B marks a bucket.', A.chars('row', r)); for (let i = 0; i < s.length; i++) { if (s[i] === '.') continue; if (r[i - 1] === 'B') { A.step(`The hamster at ${i} shares the bucket at ${i - 1}.`, A.chars('row', r, { hl: { [i]: 'ok', [i - 1]: 'ok' } }), A.vars({ buckets: n })); continue; } if (s[i + 1] === '.') { r[i + 1] = 'B'; n++; A.step(`Hamster at ${i}: put a bucket on its right.`, A.chars('row', r, { hl: { [i]: 'ok', [i + 1]: 'cur' } }), A.vars({ buckets: n })); } else if (s[i - 1] === '.') { r[i - 1] = 'B'; n++; A.step(`Hamster at ${i}: the right side is not free, use the left.`, A.chars('row', r, { hl: { [i]: 'ok', [i - 1]: 'cur' } }), A.vars({ buckets: n })); } else { A.step(`The hamster at ${i} has no free place beside it.`, A.chars('row', r, { hl: { [i]: 'bad' } })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } } A.step(`${n} buckets.`, A.text('Result', n, 'ok'));
}
A.scenario('Sharing buckets', '".H.H..HH."', () => run('.H.H..HH.'));
A.scenario('Hamster without a free place', '".H.HHH."', () => run('.H.HHH.'));
'''),

P(num=1331, slug="rank-transform-of-an-array", title="Rank Transform of an Array", diff="Easy", topic="Sorting", cls="RankTransform",
idea="In a sorted copy, every new value gets the next rank; a map translates the original array.",
vname="Sort and number the values",
variants=[dict(
name="Count smaller values",
idea="The rank is one more than the number of different smaller values.",
approach=r'''
**Direct definition.** For every element, collect all smaller values in a set; its size plus 1 is the rank.

* Time: **O(n²)** — a full scan per element.
* Space: **O(n)** — the set.
''',
tc="n2", sc="n",
java=r'''
public class RankTransform {

    public int[] arrayRankTransform(int[] arr) {
        int[] out = new int[arr.length];
        for (int i = 0; i < arr.length; i++) {
            MyHashSet<Integer> smaller = new MyHashSet<>();
            for (int x : arr) if (x < arr[i]) smaller.add(x);
            out[i] = smaller.size() + 1;
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const o = []; A.step('For each element, count the different smaller values.', A.arr('arr', a)); a.forEach((x, i) => { const s = new Set(a.filter(y => y < x)); o.push(s.size + 1); A.step(`${s.size} different value${s.size === 1 ? ' is' : 's are'} smaller than ${x}: rank ${s.size + 1}.`, A.arr('arr', a, { hl: { ...Object.fromEntries(a.map((y, k) => [k, y < x ? 'sel' : ''])), [i]: 'cur' } }), A.arr('ranks', o)); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Equal values', '[37,12,28,12]', () => run([37, 12, 28, 12]));
''',
)],
spec=r'''
Replace each element by its rank: the smallest value has rank 1, larger values have larger ranks, equal values the same, and ranks are as small as possible.

**Example**
```
[40,10,20,30] → [4,1,2,3]
[100,100,100] → [1,1,1]
```

**Constraints**
* `0 <= arr.length <= 10^5`
''',
approach=r'''
**Map from value to rank.** Go through a sorted copy. A value that is not in the map yet gets the rank `map.size() + 1`. Then look up each element.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy and the map.
''',
tc="nlogn", sc="n",
java=r'''
public class RankTransform {

    public int[] arrayRankTransform(int[] arr) {
        int[] sorted = arr.clone();
        Arrays.sort(sorted);
        MyHashMap<Integer, Integer> rank = new MyHashMap<>();
        for (int x : sorted) if (!rank.containsKey(x)) rank.put(x, rank.size() + 1);
        int[] out = new int[arr.length];
        for (int i = 0; i < arr.length; i++) out[i] = rank.get(arr[i]);
        return out;
    }
}
''',
test=r'''
class RankTransformTest {

    private final RankTransform solution = new RankTransform();

    @Test
    void examples() {
        assertArrayEquals(new int[]{4, 1, 2, 3}, solution.arrayRankTransform(new int[]{40, 10, 20, 30}));
        assertArrayEquals(new int[]{1, 1, 1}, solution.arrayRankTransform(new int[]{100, 100, 100}));
        assertArrayEquals(new int[]{5, 3, 4, 2, 8, 6, 7, 1, 3}, solution.arrayRankTransform(new int[]{37, 12, 28, 9, 100, 56, 80, 5, 12}));
        assertArrayEquals(new int[]{}, solution.arrayRankTransform(new int[]{}));
    }
}
''',
trace=r'''
function run(a) {
  const s = a.slice().sort((x, y) => x - y), m = {}; A.step('Sort a copy.', A.arr('arr', a), A.arr('sorted', s)); let n = 0; const M = new Map(); s.forEach((x, i) => { const w = !M.has(x); if (w) M.set(x, ++n); A.step(w ? `${x} is new: rank ${n}.` : `${x} already has rank ${M.get(x)}.`, A.arr('sorted', s, { hl: { [i]: w ? 'ok' : 'alt' } }), A.hashTable('rank', M, { hl: x })); }); A.step('Translate every element.', A.arr('arr', a), A.arr('Result', a.map(x => M.get(x))));
}
A.scenario('Different values', '[40,10,20,30]', () => run([40, 10, 20, 30]));
A.scenario('Equal values', '[37,12,28,12]', () => run([37, 12, 28, 12]));
'''),

P(num=414, slug="third-maximum-number", title="Third Maximum Number", diff="Easy", topic="Array", cls="ThirdMaximum",
idea="Keep the three largest different values while passing through the array.",
vname="Three variables",
variants=[dict(
name="Sort",
idea="Sort and count different values from the end.",
approach=r'''
**Walk back.** After sorting, step from the largest down and count each change. At the third different value, stop.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class ThirdMaximum {

    public int thirdMax(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length, different = 1;
        for (int i = n - 2; i >= 0; i--)
            if (nums[i] != nums[i + 1] && ++different == 3) return nums[i];
        return nums[n - 1];
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let d = 1; const n = a.length; A.step('Sort the array.', A.arr('nums', a)); A.step(`${a[n - 1]} is the largest.`, A.arr('nums', a, { hl: { [n - 1]: 'ok' } }), A.vars({ different: 1 })); for (let i = n - 2; i >= 0; i--) { const w = a[i] !== a[i + 1]; if (w) d++; A.step(w ? `${a[i]} is a new value.` : `${a[i]} again.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'cur' } }), A.vars({ different: d })); if (d === 3) { A.step(`Third largest: ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } } A.step(`Fewer than three values: ${a[n - 1]}.`, A.text('Result', a[n - 1], 'ok'));
}
A.scenario('With duplicates', '[2,2,3,1,5]', () => run([2, 2, 3, 1, 5]));
''',
)],
spec=r'''
Return the third largest *different* value of `nums`, or the largest one if there are fewer than three.

**Example**
```
[3,2,1]   → 1
[1,2]     → 2
[2,2,3,1] → 1
```

**Constraints**
* `1 <= nums.length <= 10^4`, any `int` values
''',
approach=r'''
**A small podium.** Skip values that are already on the podium. A larger value moves the lower places down. `null` marks an empty place, which also works when `Integer.MIN_VALUE` occurs in the array.

* Time: **O(n)** — constant work per element.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ThirdMaximum {

    public int thirdMax(int[] nums) {
        Integer first = null, second = null, third = null;
        for (Integer x : nums) {
            if (x.equals(first) || x.equals(second) || x.equals(third)) continue;
            if (first == null || x > first) {
                third = second;
                second = first;
                first = x;
            } else if (second == null || x > second) {
                third = second;
                second = x;
            } else if (third == null || x > third) third = x;
        }
        return third != null ? third : first;
    }
}
''',
test=r'''
class ThirdMaximumTest {

    private final ThirdMaximum solution = new ThirdMaximum();

    @Test
    void examples() {
        assertEquals(1, solution.thirdMax(new int[]{3, 2, 1}));
        assertEquals(2, solution.thirdMax(new int[]{1, 2}));
        assertEquals(1, solution.thirdMax(new int[]{2, 2, 3, 1}));
        assertEquals(Integer.MIN_VALUE, solution.thirdMax(new int[]{1, 2, Integer.MIN_VALUE}));
    }
}
''',
trace=r'''
function run(a) {
  const p = []; A.step('Keep the three largest different values.', A.arr('nums', a)); a.forEach((x, i) => { let s; if (p.includes(x)) s = `${x} is already there: skip.`; else { p.push(x); p.sort((q, r) => r - q); const d = p.length > 3 ? p.pop() : null; s = d === x ? `${x} is too small.` : `${x} takes place ${p.indexOf(x) + 1}${d !== null ? `, and ${d} drops out` : ''}.`; } A.step(s, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('first, second, third', p, { noIdx: true, hl: { [p.indexOf(x)]: 'ok' } })); }); const r = p.length > 2 ? p[2] : p[0]; A.step(p.length > 2 ? `Third largest: ${r}.` : `Fewer than three values: return the largest, ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('With duplicates', '[2,2,3,1,5]', () => run([2, 2, 3, 1, 5]));
A.scenario('Only two values', '[1,2,2]', () => run([1, 2, 2]));
'''),

P(num=1610, slug="maximum-number-of-visible-points", title="Maximum Number of Visible Points", diff="Hard", topic="Sliding Window", cls="MaxVisiblePoints",
idea="Turn points into directions, sort them, and slide a window of the viewing angle around the full circle.",
vname="Sort angles and slide around",
variants=[dict(
name="Start at every point",
idea="The best view can be turned until its edge touches a point; test each of these views.",
approach=r'''
**Brute force.** For each direction, count all points whose direction is at most `angle` further counterclockwise.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the directions.
''',
tc="n2", sc="n",
java=r'''
public class MaxVisiblePoints {

    public int visiblePoints(List<List<Integer>> points, int angle, List<Integer> location) {
        List<Double> d = new ArrayList<>();
        for (List<Integer> p : points) {
            int dx = p.get(0) - location.get(0), dy = p.get(1) - location.get(1);
            if (dx != 0 || dy != 0) d.add(Math.toDegrees(Math.atan2(dy, dx)));
        }
        int best = 0;
        for (double from : d) {
            int count = 0;
            for (double x : d) if ((x - from + 360) % 360 <= angle + 1e-9) count++;
            best = Math.max(best, count);
        }
        return best + points.size() - d.size();
    }
}
''',
trace=r'''
function run(P, ang, L) {
  let h = 0; const D = []; P.forEach(([x, y]) => (x === L[0] && y === L[1] ? h++ : D.push(Math.round(Math.atan2(y - L[1], x - L[0]) * 1800 / Math.PI) / 10))); A.step('Compute the direction of every point.', A.arr('degrees', D)); let b = 0; D.forEach((f, i) => { const o = D.map(x => (x - f + 360) % 360 <= ang + 1e-9), c = o.filter(Boolean).length; b = Math.max(b, c); A.step(`View starting at ${f}°: ${c} point${c > 1 ? 's' : ''}.`, A.arr('degrees', D, { hl: { ...Object.fromEntries(o.map((x, k) => [k, x ? 'ok' : ''])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`${b + h} visible at once.`, A.text('Result', b + h, 'ok'));
}
A.scenario('Across the zero direction', 'angle 100', () => run([[0, 2], [0, 0], [2, 1], [1, 3]], 100, [1, 1]));
''',
)],
spec=r'''
You stand at `location` and can turn freely. Your field of view covers `angle` degrees, borders included. Return the largest number of points visible at once. Points at your own location are always visible.

**Example**
```
points = [[2,1],[2,2],[3,3]], angle = 90, location = [1,1] → 3
points = [[1,0],[2,1]], angle = 13, location = [1,1]       → 1
```

**Constraints**
* up to `10^5` points, `0 <= angle < 360`
''',
approach=r'''
**Directions on a circle.** `atan2` gives the direction of each point; points at the location are counted apart. Sort the directions and append each again plus 360°, so that a window may cross the zero direction. For each left end, extend the right end as long as the difference is at most `angle` (plus a tiny tolerance for rounding).

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the directions.
''',
tc="nlogn", sc="n",
java=r'''
public class MaxVisiblePoints {

    public int visiblePoints(List<List<Integer>> points, int angle, List<Integer> location) {
        int here = 0, n = 0, best = 0;
        double[] d = new double[2 * points.size()];
        for (List<Integer> p : points) {
            int dx = p.get(0) - location.get(0), dy = p.get(1) - location.get(1);
            if (dx == 0 && dy == 0) here++;
            else d[n++] = Math.toDegrees(Math.atan2(dy, dx));
        }
        Arrays.sort(d, 0, n);
        for (int i = 0; i < n; i++) d[n + i] = d[i] + 360;
        for (int from = 0, to = 0; from < n; from++) {
            while (to < 2 * n && d[to] - d[from] <= angle + 1e-9) to++;
            best = Math.max(best, to - from);
        }
        return best + here;
    }
}
''',
test=r'''
class MaxVisiblePointsTest {

    private final MaxVisiblePoints solution = new MaxVisiblePoints();

    @Test
    void examples() {
        assertEquals(3, solution.visiblePoints(List.of(List.of(2, 1), List.of(2, 2), List.of(3, 3)), 90, List.of(1, 1)));
        assertEquals(4, solution.visiblePoints(List.of(List.of(2, 1), List.of(2, 2), List.of(3, 4), List.of(1, 1)), 90, List.of(1, 1)));
        assertEquals(1, solution.visiblePoints(List.of(List.of(1, 0), List.of(2, 1)), 13, List.of(1, 1)));
        assertEquals(2, solution.visiblePoints(List.of(List.of(0, 1), List.of(0, 0)), 60, List.of(1, 1)));
    }
}
''',
trace=r'''
function run(P, ang, L) {
  let h = 0; const D = []; P.forEach(([x, y]) => (x === L[0] && y === L[1] ? h++ : D.push(Math.round(Math.atan2(y - L[1], x - L[0]) * 1800 / Math.PI) / 10))); A.step(`You stand at (${L}). ${h ? `${h} point${h > 1 ? 's are' : ' is'} right here.` : ''}`, A.arr('points', P.map(p => `(${p})`), { noIdx: true })); D.sort((a, b) => a - b); A.step('Directions of the others, sorted.', A.arr('degrees', D)); const n = D.length, E = [...D, ...D.map(x => x + 360)]; A.step('Append every direction plus 360, to go around the circle.', A.arr('degrees', E)); let b = 0, t = 0; for (let f = 0; f < n; f++) { while (t < 2 * n && E[t] - E[f] <= ang + 1e-9) t++; b = Math.max(b, t - f); A.step(`From ${E[f]}° to ${Math.round((E[f] + ang) * 10) / 10}°: ${t - f} point${t - f > 1 ? 's' : ''}.`, A.arr('degrees', E, { range: [f, t - 1] }), A.vars({ best: b })); } A.step(`${b}${h ? ` + ${h}` : ''} visible at once.`, A.text('Result', b + h, 'ok'));
}
A.scenario('One point right here', 'angle 90', () => run([[2, 1], [2, 2], [3, 4], [1, 1]], 90, [1, 1]));
A.scenario('Across the zero direction', 'angle 100', () => run([[0, 2], [0, 0], [2, 1], [1, 3]], 100, [1, 1]));
'''),

P(num=930, slug="binary-subarrays-with-sum", title="Binary Subarrays With Sum", diff="Medium", topic="Sliding Window", cls="BinarySubarraysWithSum",
idea="Counting subarrays with a sum of at most k is a plain sliding window; two such counts give the exact number.",
vname="At most goal minus at most goal − 1",
variants=[dict(
name="All subarrays",
idea="Extend every start and count the matching sums.",
approach=r'''
**Brute force.** For each start, add elements one by one; stop once the sum is larger than `goal`.

* Time: **O(n²)** — all start and end pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BinarySubarraysWithSum {

    public int numSubarraysWithSum(int[] nums, int goal) {
        int count = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = 0;
            for (int j = i; j < nums.length && sum <= goal; j++) {
                sum += nums[j];
                if (sum == goal) count++;
            }
        }
        return count;
    }
}
''',
trace=r'''
function run(a, g) {
  let c = 0; A.step('Extend every start to the right.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = 0; for (let j = i; j < a.length && s <= g; j++) { s += a[j]; if (s === g) c++; A.step(`From ${i} to ${j}: sum ${s}${s === g ? ', count it' : ''}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: s === g ? 'ok' : s > g ? 'bad' : 'cur' } }), A.vars({ count: c })); } } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Ones and zeros', '[1,0,1,0,1], goal = 2', () => run([1, 0, 1, 0, 1], 2));
''',
), dict(
name="Prefix sums",
idea="Count how often each prefix sum has occurred so far.",
approach=r'''
**Matching prefixes.** A subarray ending here has the sum `goal` if a former prefix sum equals `sum - goal`. Prefix sums are at most `n`, so an array holds the counts.

* Time: **O(n)** — one pass.
* Space: **O(n)** — counts of prefix sums.
''',
tc="n", sc="n",
java=r'''
public class BinarySubarraysWithSum {

    public int numSubarraysWithSum(int[] nums, int goal) {
        int[] seen = new int[nums.length + 1];
        seen[0] = 1;
        int sum = 0, count = 0;
        for (int x : nums) {
            sum += x;
            if (sum >= goal) count += seen[sum - goal];
            seen[sum]++;
        }
        return count;
    }
}
''',
trace=r'''
function run(a, g) {
  const s = new Array(a.length + 1).fill(0); s[0] = 1; let t = 0, c = 0; A.step('The empty prefix has the sum 0.', A.arr('nums', a), A.arr('how often each prefix sum occurred', s)); a.forEach((x, i) => { t += x; const n = t >= g ? s[t - g] : 0; c += n; s[t]++; A.step(`Prefix sum ${t}: ${t >= g ? `${n} earlier prefix${n === 1 ? '' : 'es'} with the sum ${t - g}` : 'still below the goal'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('how often each prefix sum occurred', s, { hl: { ...(t >= g ? { [t - g]: 'ok' } : {}), [t]: 'sel' } }), A.vars({ count: c })); }); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Ones and zeros', '[1,0,1,0,1], goal = 2', () => run([1, 0, 1, 0, 1], 2));
''',
)],
spec=r'''
Return how many non-empty subarrays of a binary array have the sum `goal`.

**Example**
```
[1,0,1,0,1], goal = 2 → 4
[0,0,0,0,0], goal = 0 → 15
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`
''',
approach=r'''
**Difference of two counts.** With a window whose sum is at most `k`, each right end contributes as many subarrays as the window is long. `atMost(goal) - atMost(goal - 1)` leaves exactly those with sum `goal`.

* Time: **O(n)** — two passes with a window.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BinarySubarraysWithSum {

    public int numSubarraysWithSum(int[] nums, int goal) {
        return atMost(nums, goal) - atMost(nums, goal - 1);
    }

    private int atMost(int[] nums, int k) {
        if (k < 0) return 0;
        int count = 0, sum = 0;
        for (int from = 0, to = 0; to < nums.length; to++) {
            sum += nums[to];
            while (sum > k) sum -= nums[from++];
            count += to - from + 1;
        }
        return count;
    }
}
''',
test=r'''
class BinarySubarraysWithSumTest {

    private final BinarySubarraysWithSum solution = new BinarySubarraysWithSum();

    @Test
    void examples() {
        assertEquals(4, solution.numSubarraysWithSum(new int[]{1, 0, 1, 0, 1}, 2));
        assertEquals(15, solution.numSubarraysWithSum(new int[]{0, 0, 0, 0, 0}, 0));
        assertEquals(0, solution.numSubarraysWithSum(new int[]{0, 0}, 1));
        assertEquals(4, solution.numSubarraysWithSum(new int[]{0, 1, 0, 0}, 0));
    }
}
''',
trace=r'''
function run(a, g) {
  const M = k => { let c = 0, s = 0, f = 0; if (k < 0) { A.step('A sum below 0 is impossible: 0 subarrays.', A.arr('nums', a)); return 0; } a.forEach((x, t) => { s += x; while (s > k) s -= a[f++]; c += t - f + 1; A.step(`At most ${k}, ending at ${t}: ${t - f + 1} subarray${t - f === 0 ? '' : 's'}.`, A.arr('nums', a, { range: [f, t], hl: { [t]: 'cur' } }), A.vars({ sum: s, count: c })); }); return c; }; A.step(`Count sums up to ${g}, then sums up to ${g - 1}.`, A.arr('nums', a)); const p = M(g), q = M(g - 1); A.step(`${p} − ${q} = ${p - q}.`, A.text('Result', p - q, 'ok'));
}
A.scenario('Ones and zeros', '[1,0,1,0,1], goal = 2', () => run([1, 0, 1, 0, 1], 2));
A.scenario('Goal zero', '[0,1,0,0], goal = 0', () => run([0, 1, 0, 0], 0));
'''),

P(num=2360, slug="longest-cycle-in-a-graph", title="Longest Cycle in a Graph", diff="Hard", topic="Graph General", cls="LongestCycle",
idea="Walk from every unvisited node; a node met again in the same walk closes a cycle.",
vname="Time stamps",
variants=[dict(
name="Peel off nodes without incoming edges",
idea="Remove everything outside cycles first; what remains consists of cycles only.",
approach=r'''
**Topological removal.** Nodes with no incoming edge cannot be on a cycle. Remove them, which may free others. Every remaining node has exactly one incoming and one outgoing edge, so the rest falls into separate cycles that are easy to count.

* Time: **O(n)** — each node is removed or counted once.
* Space: **O(n)** — in-degrees and marks.
''',
tc="n", sc="n",
java=r'''
public class LongestCycle {

    public int longestCycle(int[] edges) {
        int n = edges.length, best = -1;
        int[] in = new int[n];
        for (int to : edges) if (to >= 0) in[to]++;
        for (int i = 0; i < n; i++) {
            for (int at = i; at >= 0 && in[at] == 0; at = edges[at]) {
                in[at] = -1; // removed
                if (edges[at] < 0) break;
                in[edges[at]]--;
            }
        }
        for (int i = 0; i < n; i++) {
            int length = 0;
            for (int at = i; in[at] > 0; at = edges[at]) {
                in[at] = -1;
                length++;
            }
            if (length > 0) best = Math.max(best, length);
        }
        return best;
    }
}
''',
trace=r'''
function circle(n) { return [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / n)), y: Math.round(150 - 110 * Math.cos(2 * Math.PI * i / n)) })); }
function run(e) {
  const n = e.length, N = circle(n), E = e.map((x, i) => [i, x]).filter(x => x[1] >= 0), d = e.map((_, i) => e.filter(x => x === i).length); const V = hl => [A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(d.map((x, i) => [i, x < 0 ? 'bad' : ''])), ...hl } }), A.arr('incoming edges', d.map(x => (x < 0 ? '–' : x)))]; A.step('Count the incoming edges.', V({})); let b = -1; for (let i = 0; i < n; i++) for (let a = i; a >= 0 && d[a] === 0; a = e[a]) { d[a] = -1; if (e[a] >= 0) d[e[a]]--; A.step(`Nothing leads to ${a}: remove it.`, V({ [a]: 'cur' })); if (e[a] < 0) break; } for (let i = 0; i < n; i++) { let c = 0; const hl = {}; for (let a = i; d[a] > 0; a = e[a]) { d[a] = -1; hl[a] = 'ok'; c++; } if (c) { b = Math.max(b, c); A.step(`A cycle with ${c} nodes remains.`, V(hl)); } } A.step(`Longest cycle: ${b}.`, A.text('Result', b, b > 0 ? 'ok' : 'bad'));
}
A.scenario('Two entry nodes', '[3,3,4,2,3]', () => run([3, 3, 4, 2, 3]));
A.scenario('No cycle', '[2,-1,3,1]', () => run([2, -1, 3, 1]));
''',
)],
spec=r'''
In a directed graph each node has at most one outgoing edge: to `edges[i]`, or none if it is -1. Return the length of the longest cycle, or -1 if there is none.

**Example**
```
[3,3,4,2,3] → 3
[2,-1,3,1]  → -1
```

**Constraints**
* `2 <= n <= 10^5`, `edges[i] != i`
''',
approach=r'''
**Stamp each node once.** A global clock gives every visited node a time. Note the time at which a walk starts. If the walk reaches a stamped node, it was either stamped in this walk (time at or after its start), so a cycle has the length `clock - time`, or in an earlier walk, so there is nothing new.

* Time: **O(n)** — each node is stamped once.
* Space: **O(n)** — the time stamps.
''',
tc="n", sc="n",
java=r'''
public class LongestCycle {

    public int longestCycle(int[] edges) {
        int[] time = new int[edges.length];
        int clock = 1, best = -1;
        for (int i = 0; i < edges.length; i++) {
            int start = clock, at = i;
            while (at != -1 && time[at] == 0) {
                time[at] = clock++;
                at = edges[at];
            }
            if (at != -1 && time[at] >= start) best = Math.max(best, clock - time[at]);
        }
        return best;
    }
}
''',
test=r'''
class LongestCycleTest {

    private final LongestCycle solution = new LongestCycle();

    @Test
    void examples() {
        assertEquals(3, solution.longestCycle(new int[]{3, 3, 4, 2, 3}));
        assertEquals(-1, solution.longestCycle(new int[]{2, -1, 3, 1}));
        assertEquals(4, solution.longestCycle(new int[]{1, 0, 3, 4, 5, 2}));
    }
}
''',
trace=r'''
function circle(n) { return [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / n)), y: Math.round(150 - 110 * Math.cos(2 * Math.PI * i / n)) })); }
function run(e) {
  const n = e.length, N = circle(n), E = e.map((x, i) => [i, x]).filter(x => x[1] >= 0), t = e.map(() => 0); let k = 1, b = -1; const V = hl => [A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(t.map((x, i) => [i, x ? 'sel' : ''])), ...hl } }), A.arr('time stamps', t.map(x => x || ''))]; A.step('Walk from each node and stamp the time.', V({})); for (let i = 0; i < n; i++) { if (t[i]) continue; const s = k; let a = i; while (a !== -1 && !t[a]) { t[a] = k++; A.step(`Node ${a} gets time ${t[a]}.`, V({ [a]: 'cur' })); a = e[a]; } if (a === -1) A.step('The walk ends: no cycle.', V({})); else if (t[a] >= s) { b = Math.max(b, k - t[a]); const hl = {}; let x = a; do { hl[x] = 'ok'; x = e[x]; } while (x !== a); A.step(`Node ${a} again, from this walk: a cycle of ${k} − ${t[a]} = ${k - t[a]} nodes.`, V(hl)); } else A.step(`Node ${a} belongs to an earlier walk: nothing new.`, V({ [a]: 'alt' })); } A.step(`Longest cycle: ${b}.`, A.text('Result', b, b > 0 ? 'ok' : 'bad'));
}
A.scenario('Two walks', '[3,3,4,2,3]', () => run([3, 3, 4, 2, 3]));
A.scenario('Two cycles', '[1,0,3,4,2,3]', () => run([1, 0, 3, 4, 2, 3]));
'''),

P(num=935, slug="knight-dialer", title="Knight Dialer", diff="Medium", topic="Dynamic Programming", cls="KnightDialer",
idea="Only the last digit matters; pass the counts along the knight's moves n − 1 times.",
vname="Count per digit, step by step",
variants=[dict(
name="Memoized recursion",
idea="Ask how many numbers can still be dialled from a digit with a given number of jumps left.",
approach=r'''
**Recursion with a memo.** The count for a digit and `k` remaining jumps is the sum over all next digits with `k - 1` jumps. Without a memo the same questions come up again and again, about 2.3^n times; with it, each of the 10 · n questions is answered once.

* Time: **O(n)** — ten digits for each number of jumps.
* Space: **O(n)** — the memo and the recursion depth.
''',
tc="n", sc="n",
java=r'''
public class KnightDialer {

    private static final int[][] MOVES = {{4, 6}, {6, 8}, {7, 9}, {4, 8}, {0, 3, 9}, {}, {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

    private int[][] memo;

    public int knightDialer(int n) {
        memo = new int[n][10];
        long total = 0;
        for (int d = 0; d < 10; d++) total += count(d, n - 1);
        return (int) (total % 1_000_000_007);
    }

    private int count(int d, int jumps) {
        if (jumps == 0) return 1;
        if (memo[jumps][d] > 0) return memo[jumps][d];
        long sum = 0;
        for (int to : MOVES[d]) sum += count(to, jumps - 1);
        return memo[jumps][d] = (int) (sum % 1_000_000_007);
    }
}
''',
trace=r'''
const MV = [[4, 6], [6, 8], [7, 9], [4, 8], [0, 3, 9], [], [0, 1, 7], [2, 6], [1, 3], [2, 4]];
function run(n) {
  const M = [...Array(n - 1)].map(() => new Array(10).fill('')); let t = 0; const V = hl => A.grid('memo (row: jumps left minus 1, column: digit)', M, { hl }); A.step(`Dial ${n} digits: ${n - 1} jumps after the first.`, V({})); const f = (d, k) => { if (!k) return 1; if (M[k - 1][d] !== '') return M[k - 1][d]; const p = MV[d].map(x => f(x, k - 1)); M[k - 1][d] = p.reduce((a, b) => a + b, 0); A.step(p.length ? `From ${d} with ${k} jump${k > 1 ? 's' : ''} left: go to ${MV[d].join(', ')}, together ${M[k - 1][d]}.` : `From ${d} no jump is possible: 0.`, V({ [`${k - 1},${d}`]: 'cur' })); return M[k - 1][d]; }; for (let d = 0; d < 10; d++) t += f(d, n - 1); A.step(`Add up all ten starts: ${t} numbers.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', 'n = 3', () => run(3));
''',
)],
spec=r'''
A chess knight stands on a digit of a phone pad (rows `123`, `456`, `789`, `*0#`) and makes `n - 1` jumps, always landing on digits. Return how many different numbers of length `n` it can dial, modulo `10^9 + 7`.

**Example**
```
n = 1    → 10
n = 2    → 20
n = 3131 → 136006598
```

**Constraints**
* `1 <= n <= 5000`
''',
approach=r'''
**Ten counters.** `ways[d]` is the number of dialled numbers that end at `d`. For one more digit, each `d` receives the counts of all digits from which it can be reached. The moves are symmetrical, so one table serves both directions.

* Time: **O(n)** — about 20 additions per jump.
* Space: **O(1)** — ten counters.
''',
tc="n", sc="1",
java=r'''
public class KnightDialer {

    private static final int[][] MOVES = {{4, 6}, {6, 8}, {7, 9}, {4, 8}, {0, 3, 9}, {}, {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

    public int knightDialer(int n) {
        int mod = 1_000_000_007;
        long[] ways = new long[10];
        Arrays.fill(ways, 1);
        for (int step = 1; step < n; step++) {
            long[] next = new long[10];
            for (int d = 0; d < 10; d++) {
                for (int from : MOVES[d]) next[d] += ways[from];
                next[d] %= mod;
            }
            ways = next;
        }
        long total = 0;
        for (long w : ways) total += w;
        return (int) (total % mod);
    }
}
''',
test=r'''
class KnightDialerTest {

    private final KnightDialer solution = new KnightDialer();

    @Test
    void examples() {
        assertEquals(10, solution.knightDialer(1));
        assertEquals(20, solution.knightDialer(2));
        assertEquals(46, solution.knightDialer(3));
        assertEquals(104, solution.knightDialer(4));
        assertEquals(136006598, solution.knightDialer(3131));
    }
}
''',
trace=r'''
const MV = [[4, 6], [6, 8], [7, 9], [4, 8], [0, 3, 9], [], [0, 1, 7], [2, 6], [1, 3], [2, 4]];
function run(n) {
  let w = new Array(10).fill(1); const pad = h => A.grid('phone pad', [[1, 2, 3], [4, 5, 6], [7, 8, 9], ['', 0, '']], { hl: h }), P = d => (d ? `${Math.floor((d - 1) / 3)},${(d - 1) % 3}` : '3,1'); A.step('Length 1: one number per digit.', pad({}), A.arr('numbers ending at each digit', w)); A.step('For example, 4 can be reached from 0, 3 and 9.', pad({ [P(4)]: 'cur', [P(0)]: 'ok', [P(3)]: 'ok', [P(9)]: 'ok' }), A.arr('numbers ending at each digit', w)); for (let s = 2; s <= n; s++) { w = MV.map(m => m.reduce((t, f) => t + w[f], 0)); A.step(`Length ${s}: add up the counts of the digits a jump away.${s === 2 ? ' Nothing reaches 5.' : ''}`, pad({}), A.arr('numbers ending at each digit', w), A.vars({ total: w.reduce((a, b) => a + b) })); } const t = w.reduce((a, b) => a + b); A.step(`${t} numbers.`, A.text('Result', t, 'ok'));
}
A.scenario('Four digits', 'n = 4', () => run(4));
A.scenario('Six digits', 'n = 6', () => run(6));
'''),

P(num=765, slug="couples-holding-hands", title="Couples Holding Hands", diff="Hard", topic="Greedy", cls="CouplesHoldingHands",
idea="Go sofa by sofa and bring in the missing partner with one swap.",
vname="Swap the partner next to you",
variants=[dict(
name="Union find over couples",
idea="People on one sofa connect their couples; each group of k couples needs k − 1 swaps.",
approach=r'''
**Count connections.** Couples are nodes and each sofa joins the couples of its two people. A union that joins two different groups stands for one swap.

* Time: **O(n log n)** — `n` unions with path halving.
* Space: **O(n)** — the parent array.
''',
tc="nlogn", sc="n",
java=r'''
public class CouplesHoldingHands {

    public int minSwapsCouples(int[] row) {
        int[] parent = new int[row.length / 2];
        for (int i = 0; i < parent.length; i++) parent[i] = i;
        int swaps = 0;
        for (int i = 0; i < row.length; i += 2) {
            int a = find(parent, row[i] / 2), b = find(parent, row[i + 1] / 2);
            if (a == b) continue;
            parent[a] = b;
            swaps++;
        }
        return swaps;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
trace=r'''
function run(r) {
  const n = r.length / 2, p = [...Array(n).keys()], f = x => (p[x] === x ? x : f(p[x])), E = []; let s = 0; const N = [...Array(n).keys()].map(i => ({ id: i, label: `${2 * i},${2 * i + 1}`, x: Math.round(180 + 110 * Math.sin(2 * Math.PI * i / n)), y: Math.round(140 - 95 * Math.cos(2 * Math.PI * i / n)) })); A.step('Each couple is a node; each sofa connects two couples.', A.arr('row', r), A.graph('couples', N, E)); for (let i = 0; i < r.length; i += 2) { const x = r[i] >> 1, y = r[i + 1] >> 1, a = f(x), b = f(y); if (x !== y) E.push([x, y]); if (a !== b) { p[a] = b; s++; } A.step(x === y ? `${r[i]} and ${r[i + 1]} are a couple.` : a === b ? `Sofa with ${r[i]} and ${r[i + 1]}: these couples are already connected.` : `Sofa with ${r[i]} and ${r[i + 1]} joins two groups: one swap.`, A.arr('row', r, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.graph('couples', N, E, { hl: { [x]: 'ok', [y]: 'ok' } }), A.vars({ swaps: s })); } A.step(`${s} swaps.`, A.text('Result', s, 'ok'));
}
A.scenario('Three mixed couples', '[0,2,4,1,3,5]', () => run([0, 2, 4, 1, 3, 5]));
''',
)],
spec=r'''
`2n` people sit in a row of sofas for two. Person `2k` and person `2k + 1` are a couple. Return the fewest swaps of two people so that each couple shares a sofa.

**Example**
```
[0,2,1,3] → 1
[3,2,0,1] → 0
```

**Constraints**
* `2 <= n <= 30`
''',
approach=r'''
**Fix one sofa per swap.** Keep the first person of a sofa and swap the partner into the second seat. Couples that are mixed up over `k` sofas need exactly `k - 1` swaps, because each swap can separate at most one sofa from such a group. The greedy way does just that. `x ^ 1` is the partner of `x`; a position array finds them at once.

* Time: **O(n)** — one step per sofa.
* Space: **O(n)** — positions of the people.
''',
tc="n", sc="n",
java=r'''
public class CouplesHoldingHands {

    public int minSwapsCouples(int[] row) {
        int[] seat = new int[row.length];
        for (int i = 0; i < row.length; i++) seat[row[i]] = i;
        int swaps = 0;
        for (int i = 0; i < row.length; i += 2) {
            int partner = row[i] ^ 1, other = row[i + 1];
            if (other == partner) continue;
            int from = seat[partner];
            row[from] = other;
            seat[other] = from;
            row[i + 1] = partner;
            seat[partner] = i + 1;
            swaps++;
        }
        return swaps;
    }
}
''',
test=r'''
class CouplesHoldingHandsTest {

    private final CouplesHoldingHands solution = new CouplesHoldingHands();

    @Test
    void examples() {
        assertEquals(1, solution.minSwapsCouples(new int[]{0, 2, 1, 3}));
        assertEquals(0, solution.minSwapsCouples(new int[]{3, 2, 0, 1}));
        assertEquals(2, solution.minSwapsCouples(new int[]{0, 2, 4, 1, 3, 5}));
    }
}
''',
trace=r'''
function run(r) {
  r = r.slice(); let n = 0; const S = () => A.arr('sofas', r.reduce((o, x, i) => (i % 2 ? o : [...o, `${x} ${r[i + 1]}`]), []), { noIdx: true }); A.step('Couples are 0 and 1, 2 and 3, and so on.', A.arr('row', r), S()); for (let i = 0; i < r.length; i += 2) { const p = r[i] ^ 1; if (r[i + 1] === p) { A.step(`${r[i]} and ${p} already sit together.`, A.arr('row', r, { hl: { [i]: 'ok', [i + 1]: 'ok' } }), A.vars({ swaps: n })); continue; } const k = r.indexOf(p); A.step(`${r[i]} needs ${p}, who sits at ${k}. Swap with ${r[i + 1]}.`, A.arr('row', r, { hl: { [i]: 'cur', [i + 1]: 'bad', [k]: 'ok' } }), A.vars({ swaps: ++n })); [r[i + 1], r[k]] = [r[k], r[i + 1]]; A.step('This sofa is done.', A.arr('row', r, { hl: { [i]: 'ok', [i + 1]: 'ok' } }), S()); } A.step(`${n} swaps.`, A.text('Result', n, 'ok'));
}
A.scenario('Three mixed couples', '[0,2,4,1,3,5]', () => run([0, 2, 4, 1, 3, 5]));
A.scenario('One sofa is right', '[0,1,2,4,3,5]', () => run([0, 1, 2, 4, 3, 5]));
'''),

P(num=1639, slug="number-of-ways-to-form-a-target-string-given-a-dictionary", title="Number of Ways to Form a Target String Given a Dictionary", diff="Hard", topic="Multidimensional DP", cls="WaysToFormTarget",
idea="Only how often a letter occurs in each column matters; use or skip every column once.",
vname="Column counts and one row",
variants=[dict(
name="Memoized recursion",
idea="Decide for each column and target position whether to use the column.",
approach=r'''
**Use or skip.** `ways(j, column)` is `ways(j, column + 1)` plus the count of the needed letter times `ways(j + 1, column + 1)`. Each pair is stored.

* Time: **O(W · L + L · T)** — counting, then every pair once.
* Space: **O(L · T)** — the memo.
''',
tc="n2", sc="n2",
java=r'''
public class WaysToFormTarget {

    private int[][] count;
    private long[][] memo;
    private String target;

    public int numWays(String[] words, String target) {
        int length = words[0].length();
        this.target = target;
        count = new int[length][26];
        for (String w : words) for (int c = 0; c < length; c++) count[c][w.charAt(c) - 'a']++;
        memo = new long[target.length()][length];
        for (long[] row : memo) Arrays.fill(row, -1);
        return (int) ways(0, 0);
    }

    private long ways(int j, int column) {
        if (j == target.length()) return 1;
        if (count.length - column < target.length() - j) return 0;
        if (memo[j][column] >= 0) return memo[j][column];
        long use = count[column][target.charAt(j) - 'a'], sum = ways(j, column + 1);
        if (use > 0) sum += use * ways(j + 1, column + 1);
        return memo[j][column] = sum % 1_000_000_007;
    }
}
''',
trace=r'''
function run(W, t) {
  const L = W[0].length, M = [...t].map(() => new Array(L).fill('')); const V = hl => [A.grid('words', W.map(x => [...x]), {}), A.grid(`memo (row: letter of "${t}", column: next column)`, M, { hl })]; A.step('Use or skip each column.', V({})); const f = (j, c) => { if (j === t.length) return 1; if (L - c < t.length - j) return 0; if (M[j][c] !== '') return M[j][c]; const n = W.filter(w => w[c] === t[j]).length, a = f(j, c + 1), b = n ? f(j + 1, c + 1) : 0; M[j][c] = a + n * b; A.step(`Letter ${j} ('${t[j]}') from column ${c} on: skip ${a}, use ${n} × ${b}, total ${M[j][c]}.`, V({ [`${j},${c}`]: 'ok' })); return M[j][c]; }; const r = f(0, 0); A.step(`${r} ways.`, A.text('Result', r, 'ok'));
}
A.scenario('Three words', '"aba"', () => run(['acca', 'bbbb', 'caca'], 'aba'));
''',
)],
spec=r'''
All `words` have the same length. Build `target` from left to right: each letter is taken from some word at column `k`, and afterwards only columns right of `k` may be used in any word. Return the number of ways modulo `10^9 + 7`.

**Example**
```
["acca","bbbb","caca"], "aba" → 6
["abba","baab"], "bab"        → 4
```

**Constraints**
* up to `1000` words of up to `1000` letters
''',
approach=r'''
**Go through the columns.** `ways[j]` counts the ways to build the first `j` letters with the columns seen so far. A new column may be skipped, or provide letter `j` in as many ways as this letter occurs in it: `ways[j] += ways[j - 1] · count`. Go from high `j` to low, so each column is used at most once.

* Time: **O(W · L + L · T)** — counting letters in `W` words of length `L`, then the table for a target of length `T`.
* Space: **O(T)** — one row, and 26 counters per column.
''',
tc="n2", sc="n",
java=r'''
public class WaysToFormTarget {

    public int numWays(String[] words, String target) {
        int mod = 1_000_000_007, t = target.length();
        long[] ways = new long[t + 1];
        ways[0] = 1;
        for (int column = 0; column < words[0].length(); column++) {
            int[] count = new int[26];
            for (String w : words) count[w.charAt(column) - 'a']++;
            for (int j = Math.min(t, column + 1); j > 0; j--)
                ways[j] = (ways[j] + ways[j - 1] * count[target.charAt(j - 1) - 'a']) % mod;
        }
        return (int) ways[t];
    }
}
''',
test=r'''
class WaysToFormTargetTest {

    private final WaysToFormTarget solution = new WaysToFormTarget();

    @Test
    void examples() {
        assertEquals(6, solution.numWays(new String[]{"acca","bbbb","caca"}, "aba"));
        assertEquals(4, solution.numWays(new String[]{"abba","baab"}, "bab"));
        assertEquals(1, solution.numWays(new String[]{"abcd"}, "abcd"));
        assertEquals(0, solution.numWays(new String[]{"ab"}, "abc"));
    }
}
''',
trace=r'''
function run(W, t) {
  const w = [1, ...[...t].map(() => 0)], lab = ['""', ...[...t].map((_, i) => `"${t.slice(0, i + 1)}"`)]; const V = (c, hl) => [A.grid('words', W.map(x => [...x]), { hl: c === undefined ? {} : Object.fromEntries(W.map((_, i) => [`${i},${c}`, 'cur'])) }), A.arr(`ways for ${lab.join(', ')}`, w, { hl })]; A.step(`Build "${t}". There is one way to build nothing.`, V(undefined, { 0: 'ok' })); for (let c = 0; c < W[0].length; c++) { const n = {}; W.forEach(x => (n[x[c]] = (n[x[c]] || 0) + 1)); const hl = {}, s = []; for (let j = Math.min(t.length, c + 1); j > 0; j--) { const a = w[j - 1] * (n[t[j - 1]] || 0); if (a) { w[j] += a; hl[j] = 'ok'; s.push(`+${a} for ${lab[j]}`); } } A.step(`Column ${c} has ${Object.entries(n).map(([k, v]) => `${v} × ${k}`).join(', ')}: ${s.join(', ') || 'no use'}.`, V(c, hl)); } A.step(`${w.at(-1)} ways.`, A.text('Result', w.at(-1), 'ok'));
}
A.scenario('Three words', '"aba"', () => run(['acca', 'bbbb', 'caca'], 'aba'));
A.scenario('Two words', '"bab"', () => run(['abba', 'baab'], 'bab'));
'''),

P(num=1652, slug="defuse-the-bomb", title="Defuse the Bomb", diff="Easy", topic="Sliding Window", cls="DefuseTheBomb",
idea="The sum for the next position is the old one plus one new and minus one old number.",
vname="Circular window",
variants=[dict(
name="Add up every window",
idea="Compute each sum on its own.",
approach=r'''
**Direct solution.** For each position, add `|k|` numbers in the right direction.

* Time: **O(n · |k|)** — `|k|` additions per position.
* Space: **O(n)** — the result.
''',
tc="n2", sc="n",
java=r'''
public class DefuseTheBomb {

    public int[] decrypt(int[] code, int k) {
        int n = code.length, step = Integer.signum(k);
        int[] out = new int[n];
        for (int i = 0; i < n; i++)
            for (int j = step; j != k + step && k != 0; j += step) out[i] += code[(i + j + n) % n];
        return out;
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, o = []; A.step(`Add ${Math.abs(k)} numbers for every position.`, A.arr('code', a)); for (let i = 0; i < n; i++) { const w = [...Array(Math.abs(k)).keys()].map(j => (i + (j + 1) * Math.sign(k) + n) % n); o.push(w.reduce((s, j) => s + a[j], 0)); A.step(`Position ${i}: ${w.map(j => a[j]).join(' + ')} = ${o[i]}.`, A.arr('code', a, { hl: { [i]: 'cur', ...Object.fromEntries(w.map(j => [j, 'ok'])) } }), A.arr('result', o)); } A.step('Done.', A.arr('Result', o));
}
A.scenario('Previous two numbers', '[2,4,9,3], k = -2', () => run([2, 4, 9, 3], -2));
''',
)],
spec=r'''
Replace every number of a circular array at the same time: by the sum of the next `k` numbers if `k > 0`, of the previous `-k` numbers if `k < 0`, and by 0 if `k == 0`.

**Example**
```
[5,7,1,4], k = 3  → [12,10,16,13]
[1,2,3,4], k = 0  → [0,0,0,0]
[2,4,9,3], k = -2 → [12,5,6,13]
```

**Constraints**
* `1 <= n <= 100`, `|k| < n`
''',
approach=r'''
**One window for both signs.** For position 0 the window is `1..k` or `n + k..n - 1`. Compute its sum, then move it: add the number after its end, subtract its first one, with indices modulo `n`.

* Time: **O(n)** — constant work per position.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class DefuseTheBomb {

    public int[] decrypt(int[] code, int k) {
        int n = code.length, sum = 0;
        int[] out = new int[n];
        int from = k > 0 ? 1 : n + k, size = Math.abs(k);
        for (int i = 0; i < size; i++) sum += code[(from + i) % n];
        for (int i = 0; i < n; i++) {
            out[i] = sum;
            sum += code[(from + size + i) % n] - code[(from + i) % n];
        }
        return out;
    }
}
''',
test=r'''
class DefuseTheBombTest {

    private final DefuseTheBomb solution = new DefuseTheBomb();

    @Test
    void examples() {
        assertArrayEquals(new int[]{12, 10, 16, 13}, solution.decrypt(new int[]{5, 7, 1, 4}, 3));
        assertArrayEquals(new int[]{0, 0, 0, 0}, solution.decrypt(new int[]{1, 2, 3, 4}, 0));
        assertArrayEquals(new int[]{12, 5, 6, 13}, solution.decrypt(new int[]{2, 4, 9, 3}, -2));
        assertArrayEquals(new int[]{0}, solution.decrypt(new int[]{7}, 0));
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, z = Math.abs(k), f = k > 0 ? 1 : n + k, o = []; let s = 0; for (let i = 0; i < z; i++) s += a[(f + i) % n]; const W = i => Object.fromEntries([...Array(z).keys()].map(j => [(f + i + j) % n, 'ok'])); A.step(`Each number becomes the sum of the ${z} ${k > 0 ? 'next' : 'previous'} ones.`, A.arr('code', a)); A.step(`The window of position 0 has the sum ${s}.`, A.arr('code', a, { hl: { 0: 'cur', ...W(0) } })); for (let i = 0; i < n; i++) { o.push(s); const x = a[(f + z + i) % n], y = a[(f + i) % n]; A.step(`Position ${i}: ${s}.${i < n - 1 ? ` Then add ${x} and subtract ${y}.` : ''}`, A.arr('code', a, { hl: { [i]: 'cur', ...W(i) } }), A.arr('result', o)); s += x - y; } A.step('Done.', A.arr('Result', o));
}
A.scenario('Next three numbers', '[5,7,1,4], k = 3', () => run([5, 7, 1, 4], 3));
A.scenario('Previous two numbers', '[2,4,9,3], k = -2', () => run([2, 4, 9, 3], -2));
'''),

P(num=1653, slug="minimum-deletions-to-make-string-balanced", title="Minimum Deletions to Make String Balanced", diff="Medium", topic="String", cls="MinDeletionsBalanced",
idea="Each a after some b is a conflict: remove that a, or all the b seen so far.",
vname="Delete this a, or all b before it",
variants=[dict(
name="Try every border",
idea="Choose where the a part ends and count the wrong letters on both sides.",
approach=r'''
**Brute force.** For a border `k`, delete each `b` before it and each `a` after it.

* Time: **O(n²)** — `n + 1` borders, one scan each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MinDeletionsBalanced {

    public int minimumDeletions(String s) {
        int best = s.length();
        for (int k = 0; k <= s.length(); k++) {
            int wrong = 0;
            for (int i = 0; i < s.length(); i++) if (s.charAt(i) == (i < k ? 'b' : 'a')) wrong++;
            best = Math.min(best, wrong);
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  let b = s.length; A.step('Try each border between the a part and the b part.', A.chars('s', s)); for (let k = 0; k <= s.length; k++) { const w = [...s].map((c, i) => c === (i < k ? 'b' : 'a')), n = w.filter(Boolean).length; b = Math.min(b, n); A.step(`Border at ${k}: ${n} wrong letter${n === 1 ? '' : 's'}.`, A.chars('s', s, { hl: Object.fromEntries(w.map((x, i) => [i, x ? 'bad' : i < k ? 'ok' : 'sel'])) }), A.vars({ best: b })); } A.step(`${b} deletions.`, A.text('Result', b, 'ok'));
}
A.scenario('Mixed letters', '"aababbab"', () => run('aababbab'));
''',
), dict(
name="Prefix and suffix counts",
idea="Precompute the number of a after each border; count the b before it on the way.",
approach=r'''
**Remember the counts.** The array `after` holds how many `a` stand at or after each index. Walking the border to the right, the cost is `b` before plus `after[k]`.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the suffix counts.
''',
tc="n", sc="n",
java=r'''
public class MinDeletionsBalanced {

    public int minimumDeletions(String s) {
        int n = s.length(), before = 0;
        int[] after = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) after[i] = after[i + 1] + (s.charAt(i) == 'a' ? 1 : 0);
        int best = after[0];
        for (int k = 1; k <= n; k++) {
            if (s.charAt(k - 1) == 'b') before++;
            best = Math.min(best, before + after[k]);
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, f = new Array(n + 1).fill(0); for (let i = n - 1; i >= 0; i--) f[i] = f[i + 1] + (s[i] === 'a' ? 1 : 0); A.step('Count the a from each position to the end.', A.chars('s', s), A.arr('a after the border', f)); let b = f[0], p = 0; A.step(`Border at 0: delete all ${f[0]} a.`, A.chars('s', s), A.arr('a after the border', f, { hl: { 0: 'ok' } }), A.vars({ best: b })); for (let k = 1; k <= n; k++) { if (s[k - 1] === 'b') p++; b = Math.min(b, p + f[k]); A.step(`Border at ${k}: ${p} b before + ${f[k]} a after = ${p + f[k]}.`, A.chars('s', s, { range: [0, k - 1] }), A.arr('a after the border', f, { hl: { [k]: 'cur' } }), A.vars({ best: b })); } A.step(`${b} deletions.`, A.text('Result', b, 'ok'));
}
A.scenario('Mixed letters', '"aababbab"', () => run('aababbab'));
''',
)],
spec=r'''
A string of `a` and `b` is balanced if no `b` stands before an `a`. Return the fewest deletions that make `s` balanced.

**Example**
```
"aababbab" → 2
"bbaaaaabb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`
''',
approach=r'''
**Two numbers.** `deletions` is the best result for the part read so far, `b` the number of `b` in it. A `b` never causes harm at the end. For an `a`, either delete it (`deletions + 1`), or keep it and delete every `b` before it (`b`).

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinDeletionsBalanced {

    public int minimumDeletions(String s) {
        int deletions = 0, b = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'b') b++;
            else deletions = Math.min(deletions + 1, b);
        }
        return deletions;
    }
}
''',
test=r'''
class MinDeletionsBalancedTest {

    private final MinDeletionsBalanced solution = new MinDeletionsBalanced();

    @Test
    void examples() {
        assertEquals(2, solution.minimumDeletions("aababbab"));
        assertEquals(2, solution.minimumDeletions("bbaaaaabb"));
        assertEquals(0, solution.minimumDeletions("aabb"));
        assertEquals(1, solution.minimumDeletions("ba"));
    }
}
''',
trace=r'''
function run(s) {
  let d = 0, b = 0; A.step('For each a, choose the cheaper way out.', A.chars('s', s)); [...s].forEach((c, i) => { if (c === 'b') { b++; A.step(`b: fine at the end. ${b} so far.`, A.chars('s', s, { hl: { [i]: 'sel' } }), A.vars({ b, deletions: d })); } else { const o = d; d = Math.min(d + 1, b); A.step(b ? `a: delete it (${o} + 1), or delete all ${b} b before it. Best: ${d}.` : 'a: no b before it, nothing to do.', A.chars('s', s, { hl: { [i]: 'cur' } }), A.vars({ b, deletions: d })); } }); A.step(`${d} deletions.`, A.text('Result', d, 'ok'));
}
A.scenario('Mixed letters', '"aababbab"', () => run('aababbab'));
A.scenario('Many a after two b', '"bbaaaaabb"', () => run('bbaaaaabb'));
'''),

P(num=2672, slug="number-of-adjacent-elements-with-the-same-color", title="Number of Adjacent Elements With the Same Color", diff="Medium", topic="Array", cls="AdjacentSameColor",
idea="A query changes at most two pairs: subtract the old matches and add the new ones.",
vname="Update only the two neighbours",
variants=[dict(
name="Count again after each query",
idea="Scan the whole array for equal neighbours each time.",
approach=r'''
**Brute force.** Colour the element and compare all neighbouring pairs.

* Time: **O(n · q)** — a scan per query.
* Space: **O(n)** — the colours.
''',
tc="n2", sc="n",
java=r'''
public class AdjacentSameColor {

    public int[] colorTheArray(int n, int[][] queries) {
        int[] color = new int[n], out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            color[queries[q][0]] = queries[q][1];
            for (int i = 1; i < n; i++) if (color[i] != 0 && color[i] == color[i - 1]) out[q]++;
        }
        return out;
    }
}
''',
trace=r'''
function run(n, Q) {
  const c = new Array(n).fill(0), o = []; A.step('All elements are uncoloured (0).', A.arr('colours', c)); Q.forEach(([i, x]) => { c[i] = x; const hl = {}; let s = 0; for (let k = 1; k < n; k++) if (c[k] && c[k] === c[k - 1]) { s++; hl[k] = hl[k - 1] = 'ok'; } o.push(s); A.step(`Colour ${i} with ${x} and compare all neighbours: ${s} equal pair${s === 1 ? '' : 's'}.`, A.arr('colours', c, { hl }), A.arr('answers', o)); }); A.step('All queries are done.', A.arr('Result', o));
}
A.scenario('Four elements', '5 queries', () => run(4, [[0, 2], [1, 2], [3, 1], [1, 1], [2, 1]]));
''',
)],
spec=r'''
`n` elements start uncoloured (0). Each query `[index, color]` colours one element. Return after each query how many neighbouring pairs have the same colour, not counting uncoloured elements.

**Example**
```
n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]] → [0,1,1,0,2]
n = 1, queries = [[0,100000]]                    → [0]
```

**Constraints**
* up to `10^5` elements and queries
''',
approach=r'''
**Keep a running count.** Only the pairs with the left and the right neighbour can change. If the element had a colour, subtract the pairs that matched it; then set the new colour and add the pairs that match now.

* Time: **O(n + q)** — constant work for each of `q` queries.
* Space: **O(n)** — the colours.
''',
tc="n", sc="n",
java=r'''
public class AdjacentSameColor {

    public int[] colorTheArray(int n, int[][] queries) {
        int[] color = new int[n + 2], out = new int[queries.length]; // a 0 on both sides
        int same = 0;
        for (int q = 0; q < queries.length; q++) {
            int i = queries[q][0] + 1;
            same -= matches(color, i);
            color[i] = queries[q][1];
            same += matches(color, i);
            out[q] = same;
        }
        return out;
    }

    private int matches(int[] color, int i) {
        if (color[i] == 0) return 0;
        return (color[i - 1] == color[i] ? 1 : 0) + (color[i + 1] == color[i] ? 1 : 0);
    }
}
''',
test=r'''
class AdjacentSameColorTest {

    private final AdjacentSameColor solution = new AdjacentSameColor();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 1, 1, 0, 2}, solution.colorTheArray(4, new int[][]{{0, 2}, {1, 2}, {3, 1}, {1, 1}, {2, 1}}));
        assertArrayEquals(new int[]{0}, solution.colorTheArray(1, new int[][]{{0, 100000}}));
        assertArrayEquals(new int[]{0, 1, 1}, solution.colorTheArray(2, new int[][]{{0, 3}, {1, 3}, {1, 3}}));
    }
}
''',
trace=r'''
function run(n, Q) {
  const c = new Array(n).fill(0), o = []; let s = 0; const m = i => (c[i] ? (c[i - 1] === c[i]) + (c[i + 1] === c[i]) : 0); A.step('All elements are uncoloured (0).', A.arr('colours', c)); Q.forEach(([i, x]) => { const a = m(i); c[i] = x; const b = m(i); s += b - a; o.push(s); A.step(`Colour ${i} with ${x}: ${a} old pair${a === 1 ? '' : 's'} lost, ${b} new. Now ${s}.`, A.arr('colours', c, { hl: { [i]: 'cur', ...(b && c[i - 1] === x ? { [i - 1]: 'ok' } : {}), ...(b && c[i + 1] === x ? { [i + 1]: 'ok' } : {}) } }), A.arr('answers', o)); }); A.step('All queries are done.', A.arr('Result', o));
}
A.scenario('Four elements', '5 queries', () => run(4, [[0, 2], [1, 2], [3, 1], [1, 1], [2, 1]]));
A.scenario('Same colour again', '4 queries', () => run(3, [[0, 3], [2, 3], [1, 3], [1, 3]]));
'''),

P(num=1171, slug="remove-zero-sum-consecutive-nodes-from-linked-list", title="Remove Zero Sum Consecutive Nodes from Linked List", diff="Medium", topic="Linked List", cls="RemoveZeroSumNodes",
idea="Two equal prefix sums enclose nodes with the sum 0; link the first directly behind the last.",
vname="Last node for each prefix sum", helpers=["ListNode"],
variants=[dict(
name="Search from each node",
idea="From each node, look for the farthest end of a sum of 0 and skip it.",
approach=r'''
**Two loops.** For each node, add up the following values. Whenever the sum becomes 0, link past everything seen so far, then keep looking for a longer one.

* Time: **O(n²)** — a scan for each remaining node.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class RemoveZeroSumNodes {

    public ListNode removeZeroSumSublists(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode before = dummy; before != null; before = before.next) {
            int sum = 0;
            for (ListNode n = before.next; n != null; n = n.next) {
                sum += n.val;
                if (sum == 0) before.next = n.next;
            }
        }
        return dummy.next;
    }
}
''',
trace=r'''
function run(v) {
  let a = ['dummy', ...v]; A.step('From each node, add up what follows.', A.list('list', a)); for (let i = 0; i < a.length; i++) { let s = 0, e = 0; for (let j = i + 1; j < a.length; j++) { s += a[j]; if (!s) e = j; } if (e) { A.step(`After position ${i}: nodes ${i + 1} to ${e} add up to 0.`, A.list('list', a, { hl: { [i]: 'cur', ...Object.fromEntries(a.map((_, q) => [q, q]).filter(([q]) => q > i && q <= e).map(([q]) => [q, 'bad'])) } })); a = [...a.slice(0, i + 1), ...a.slice(e + 1)]; A.step('Link past them.', A.list('list', a, { hl: { [i]: 'ok' } })); } else A.step(`After position ${i}: no sum of 0 starts here.`, A.list('list', a, { hl: { [i]: 'cur' } })); } A.step('These nodes remain.', A.list('Result', a.slice(1)));
}
A.scenario('Zero sum at the head', '[1,2,-3,3,1]', () => run([1, 2, -3, 3, 1]));
''',
)],
spec=r'''
Repeatedly delete consecutive nodes whose sum is 0 until there are none. Return the head of the remaining list; any valid result is accepted.

**Example**
```
[1,2,-3,3,1]  → [3,1]
[1,2,3,-3,4]  → [1,2,4]
[1,2,3,-3,-2] → [1]
```

**Constraints**
* up to `1000` nodes
''',
approach=r'''
**Two passes.** First, store for each prefix sum the *last* node where it occurs; later nodes overwrite earlier ones. Second, walk again from a dummy node: from a node with prefix sum `s`, everything up to the last node with the same `s` sums to 0, so link behind that node.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class RemoveZeroSumNodes {

    public ListNode removeZeroSumSublists(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        MyHashMap<Integer, ListNode> last = new MyHashMap<>();
        int sum = 0;
        for (ListNode n = dummy; n != null; n = n.next) last.put(sum += n.val, n);
        sum = 0;
        for (ListNode n = dummy; n != null; n = n.next) n.next = last.get(sum += n.val).next;
        return dummy.next;
    }
}
''',
test=r'''
class RemoveZeroSumNodesTest {

    private final RemoveZeroSumNodes solution = new RemoveZeroSumNodes();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 1}, ListNode.toArray(solution.removeZeroSumSublists(ListNode.of(1, 2, -3, 3, 1))));
        assertArrayEquals(new int[]{1, 2, 4}, ListNode.toArray(solution.removeZeroSumSublists(ListNode.of(1, 2, 3, -3, 4))));
        assertArrayEquals(new int[]{1}, ListNode.toArray(solution.removeZeroSumSublists(ListNode.of(1, 2, 3, -3, -2))));
        assertNull(solution.removeZeroSumSublists(ListNode.of(1, -1)));
    }
}
''',
trace=r'''
function run(v) {
  const a = [0, ...v], P = []; let s = 0; const M = new Map(); a.forEach((x, i) => { s += x; P.push(s); M.set(s, i); }); A.step('Put a dummy node with 0 in front.', A.list('list', a)); A.step('Compute all prefix sums.', A.list('list', a), A.arr('prefix sums', P)); A.step('Remember the last position of each sum.', A.arr('prefix sums', P), A.hashTable('last position', M)); const k = []; for (let i = 0; i < a.length;) { k.push(i); const j = M.get(P[i]); A.step(j > i ? `Sum ${P[i]} occurs last at ${j}: nodes ${i + 1} to ${j} add up to 0. Skip them.` : `Sum ${P[i]} does not occur later: go on.`, A.list('list', a, { hl: { ...Object.fromEntries(a.map((_, q) => [q, q > i && q <= j ? 'bad' : k.includes(q) ? 'ok' : ''])), [i]: 'cur' } }), A.arr('prefix sums', P, { hl: { [i]: 'cur', ...(j > i ? { [j]: 'ok' } : {}) } })); i = j + 1; } A.step('These nodes remain.', A.list('Result', k.slice(1).map(i => a[i])));
}
A.scenario('Zero sum at the head', '[1,2,-3,3,1]', () => run([1, 2, -3, 3, 1]));
A.scenario('Nested zero sums', '[1,2,3,-3,-2]', () => run([1, 2, 3, -3, -2]));
'''),

P(num=2472, slug="maximum-number-of-non-overlapping-palindrome-substrings", title="Maximum Number of Non-overlapping Palindrome Substrings", diff="Hard", topic="Two Pointers", cls="NonOverlappingPalindromes",
idea="Only lengths k and k + 1 matter; whenever one ends here behind the last choice, take it.",
vname="Take the palindrome that ends first",
variants=[dict(
name="DP over prefixes with a palindrome table",
idea="Compute all palindromes, then the best number for every prefix.",
approach=r'''
**Table and prefix DP.** `pal[i][j]` is true if the outer letters match and the inside is a palindrome. `best[j]` is the best for the first `j` letters: `best[j - 1]`, or `best[i] + 1` for a palindrome `i..j - 1` that is long enough.

* Time: **O(n²)** — all substrings.
* Space: **O(n²)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class NonOverlappingPalindromes {

    public int maxPalindromes(String s, int k) {
        int n = s.length();
        boolean[][] pal = new boolean[n][n];
        int[] best = new int[n + 1];
        for (int j = 0; j < n; j++) {
            best[j + 1] = best[j];
            for (int i = j; i >= 0; i--) {
                pal[i][j] = s.charAt(i) == s.charAt(j) && (j - i < 2 || pal[i + 1][j - 1]);
                if (pal[i][j] && j - i + 1 >= k) best[j + 1] = Math.max(best[j + 1], best[i] + 1);
            }
        }
        return best[n];
    }
}
''',
trace=r'''
function run(s, k) {
  const n = s.length, b = [0], P = x => x === [...x].reverse().join(''); A.step('best[j] is the largest number for the first j letters.', A.chars('s', s), A.arr('best', b)); for (let j = 1; j <= n; j++) { let v = b[j - 1], g = -1; for (let i = j - k; i >= 0; i--) if (P(s.slice(i, j)) && b[i] + 1 > v) { v = b[i] + 1; g = i; } b.push(v); A.step(g < 0 ? `First ${j}: no palindrome ending here improves it. Still ${v}.` : `First ${j}: "${s.slice(g, j)}" gives best[${g}] + 1 = ${v}.`, A.chars('s', s, { hl: g < 0 ? { [j - 1]: 'cur' } : Object.fromEntries([...Array(j - g).keys()].map(i => [g + i, 'ok'])) }), A.arr('best', b, { hl: { [j]: 'cur', ...(g >= 0 ? { [g]: 'ok' } : {}) } })); } A.step(`${b[n]} palindromes.`, A.text('Result', b[n], 'ok'));
}
A.scenario('Two palindromes', '"abaccdbbd", k = 3', () => run('abaccdbbd', 3));
''',
)],
spec=r'''
Choose substrings of `s` that do not overlap, are palindromes, and have at least `k` letters. Return the largest possible number of them.

**Example**
```
"abaccdbbd", k = 3 → 2   ("aba", "dbbd")
"adbcda", k = 2    → 0
```

**Constraints**
* `1 <= k <= s.length <= 2000`
''',
approach=r'''
**Short ones are enough.** Removing both outer letters of a palindrome leaves a palindrome, so each long one contains one of length `k` or `k + 1`. As with intervals, always take the one that ends earliest: for each end, test these two lengths, starting behind the last chosen one.

* Time: **O(n · k)** — two checks of up to `k` letters per position.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class NonOverlappingPalindromes {

    public int maxPalindromes(String s, int k) {
        int count = 0, free = 0;
        for (int end = k; end <= s.length(); end++) {
            if (!palindrome(s, end - k, end - 1, free) && !palindrome(s, end - k - 1, end - 1, free)) continue;
            count++;
            free = end;
        }
        return count;
    }

    private boolean palindrome(String s, int i, int j, int free) {
        if (i < free) return false;
        while (i < j && s.charAt(i) == s.charAt(j)) {
            i++;
            j--;
        }
        return i >= j;
    }
}
''',
test=r'''
class NonOverlappingPalindromesTest {

    private final NonOverlappingPalindromes solution = new NonOverlappingPalindromes();

    @Test
    void examples() {
        assertEquals(2, solution.maxPalindromes("abaccdbbd", 3));
        assertEquals(0, solution.maxPalindromes("adbcda", 2));
        assertEquals(3, solution.maxPalindromes("abc", 1));
        assertEquals(2, solution.maxPalindromes("aaaaa", 2));
    }
}
''',
trace=r'''
function run(s, k) {
  let c = 0, f = 0; const T = {}, P = x => x === [...x].reverse().join(''); A.step(`Look for palindromes of length ${k} or ${k + 1} ending at each position.`, A.chars('s', s)); for (let e = k; e <= s.length; e++) { const L = [k, k + 1].filter(z => e - z >= f), g = L.find(z => P(s.slice(e - z, e))); if (g) { for (let i = e - g; i < e; i++) T[i] = 'ok'; c++; f = e; A.step(`"${s.slice(e - g, e)}" is a palindrome: take it. The next one starts at ${f} or later.`, A.chars('s', s, { hl: T }), A.vars({ count: c })); } else A.step(L.length ? `Ending at ${e - 1}: ${L.map(z => `"${s.slice(e - z, e)}"`).join(' and ')} ${L.length > 1 ? 'are' : 'is'} no palindrome${L.length > 1 ? 's' : ''}.` : `Ending at ${e - 1}: it would overlap the last choice.`, A.chars('s', s, { hl: { ...T, [e - 1]: 'cur' } }), A.vars({ count: c })); } A.step(`${c} palindromes.`, A.text('Result', c, 'ok'));
}
A.scenario('Two palindromes', '"abaccdbbd", k = 3', () => run('abaccdbbd', 3));
A.scenario('Equal letters', '"aaaaa", k = 2', () => run('aaaaa', 2));
'''),

P(num=754, slug="reach-a-number", title="Reach a Number", diff="Medium", topic="Math", cls="ReachNumber",
idea="Go right until the target is reached or passed by an even distance; then flipping one move fixes it.",
vname="Parity of the overshoot",
variants=[dict(
name="Add moves one by one",
idea="Increase the sum until it is large enough and has the right parity.",
approach=r'''
**Simple loop.** Same condition, without the formula. The number of moves grows only with the square root of the target.

* Time: **O(√t)** — `t` is the absolute target.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ReachNumber {

    public int reachNumber(int target) {
        int t = Math.abs(target), sum = 0, k = 0;
        while (sum < t || (sum - t) % 2 != 0) sum += ++k;
        return k;
    }
}
''',
trace=r'''
function run(t) {
  let s = 0, k = 0; const g = Math.abs(t); A.step(`Add moves until the sum is at least ${g} and the difference is even.`, A.vars({ sum: 0 })); while (s < g || (s - g) % 2) { s += ++k; A.step(`Move ${k}: sum ${s}. ${s < g ? 'Too small.' : (s - g) % 2 ? `${s - g} too far, odd.` : `${s - g} too far, even: done.`}`, A.arr('moves', [...Array(k).keys()].map(i => i + 1), { noIdx: true, hl: { [k - 1]: 'cur' } }), A.vars({ sum: s })); } A.step(`${k} moves.`, A.text('Result', k, 'ok'));
}
A.scenario('Two extra moves', 'target = 5', () => run(5));
''',
)],
spec=r'''
You start at 0. Move number `i` goes `i` steps to the left or to the right. Return the fewest moves to land exactly on `target`.

**Example**
```
2 → 3   (1 − 2 + 3)
3 → 2   (1 + 2)
```

**Constraints**
* `-10^9 <= target <= 10^9`, `target != 0`
''',
approach=r'''
**Flipping changes the sum by an even number.** By symmetry use `|target|`. Turning move `i` around lowers the sum by `2i`. So `k` moves work exactly if `1 + … + k >= target` and the difference is even. A formula gives the smallest `k` that is large enough; at most two more moves repair the parity.

* Time: **O(1)** — a square root and at most two steps.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ReachNumber {

    public int reachNumber(int target) {
        long t = Math.abs(target);
        long k = (long) Math.ceil((Math.sqrt(8.0 * t + 1) - 1) / 2);
        while ((k * (k + 1) / 2 - t) % 2 != 0) k++;
        return (int) k;
    }
}
''',
test=r'''
class ReachNumberTest {

    private final ReachNumber solution = new ReachNumber();

    @Test
    void examples() {
        assertEquals(3, solution.reachNumber(2));
        assertEquals(2, solution.reachNumber(3));
        assertEquals(1, solution.reachNumber(-1));
        assertEquals(5, solution.reachNumber(5));
        assertEquals(44723, solution.reachNumber(1000000000));
    }
}
''',
trace=r'''
function run(t) {
  const g = Math.abs(t); A.step(`Target ${t}: by symmetry, use ${g}.`, A.vars({ target: g })); let k = Math.ceil((Math.sqrt(8 * g + 1) - 1) / 2), s = k * (k + 1) / 2; A.step(`The first sum that is large enough: 1 + … + ${k} = ${s}.`, A.arr('moves', [...Array(k).keys()].map(i => i + 1), { noIdx: true }), A.vars({ sum: s, over: s - g })); while ((s - g) % 2) { A.step(`${s - g} too far is odd: one more move.`, A.vars({ moves: k, sum: s, over: s - g })); k++; s += k; A.step(`Now ${k} moves with the sum ${s}.`, A.arr('moves', [...Array(k).keys()].map(i => i + 1), { noIdx: true }), A.vars({ sum: s, over: s - g })); } let h = (s - g) / 2; const m = [...Array(k).keys()].map(i => i + 1), hl = {}; for (let i = k; i > 0; i--) if (i <= h) { h -= i; m[i - 1] = -i; hl[i - 1] = 'ok'; } A.step(s === g ? 'Exactly on the target: nothing to flip.' : `${s - g} too far is even: flip moves that add up to ${(s - g) / 2}.`, A.arr('moves', m, { noIdx: true, hl })); A.step(`${k} moves.`, A.text('Result', k, 'ok'));
}
A.scenario('Flip one move', 'target = 2', () => run(2));
A.scenario('Two extra moves', 'target = 5', () => run(5));
A.scenario('Exact sum', 'target = -10', () => run(-10));
'''),

P(num=2571, slug="minimum-operations-to-reduce-an-integer-to-0", title="Minimum Operations to Reduce an Integer to 0", diff="Medium", topic="Bit Manipulation", cls="ReduceIntegerToZero",
idea="Runs of 1s are cheaper to round up; the number of steps equals the bits in which n and 3n differ.",
vname="Bits of n xor 3n",
variants=[dict(
name="Try both operations",
idea="Remove trailing zeros; for an odd number, try adding and subtracting 1.",
approach=r'''
**Recursion.** Halving costs nothing, because the powers can be shifted too. An odd number needs an operation with 1, in one of the two directions. Both results are even and roughly half as large.

* Time: **O(n)** — two branches on each of up to log n levels.
* Space: **O(log n)** — recursion depth.
''',
tc="n", sc="logn",
java=r'''
public class ReduceIntegerToZero {

    public int minOperations(int n) {
        while (n % 2 == 0) n /= 2;
        if (n == 1) return 1;
        return 1 + Math.min(minOperations(n + 1), minOperations(n - 1));
    }
}
''',
trace=r'''
function run(n) {
  A.step('Halve while even; then try +1 and −1.', A.vars({ n })); let k = 0; const f = (x, d) => { const o = x; while (x % 2 === 0) x /= 2; if (x === 1) { if (k++ < 40) A.step(`${o === x ? '' : `${o} is halved to 1: `}one last operation.`, A.vars({ depth: d, x: o, operations: 1 })); return 1; } if (k++ < 40) A.step(`${o === x ? x : `${o} is halved to ${x}`}: try ${x + 1} and ${x - 1}.`, A.vars({ depth: d, x })); const p = f(x + 1, d + 1), q = f(x - 1, d + 1); if (k++ < 40) A.step(`${x}: 1 + min(${p}, ${q}) = ${1 + Math.min(p, q)}.`, A.vars({ depth: d, x, operations: 1 + Math.min(p, q) })); return 1 + Math.min(p, q); }; const r = f(n, 0); A.step(`${r} operations.`, A.text('Result', r, 'ok'));
}
A.scenario('Small number', 'n = 13', () => run(13));
''',
), dict(
name="Greedy on the last two bits",
idea="A single 1 is subtracted; at the end of a run of 1s, adding is better.",
approach=r'''
**Look at the last two bits.** Drop trailing zeros. If the number ends in `11`, adding 1 clears the whole run with one operation; if it ends in `01`, subtract 1. For 3 both ways cost the same.

* Time: **O(log n)** — each bit once.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class ReduceIntegerToZero {

    public int minOperations(int n) {
        int operations = 0;
        while (n > 0) {
            if (n % 2 == 0) {
                n /= 2;
                continue;
            }
            n += n % 4 == 3 ? 1 : -1;
            operations++;
        }
        return operations;
    }
}
''',
trace=r'''
function run(n) {
  let c = 0; A.step(`${n} in binary.`, A.chars('n', n.toString(2))); while (n) { const b = n.toString(2), L = b.length; if (n % 2 === 0) { n /= 2; A.step(`The last bit is 0: drop it.`, A.chars('n', n.toString(2)), A.vars({ n, operations: c })); continue; } const up = n % 4 === 3; c++; const o = n; n += up ? 1 : -1; A.step(up ? `Ends in 11: add 1, ${o} → ${n}.` : `Ends in a single 1: subtract 1, ${o} → ${n}.`, A.chars('before', b, { hl: up ? { [L - 1]: 'cur', [L - 2]: 'cur' } : { [L - 1]: 'cur' } }), A.chars('after', n.toString(2)), A.vars({ operations: c })); } A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('A run of ones', 'n = 39', () => run(39));
A.scenario('Ones near the top', 'n = 54', () => run(54));
''',
)],
spec=r'''
In one operation, add or subtract a power of 2. Return the fewest operations that turn `n` into 0.

**Example**
```
39 → 3   (39 + 1 = 40, − 8 = 32, − 32 = 0)
54 → 3
```

**Constraints**
* `1 <= n <= 10^5`
''',
approach=r'''
**Non-adjacent form.** The fewest powers of 2 with signs are given by a form in which no two neighbouring digits are nonzero. Its nonzero digits stand exactly where `n` and `3n` differ (shifted by one place). So count the 1 bits of `n ^ 3n`.

* Time: **O(1)** — a few machine operations.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class ReduceIntegerToZero {

    public int minOperations(int n) {
        return Integer.bitCount(n ^ 3 * n);
    }
}
''',
test=r'''
class ReduceIntegerToZeroTest {

    private final ReduceIntegerToZero solution = new ReduceIntegerToZero();

    @Test
    void examples() {
        assertEquals(3, solution.minOperations(39));
        assertEquals(3, solution.minOperations(54));
        assertEquals(1, solution.minOperations(64));
        assertEquals(2, solution.minOperations(7));
    }
}
''',
trace=r'''
function run(n) {
  const W = (3 * n).toString(2).length, b = x => x.toString(2).padStart(W, '0'); A.step(`n = ${n}, 3n = ${3 * n}.`, A.chars('n', b(n)), A.chars('3n', b(3 * n))); const x = n ^ (3 * n), s = b(x), hl = Object.fromEntries([...s].map((c, i) => [i, c === '1' ? 'ok' : ''])); A.step('Mark the places where both differ.', A.chars('n', b(n), { hl }), A.chars('3n', b(3 * n), { hl }), A.chars('xor', s, { hl })); const t = [...s].map((c, i) => (c === '1' ? (b(3 * n)[i] === '1' ? '+' : '−') + 2 ** (W - 2 - i) : null)).filter(Boolean); A.step('Halve each place value; a 1 in 3n means plus, a 1 in n means minus.', A.arr('signed powers', t, { noIdx: true })); A.step(`Together they are ${n}: ${t.join(' ').replace(/^\+/, '')}.`, A.vars({ n, powers: t.length })); A.step(`${t.length} operations.`, A.text('Result', t.length, 'ok'));
}
A.scenario('A run of ones', 'n = 39', () => run(39));
A.scenario('Ones near the top', 'n = 54', () => run(54));
'''),

P(num=3105, slug="longest-strictly-increasing-or-strictly-decreasing-subarray", title="Longest Strictly Increasing or Strictly Decreasing Subarray", diff="Easy", topic="Array", cls="LongestMonotonicSubarray",
idea="Keep the length of the rising and of the falling run that end here.",
vname="Two run lengths",
variants=[dict(
name="Extend from every start",
idea="For each start, run as far as possible in both directions of change.",
approach=r'''
**Brute force.** From each index, count how long the values keep rising, and how long they keep falling.

* Time: **O(n²)** — a run per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LongestMonotonicSubarray {

    public int longestMonotonicSubarray(int[] nums) {
        int best = 1;
        for (int i = 0; i < nums.length; i++) {
            int up = i + 1, down = i + 1;
            while (up < nums.length && nums[up] > nums[up - 1]) up++;
            while (down < nums.length && nums[down] < nums[down - 1]) down++;
            best = Math.max(best, Math.max(up, down) - i);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 1; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, i) => { let u = i + 1, d = i + 1; while (a[u] > a[u - 1]) u++; while (a[d] < a[d - 1]) d++; const e = Math.max(u, d); b = Math.max(b, e - i); A.step(`From ${i}: ${e - i === 1 ? 'length 1' : `${u > d ? 'rising' : 'falling'} for ${e - i} elements`}.`, A.arr('nums', a, { range: [i, e - 1] }), A.vars({ best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Rise in the middle', '[5,1,2,3,9,4]', () => run([5, 1, 2, 3, 9, 4]));
''',
)],
spec=r'''
Return the length of the longest contiguous subarray that is strictly increasing or strictly decreasing.

**Example**
```
[1,4,3,3,2] → 2
[3,3,3,3]   → 1
[3,2,1]     → 3
```

**Constraints**
* `1 <= nums.length <= 50`
''',
approach=r'''
**Compare with the previous number.** If it is larger, the rising run grows and the falling one restarts at 1; if smaller, the other way round; if equal, both restart.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongestMonotonicSubarray {

    public int longestMonotonicSubarray(int[] nums) {
        int up = 1, down = 1, best = 1;
        for (int i = 1; i < nums.length; i++) {
            up = nums[i] > nums[i - 1] ? up + 1 : 1;
            down = nums[i] < nums[i - 1] ? down + 1 : 1;
            best = Math.max(best, Math.max(up, down));
        }
        return best;
    }
}
''',
test=r'''
class LongestMonotonicSubarrayTest {

    private final LongestMonotonicSubarray solution = new LongestMonotonicSubarray();

    @Test
    void examples() {
        assertEquals(2, solution.longestMonotonicSubarray(new int[]{1, 4, 3, 3, 2}));
        assertEquals(1, solution.longestMonotonicSubarray(new int[]{3, 3, 3, 3}));
        assertEquals(3, solution.longestMonotonicSubarray(new int[]{3, 2, 1}));
        assertEquals(4, solution.longestMonotonicSubarray(new int[]{5, 1, 2, 3, 9, 4}));
    }
}
''',
trace=r'''
function run(a) {
  let u = 1, d = 1, b = 1; A.step('Both runs start with length 1.', A.arr('nums', a, { hl: { 0: 'cur' } }), A.vars({ rising: 1, falling: 1, best: 1 })); for (let i = 1; i < a.length; i++) { const c = a[i] - a[i - 1]; u = c > 0 ? u + 1 : 1; d = c < 0 ? d + 1 : 1; const l = Math.max(u, d); b = Math.max(b, l); A.step(`${a[i]} is ${c > 0 ? 'larger than' : c < 0 ? 'smaller than' : 'equal to'} ${a[i - 1]}: ${c > 0 ? `rising run of ${u}` : c < 0 ? `falling run of ${d}` : 'both runs restart'}.`, A.arr('nums', a, { range: [i - l + 1, i], hl: { [i]: 'cur' } }), A.vars({ rising: u, falling: d, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Rise in the middle', '[5,1,2,3,9,4]', () => run([5, 1, 2, 3, 9, 4]));
A.scenario('Equal neighbours', '[1,4,3,3,2]', () => run([1, 4, 3, 3, 2]));
'''),
]
