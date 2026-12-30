PROBLEMS = [
P(num=1328, slug="break-a-palindrome", title="Break a Palindrome", diff="Medium", topic="Greedy", cls="BreakPalindrome",
idea="Turn the first letter of the left half that is not an a into an a; if there is none, make the last letter a b.",
vname="First letter that is not a",
variants=[dict(
name="Try every replacement",
idea="Test all positions with all letters and keep the smallest result that is no palindrome.",
approach=r'''
**Brute force.** Only the letters `a` and `b` can lead to the smallest result, so two letters per position are enough.

* Time: **O(n²)** — 2n candidates, each compared in O(n).
* Space: **O(n)** — a candidate.
''',
tc="n2", sc="n",
java=r'''
public class BreakPalindrome {

    public String breakPalindrome(String palindrome) {
        String best = "";
        for (int i = 0; i < palindrome.length(); i++) {
            for (char c = 'a'; c <= 'b'; c++) {
                StringBuilder b = new StringBuilder(palindrome);
                b.setCharAt(i, c);
                String s = b.toString();
                if (s.equals(b.reverse().toString())) continue;
                if (best.isEmpty() || s.compareTo(best) < 0) best = s;
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  let b = ''; A.step("Try 'a' and 'b' at every position.", A.chars('palindrome', s)); for (let i = 0; i < s.length; i++) for (const c of 'ab') { const r = s.slice(0, i) + c + s.slice(i + 1), p = r === [...r].reverse().join(''), w = !p && (!b || r < b); if (w) b = r; A.step(`"${r}": ${p ? 'still a palindrome' : w ? 'smallest so far' : 'not smaller'}.`, A.chars('new', r, { hl: { [i]: p ? 'bad' : w ? 'ok' : 'cur' } }), A.vars({ best: b || '–' })); } A.step(`Result: "${b}".`, A.text('Result', b, 'ok'));
}
A.scenario('Short word', '"aba"', () => run('aba'));
''',
)],
spec=r'''
Replace exactly one character of a palindrome so that it is no palindrome any more and is as small as possible (alphabetically). Return it, or `""` if that is impossible.

**Example**
```
"abccba" → "aaccba"
"a"      → ""
```

**Constraints**
* `1 <= palindrome.length <= 1000`
''',
approach=r'''
**Improve as far left as possible.** The first letter that is not `a` should become `a`; because it is in the left half, its mirror image differs now. The middle letter cannot help, since changing it keeps the palindrome. If the left half is all `a`, the smallest harm is to change the last letter to `b`.

* Time: **O(n)** — half a pass.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class BreakPalindrome {

    public String breakPalindrome(String palindrome) {
        char[] c = palindrome.toCharArray();
        if (c.length == 1) return "";
        for (int i = 0; i < c.length / 2; i++) {
            if (c[i] == 'a') continue;
            c[i] = 'a';
            return new String(c);
        }
        c[c.length - 1] = 'b';
        return new String(c);
    }
}
''',
test=r'''
class BreakPalindromeTest {

    private final BreakPalindrome solution = new BreakPalindrome();

    @Test
    void examples() {
        assertEquals("aaccba", solution.breakPalindrome("abccba"));
        assertEquals("", solution.breakPalindrome("a"));
        assertEquals("ab", solution.breakPalindrome("aa"));
        assertEquals("abb", solution.breakPalindrome("aba"));
    }
}
''',
trace=r'''
function run(s) {
  const h = s.length >> 1; A.step(`Look at the left half, ${h} letters.`, A.chars('palindrome', s, { range: [0, h - 1] })); for (let i = 0; i < h; i++) { if (s[i] === 'a') { A.step(`Position ${i} is 'a' already: it cannot get smaller.`, A.chars('palindrome', s, { hl: { [i]: 'sel' } })); continue; } A.step(`'${s[i]}' at ${i} can become 'a'. Its partner at ${s.length - 1 - i} stays '${s[i]}'.`, A.chars('palindrome', s, { hl: { [i]: 'cur', [s.length - 1 - i]: 'alt' } })); const r = s.slice(0, i) + 'a' + s.slice(i + 1); A.step('The result is smaller and no palindrome.', A.chars('new', r, { hl: { [i]: 'ok' } })); A.step(`Result: "${r}".`, A.text('Result', r, 'ok')); return; } const r = s.slice(0, -1) + 'b'; A.step("The left half is all 'a': change the last letter to 'b'.", A.chars('new', r, { hl: { [s.length - 1]: 'ok' } })); A.step(`Result: "${r}".`, A.text('Result', r, 'ok'));
}
A.scenario('Change a letter to a', '"abccba"', () => run('abccba'));
A.scenario('Only the middle differs', '"aabaa"', () => run('aabaa'));
'''),

P(num=1669, slug="merge-in-between-linked-lists", title="Merge In Between Linked Lists", diff="Medium", topic="Linked List", cls="MergeInBetween",
idea="Find the node before position a and the node after position b, and hang the second list between them.",
vname="Relink two borders", helpers=["ListNode"],
variants=[dict(
name="Rebuild from arrays",
idea="Copy both lists into one array and build a new list.",
approach=r'''
**Collect the values.** Take the first `a` values of `list1`, all of `list2`, then the rest of `list1`. This needs extra memory and creates new nodes.

* Time: **O(n + m)** — every value once.
* Space: **O(n + m)** — the collected values.
''',
tc="n", sc="n",
java=r'''
public class MergeInBetween {

    public ListNode mergeInBetween(ListNode list1, int a, int b, ListNode list2) {
        List<Integer> values = new ArrayList<>();
        int i = 0;
        for (ListNode n = list1; n != null; n = n.next, i++) {
            if (i == a) for (ListNode m = list2; m != null; m = m.next) values.add(m.val);
            if (i < a || i > b) values.add(n.val);
        }
        ListNode head = null;
        for (int k = values.size() - 1; k >= 0; k--) {
            ListNode n = new ListNode(values.get(k));
            n.next = head;
            head = n;
        }
        return head;
    }
}
''',
trace=r'''
function run(l, a, b, m) {
  const v = []; A.step('Collect the values in their new order.', A.list('list1', l), A.list('list2', m)); l.forEach((x, i) => { let s; if (i === a) { v.push(...m); s = `Position ${i}: first insert all of list2, then skip ${x}.`; } else if (i > a && i <= b) s = `Position ${i} is removed.`; else { v.push(x); s = `Keep ${x}.`; } A.step(s, A.list('list1', l, { hl: { [i]: i >= a && i <= b ? 'bad' : 'ok' } }), A.arr('values', v)); }); A.step('Build a new list from the values.', A.list('Result', v));
}
A.scenario('Replace two nodes', 'a = 3, b = 4', () => run([10, 1, 13, 6, 9, 5], 3, 4, [70, 71, 72]));
''',
)],
spec=r'''
Remove the nodes from position `a` to `b` (0-based) of `list1` and put `list2` in their place.

**Example**
```
[10,1,13,6,9,5], a = 3, b = 4, [1000000,1000001,1000002] → [10,1,13,1000000,1000001,1000002,5]
```

**Constraints**
* `1 <= a <= b < list1.length - 1`
''',
approach=r'''
**Two links change.** Walk to node `a - 1`, then on to node `b + 1`. Link the first to the head of `list2` and the tail of `list2` to the second.

* Time: **O(n + m)** — walking to `b` and to the end of `list2`.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MergeInBetween {

    public ListNode mergeInBetween(ListNode list1, int a, int b, ListNode list2) {
        ListNode before = list1;
        for (int i = 1; i < a; i++) before = before.next;
        ListNode after = before;
        for (int i = a - 1; i <= b; i++) after = after.next;
        before.next = list2;
        ListNode tail = list2;
        while (tail.next != null) tail = tail.next;
        tail.next = after;
        return list1;
    }
}
''',
test=r'''
class MergeInBetweenTest {

    private final MergeInBetween solution = new MergeInBetween();

    @Test
    void examples() {
        assertArrayEquals(new int[]{10, 1, 13, 1000000, 1000001, 1000002, 5}, ListNode.toArray(solution.mergeInBetween(ListNode.of(10, 1, 13, 6, 9, 5), 3, 4, ListNode.of(1000000, 1000001, 1000002))));
        assertArrayEquals(new int[]{0, 1, 70, 71, 72, 6}, ListNode.toArray(solution.mergeInBetween(ListNode.of(0, 1, 2, 3, 4, 5, 6), 2, 5, ListNode.of(70, 71, 72))));
        assertArrayEquals(new int[]{1, 9, 3}, ListNode.toArray(solution.mergeInBetween(ListNode.of(1, 2, 3), 1, 1, ListNode.of(9))));
    }
}
''',
trace=r'''
function run(l, a, b, m) {
  A.step(`Replace positions ${a} to ${b}.`, A.list('list1', l), A.list('list2', m)); A.step(`The last node to keep is at ${a - 1}: ${l[a - 1]}.`, A.list('list1', l, { hl: { [a - 1]: 'ok' } })); A.step(`Walk on to position ${b + 1}: ${l[b + 1]}.`, A.list('list1', l, { hl: { [a - 1]: 'ok', ...Object.fromEntries(l.map((_, i) => [i, i]).filter(([i]) => i >= a && i <= b).map(([i]) => [i, 'bad'])), [b + 1]: 'ok' } })); A.step(`Link ${l[a - 1]} to ${m[0]}, the head of list2.`, A.list('new list', [...l.slice(0, a), ...m], { hl: { [a - 1]: 'ok', [a]: 'ok' } })); const r = [...l.slice(0, a), ...m, ...l.slice(b + 1)]; A.step(`Link ${m.at(-1)}, its tail, to ${l[b + 1]}.`, A.list('new list', r, { hl: { [a + m.length - 1]: 'ok', [a + m.length]: 'ok' } })); A.step('Done.', A.list('Result', r));
}
A.scenario('Replace two nodes', 'a = 3, b = 4', () => run([10, 1, 13, 6, 9, 5], 3, 4, [70, 71, 72]));
A.scenario('Replace four nodes', 'a = 1, b = 4', () => run([0, 1, 2, 3, 4, 5], 1, 4, [8, 9]));
'''),

P(num=2817, slug="minimum-absolute-difference-between-elements-with-constraint", title="Minimum Absolute Difference Between Elements With Constraint", diff="Medium", topic="Binary Search Tree", cls="MinDifferenceWithDistance",
idea="Only add an element to the set once it is x positions back, then look up its nearest values.",
vname="Sorted set that lags behind",
variants=[dict(
name="All pairs",
idea="Compare every two elements that are far enough apart.",
approach=r'''
**Brute force.** For each `i`, try every `j >= i + x`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MinDifferenceWithDistance {

    public int minAbsoluteDifference(List<Integer> nums, int x) {
        int best = Integer.MAX_VALUE;
        int[] a = nums.stream().mapToInt(Integer::intValue).toArray();
        for (int i = 0; i < a.length; i++)
            for (int j = i + x; j < a.length; j++) best = Math.min(best, Math.abs(a[i] - a[j]));
        return best;
    }
}
''',
trace=r'''
function run(a, x) {
  let b = Infinity; A.step(`Compare all pairs with distance ${x} or more.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + x; j < a.length; j++) { const d = Math.abs(a[i] - a[j]), w = d < b; if (w) b = d; A.step(`|${a[i]} − ${a[j]}| = ${d}${w ? ', new best' : ''}.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'cur', [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Distance two', '[4,9,2,15,8], x = 2', () => run([4, 9, 2, 15, 8], 2));
''',
)],
spec=r'''
Return the smallest absolute difference between two elements of `nums` whose indices are at least `x` apart.

**Example**
```
[4,3,2,4], x = 2     → 0
[5,3,2,10,15], x = 1 → 1
[1,2,3,4], x = 3     → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= x < nums.length`
''',
approach=r'''
**Delayed insertion.** When index `i` is handled, the `TreeSet` holds exactly the values at indices up to `i - x`: all allowed partners on the left. The closest one is either the largest value `<= nums[i]` or the smallest `>= nums[i]`.

* Time: **O(n log n)** — one insertion and two lookups per element.
* Space: **O(n)** — the set.
''',
tc="nlogn", sc="n",
java=r'''
public class MinDifferenceWithDistance {

    public int minAbsoluteDifference(List<Integer> nums, int x) {
        TreeSet<Integer> allowed = new TreeSet<>();
        int best = Integer.MAX_VALUE;
        for (int i = x; i < nums.size(); i++) {
            allowed.add(nums.get(i - x));
            int v = nums.get(i);
            Integer below = allowed.floor(v), above = allowed.ceiling(v);
            if (below != null) best = Math.min(best, v - below);
            if (above != null) best = Math.min(best, above - v);
        }
        return best;
    }
}
''',
test=r'''
class MinDifferenceWithDistanceTest {

    private final MinDifferenceWithDistance solution = new MinDifferenceWithDistance();

    @Test
    void examples() {
        assertEquals(0, solution.minAbsoluteDifference(List.of(4, 3, 2, 4), 2));
        assertEquals(1, solution.minAbsoluteDifference(List.of(5, 3, 2, 10, 15), 1));
        assertEquals(3, solution.minAbsoluteDifference(List.of(1, 2, 3, 4), 3));
        assertEquals(0, solution.minAbsoluteDifference(List.of(7), 0));
    }
}
''',
trace=r'''
function run(a, x) {
  const s = []; let b = Infinity; A.step(`Partners must be at least ${x} positions away.`, A.arr('nums', a)); for (let i = x; i < a.length; i++) { s.push(a[i - x]); s.sort((p, q) => p - q); const f = s.filter(v => v <= a[i]).at(-1), c = s.find(v => v >= a[i]), d = Math.min(f === undefined ? Infinity : a[i] - f, c === undefined ? Infinity : c - a[i]); b = Math.min(b, d); A.step(`Add ${a[i - x]} to the set. Nearest to ${a[i]}: ${[f, c].filter((v, k, z) => v !== undefined && z.indexOf(v) === k).join(' and ')}, difference ${d}.`, A.arr('nums', a, { hl: { [i - x]: 'sel', [i]: 'cur' } }), A.arr('sorted set', s, { noIdx: true, hl: Object.fromEntries(s.map((v, k) => [k, v === f || v === c ? 'ok' : ''])) }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Distance two', '[4,9,2,15,8,3], x = 2', () => run([4, 9, 2, 15, 8, 3], 2));
A.scenario('Neighbours allowed', '[5,3,2,10,15], x = 1', () => run([5, 3, 2, 10, 15], 1));
'''),

P(num=1297, slug="maximum-number-of-occurrences-of-a-substring", title="Maximum Number of Occurrences of a Substring", diff="Medium", topic="Sliding Window", cls="MaxSubstringOccurrences",
idea="Every occurrence of a longer substring contains an occurrence of its beginning, so count windows of minSize only.",
vname="Only the smallest size matters",
variants=[dict(
name="Count every allowed length",
idea="Go through all start positions and all lengths from minSize to maxSize.",
approach=r'''
**Literal solution.** For each start, extend to `maxSize`, stop when there are too many different letters, and count every text of allowed length.

* Time: **O(n · maxSize²)** — up to `maxSize` texts per start, each hashed.
* Space: **O(n · maxSize²)** — all counted texts.
''',
tc="n2", sc="n",
java=r'''
public class MaxSubstringOccurrences {

    public int maxFreq(String s, int maxLetters, int minSize, int maxSize) {
        MyHashMap<String, Integer> seen = new MyHashMap<>();
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int letters = 0;
            for (int j = i; j < s.length() && j < i + maxSize; j++) {
                letters |= 1 << s.charAt(j) - 'a';
                if (Integer.bitCount(letters) > maxLetters) break;
                if (j - i + 1 >= minSize) best = Math.max(best, seen.merge(s.substring(i, j + 1), 1, Integer::sum));
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(s, L, lo, hi) {
  const m = {}; let b = 0; A.step(`Count all substrings of length ${lo} to ${hi}.`, A.chars('s', s)); for (let i = 0; i + lo <= s.length; i++) { const t = []; for (let j = i + 1; j <= Math.min(s.length, i + hi); j++) { const w = s.slice(i, j); if (new Set(w).size > L) break; if (w.length >= lo) { m[w] = (m[w] || 0) + 1; b = Math.max(b, m[w]); t.push(w); } } A.step(`From ${i}: ${t.map(x => `"${x}"`).join(', ') || 'nothing allowed'}.`, A.chars('s', s, { hl: { [i]: t.length ? 'ok' : 'bad' } }), A.map('occurrences', m), A.vars({ best: b })); } A.step(`Most frequent: ${b} times. No longer text beats its own beginning.`, A.text('Result', b, 'ok'));
}
A.scenario('LeetCode example', '"aababcaab", sizes 3 and 4', () => run('aababcaab', 2, 3, 4));
''',
)],
spec=r'''
Return how often the most frequent substring occurs that has at most `maxLetters` different letters and a length between `minSize` and `maxSize`. Occurrences may overlap.

**Example**
```
"aababcaab", maxLetters = 2, minSize = 3, maxSize = 4 → 2
"aaaa", maxLetters = 1, minSize = 3, maxSize = 3      → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= minSize <= maxSize <= 26`
''',
approach=r'''
**Ignore maxSize.** The first `minSize` letters of a valid longer substring are valid too and occur at least as often. Slide a window of this fixed size, keep the counts of its letters and the number of different ones, and count the window text in a hash map if it is allowed.

* Time: **O(n · minSize)** — each window text is hashed; its size is at most 26.
* Space: **O(n · minSize)** — the counted texts.
''',
tc="n", sc="n",
java=r'''
public class MaxSubstringOccurrences {

    public int maxFreq(String s, int maxLetters, int minSize, int maxSize) {
        MyHashMap<String, Integer> seen = new MyHashMap<>();
        int[] count = new int[128];
        int different = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            if (count[s.charAt(i)]++ == 0) different++;
            if (i >= minSize && --count[s.charAt(i - minSize)] == 0) different--;
            if (i >= minSize - 1 && different <= maxLetters)
                best = Math.max(best, seen.merge(s.substring(i - minSize + 1, i + 1), 1, Integer::sum));
        }
        return best;
    }
}
''',
test=r'''
class MaxSubstringOccurrencesTest {

    private final MaxSubstringOccurrences solution = new MaxSubstringOccurrences();

    @Test
    void examples() {
        assertEquals(2, solution.maxFreq("aababcaab", 2, 3, 4));
        assertEquals(2, solution.maxFreq("aaaa", 1, 3, 3));
        assertEquals(3, solution.maxFreq("aabcabcab", 2, 2, 3));
        assertEquals(0, solution.maxFreq("abcde", 2, 3, 3));
    }
}
''',
trace=r'''
function run(s, L, k) {
  const m = {}; let b = 0; A.step(`Slide a window of size ${k}; at most ${L} different letters.`, A.chars('s', s)); for (let i = 0; i + k <= s.length; i++) { const w = s.slice(i, i + k), d = new Set(w).size, ok = d <= L; if (ok) { m[w] = (m[w] || 0) + 1; b = Math.max(b, m[w]); } A.step(`"${w}" has ${d} different letter${d > 1 ? 's' : ''}: ${ok ? `seen ${m[w]} time${m[w] > 1 ? 's' : ''}` : 'too many'}.`, A.chars('s', s, { range: [i, i + k - 1], hl: Object.fromEntries([...w].map((_, j) => [i + j, ok ? 'ok' : 'bad'])) }), A.map('occurrences', m), A.vars({ best: b })); } A.step(`Most frequent: ${b} times.`, A.text('Result', b, 'ok'));
}
A.scenario('LeetCode example', '"aababcaab", size 3', () => run('aababcaab', 2, 3));
A.scenario('Overlapping', '"aaaa", size 3', () => run('aaaa', 1, 3));
'''),

P(num=1169, slug="invalid-transactions", title="Invalid Transactions", diff="Medium", topic="Sorting", cls="InvalidTransactions",
idea="Sort each person's transactions by time; a transaction is suspicious if its 60-minute neighbourhood holds a second city.",
vname="Window of 60 minutes per name",
variants=[dict(
name="Compare all pairs",
idea="Check every transaction against every other.",
approach=r'''
**Direct definition.** A transaction is invalid if its amount is too high or if some other has the same name, another city and a time difference of at most 60.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the parsed fields.
''',
tc="n2", sc="n",
java=r'''
public class InvalidTransactions {

    public List<String> invalidTransactions(String[] transactions) {
        String[][] p = new String[transactions.length][];
        for (int i = 0; i < p.length; i++) p[i] = transactions[i].split(",");
        List<String> invalid = new ArrayList<>();
        for (int i = 0; i < p.length; i++) {
            boolean bad = Integer.parseInt(p[i][2]) > 1000;
            for (int j = 0; j < p.length && !bad; j++)
                bad = p[i][0].equals(p[j][0]) && !p[i][3].equals(p[j][3]) && Math.abs(Integer.parseInt(p[i][1]) - Integer.parseInt(p[j][1])) <= 60;
            if (bad) invalid.add(transactions[i]);
        }
        return invalid;
    }
}
''',
trace=r'''
function run(T) {
  const P = T.map(t => t.split(',')), o = []; A.step('Compare every transaction with all others.', A.arr('transactions', T, { noIdx: true })); P.forEach((p, i) => { const big = +p[2] > 1000, j = P.findIndex(q => q[0] === p[0] && q[3] !== p[3] && Math.abs(q[1] - p[1]) <= 60), bad = big || j >= 0; if (bad) o.push(T[i]); A.step(`${T[i]}: ${big ? 'amount over 1000' : j >= 0 ? `conflicts with ${T[j]}` : 'no conflict'}.`, A.arr('transactions', T, { noIdx: true, hl: { [i]: bad ? 'bad' : 'ok', ...(j >= 0 && !big ? { [j]: 'alt' } : {}) } }), A.arr('invalid', o, { noIdx: true })); }); A.step(`${o.length} possibly invalid.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Two cities, one large amount', 'alice and bob', () => run(['alice,20,800,mtv', 'bob,50,1200,mtv', 'alice,50,100,beijing', 'alice,130,90,mtv']));
''',
)],
spec=r'''
A transaction `"name,time,amount,city"` is possibly invalid if its amount is over 1000, or if the same name has a transaction in another city at most 60 minutes away. Return all possibly invalid ones in any order.

**Example**
```
["alice,20,800,mtv","alice,50,100,beijing"] → both
["alice,20,800,mtv","alice,50,1200,mtv"]    → ["alice,50,1200,mtv"]
```

**Constraints**
* up to `1000` transactions
''',
approach=r'''
**Count cities in a window.** Group by name and sort by time. For each transaction, the window contains all of this person's transactions within 60 minutes before and after. A map counts the cities inside; two or more cities mean the transaction conflicts with some other. Both window ends only move forward.

* Time: **O(n log n)** — sorting; the windows are linear.
* Space: **O(n)** — groups and counts.
''',
tc="nlogn", sc="n",
java=r'''
public class InvalidTransactions {

    private record Entry(String line, int time, int amount, String city) {
    }

    public List<String> invalidTransactions(String[] transactions) {
        MyHashMap<String, List<Entry>> byName = new MyHashMap<>();
        for (String line : transactions) {
            String[] p = line.split(",");
            byName.computeIfAbsent(p[0], k -> new ArrayList<>()).add(new Entry(line, Integer.parseInt(p[1]), Integer.parseInt(p[2]), p[3]));
        }
        List<String> invalid = new ArrayList<>();
        for (List<Entry> list : byName.values()) {
            list.sort(Comparator.comparingInt(Entry::time));
            MyHashMap<String, Integer> cities = new MyHashMap<>();
            int from = 0, to = 0;
            for (Entry e : list) {
                while (to < list.size() && list.get(to).time() <= e.time() + 60) cities.merge(list.get(to++).city(), 1, Integer::sum);
                for (; list.get(from).time() < e.time() - 60; from++)
                    if (cities.merge(list.get(from).city(), -1, Integer::sum) == 0) cities.remove(list.get(from).city());
                if (e.amount() > 1000 || cities.size() > 1) invalid.add(e.line());
            }
        }
        return invalid;
    }
}
''',
test=r'''
class InvalidTransactionsTest {

    private final InvalidTransactions solution = new InvalidTransactions();

    private List<String> solve(String... t) {
        List<String> out = new ArrayList<>(solution.invalidTransactions(t));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("alice,20,800,mtv", "alice,50,100,beijing"), solve("alice,20,800,mtv", "alice,50,100,beijing"));
        assertEquals(List.of("alice,50,1200,mtv"), solve("alice,20,800,mtv", "alice,50,1200,mtv"));
        assertEquals(List.of("bob,50,1200,mtv"), solve("alice,20,800,mtv", "bob,50,1200,mtv"));
        assertEquals(List.of(), solve("a,0,10,x", "a,61,10,y"));
        assertEquals(List.of("a,0,10,x", "a,0,10,x", "a,60,10,y"), solve("a,0,10,x", "a,60,10,y", "a,0,10,x"));
    }
}
''',
trace=r'''
function run(T) {
  const P = T.map(t => { const p = t.split(','); return { l: t, n: p[0], t: +p[1], a: +p[2], c: p[3] }; }), out = []; A.step('Group the transactions by name and sort them by time.', A.arr('transactions', T, { noIdx: true })); for (const n of [...new Set(P.map(p => p.n))]) { const L = P.filter(p => p.n === n).sort((a, b) => a.t - b.t); L.forEach((e, i) => { const w = L.map(x => Math.abs(x.t - e.t) <= 60), C = [...new Set(L.filter((_, k) => w[k]).map(x => x.c))], big = e.a > 1000, bad = big || C.length > 1; if (bad) out.push(e.l); A.step(`${n} at ${e.t}: cities within 60 minutes: ${C.join(', ')}. ${big ? `Amount ${e.a} is over 1000. ` : ''}${bad ? 'Possibly invalid.' : 'Fine.'}`, A.arr(`${n}, by time`, L.map(x => `${x.t} ${x.c} ${x.a}`), { noIdx: true, hl: { ...Object.fromEntries(w.map((x, k) => [k, x ? 'sel' : ''])), [i]: bad ? 'bad' : 'ok' } }), A.arr('invalid', out, { noIdx: true })); }); } A.step(`${out.length} possibly invalid.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('Two cities, one large amount', 'alice and bob', () => run(['alice,20,800,mtv', 'bob,50,1200,mtv', 'alice,50,100,beijing', 'alice,130,90,mtv']));
A.scenario('Just over an hour', 'alice only', () => run(['alice,0,100,rome', 'alice,61,100,oslo', 'alice,100,50,oslo']));
'''),

P(num=1277, slug="count-square-submatrices-with-all-ones", title="Count Square Submatrices with All Ones", diff="Medium", topic="Multidimensional DP", cls="CountSquareSubmatrices",
idea="The largest square ending at a cell also tells how many squares end there.",
vname="DP on the bottom-right corner",
variants=[dict(
name="Grow a square from each corner",
idea="For every top-left corner, enlarge the square while the new border is all ones.",
approach=r'''
**Check only the new border.** A square of side `k + 1` is valid if the one of side `k` was and the added row and column hold only ones.

* Time: **O(m · n · min(m, n)²)** — each border cell of each growing square.
* Space: **O(1)**
''',
tc="exp", sc="1",
java=r'''
public class CountSquareSubmatrices {

    public int countSquares(int[][] matrix) {
        int total = 0;
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++)
                for (int k = 0; border(matrix, r, c, k); k++) total++;
        return total;
    }

    private boolean border(int[][] a, int r, int c, int k) {
        if (r + k >= a.length || c + k >= a[0].length) return false;
        for (int i = 0; i <= k; i++) if (a[r + k][c + i] == 0 || a[r + i][c + k] == 0) return false;
        return true;
    }
}
''',
trace=r'''
function run(M) {
  let t = 0; A.step('Take each cell as the top-left corner and grow.', A.grid('matrix', M)); M.forEach((r, i) => r.forEach((_, j) => { let k = 0; const ok = s => { for (let p = 0; p <= s; p++) for (let q = 0; q <= s; q++) if (!M[i + p]?.[j + q]) return false; return true; }; while (ok(k)) k++; t += k; const hl = {}; for (let p = 0; p < k; p++) for (let q = 0; q < k; q++) hl[`${i + p},${j + q}`] = 'ok'; A.step(`Corner (${i}, ${j}): ${k} square${k === 1 ? '' : 's'}.`, A.grid('matrix', M, { hl: k ? hl : { [`${i},${j}`]: 'bad' } }), A.vars({ total: t })); })); A.step(`${t} squares.`, A.text('Result', t, 'ok'));
}
A.scenario('Few squares', '3 × 3', () => run([[1, 0, 1], [1, 1, 0], [1, 1, 0]]));
''',
)],
spec=r'''
Return how many square submatrices of a binary matrix contain only ones.

**Example**
```
[[0,1,1,1],[1,1,1,1],[0,1,1,1]] → 15
[[1,0,1],[1,1,0],[1,1,0]]       → 7
```

**Constraints**
* `1 <= m, n <= 300`
''',
approach=r'''
**Side length per corner.** `side(r, c)` is the side of the largest all-one square whose bottom-right corner is `(r, c)`: 1 plus the minimum of the three neighbours above, left and diagonal. Exactly that many squares end at this cell, one for every size. Sum them up, keeping only one row.

* Time: **O(m · n)** — each cell once.
* Space: **O(n)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class CountSquareSubmatrices {

    public int countSquares(int[][] matrix) {
        int n = matrix[0].length, total = 0;
        int[] side = new int[n + 1];
        for (int[] row : matrix) {
            int diagonal = 0;
            for (int c = 1; c <= n; c++) {
                int above = side[c];
                side[c] = row[c - 1] == 0 ? 0 : 1 + Math.min(diagonal, Math.min(above, side[c - 1]));
                total += side[c];
                diagonal = above;
            }
        }
        return total;
    }
}
''',
test=r'''
class CountSquareSubmatricesTest {

    private final CountSquareSubmatrices solution = new CountSquareSubmatrices();

    @Test
    void examples() {
        assertEquals(15, solution.countSquares(new int[][]{{0, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}}));
        assertEquals(7, solution.countSquares(new int[][]{{1, 0, 1}, {1, 1, 0}, {1, 1, 0}}));
        assertEquals(0, solution.countSquares(new int[][]{{0}}));
        assertEquals(5, solution.countSquares(new int[][]{{1, 1}, {1, 1}}));
    }
}
''',
trace=r'''
function run(M) {
  const d = M.map(r => r.map(() => '')); let t = 0; A.step('For each cell, find the largest square that ends there.', A.grid('matrix', M)); M.forEach((r, i) => r.forEach((x, j) => { const a = d[i - 1]?.[j] || 0, b = d[i][j - 1] || 0, c = d[i - 1]?.[j - 1] || 0; d[i][j] = x ? 1 + Math.min(a, b, c) : 0; t += d[i][j]; const hl = {}; for (let p = 0; p < d[i][j]; p++) for (let q = 0; q < d[i][j]; q++) hl[`${i - p},${j - q}`] = 'ok'; A.step(x ? `(${i}, ${j}): 1 + min(${a}, ${b}, ${c}) = ${d[i][j]} square${d[i][j] > 1 ? 's' : ''} end${d[i][j] > 1 ? '' : 's'} here.` : `(${i}, ${j}) is 0: no square.`, A.grid('matrix', M, { hl: x ? hl : { [`${i},${j}`]: 'bad' } }), A.grid('largest side', d, { hl: { [`${i},${j}`]: 'cur' } }), A.vars({ total: t })); })); A.step(`${t} squares.`, A.text('Result', t, 'ok'));
}
A.scenario('Many squares', '3 × 4', () => run([[0, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]));
A.scenario('Few squares', '3 × 3', () => run([[1, 0, 1], [1, 1, 0], [1, 1, 0]]));
'''),

P(num=855, slug="exam-room", title="Exam Room", diff="Medium", topic="Design", cls="ExamRoom",
idea="Keep all free gaps ordered by the distance they offer, so that the best seat is always the first entry.",
vname="Gaps in a sorted set",
variants=[dict(
name="Scan the sorted students",
idea="Keep the taken seats sorted and compare all gaps for each new student.",
approach=r'''
**Direct search.** Seat 0 has the distance of the first student, the last seat that of the last student, and between two neighbours the middle seat is best. Take the first largest.

* Time: **O(s)** — per call, `s` students in the room.
* Space: **O(s)** — the list of students.
''',
tc="n", sc="n",
java=r'''
public class ExamRoom {

    private final int n;
    private final List<Integer> students = new ArrayList<>();

    public ExamRoom(int n) {
        this.n = n;
    }

    public int seat() {
        if (students.isEmpty()) {
            students.add(0);
            return 0;
        }
        int best = students.getFirst(), seat = 0, at = 0;
        for (int i = 1; i < students.size(); i++) {
            int d = (students.get(i) - students.get(i - 1)) / 2;
            if (d > best) {
                best = d;
                seat = students.get(i - 1) + d;
                at = i;
            }
        }
        if (n - 1 - students.getLast() > best) {
            seat = n - 1;
            at = students.size();
        }
        students.add(at, seat);
        return seat;
    }

    public void leave(int p) {
        students.remove((Integer) p);
    }
}
''',
trace=r'''
function run(n, ops) {
  const S = [], V = h => A.arr('seats', [...Array(n).keys()].map(i => (S.includes(i) ? '●' : '')), { hl: h || {} }); A.step('Compare all gaps for each new student.', V()); for (const o of ops) { if (o !== 'seat') { S.splice(S.indexOf(o), 1); A.step(`leave(${o}).`, V()); continue; } const c = []; if (!S.length) c.push([0, n]); else { c.push([0, S[0]]); S.slice(1).forEach((x, i) => { const d = (x - S[i]) >> 1; c.push([S[i] + d, d]); }); c.push([n - 1, n - 1 - S.at(-1)]); } const b = c.reduce((x, y) => (y[1] > x[1] ? y : x)); S.push(b[0]); S.sort((x, y) => x - y); A.step(`seat(): candidates ${c.filter(x => x[1]).map(x => `${x[0]} (distance ${x[1]})`).join(', ')}. Take ${b[0]}.`, V({ [b[0]]: 'ok' })); }
}
A.scenario('Ten seats', 'five students, one leaves', () => run(10, ['seat', 'seat', 'seat', 'seat', 4, 'seat']));
''',
)],
spec=r'''
A room has seats `0` to `n - 1` in a row. `seat()` puts a student on the seat with the largest distance to the closest person (lowest number on ties; seat 0 if the room is empty) and returns it. `leave(p)` frees seat `p`.

**Example**
```
n = 10: seat() → 0, seat() → 9, seat() → 4, seat() → 2, leave(4), seat() → 5
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` calls
''',
approach=r'''
**Order the gaps.** A gap `(a, b)` lies between two students, with -1 and `n` as imaginary borders. Its best distance is `(b - a) / 2`, or the full width at a border. A `TreeSet` sorts gaps by distance, then by position. `seat` splits the first gap; `leave` joins the two gaps around the seat, which are found through a sorted set of students.

* Time: **O(log s)** — per call, `s` students in the room.
* Space: **O(s)** — students and gaps.
''',
tc="log", sc="n",
java=r'''
public class ExamRoom {

    private final int n;
    private final TreeSet<Integer> students = new TreeSet<>();
    private final TreeSet<int[]> gaps = new TreeSet<>((x, y) -> distance(x) != distance(y) ? Integer.compare(distance(y), distance(x)) : Integer.compare(x[0], y[0]));

    public ExamRoom(int n) {
        this.n = n;
        gaps.add(new int[]{-1, n});
    }

    private int distance(int[] g) {
        if (g[0] == -1 && g[1] == n) return n;
        if (g[0] == -1) return g[1];
        if (g[1] == n) return n - 1 - g[0];
        return (g[1] - g[0]) / 2;
    }

    public int seat() {
        int[] g = gaps.pollFirst();
        int p = g[0] == -1 ? 0 : g[1] == n ? n - 1 : (g[0] + g[1]) / 2;
        gaps.add(new int[]{g[0], p});
        gaps.add(new int[]{p, g[1]});
        students.add(p);
        return p;
    }

    public void leave(int p) {
        students.remove(p);
        Integer a = students.lower(p), b = students.higher(p);
        int left = a == null ? -1 : a, right = b == null ? n : b;
        gaps.remove(new int[]{left, p});
        gaps.remove(new int[]{p, right});
        gaps.add(new int[]{left, right});
    }
}
''',
test=r'''
class ExamRoomTest {

    @Test
    void examples() {
        ExamRoom r = new ExamRoom(10);
        assertEquals(0, r.seat());
        assertEquals(9, r.seat());
        assertEquals(4, r.seat());
        assertEquals(2, r.seat());
        r.leave(4);
        assertEquals(5, r.seat());
        ExamRoom q = new ExamRoom(4);
        assertEquals(0, q.seat());
        assertEquals(3, q.seat());
        assertEquals(1, q.seat());
        assertEquals(2, q.seat());
        q.leave(1);
        q.leave(3);
        assertEquals(1, q.seat());
    }
}
''',
trace=r'''
function run(n, ops) {
  const S = []; const G = () => { const p = [-1, ...S, n]; return p.slice(1).map((b, i) => { const a = p[i]; return { a, b, d: a < 0 && b === n ? n : a < 0 ? b : b === n ? n - 1 - a : (b - a) >> 1 }; }).filter(g => g.b - g.a > 1).sort((x, y) => y.d - x.d || x.a - y.a); }; const V = h => [A.arr('seats', [...Array(n).keys()].map(i => (S.includes(i) ? '●' : '')), { hl: h === undefined ? {} : { [h]: 'ok' } }), A.arr('gaps: seats, distance', G().map(g => `${g.a + 1}–${g.b - 1}: ${g.d}`), { noIdx: true, hl: { 0: 'cur' } })]; A.step('One free gap: the whole row.', V()); for (const o of ops) { if (o === 'seat') { const g = G()[0], p = g.a < 0 ? 0 : g.b === n ? n - 1 : (g.a + g.b) >> 1; S.push(p); S.sort((x, y) => x - y); A.step(`seat(): the best gap was ${g.a + 1}–${g.b - 1}. Take seat ${p}.`, V(p)); } else { S.splice(S.indexOf(o), 1); A.step(`leave(${o}): the gaps on both sides become one.`, V()); } }
}
A.scenario('Ten seats', 'five students, one leaves', () => run(10, ['seat', 'seat', 'seat', 'seat', 4, 'seat']));
A.scenario('Nearly full', 'four seats', () => run(4, ['seat', 'seat', 'seat', 'seat', 1, 'seat']));
'''),

P(num=203, slug="remove-linked-list-elements", title="Remove Linked List Elements", diff="Easy", topic="Linked List", cls="RemoveListElements",
idea="A dummy node in front makes removing the head the same as removing any other node.",
vname="Dummy node", helpers=["ListNode"],
variants=[dict(
name="Recursion",
idea="Clean the rest first, then decide about the head.",
approach=r'''
**One node per call.** The result for the list is the cleaned rest, with the head in front unless it has the value.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class RemoveListElements {

    public ListNode removeElements(ListNode head, int val) {
        if (head == null) return null;
        head.next = removeElements(head.next, val);
        return head.val == val ? head.next : head;
    }
}
''',
trace=r'''
function run(a, v) {
  A.step('Go to the end, then decide on the way back.', A.list('list', a)); let r = []; for (let i = a.length - 1; i >= 0; i--) { const d = a[i] === v; if (!d) r = [a[i], ...r]; A.step(d ? `${a[i]} is removed.` : `${a[i]} goes in front of the rest.`, A.list('list', a, { hl: { [i]: d ? 'bad' : 'cur' } }), A.list('cleaned', r)); } A.step('The head is reached.', A.list('Result', r));
}
A.scenario('Inside and at the end', 'val = 6', () => run([1, 2, 6, 3, 6], 6));
''',
)],
spec=r'''
Remove all nodes with the value `val` from a linked list and return the new head.

**Example**
```
[1,2,6,3,4,5,6], val = 6 → [1,2,3,4,5]
[7,7,7,7], val = 7       → []
```

**Constraints**
* up to `10^4` nodes
''',
approach=r'''
**Look one node ahead.** Stay on the last node that is kept. If the next node has the value, link past it and check again; otherwise move forward. The dummy node before the head means there is always such a node.

* Time: **O(n)** — every node once.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RemoveListElements {

    public ListNode removeElements(ListNode head, int val) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode at = dummy; at.next != null; ) {
            if (at.next.val == val) at.next = at.next.next;
            else at = at.next;
        }
        return dummy.next;
    }
}
''',
test=r'''
class RemoveListElementsTest {

    private final RemoveListElements solution = new RemoveListElements();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2, 3, 4, 5}, ListNode.toArray(solution.removeElements(ListNode.of(1, 2, 6, 3, 4, 5, 6), 6)));
        assertNull(solution.removeElements(null, 1));
        assertNull(solution.removeElements(ListNode.of(7, 7, 7, 7), 7));
        assertArrayEquals(new int[]{2}, ListNode.toArray(solution.removeElements(ListNode.of(1, 2), 1)));
    }
}
''',
trace=r'''
function run(a, v) {
  const L = ['dummy', ...a]; let i = 0; A.step('Put a dummy node before the head.', A.list('list', L, { hl: { 0: 'cur' } })); while (i < L.length - 1) { if (L[i + 1] === v) { A.step(`The next node is ${v}: link past it.`, A.list('list', L, { hl: { [i]: 'cur', [i + 1]: 'bad' } })); L.splice(i + 1, 1); } else { i++; A.step(`Keep ${L[i]} and move on.`, A.list('list', L, { hl: { [i]: 'cur' } })); } } A.step('Return the list after the dummy.', A.list('Result', L.slice(1)));
}
A.scenario('Inside and at the end', 'val = 6', () => run([1, 2, 6, 3, 6], 6));
A.scenario('At the head', 'val = 7', () => run([7, 7, 1, 7], 7));
'''),

P(num=851, slug="loud-and-rich", title="Loud and Rich", diff="Medium", topic="Graph DFS", cls="LoudAndRich",
idea="The quietest among all richer people is the quietest of the answers of those directly above.",
vname="Memoized DFS to richer people",
variants=[dict(
name="Topological order",
idea="Start with the people nobody is richer than and pass the best answer down.",
approach=r'''
**Push answers to poorer people.** Process everyone after all richer people are done. Each finished person offers their answer to everybody directly poorer.

* Time: **O(n + e)** — each person and relation once.
* Space: **O(n + e)** — neighbour lists and queue.
''',
tc="n2", sc="n2",
java=r'''
public class LoudAndRich {

    public int[] loudAndRich(int[][] richer, int[] quiet) {
        int n = quiet.length;
        List<List<Integer>> below = new ArrayList<>();
        int[] waiting = new int[n], answer = new int[n];
        for (int i = 0; i < n; i++) {
            below.add(new ArrayList<>());
            answer[i] = i;
        }
        for (int[] r : richer) {
            below.get(r[0]).add(r[1]);
            waiting[r[1]]++;
        }
        Deque<Integer> ready = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (waiting[i] == 0) ready.add(i);
        while (!ready.isEmpty()) {
            int x = ready.poll();
            for (int y : below.get(x)) {
                if (quiet[answer[x]] < quiet[answer[y]]) answer[y] = answer[x];
                if (--waiting[y] == 0) ready.add(y);
            }
        }
        return answer;
    }
}
''',
trace=r'''
const POS = [[60, 250], [60, 180], [60, 90], [220, 180], [150, 40], [240, 40], [330, 40], [300, 250]];
function run(R, q) {
  const n = q.length, N = POS.slice(0, n).map(([x, y], i) => ({ id: i, label: `${i} (${q[i]})`, x, y })), a = q.map((_, i) => i), w = q.map((_, i) => R.filter(r => r[1] === i).length), Q = q.map((_, i) => i).filter(i => !w[i]), done = {}; const V = hl => [A.graph('person (loudness), arrows to poorer people', N, R, { directed: true, hl: { ...done, ...hl } }), A.arr('answer', a)]; A.step(`Start with the richest: ${Q.join(', ')}.`, V(Object.fromEntries(Q.map(i => [i, 'cur'])))); while (Q.length) { const x = Q.shift(), up = []; R.filter(r => r[0] === x).forEach(([, y]) => { if (q[a[x]] < q[a[y]]) { a[y] = a[x]; up.push(y); } if (!--w[y]) Q.push(y); }); done[x] = 'sel'; A.step(`${x} passes on ${a[x]}${up.length ? `: better for ${up.join(', ')}` : ', but nobody gains'}.`, V({ [x]: 'cur', ...Object.fromEntries(up.map(y => [y, 'ok'])) })); } A.step('Everyone is done.', A.arr('Result', a));
}
A.scenario('LeetCode example', '8 people', () => run([[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]], [3, 2, 5, 4, 6, 1, 7, 0]));
''',
)],
spec=r'''
`richer[i] = [a, b]` means person `a` has more money than `b`; `quiet[x]` is how loud `x` is (small is quiet, all values differ). For each person `x`, return the quietest person among all who certainly have at least as much money as `x`.

**Example**
```
richer = [[1,0],[2,1],[3,1],[3,7],[4,3],[5,3],[6,3]], quiet = [3,2,5,4,6,1,7,0] → [5,5,2,5,4,5,6,7]
```

**Constraints**
* `1 <= n <= 500`, no contradictions
''',
approach=r'''
**Reuse the answers above.** Draw an edge from each person to those known to be richer. There are no cycles. The answer of `x` is the quietest of `x` itself and the answers of all direct richer people. Store each answer so it is computed only once.

* Time: **O(n + e)** — `e` relations, up to n²/2.
* Space: **O(n + e)** — neighbour lists, answers and recursion.
''',
tc="n2", sc="n2",
java=r'''
public class LoudAndRich {

    private List<List<Integer>> above;
    private int[] quiet, answer;

    public int[] loudAndRich(int[][] richer, int[] quiet) {
        int n = quiet.length;
        this.quiet = quiet;
        above = new ArrayList<>();
        for (int i = 0; i < n; i++) above.add(new ArrayList<>());
        for (int[] r : richer) above.get(r[1]).add(r[0]);
        answer = new int[n];
        Arrays.fill(answer, -1);
        for (int i = 0; i < n; i++) find(i);
        return answer;
    }

    private int find(int x) {
        if (answer[x] >= 0) return answer[x];
        answer[x] = x;
        for (int y : above.get(x)) if (quiet[find(y)] < quiet[answer[x]]) answer[x] = answer[y];
        return answer[x];
    }
}
''',
test=r'''
class LoudAndRichTest {

    private final LoudAndRich solution = new LoudAndRich();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 5, 2, 5, 4, 5, 6, 7}, solution.loudAndRich(new int[][]{{1, 0}, {2, 1}, {3, 1}, {3, 7}, {4, 3}, {5, 3}, {6, 3}}, new int[]{3, 2, 5, 4, 6, 1, 7, 0}));
        assertArrayEquals(new int[]{0}, solution.loudAndRich(new int[][]{}, new int[]{0}));
        assertArrayEquals(new int[]{0, 0, 0}, solution.loudAndRich(new int[][]{{0, 1}, {1, 2}}, new int[]{0, 1, 2}));
    }
}
''',
trace=r'''
const POS = [[60, 250], [60, 180], [60, 90], [220, 180], [150, 40], [240, 40], [330, 40], [300, 250]];
function run(R, q) {
  const n = q.length, N = POS.slice(0, n).map(([x, y], i) => ({ id: i, label: `${i} (${q[i]})`, x, y })), E = R.map(([a, b]) => [b, a]), ans = {}; const V = hl => [A.graph('person (loudness), arrows to richer people', N, E, { directed: true, hl: { ...Object.fromEntries(Object.keys(ans).map(k => [k, 'sel'])), ...hl } }), A.map('answer', ans)]; A.step('Follow the arrows to richer people.', V({})); const f = x => { if (ans[x] !== undefined) return ans[x]; const up = E.filter(e => e[0] === x).map(e => e[1]); let b = x; up.forEach(y => { const r = f(y); if (q[r] < q[b]) b = r; }); ans[x] = b; A.step(up.length ? `Person ${x}: compare own loudness ${q[x]} with the answers of ${up.join(', ')}. Quietest: ${b}.` : `Nobody is known to be richer than ${x}: the answer is ${x}.`, V({ [x]: 'cur', ...(b !== x ? { [b]: 'ok' } : {}) })); return b; }; for (let i = 0; i < n; i++) f(i); A.step('All answers are known.', A.arr('Result', q.map((_, i) => ans[i])));
}
A.scenario('LeetCode example', '8 people', () => run([[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]], [3, 2, 5, 4, 6, 1, 7, 0]));
A.scenario('A simple chain', '3 people', () => run([[2, 1], [1, 0]], [2, 0, 1]));
'''),

P(num=1824, slug="minimum-sideway-jumps", title="Minimum Sideway Jumps", diff="Medium", topic="1D DP", cls="MinSidewayJumps",
idea="Track the fewest side jumps needed to stand in each of the three lanes at every point.",
vname="Three running costs",
variants=[dict(
name="Greedy: jump only when blocked",
idea="Walk straight on until blocked, then change to the lane that stays free longest.",
approach=r'''
**As late as possible.** Without an obstacle ahead a jump never helps. When the next point is blocked, two lanes are left. Look ahead to see which of them is blocked first, and take the other one. The look-ahead ends where the next jump may become necessary, so it is linear overall.

* Time: **O(n)** — the frog's position and the look-ahead only advance together.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MinSidewayJumps {

    public int minSideJumps(int[] obstacles) {
        int lane = 2, jumps = 0;
        for (int i = 0; i + 1 < obstacles.length; i++) {
            if (obstacles[i + 1] != lane) continue;
            jumps++;
            int k = i + 1, here = obstacles[i];
            if (here != 0) lane = 6 - lane - here; // only one lane is free at this point
            else {
                while (k < obstacles.length && (obstacles[k] == lane || obstacles[k] == 0)) k++;
                lane = k == obstacles.length ? lane % 3 + 1 : 6 - lane - obstacles[k];
            }
        }
        return jumps;
    }
}
''',
trace=r'''
function run(o) {
  let l = 2, n = 0; const G = [1, 2, 3].map(q => o.map(x => (x === q ? '■' : ''))), p = { '1,0': 'cur' }; A.step('Go straight on as long as possible.', A.grid('road (lanes 1 to 3)', G, { hl: p })); for (let i = 0; i + 1 < o.length; i++) { if (o[i + 1] === l) { n++; let s; if (o[i]) { const q = 6 - l - o[i]; s = `lane ${o[i]} is blocked here, so only lane ${q} is possible`; l = q; } else { let k = i + 1; while (k < o.length && (o[k] === l || !o[k])) k++; const q = k === o.length ? l % 3 + 1 : 6 - l - o[k]; s = k === o.length ? `both other lanes stay free: take lane ${q}` : `lane ${o[k]} is blocked first, at ${k}: take lane ${q}`; l = q; } p[`${l - 1},${i}`] = 'ok'; A.step(`Blocked at point ${i + 1}: ${s}.`, A.grid('road (lanes 1 to 3)', G, { hl: p }), A.vars({ jumps: n })); } p[`${l - 1},${i + 1}`] = 'cur'; A.step(`Move to point ${i + 1} in lane ${l}.`, A.grid('road (lanes 1 to 3)', G, { hl: p }), A.vars({ jumps: n })); } A.step(`${n} side jumps.`, A.text('Result', n, 'ok'));
}
A.scenario('Obstacles in every lane', '[0,1,2,3,0]', () => run([0, 1, 2, 3, 0]));
A.scenario('Look ahead', '[0,2,1,0,3,0]', () => run([0, 2, 1, 0, 3, 0]));
''',
)],
spec=r'''
A frog starts in lane 2 of a road with three lanes and moves from point 0 to `n`. `obstacles[i]` is the lane blocked at point `i` (0 for none). It moves forward if the lane is free at the next point, and can jump to any free lane at the same point. Return the fewest side jumps.

**Example**
```
[0,1,2,3,0]   → 2
[0,1,1,3,3,0] → 0
[0,2,1,0,3,0] → 2
```

**Constraints**
* `1 <= n <= 5 * 10^5`
''',
approach=r'''
**Dynamic programming with three values.** At each point the blocked lane costs infinity. Going straight keeps the cost of a lane. Every free lane can also be reached by one jump from the cheapest free lane at this point.

* Time: **O(n)** — constant work per point.
* Space: **O(1)** — three values.
''',
tc="n", sc="1",
java=r'''
public class MinSidewayJumps {

    public int minSideJumps(int[] obstacles) {
        int blocked = 1_000_000;
        int[] cost = {1, 0, 1};
        for (int o : obstacles) {
            if (o > 0) cost[o - 1] = blocked;
            int jump = Math.min(cost[0], Math.min(cost[1], cost[2])) + 1;
            for (int lane = 0; lane < 3; lane++) if (lane != o - 1) cost[lane] = Math.min(cost[lane], jump);
        }
        return Math.min(cost[0], Math.min(cost[1], cost[2]));
    }
}
''',
test=r'''
class MinSidewayJumpsTest {

    private final MinSidewayJumps solution = new MinSidewayJumps();

    @Test
    void examples() {
        assertEquals(2, solution.minSideJumps(new int[]{0, 1, 2, 3, 0}));
        assertEquals(0, solution.minSideJumps(new int[]{0, 1, 1, 3, 3, 0}));
        assertEquals(2, solution.minSideJumps(new int[]{0, 2, 1, 0, 3, 0}));
        assertEquals(0, solution.minSideJumps(new int[]{0, 0}));
    }
}
''',
trace=r'''
function run(o) {
  let c = [1, 0, 1]; const G = [1, 2, 3].map(l => o.map(x => (x === l ? '■' : ''))), D = [0, 1, 2].map(() => o.map(() => '')); A.step('The frog starts in lane 2. ■ marks an obstacle.', A.grid('road (lanes 1 to 3)', G, { hl: { '1,0': 'cur' } })); o.forEach((x, i) => { if (x) c[x - 1] = Infinity; const j = Math.min(...c) + 1; c = c.map((v, l) => (l === x - 1 ? v : Math.min(v, j))); c.forEach((v, l) => (D[l][i] = v === Infinity ? '■' : v)); A.step(`Point ${i}: ${x ? `lane ${x} is blocked. ` : ''}Cheapest lane costs ${j - 1}; any other free lane at most ${j}.`, A.grid('fewest side jumps', D, { hl: Object.fromEntries([0, 1, 2].map(l => [`${l},${i}`, c[l] === Infinity ? 'bad' : c[l] === j - 1 ? 'ok' : 'cur'])) })); }); A.step(`Fewest side jumps: ${Math.min(...c)}.`, A.text('Result', Math.min(...c), 'ok'));
}
A.scenario('Obstacles in every lane', '[0,1,2,3,0]', () => run([0, 1, 2, 3, 0]));
A.scenario('Lane 2 stays free', '[0,1,1,3,3,0]', () => run([0, 1, 1, 3, 3, 0]));
'''),

P(num=1464, slug="maximum-product-of-two-elements-in-an-array", title="Maximum Product of Two Elements in an Array", diff="Easy", topic="Array", cls="MaxProductOfTwo",
idea="All values are at least 1, so the two largest give the best product.",
vname="Track the two largest",
variants=[dict(
name="All pairs",
idea="Compute the product for each pair.",
approach=r'''
**Brute force.** Two nested loops.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaxProductOfTwo {

    public int maxProduct(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) best = Math.max(best, (nums[i] - 1) * (nums[j] - 1));
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Try every pair.', A.arr('nums', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const p = (x - 1) * (y - 1), w = p > b; if (w) b = p; A.step(`(${x} − 1) × (${y} − 1) = ${p}${w ? ', new best' : ''}.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'cur', [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); })); A.step(`Best: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[3,4,5,2]', () => run([3, 4, 5, 2]));
''',
), dict(
name="Sort",
idea="Sort and use the last two elements.",
approach=r'''
**Two largest at the end.** After sorting, they are in the last two places.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class MaxProductOfTwo {

    public int maxProduct(int[] nums) {
        Arrays.sort(nums);
        return (nums[nums.length - 1] - 1) * (nums[nums.length - 2] - 1);
    }
}
''',
trace=r'''
function run(a) {
  A.step('Unsorted numbers.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); const n = a.length; A.step('Sort them.', A.arr('nums', a)); A.step('The two largest are at the end.', A.arr('nums', a, { hl: { [n - 1]: 'ok', [n - 2]: 'ok' } })); const r = (a[n - 1] - 1) * (a[n - 2] - 1); A.step(`(${a[n - 1]} − 1) × (${a[n - 2]} − 1) = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Four numbers', '[3,4,5,2]', () => run([3, 4, 5, 2]));
''',
)],
spec=r'''
Choose two different indices `i` and `j` and return the largest value of `(nums[i] - 1) * (nums[j] - 1)`.

**Example**
```
[3,4,5,2] → 12
[1,5,4,5] → 16
[3,7]     → 12
```

**Constraints**
* `2 <= nums.length <= 500`, `1 <= nums[i] <= 1000`
''',
approach=r'''
**One pass, two variables.** `first >= second` are the two largest values so far. A new maximum pushes the old one to second place; a value in between replaces only the second.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MaxProductOfTwo {

    public int maxProduct(int[] nums) {
        int first = 0, second = 0;
        for (int x : nums) {
            if (x > first) {
                second = first;
                first = x;
            } else if (x > second) second = x;
        }
        return (first - 1) * (second - 1);
    }
}
''',
test=r'''
class MaxProductOfTwoTest {

    private final MaxProductOfTwo solution = new MaxProductOfTwo();

    @Test
    void examples() {
        assertEquals(12, solution.maxProduct(new int[]{3, 4, 5, 2}));
        assertEquals(16, solution.maxProduct(new int[]{1, 5, 4, 5}));
        assertEquals(12, solution.maxProduct(new int[]{3, 7}));
        assertEquals(0, solution.maxProduct(new int[]{1, 1}));
    }
}
''',
trace=r'''
function run(a) {
  let f = 0, s = 0; A.step('Keep the two largest values.', A.arr('nums', a)); a.forEach((x, i) => { let m; if (x > f) { s = f; f = x; m = 'the new largest'; } else if (x > s) { s = x; m = 'the new second largest'; } else m = 'too small'; A.step(`${x} is ${m}.`, A.arr('nums', a, { hl: { [i]: m[0] === 't' && m[1] === 'o' ? 'bad' : 'ok' } }), A.vars({ first: f, second: s || '–' })); }); A.step(`(${f} − 1) × (${s} − 1) = ${(f - 1) * (s - 1)}.`, A.text('Result', (f - 1) * (s - 1), 'ok'));
}
A.scenario('Rising, then falling', '[3,4,5,2]', () => run([3, 4, 5, 2]));
A.scenario('Equal largest values', '[1,5,4,5]', () => run([1, 5, 4, 5]));
'''),

P(num=1335, slug="minimum-difficulty-of-a-job-schedule", title="Minimum Difficulty of a Job Schedule", diff="Hard", topic="Multidimensional DP", cls="JobScheduleDifficulty",
idea="When the last day's hardest job stays the same, extending the day costs nothing; a harder job merges the groups on a stack.",
vname="DP with a monotonic stack",
variants=[dict(
name="Memoless recursion",
idea="Choose where the first day ends and solve the rest.",
approach=r'''
**Try every split.** `best(i, d)` puts jobs `i..j` on the first day, for each possible `j`, and adds the result for the rest with `d - 1` days.

* Time: **O(C(n, d))** — all ways to cut the jobs into `d` days, up to 2^n.
* Space: **O(d)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class JobScheduleDifficulty {

    public int minDifficulty(int[] jobDifficulty, int d) {
        return jobDifficulty.length < d ? -1 : best(jobDifficulty, 0, d);
    }

    private int best(int[] jobs, int i, int d) {
        int hardest = 0, best = Integer.MAX_VALUE;
        for (int j = i; j <= jobs.length - d; j++) {
            hardest = Math.max(hardest, jobs[j]);
            if (d > 1) best = Math.min(best, hardest + best(jobs, j + 1, d - 1));
        }
        return d == 1 ? hardest : best;
    }
}
''',
trace=r'''
function run(a, d) {
  let b = Infinity; A.step(`Cut the jobs into ${d} days in every possible way.`, A.arr('jobs', a)); (function f(i, k, c) { if (k === 1) { const p = [...c, a.length], s = p.map((e, q) => Math.max(...a.slice(q ? p[q - 1] : 0, e))), t = s.reduce((x, y) => x + y), w = t < b; if (w) b = t; const hl = {}; p.forEach((e, q) => { for (let z = q ? p[q - 1] : 0; z < e; z++) hl[z] = ['sel', 'alt', 'cur', 'ok'][q % 4]; }); A.step(`Days ${s.join(' + ')} = ${t}${w ? ', new best' : ''}.`, A.arr('jobs', a, { hl }), A.vars({ best: b })); return; } for (let j = i + 1; j <= a.length - k + 1; j++) f(j, k - 1, [...c, j]); })(0, d, []); A.step(`Smallest total difficulty: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Up and down', '[3,1,4,2,5], d = 3', () => run([3, 1, 4, 2, 5], 3));
''',
), dict(
name="DP over the last day",
idea="For each day and last job, try every first job of that day.",
approach=r'''
**Table by days.** `best[j]` for `t` days is the minimum over the start `i` of the last day: the best for the jobs before `i` in `t - 1` days plus the hardest job in `i..j`. Moving `i` to the left updates the hardest job at once.

* Time: **O(d · n²)** — each day, end and start.
* Space: **O(n)** — one row.
''',
tc="n3", sc="n",
java=r'''
public class JobScheduleDifficulty {

    public int minDifficulty(int[] jobDifficulty, int d) {
        int n = jobDifficulty.length, none = 1_000_000;
        if (n < d) return -1;
        int[] best = new int[n + 1]; // best[j]: the first j jobs
        Arrays.fill(best, none);
        best[0] = 0;
        for (int day = 1; day <= d; day++) {
            for (int j = n; j >= 0; j--) {
                int hardest = 0, b = none;
                for (int i = j; i >= day; i--) {
                    hardest = Math.max(hardest, jobDifficulty[i - 1]);
                    b = Math.min(b, best[i - 1] + hardest);
                }
                best[j] = b;
            }
        }
        return best[n];
    }
}
''',
trace=r'''
function run(a, d) {
  const n = a.length; let b = [0, ...a.map(() => 1e6)]; const sh = r => r.map(x => (x >= 1e6 ? '–' : x)); A.step('best[j] is the smallest sum for the first j jobs.', A.arr('jobs', a), A.arr('best for 0 days', sh(b))); for (let t = 1; t <= d; t++) { const x = new Array(n + 1).fill(1e6); for (let j = t; j <= n; j++) { let h = 0, s = 0; for (let i = j; i >= t; i--) { h = Math.max(h, a[i - 1]); if (b[i - 1] + h < x[j]) { x[j] = b[i - 1] + h; s = i - 1; } } A.step(`${t} day${t > 1 ? 's' : ''}, ${j} job${j > 1 ? 's' : ''}: the last day best starts at job ${s}, total ${x[j]}.`, A.arr('jobs', a, { range: [s, j - 1] }), A.arr(`best for ${t} day${t > 1 ? 's' : ''}`, sh(x), { hl: { [j]: 'ok' } })); } b = x; } A.step(`Smallest total difficulty: ${b[n]}.`, A.text('Result', b[n], 'ok'));
}
A.scenario('Up and down', '[3,1,4,2,5], d = 3', () => run([3, 1, 4, 2, 5], 3));
''',
)],
spec=r'''
Jobs must be done in order, with at least one job on each of `d` days. A day is as hard as its hardest job. Return the smallest sum over all days, or -1 if there are fewer jobs than days.

**Example**
```
[6,5,4,3,2,1], d = 2 → 7
[9,9,9], d = 4       → -1
[1,1,1], d = 3       → 3
```

**Constraints**
* `1 <= jobDifficulty.length <= 300`, `1 <= d <= 10`
''',
approach=r'''
**One row per day.** `next[j]` is the best sum if today ends with job `j`. Either today has only job `j`, or it also includes earlier ones. The stack holds jobs with falling difficulty. If job `j` is harder than the job `i` on top, a day ending at `i` can be extended to `j` for `job[j] - job[i]` more; if the job on top is harder, extending to `j` is free.

* Time: **O(n · d)** — each job is pushed and popped once per day.
* Space: **O(n)** — rows and stack.
''',
tc="n2", sc="n",
java=r'''
public class JobScheduleDifficulty {

    public int minDifficulty(int[] jobDifficulty, int d) {
        int n = jobDifficulty.length;
        if (n < d) return -1;
        int[] best = new int[n], stack = new int[n];
        Arrays.fill(best, 1_000_000);
        for (int day = 0; day < d; day++) {
            int[] next = new int[n];
            int top = -1;
            for (int j = day; j < n; j++) {
                next[j] = (j == 0 ? 0 : best[j - 1]) + jobDifficulty[j];
                if (day > 0 && j == 0) next[j] = 1_000_000;
                while (top >= 0 && jobDifficulty[stack[top]] <= jobDifficulty[j]) {
                    int i = stack[top--];
                    next[j] = Math.min(next[j], next[i] - jobDifficulty[i] + jobDifficulty[j]);
                }
                if (top >= 0) next[j] = Math.min(next[j], next[stack[top]]);
                stack[++top] = j;
            }
            best = next;
            for (int j = 0; j < day; j++) best[j] = 1_000_000;
            if (day == 0) for (int j = 1; j < n; j++) best[j] = Math.max(best[j - 1], jobDifficulty[j]);
        }
        return best[n - 1];
    }
}
''',
test=r'''
class JobScheduleDifficultyTest {

    private final JobScheduleDifficulty solution = new JobScheduleDifficulty();

    @Test
    void examples() {
        assertEquals(7, solution.minDifficulty(new int[]{6, 5, 4, 3, 2, 1}, 2));
        assertEquals(-1, solution.minDifficulty(new int[]{9, 9, 9}, 4));
        assertEquals(3, solution.minDifficulty(new int[]{1, 1, 1}, 3));
        assertEquals(843, solution.minDifficulty(new int[]{11, 111, 22, 222, 33, 333, 44, 444}, 6));
        assertEquals(15, solution.minDifficulty(new int[]{7, 1, 7, 1, 7, 1}, 3));
        assertEquals(5, solution.minDifficulty(new int[]{5}, 1));
    }
}
''',
trace=r'''
function run(a, d) {
  const n = a.length; let b = a.map((_, j) => Math.max(...a.slice(0, j + 1))); const sh = r => r.map(x => (x >= 1e6 ? '–' : x)); A.step('With a single day, the cost is the hardest job so far.', A.arr('jobs', a), A.arr('best for 1 day', b)); for (let t = 2; t <= d; t++) { const x = a.map(() => 1e6), st = []; for (let j = t - 1; j < n; j++) { x[j] = b[j - 1] + a[j]; let s = `job ${j} alone on the last day costs ${b[j - 1]} + ${a[j]} = ${x[j]}`; while (st.length && a[st.at(-1)] <= a[j]) { const i = st.pop(), c = x[i] - a[i] + a[j]; s += `; starting with the day that ended at ${i}: ${c}`; x[j] = Math.min(x[j], c); } if (st.length) { s += `; joining the harder job ${st.at(-1)}: ${x[st.at(-1)]}`; x[j] = Math.min(x[j], x[st.at(-1)]); } st.push(j); A.step(`${t} days, up to job ${j}: ${s}. Best ${x[j]}.`, A.arr('jobs', a, { hl: { ...Object.fromEntries(st.map(i => [i, 'sel'])), [j]: 'cur' } }), A.arr(`best for ${t - 1} day${t > 2 ? 's' : ''}`, sh(b), { hl: { [j - 1]: 'alt' } }), A.arr(`best for ${t} days`, sh(x), { hl: { [j]: 'ok' } })); } b = x; } A.step(`Smallest total difficulty: ${b[n - 1]}.`, A.text('Result', b[n - 1], 'ok'));
}
A.scenario('Falling difficulty', '[6,5,4,3,2,1], d = 2', () => run([6, 5, 4, 3, 2, 1], 2));
A.scenario('Up and down', '[3,1,4,2,5], d = 3', () => run([3, 1, 4, 2, 5], 3));
'''),

P(num=321, slug="create-maximum-number", title="Create Maximum Number", diff="Hard", topic="Monotonic Stack", cls="CreateMaximumNumber",
idea="Decide how many digits come from each array, take the largest subsequence of each, and merge them.",
vname="Best subsequences, then merge",
variants=[dict(
name="Try all selections",
idea="At every step, take any later digit from one of the arrays.",
approach=r'''
**Recursion.** The largest number is the best over all next digits, from either array, followed by the best continuation. Only the largest possible next digit can be right, but it may occur in several places, and all of them are tried.

* Time: **O(2^(m + n))** — many equal digits lead to many branches.
* Space: **O(k)** — recursion depth and the current digits.
''',
tc="exp", sc="n",
java=r'''
public class CreateMaximumNumber {

    private int[] best;

    public int[] maxNumber(int[] nums1, int[] nums2, int k) {
        best = null;
        pick(nums1, 0, nums2, 0, new int[k], 0);
        return best;
    }

    private void pick(int[] a, int i, int[] b, int j, int[] out, int size) {
        int k = out.length;
        if (size == k) {
            if (best == null || Arrays.compare(out, best) > 0) best = out.clone();
            return;
        }
        int spare = a.length - i + b.length - j - (k - size), top = -1;
        for (int x = i; x < a.length && x - i <= spare; x++) top = Math.max(top, a[x]);
        for (int x = j; x < b.length && x - j <= spare; x++) top = Math.max(top, b[x]);
        out[size] = top;
        for (int x = i; x < a.length && x - i <= spare; x++) if (a[x] == top) pick(a, x + 1, b, j, out, size + 1);
        for (int x = j; x < b.length && x - j <= spare; x++) if (b[x] == top) pick(a, i, b, x + 1, out, size + 1);
    }
}
''',
trace=r'''
function run(a, b, k) {
  let best = ''; A.step('The next digit must be the largest that leaves enough digits.', A.arr('nums1', a), A.arr('nums2', b)); (function f(i, j, o, ha, hb) { if (o.length === k) { const w = o > best; if (w) best = o; A.step(`Complete: ${o}${w ? ', the largest so far' : ''}.`, A.arr('nums1', a, { hl: ha }), A.arr('nums2', b, { hl: hb }), A.vars({ best })); return; } const sp = a.length - i + b.length - j - (k - o.length), c = []; for (let x = i; x < a.length && x - i <= sp; x++) c.push([a[x], 0, x]); for (let x = j; x < b.length && x - j <= sp; x++) c.push([b[x], 1, x]); const t = Math.max(...c.map(x => x[0])), g = c.filter(x => x[0] === t); A.step(`After "${o}": the largest possible digit is ${t}, in ${g.length} place${g.length > 1 ? 's' : ''}.`, A.arr('nums1', a, { hl: ha }), A.arr('nums2', b, { hl: hb }), A.vars({ digits: o || '–' })); g.forEach(([, s, x]) => (s ? f(i, x + 1, o + t, ha, { ...hb, [x]: 'ok' }) : f(x + 1, j, o + t, { ...ha, [x]: 'ok' }, hb))); })(0, 0, '', {}, {}); A.step(`Largest number: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two nines', '[3,9] and [8,9], k = 3', () => run([3, 9], [8, 9], 3));
''',
)],
spec=r'''
`nums1` and `nums2` hold the digits of two numbers. Create the largest number with `k` digits taken from both, keeping the order of digits within each array. Return its digits.

**Example**
```
[3,4,6,5], [9,1,2,5,8,3], k = 5 → [9,8,6,5,3]
[6,7], [6,0,4], k = 5           → [6,7,6,0,4]
[3,9], [8,9], k = 3             → [9,8,9]
```

**Constraints**
* `1 <= m, n <= 500`, `1 <= k <= m + n`
''',
approach=r'''
**Three parts.** For every split `i + (k - i)`: the largest subsequence of a given length comes from a falling stack that may only drop as many digits as can be spared. When merging, always take from the array whose *remaining* digits are larger as a whole, because on ties the later digits decide. Keep the largest result.

* Time: **O(k · (m + n + k²))** — for each split two stacks and a merge whose comparisons can take O(k) each.
* Space: **O(m + n + k)** — the subsequences and the result.
''',
tc="n2", sc="n",
java=r'''
public class CreateMaximumNumber {

    public int[] maxNumber(int[] nums1, int[] nums2, int k) {
        int[] best = new int[k];
        for (int i = Math.max(0, k - nums2.length); i <= Math.min(k, nums1.length); i++) {
            int[] c = merge(largest(nums1, i), largest(nums2, k - i));
            if (greater(c, 0, best, 0)) best = c;
        }
        return best;
    }

    /** The largest subsequence of length size. */
    private int[] largest(int[] a, int size) {
        int[] stack = new int[size];
        int top = 0, spare = a.length - size;
        for (int x : a) {
            while (top > 0 && spare > 0 && stack[top - 1] < x) {
                top--;
                spare--;
            }
            if (top < size) stack[top++] = x;
            else spare--;
        }
        return stack;
    }

    private int[] merge(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        for (int k = 0, i = 0, j = 0; k < out.length; k++) out[k] = greater(a, i, b, j) ? a[i++] : b[j++];
        return out;
    }

    private boolean greater(int[] a, int i, int[] b, int j) {
        while (i < a.length && j < b.length && a[i] == b[j]) {
            i++;
            j++;
        }
        return j == b.length || i < a.length && a[i] > b[j];
    }
}
''',
test=r'''
class CreateMaximumNumberTest {

    private final CreateMaximumNumber solution = new CreateMaximumNumber();

    @Test
    void examples() {
        assertArrayEquals(new int[]{9, 8, 6, 5, 3}, solution.maxNumber(new int[]{3, 4, 6, 5}, new int[]{9, 1, 2, 5, 8, 3}, 5));
        assertArrayEquals(new int[]{6, 7, 6, 0, 4}, solution.maxNumber(new int[]{6, 7}, new int[]{6, 0, 4}, 5));
        assertArrayEquals(new int[]{9, 8, 9}, solution.maxNumber(new int[]{3, 9}, new int[]{8, 9}, 3));
        assertArrayEquals(new int[]{0}, solution.maxNumber(new int[]{0}, new int[]{0}, 1));
    }
}
''',
trace=r'''
function run(a, b, k) {
  const L = (x, s) => { const st = []; let sp = x.length - s; for (const v of x) { while (st.length && sp > 0 && st.at(-1) < v) { st.pop(); sp--; } if (st.length < s) st.push(v); else sp--; } return st; }; const S = x => x.map(v => String.fromCharCode(65 + v)).join(''), M = (p, q) => { const o = []; p = p.slice(); q = q.slice(); while (p.length || q.length) o.push((S(p) > S(q) ? p : q).shift()); return o; }; let best = []; A.step(`Choose ${k} digits. Try each way to divide them between the arrays.`, A.arr('nums1', a), A.arr('nums2', b)); for (let i = Math.max(0, k - b.length); i <= Math.min(k, a.length); i++) { const p = L(a, i), q = L(b, k - i); A.step(`${i} from nums1 and ${k - i} from nums2: the largest subsequences.`, A.arr(`largest ${i} of nums1`, p), A.arr(`largest ${k - i} of nums2`, q)); const m = M(p, q), w = S(m) > S(best); if (w) best = m; A.step(`Merged: ${m.join('')}${w ? ', the largest so far' : ', not larger'}.`, A.arr('merged', m, { hl: w ? Object.fromEntries(m.map((_, z) => [z, 'ok'])) : {} }), A.arr('best', best)); } A.step(`Largest number: ${best.join('')}.`, A.arr('Result', best));
}
A.scenario('LeetCode example', 'k = 5', () => run([3, 4, 6, 5], [9, 1, 2, 5, 8, 3], 5));
A.scenario('Ties while merging', '[6,7] and [6,0,4]', () => run([6, 7], [6, 0, 4], 5));
'''),

P(num=781, slug="rabbits-in-forest", title="Rabbits in Forest", diff="Medium", topic="Hashmap", cls="RabbitsInForest",
idea="Rabbits that answer x come in colour groups of x + 1; count how many groups are needed.",
vname="Groups of equal answers",
variants=[dict(
name="Sort and cut into groups",
idea="After sorting, equal answers are together and every x + 1 of them share a colour.",
approach=r'''
**Jump over groups.** At the start of a group with answer `x`, add `x + 1` and skip up to `x` following equal answers.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class RabbitsInForest {

    public int numRabbits(int[] answers) {
        Arrays.sort(answers);
        int rabbits = 0;
        for (int i = 0; i < answers.length; ) {
            int x = answers[i], end = i + x + 1;
            rabbits += x + 1;
            while (i < answers.length && i < end && answers[i] == x) i++;
        }
        return rabbits;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); let n = 0; A.step('Sort the answers.', A.arr('answers', a)); for (let i = 0; i < a.length;) { const x = a[i], s = i; n += x + 1; while (i < a.length && i <= s + x && a[i] === x) i++; A.step(`Positions ${s}${i - 1 > s ? ` to ${i - 1}` : ''} form one group of ${x + 1}${i - s < x + 1 ? `; ${x + 1 - i + s} of them ${x + 1 - i + s > 1 ? 'were' : 'was'} not asked` : ''}.`, A.arr('answers', a, { range: [s, i - 1] }), A.vars({ rabbits: n })); } A.step(`At least ${n} rabbits.`, A.text('Result', n, 'ok'));
}
A.scenario('A group overflows', '[2,1,1,2,1]', () => run([2, 1, 1, 2, 1]));
''',
)],
spec=r'''
Each asked rabbit tells how many other rabbits have its colour. Given the `answers`, return the smallest possible number of rabbits in the forest.

**Example**
```
[1,1,2]    → 5
[10,10,10] → 11
```

**Constraints**
* `1 <= answers.length <= 1000`, `0 <= answers[i] < 1000`
''',
approach=r'''
**Fill a group before opening the next.** A rabbit answering `x` belongs to a colour with `x + 1` rabbits. Up to `x + 1` of them can give this answer. Keep the open places per answer: if one is free, use it; otherwise open a new group, adding `x + 1` rabbits and leaving `x` places.

* Time: **O(n)** — one pass.
* Space: **O(n)** — a counter per answer.
''',
tc="n", sc="n",
java=r'''
public class RabbitsInForest {

    public int numRabbits(int[] answers) {
        MyHashMap<Integer, Integer> places = new MyHashMap<>();
        int rabbits = 0;
        for (int x : answers) {
            int free = places.getOrDefault(x, 0);
            if (free == 0) {
                rabbits += x + 1;
                places.put(x, x);
            } else places.put(x, free - 1);
        }
        return rabbits;
    }
}
''',
test=r'''
class RabbitsInForestTest {

    private final RabbitsInForest solution = new RabbitsInForest();

    @Test
    void examples() {
        assertEquals(5, solution.numRabbits(new int[]{1, 1, 2}));
        assertEquals(11, solution.numRabbits(new int[]{10, 10, 10}));
        assertEquals(5, solution.numRabbits(new int[]{1, 0, 1, 0, 0}));
        assertEquals(11, solution.numRabbits(new int[]{2, 2, 2, 2, 2, 2, 2, 1, 1}));
    }
}
''',
trace=r'''
function run(a) {
  const p = {}; let n = 0; A.step('A rabbit that answers x belongs to a group of x + 1.', A.arr('answers', a)); a.forEach((x, i) => { const o = !p[x]; if (o) { n += x + 1; p[x] = x; } else p[x]--; A.step(o ? `Answer ${x}: open a new group of ${x + 1}; ${x} place${x === 1 ? ' is' : 's are'} still free.` : `Answer ${x}: this rabbit fits into the open group.`, A.arr('answers', a, { hl: { [i]: o ? 'cur' : 'ok' } }), A.map('free places by answer', p), A.vars({ rabbits: n })); }); A.step(`At least ${n} rabbits.`, A.text('Result', n, 'ok'));
}
A.scenario('Two groups', '[1,1,2]', () => run([1, 1, 2]));
A.scenario('A group overflows', '[1,1,1,2,2]', () => run([1, 1, 1, 2, 2]));
'''),

P(num=1636, slug="sort-array-by-increasing-frequency", title="Sort Array by Increasing Frequency", diff="Easy", topic="Sorting", cls="FrequencySort",
idea="Count every value and sort with a comparator: rare values first, larger values first among equals.",
vname="Sort by count, then value",
variants=[dict(
name="Repeatedly pick the rarest",
idea="Find the next value by scanning all counts.",
approach=r'''
**Selection.** With only 201 possible values, use a count array. Again and again choose the value with the smallest count left (the larger one on ties), write it out and mark it as done.

* Time: **O(U²) + O(n)** — `U` is the number of possible values, 201 here.
* Space: **O(U)** — the counts.
''',
tc="n2", sc="1",
java=r'''
public class FrequencySort {

    public int[] frequencySort(int[] nums) {
        int[] count = new int[201], out = new int[nums.length];
        for (int x : nums) count[x + 100]++;
        for (int k = 0; k < out.length; ) {
            int best = -1;
            for (int v = 0; v < 201; v++)
                if (count[v] > 0 && (best < 0 || count[v] <= count[best])) best = v;
            for (; count[best] > 0; count[best]--) out[k++] = best - 100;
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const c = {}, o = []; a.forEach(x => (c[x] = (c[x] || 0) + 1)); A.step('Count each value.', A.arr('nums', a), A.map('count', c)); while (Object.keys(c).length) { const b = Object.keys(c).map(Number).sort((x, y) => c[x] - c[y] || y - x)[0]; for (let i = 0; i < c[b]; i++) o.push(b); A.step(`Smallest count left: ${c[b]}, value ${b}. Write it out.`, A.map('count', c, { hl: String(b) }), A.arr('result', o)); delete c[b]; } A.step('No value is left.', A.arr('Result', o));
}
A.scenario('Tie between two values', '[2,3,1,3,2]', () => run([2, 3, 1, 3, 2]));
''',
)],
spec=r'''
Sort `nums` by increasing frequency of the values. Values with the same frequency are in decreasing order.

**Example**
```
[1,1,2,2,2,3]          → [3,1,1,2,2,2]
[2,3,1,3,2]            → [1,3,3,2,2]
[-1,1,-6,4,5,-6,1,4,1] → [5,-1,4,4,-6,-6,1,1,1]
```

**Constraints**
* `1 <= nums.length <= 100`, `-100 <= nums[i] <= 100`
''',
approach=r'''
**Two keys.** Count with a hash map. Compare two numbers first by count, then by value in reverse.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — counts and boxed numbers.
''',
tc="nlogn", sc="n",
java=r'''
public class FrequencySort {

    public int[] frequencySort(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        List<Integer> list = new ArrayList<>();
        for (int x : nums) {
            count.merge(x, 1, Integer::sum);
            list.add(x);
        }
        list.sort((a, b) -> {
            int byCount = count.get(a) - count.get(b);
            return byCount != 0 ? byCount : b - a;
        });
        return list.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
test=r'''
class FrequencySortTest {

    private final FrequencySort solution = new FrequencySort();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 1, 1, 2, 2, 2}, solution.frequencySort(new int[]{1, 1, 2, 2, 2, 3}));
        assertArrayEquals(new int[]{1, 3, 3, 2, 2}, solution.frequencySort(new int[]{2, 3, 1, 3, 2}));
        assertArrayEquals(new int[]{5, -1, 4, 4, -6, -6, 1, 1, 1}, solution.frequencySort(new int[]{-1, 1, -6, 4, 5, -6, 1, 4, 1}));
    }
}
''',
trace=r'''
function run(a) {
  const c = {}; A.step('Count each value.', A.arr('nums', a)); a.forEach(x => (c[x] = (c[x] || 0) + 1)); A.step('These are the counts.', A.arr('nums', a), A.map('count', c)); const s = a.slice().sort((x, y) => c[x] - c[y] || y - x), v = [...new Set(s)]; const o = []; v.forEach((x, i) => { o.push(...a.filter(y => y === x)); const p = v[i - 1]; A.step(p === undefined ? `${x} is rarest: count ${c[x]}.` : c[p] === c[x] ? `${x} has the same count as ${p} but is smaller: next.` : `${x} occurs ${c[x]} times: next.`, A.map('count', c, { hl: String(x) }), A.arr('result', o, { hl: Object.fromEntries(o.map((y, k) => [k, y === x ? 'ok' : ''])) })); }); A.step('Sorted by frequency.', A.arr('Result', o));
}
A.scenario('Tie between two values', '[2,3,1,3,2]', () => run([2, 3, 1, 3, 2]));
A.scenario('Negative numbers', '9 numbers', () => run([-1, 1, -6, 4, 5, -6, 1, 4, 1]));
'''),

P(num=1027, slug="longest-arithmetic-subsequence", title="Longest Arithmetic Subsequence", diff="Medium", topic="Dynamic Programming", cls="LongestArithmeticSubsequence",
idea="For each element, remember for every difference how long a sequence ending there can be.",
vname="DP by last index and difference",
variants=[dict(
name="Fix the first two elements",
idea="Every pair fixes a difference; scan the rest for the elements that continue it.",
approach=r'''
**Follow each pair.** For `i < j`, the next expected value is known. Walk to the right and take the first match each time.

* Time: **O(n³)** — a scan for every pair.
* Space: **O(1)**
''',
tc="n3", sc="1",
java=r'''
public class LongestArithmeticSubsequence {

    public int longestArithSeqLength(int[] nums) {
        int best = 2;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                int d = nums[j] - nums[i], expected = nums[j] + d, length = 2;
                for (int k = j + 1; k < nums.length; k++) {
                    if (nums[k] != expected) continue;
                    expected += d;
                    length++;
                }
                best = Math.max(best, length);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 2; A.step('Every pair fixes the difference.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const d = a[j] - a[i]; let e = a[j] + d, n = 2; const hl = { [i]: 'cur', [j]: 'cur' }; for (let k = j + 1; k < a.length; k++) if (a[k] === e) { hl[k] = 'ok'; e += d; n++; } b = Math.max(b, n); A.step(`${a[i]}, ${a[j]}: difference ${d}, length ${n}.`, A.arr('nums', a, { hl }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Rising by three', '[9,4,7,2,10]', () => run([9, 4, 7, 2, 10]));
''',
)],
spec=r'''
Return the length of the longest arithmetic subsequence of `nums`: the differences of neighbours are all the same; elements may be skipped.

**Example**
```
[3,6,9,12]          → 4
[9,4,7,2,10]        → 3   (4, 7, 10)
[20,1,15,3,10,5,8]  → 4   (20, 15, 10, 5)
```

**Constraints**
* `2 <= nums.length <= 1000`, `0 <= nums[i] <= 500`
''',
approach=r'''
**Extend by one element.** `length[i][d]` is the longest sequence ending at `i` with difference `d`. Every earlier `j` gives `d = nums[i] - nums[j]` and extends `length[j][d]`, or starts a pair of length 2. Differences lie between -500 and 500, so an array works.

* Time: **O(n²)** — all pairs.
* Space: **O(n · D)** — `D` is the number of possible differences, 1001.
''',
tc="n2", sc="n2",
java=r'''
public class LongestArithmeticSubsequence {

    public int longestArithSeqLength(int[] nums) {
        int[][] length = new int[nums.length][1001]; // sequence length minus 1
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = 0; j < i; j++) {
                int d = nums[i] - nums[j] + 500;
                length[i][d] = Math.max(length[i][d], length[j][d] + 1);
                best = Math.max(best, length[i][d]);
            }
        }
        return best + 1;
    }
}
''',
test=r'''
class LongestArithmeticSubsequenceTest {

    private final LongestArithmeticSubsequence solution = new LongestArithmeticSubsequence();

    @Test
    void examples() {
        assertEquals(4, solution.longestArithSeqLength(new int[]{3, 6, 9, 12}));
        assertEquals(3, solution.longestArithSeqLength(new int[]{9, 4, 7, 2, 10}));
        assertEquals(4, solution.longestArithSeqLength(new int[]{20, 1, 15, 3, 10, 5, 8}));
        assertEquals(3, solution.longestArithSeqLength(new int[]{5, 5, 5}));
    }
}
''',
trace=r'''
function run(a) {
  const L = a.map(() => ({})); let b = 1; A.step('For each element, note the length for every difference.', A.arr('nums', a)); a.forEach((x, i) => { if (!i) return; for (let j = 0; j < i; j++) { const d = x - a[j]; L[i][d] = Math.max(L[i][d] || 0, (L[j][d] || 1) + 1); b = Math.max(b, L[i][d]); } const m = Math.max(...Object.values(L[i])), d = Object.keys(L[i]).find(k => L[i][k] === m), hl = { [i]: 'cur' }; if (m > 2) { let v = x - d; for (let j = i - 1; j >= 0; j--) if (a[j] === v) { hl[j] = 'ok'; v -= d; } } A.step(`Ending at ${x}: ${m > 2 ? `difference ${d} gives length ${m}` : 'only pairs so far'}.`, A.arr('nums', a, { hl }), A.map(`lengths at ${x} by difference`, L[i]), A.vars({ best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Falling by five', '[20,1,15,3,10,5,8]', () => run([20, 1, 15, 3, 10, 5, 8]));
A.scenario('Rising by three', '[9,4,7,2,10]', () => run([9, 4, 7, 2, 10]));
'''),

P(num=845, slug="longest-mountain-in-array", title="Longest Mountain in Array", diff="Medium", topic="Two Pointers", cls="LongestMountain",
idea="From the foot of a slope go up, then down; the next mountain cannot start before this one ends.",
vname="Climb and descend",
variants=[dict(
name="Lengths of both slopes",
idea="Compute for each element how long it rises before and falls after it.",
approach=r'''
**Two passes.** `up[i]` counts rising steps ending at `i`, `down[i]` falling steps starting there. A peak needs both to be positive; its mountain has `up + down + 1` elements.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
''',
tc="n", sc="n",
java=r'''
public class LongestMountain {

    public int longestMountain(int[] arr) {
        int n = arr.length, best = 0;
        int[] up = new int[n], down = new int[n];
        for (int i = 1; i < n; i++) if (arr[i - 1] < arr[i]) up[i] = up[i - 1] + 1;
        for (int i = n - 2; i >= 0; i--) if (arr[i] > arr[i + 1]) down[i] = down[i + 1] + 1;
        for (int i = 0; i < n; i++) if (up[i] > 0 && down[i] > 0) best = Math.max(best, up[i] + down[i] + 1);
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, u = a.map(() => 0), d = a.map(() => 0); A.step('Measure the slopes on both sides of every element.', A.arr('arr', a)); for (let i = 1; i < n; i++) if (a[i - 1] < a[i]) u[i] = u[i - 1] + 1; A.step('Rising steps that end here.', A.arr('arr', a), A.arr('up', u)); for (let i = n - 2; i >= 0; i--) if (a[i] > a[i + 1]) d[i] = d[i + 1] + 1; A.step('Falling steps that start here.', A.arr('arr', a), A.arr('up', u), A.arr('down', d)); let b = 0; a.forEach((x, i) => { if (u[i] && d[i]) { b = Math.max(b, u[i] + d[i] + 1); A.step(`Peak ${x}: ${u[i]} + ${d[i]} + 1 = ${u[i] + d[i] + 1}.`, A.arr('arr', a, { range: [i - u[i], i + d[i]], hl: { [i]: 'ok' } }), A.vars({ best: b })); } }); A.step(`Longest mountain: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two mountains and a plateau', '9 numbers', () => run([1, 3, 2, 2, 4, 6, 5, 3, 0]));
''',
)],
spec=r'''
A mountain has at least 3 elements, rises strictly to a peak and then falls strictly. Return the length of the longest contiguous mountain in `arr`, or 0.

**Example**
```
[2,1,4,7,3,2,5] → 5   (1,4,7,3,2)
[2,2,2]         → 0
```

**Constraints**
* `1 <= arr.length <= 10^4`
''',
approach=r'''
**One walk.** Starting at `foot`, go up while the values rise, then down while they fall. If there were steps in both directions, it is a mountain. Continue at its end, because a new rise can only begin there. If nothing moved, step one ahead.

* Time: **O(n)** — every element is passed a constant number of times.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class LongestMountain {

    public int longestMountain(int[] arr) {
        int best = 0, foot = 0;
        while (foot + 1 < arr.length) {
            int peak = foot;
            while (peak + 1 < arr.length && arr[peak] < arr[peak + 1]) peak++;
            int end = peak;
            while (end + 1 < arr.length && arr[end] > arr[end + 1]) end++;
            if (peak > foot && end > peak) best = Math.max(best, end - foot + 1);
            foot = Math.max(end, foot + 1);
        }
        return best;
    }
}
''',
test=r'''
class LongestMountainTest {

    private final LongestMountain solution = new LongestMountain();

    @Test
    void examples() {
        assertEquals(5, solution.longestMountain(new int[]{2, 1, 4, 7, 3, 2, 5}));
        assertEquals(0, solution.longestMountain(new int[]{2, 2, 2}));
        assertEquals(0, solution.longestMountain(new int[]{1, 2, 3}));
        assertEquals(3, solution.longestMountain(new int[]{0, 1, 0, 1, 0}));
    }
}
''',
trace=r'''
function run(a) {
  let b = 0, f = 0; A.step('Climb up, then go down.', A.arr('arr', a)); while (f + 1 < a.length) { let p = f; while (a[p] < a[p + 1]) p++; let e = p; while (a[e] > a[e + 1]) e++; const ok = p > f && e > p; if (ok) b = Math.max(b, e - f + 1); A.step(ok ? `From ${f} up to the peak at ${p}, down to ${e}: length ${e - f + 1}.` : p > f ? `From ${f} it only rises to ${p}.` : e > p ? `From ${f} it only falls to ${e}.` : `Flat at ${f}: move on.`, A.arr('arr', a, { range: [f, e], hl: { [p]: ok ? 'ok' : 'cur' } }), A.vars({ best: b })); f = Math.max(e, f + 1); } A.step(`Longest mountain: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One mountain', '[2,1,4,7,3,2,5]', () => run([2, 1, 4, 7, 3, 2, 5]));
A.scenario('Two mountains and a plateau', '9 numbers', () => run([1, 3, 2, 2, 4, 6, 5, 3, 0]));
'''),

P(num=1041, slug="robot-bounded-in-circle", title="Robot Bounded In Circle", diff="Medium", topic="Simulation", cls="RobotBoundedInCircle",
idea="After one round the robot stays bounded if it is back at the start or no longer faces north.",
vname="One round is enough",
variants=[dict(
name="Walk four rounds",
idea="After at most four rounds the robot faces north again; then it must be at the start.",
approach=r'''
**Simulate.** One round turns the robot by a multiple of 90°, so four rounds always restore the direction. The robot is bounded exactly if it is then back at the origin.

* Time: **O(n)** — four rounds.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RobotBoundedInCircle {

    public boolean isRobotBounded(String instructions) {
        int[][] step = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
        int x = 0, y = 0, d = 0;
        for (int round = 0; round < 4; round++) {
            for (char c : instructions.toCharArray()) {
                if (c == 'L') d = (d + 3) % 4;
                else if (c == 'R') d = (d + 1) % 4;
                else {
                    x += step[d][0];
                    y += step[d][1];
                }
            }
        }
        return x == 0 && y == 0;
    }
}
''',
trace=r'''
function run(s) {
  const D = [[0, 1, 'north'], [1, 0, 'east'], [0, -1, 'south'], [-1, 0, 'west']]; let x = 0, y = 0, d = 0; const P = ['(0, 0)']; A.step('Walk the instructions four times.', A.chars('instructions', s), A.arr('position after each round', P)); for (let r = 1; r <= 4; r++) { for (const c of s) { if (c === 'L') d = (d + 3) % 4; else if (c === 'R') d = (d + 1) % 4; else { x += D[d][0]; y += D[d][1]; } } P.push(`(${x}, ${y})`); A.step(`After round ${r}: at (${x}, ${y}), facing ${D[d][2]}.`, A.arr('position after each round', P, { hl: { [r]: 'cur' } })); } const o = !x && !y; A.step(o ? 'Back at the start: bounded.' : 'Not at the start: it drifts away.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Turned after a round', '"GGL"', () => run('GGL'));
A.scenario('Drifts away', '"GLGR"', () => run('GLGR'));
''',
)],
spec=r'''
A robot starts at `(0, 0)` facing north. `G` moves one step, `L` and `R` turn by 90°. It repeats the `instructions` forever. Return whether it always stays within some circle.

**Example**
```
"GGLLGG" → true
"GG"     → false
"GL"     → true
```

**Constraints**
* `1 <= instructions.length <= 100`
''',
approach=r'''
**Direction decides.** If the robot is at the origin after one round, it repeats the same path. If it faces another direction, the shift of each round is turned as well, and after two or four rounds the shifts cancel. Only if it still faces north and has moved does it drift away.

* Time: **O(n)** — one round.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RobotBoundedInCircle {

    public boolean isRobotBounded(String instructions) {
        int x = 0, y = 0, dx = 0, dy = 1;
        for (char c : instructions.toCharArray()) {
            if (c == 'G') {
                x += dx;
                y += dy;
            } else {
                int turn = c == 'L' ? 1 : -1, old = dx;
                dx = -dy * turn;
                dy = old * turn;
            }
        }
        return x == 0 && y == 0 || dy != 1;
    }
}
''',
test=r'''
class RobotBoundedInCircleTest {

    private final RobotBoundedInCircle solution = new RobotBoundedInCircle();

    @Test
    void examples() {
        assertTrue(solution.isRobotBounded("GGLLGG"));
        assertFalse(solution.isRobotBounded("GG"));
        assertTrue(solution.isRobotBounded("GL"));
        assertFalse(solution.isRobotBounded("GLRG"));
        assertFalse(solution.isRobotBounded("GLGLGGLGL"));
    }
}
''',
trace=r'''
const W = { '0,1': 'north', '-1,0': 'west', '0,-1': 'south', '1,0': 'east' }, AR = { '0,1': '↑', '-1,0': '←', '0,-1': '↓', '1,0': '→' };
function run(s) {
  let x = 0, y = 0, d = [0, 1]; const seen = { '3,3': 'sel' }, V = () => A.grid('map (start in the middle)', Array.from({ length: 7 }, (_, r) => Array.from({ length: 7 }, (_, c) => (r === 3 - y && c === 3 + x ? AR[d] : ''))), { hl: { ...seen, [`${3 - y},${3 + x}`]: 'cur' } }); A.step('Start in the middle, facing north.', V(), A.chars('instructions', s)); [...s].forEach((c, i) => { if (c === 'G') { x += d[0]; y += d[1]; seen[`${3 - y},${3 + x}`] = 'sel'; } else d = c === 'L' ? [-d[1] || 0, d[0]] : [d[1], -d[0] || 0]; A.step(c === 'G' ? `Go one step ${W[d]}.` : `Turn ${c === 'L' ? 'left' : 'right'}: now facing ${W[d]}.`, V(), A.chars('instructions', s, { hl: { [i]: 'cur' } })); }); const o = !x && !y, r = o || W[d] !== 'north'; A.step(`After one round: at (${x}, ${y}), facing ${W[d]}. ${o ? 'Back at the start' : r ? 'Turned, so later rounds cancel the movement' : 'Same direction, so it moves away for ever'}.`, V(), A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Turned after a round', '"GGL"', () => run('GGL'));
A.scenario('Drifts away', '"GLGR"', () => run('GLGR'));
A.scenario('Back at the start', '"GGLLGG"', () => run('GGLLGG'));
'''),

P(num=1648, slug="sell-diminishing-valued-colored-balls", title="Sell Diminishing-Valued Colored Balls", diff="Medium", topic="Greedy", cls="SellColoredBalls",
idea="Always sell from the largest piles; in sorted order whole levels can be sold at once.",
vname="Lower the highest level",
variants=[dict(
name="Sell one ball at a time",
idea="Take the largest pile from a max-heap for every order.",
approach=r'''
**Heap simulation.** Correct, but the number of orders can be a billion.

* Time: **O(k log n)** — `k` orders.
* Space: **O(n)** — the heap.
''',
tc="exp", sc="n",
java=r'''
public class SellColoredBalls {

    public int maxProfit(int[] inventory, int orders) {
        PriorityQueue<Integer> piles = new PriorityQueue<>(Comparator.reverseOrder());
        for (int x : inventory) piles.add(x);
        long total = 0;
        for (; orders > 0; orders--) {
            int x = piles.poll();
            total += x;
            if (x > 1) piles.add(x - 1);
        }
        return (int) (total % 1_000_000_007);
    }
}
''',
trace=r'''
function run(a, k) {
  const p = a.slice(); let t = 0; A.step('Sell from the largest pile each time.', A.arr('piles', p)); for (let i = 1; i <= k; i++) { const m = p.indexOf(Math.max(...p)); t += p[m]; const v = p[m]--; A.step(`Order ${i}: price ${v}.`, A.arr('piles', p, { hl: { [m]: 'ok' } }), A.vars({ total: t })); } A.step(`Largest total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two piles', '[3,5], 6 orders', () => run([3, 5], 6));
''',
), dict(
name="Binary search on the last price",
idea="Find the lowest price that has to be accepted, then sell everything above it.",
approach=r'''
**Threshold.** Selling all balls with a price of at least `p` takes the sum of `max(0, pile - p + 1)`. Search the smallest `p` for which this does not exceed `orders`, add these series, and sell the remaining orders at price `p - 1`.

* Time: **O(n log V)** — `V` is the largest pile.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class SellColoredBalls {

    public int maxProfit(int[] inventory, int orders) {
        long lo = 1, hi = 1;
        for (int x : inventory) hi = Math.max(hi, x + 1L);
        while (lo < hi) {
            long mid = (lo + hi) >>> 1, count = 0;
            for (int x : inventory) count += Math.max(0, x - mid + 1);
            if (count <= orders) hi = mid;
            else lo = mid + 1;
        }
        long mod = 1_000_000_007, total = 0, left = orders;
        for (int x : inventory) {
            if (x < lo) continue;
            left -= x - lo + 1;
            total = (total + (x + lo) * (x - lo + 1) / 2) % mod;
        }
        return (int) ((total + left * (lo - 1)) % mod);
    }
}
''',
trace=r'''
function run(a, k) {
  let lo = 1, hi = Math.max(...a) + 1; A.step(`Search the lowest price p for which at most ${k} balls cost p or more.`, A.arr('piles', a)); while (lo < hi) { const m = (lo + hi) >> 1, c = a.map(x => Math.max(0, x - m + 1)), n = c.reduce((x, y) => x + y); A.step(`Price ${m} or more: ${n} balls. ${n <= k ? 'Not too many: try lower.' : 'Too many: go higher.'}`, A.arr('piles', a), A.arr('balls sold per pile', c), A.vars({ low: lo, high: hi })); if (n <= k) hi = m; else lo = m + 1; } let t = 0, l = k; a.forEach(x => { for (let v = x; v >= lo; v--) { t += v; l--; } }); A.step(`All balls at ${lo} or more bring ${t}.`, A.vars({ price: lo, total: t, 'orders left': l })); t += l * (lo - 1); A.step(l ? `${l} more at price ${lo - 1}: total ${t}.` : `No orders are left: total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Five piles', '[2,8,4,10,6], 20 orders', () => run([2, 8, 4, 10, 6], 20));
''',
)],
spec=r'''
A ball of a colour is worth the number of balls of that colour still in stock. Return the largest total for selling `orders` balls, modulo `10^9 + 7`.

**Example**
```
inventory = [2,5], orders = 4 → 14   (5 + 4 + 3 + 2)
inventory = [3,5], orders = 6 → 19   (5 + 4 + 3 + 3 + 2 + 2)
```

**Constraints**
* `1 <= inventory.length <= 10^5`, `orders <= min(sum, 10^9)`
''',
approach=r'''
**Sell in layers.** Sort the piles. The `w` largest piles are all at the same height `high` and can go down to the next pile's height `low`. That sells `w · (high - low)` balls at prices from `high` to `low + 1`: an arithmetic series. If fewer orders are left, sell full levels as far as possible and the rest at the next price.

* Time: **O(n log n)** — sorting; then one step per pile.
* Space: **O(1)** — besides sorting.
''',
tc="nlogn", sc="1",
java=r'''
public class SellColoredBalls {

    public int maxProfit(int[] inventory, int orders) {
        Arrays.sort(inventory);
        long mod = 1_000_000_007, total = 0, left = orders;
        int n = inventory.length;
        for (int i = n - 1; left > 0; i--) {
            long width = n - i, high = inventory[i], low = i > 0 ? inventory[i - 1] : 0;
            long levels = Math.min(high - low, left / width);
            long bottom = high - levels;
            total = (total + (high + bottom + 1) * levels / 2 % mod * width) % mod;
            left -= levels * width;
            if (bottom > low) { // not enough orders for another full level
                total = (total + bottom * left) % mod;
                left = 0;
            }
        }
        return (int) total;
    }
}
''',
test=r'''
class SellColoredBallsTest {

    private final SellColoredBalls solution = new SellColoredBalls();

    @Test
    void examples() {
        assertEquals(14, solution.maxProfit(new int[]{2, 5}, 4));
        assertEquals(19, solution.maxProfit(new int[]{3, 5}, 6));
        assertEquals(110, solution.maxProfit(new int[]{2, 8, 4, 10, 6}, 20));
        assertEquals(21, solution.maxProfit(new int[]{1000000000}, 1000000000));
        assertEquals(373219333, solution.maxProfit(new int[]{497978859, 167261111, 483575207, 591815159}, 836556809));
    }
}
''',
trace=r'''
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let t = 0, l = k; const n = a.length; A.step('Sort the piles. The highest pile has the best price.', A.arr('piles', a), A.vars({ orders: l, total: 0 })); const p = a.slice(); for (let i = n - 1; l > 0; i--) { const w = n - i, h = p[i], lo = i ? p[i - 1] : 0, v = Math.min(h - lo, Math.floor(l / w)), b = h - v; if (v) { let s = 0; for (let x = h; x > b; x--) s += x; t += s * w; l -= v * w; for (let q = i; q < n; q++) p[q] = b; A.step(`${w} pile${w > 1 ? 's' : ''} from height ${h} to ${b}: ${v * w} balls for ${s * w}.`, A.arr('piles', p, { hl: Object.fromEntries([...Array(w).keys()].map(q => [n - 1 - q, 'ok'])) }), A.vars({ orders: l, total: t })); } if (b > lo && l) { t += b * l; for (let q = 0; q < l; q++) p[n - 1 - q]--; A.step(`Only ${l} order${l > 1 ? 's' : ''} left: sell at price ${b}, adding ${b * l}.`, A.arr('piles', p, { hl: Object.fromEntries([...Array(l).keys()].map(q => [n - 1 - q, 'cur'])) }), A.vars({ orders: 0, total: t })); l = 0; } } A.step(`Largest total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two piles', '[2,5], 4 orders', () => run([2, 5], 4));
A.scenario('Five piles', '[2,8,4,10,6], 20 orders', () => run([2, 8, 4, 10, 6], 20));
'''),

P(num=2196, slug="create-binary-tree-from-descriptions", title="Create Binary Tree From Descriptions", diff="Medium", topic="Binary Tree General", cls="TreeFromDescriptions",
idea="Create every node once, link parents with children, and the root is the only node that is nobody's child.",
vname="Map from value to node", helpers=["TreeNode"],
variants=[dict(
name="Find the root, then search the children",
idea="Look for the root first, then find the children of each node by scanning the list.",
approach=r'''
**Top down.** The root is the parent that is no child. Building a node searches all descriptions for its children and builds them recursively. Without a map, every node costs a scan.

* Time: **O(n²)** — one scan per node.
* Space: **O(n)** — recursion depth for a chain.
''',
tc="n2", sc="n",
java=r'''
public class TreeFromDescriptions {

    public TreeNode createBinaryTree(int[][] descriptions) {
        int root = descriptions[0][0];
        for (boolean moved = true; moved; ) { // go up to the root
            moved = false;
            for (int[] d : descriptions) {
                if (d[1] == root) {
                    root = d[0];
                    moved = true;
                }
            }
        }
        return build(descriptions, root);
    }

    private TreeNode build(int[][] descriptions, int value) {
        TreeNode node = new TreeNode(value);
        for (int[] d : descriptions) {
            if (d[0] != value) continue;
            if (d[2] == 1) node.left = build(descriptions, d[1]);
            else node.right = build(descriptions, d[1]);
        }
        return node;
    }
}
''',
trace=r'''
function run(D) {
  const L = D.map(d => d.join(',')); let r = D[0][0]; A.step(`Start at ${r} and go up to the root.`, A.arr('descriptions', L)); for (let e; (e = D.findIndex(d => d[1] === r)) >= 0;) { A.step(`${r} is a child of ${D[e][0]}: go up.`, A.arr('descriptions', L, { hl: { [e]: 'cur' } })); r = D[e][0]; } A.step(`${r} is nobody's child: it is the root.`, A.arr('descriptions', L)); const T = A.node(r); (function f(n) { const hl = {}; D.forEach(([p, c, l], i) => { if (p === n.val) { n[l ? 'left' : 'right'] = A.node(c); hl[i] = 'ok'; } }); A.step(Object.keys(hl).length ? `Scan the list for the children of ${n.val}.` : `${n.val} has no children.`, A.arr('descriptions', L, { hl }), A.tree('tree', T, { hl: { [n.id]: 'cur' } })); if (n.left) f(n.left); if (n.right) f(n.right); })(T); A.step('The tree is complete.', A.tree('Result', T));
}
A.scenario('LeetCode example', '5 descriptions', () => run([[20, 15, 1], [20, 17, 0], [50, 20, 1], [50, 80, 0], [80, 19, 1]]));
''',
)],
spec=r'''
Each `descriptions[i] = [parent, child, isLeft]` says that `child` is the left (1) or right (0) child of `parent`. All values are unique. Build the binary tree and return its root.

**Example**
```
[[20,15,1],[20,17,0],[50,20,1],[50,80,0],[80,19,1]] → [50,20,80,15,17,19]
[[1,2,1],[2,3,0],[3,4,1]]                           → [1,2,null,null,3,4]
```

**Constraints**
* up to `10^4` descriptions
''',
approach=r'''
**Nodes on demand.** Look up both values in a map and create missing nodes. Link them, and put the child in a set. The root never appears as a child.

* Time: **O(n)** — constant work per description.
* Space: **O(n)** — map and set.
''',
tc="n", sc="n",
java=r'''
public class TreeFromDescriptions {

    public TreeNode createBinaryTree(int[][] descriptions) {
        MyHashMap<Integer, TreeNode> nodes = new MyHashMap<>();
        MyHashSet<Integer> children = new MyHashSet<>();
        for (int[] d : descriptions) {
            TreeNode parent = nodes.computeIfAbsent(d[0], TreeNode::new), child = nodes.computeIfAbsent(d[1], TreeNode::new);
            if (d[2] == 1) parent.left = child;
            else parent.right = child;
            children.add(d[1]);
        }
        for (int[] d : descriptions) if (!children.contains(d[0])) return nodes.get(d[0]);
        return null;
    }
}
''',
test=r'''
class TreeFromDescriptionsTest {

    private final TreeFromDescriptions solution = new TreeFromDescriptions();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(50, 20, 80, 15, 17, 19)), TreeNode.toList(solution.createBinaryTree(new int[][]{{20, 15, 1}, {20, 17, 0}, {50, 20, 1}, {50, 80, 0}, {80, 19, 1}})));
        assertEquals(TreeNode.toList(TreeNode.of(1, 2, null, null, 3, 4)), TreeNode.toList(solution.createBinaryTree(new int[][]{{1, 2, 1}, {2, 3, 0}, {3, 4, 1}})));
    }
}
''',
trace=r'''
function run(D) {
  const n = {}, ch = new Set(); const V = () => D.map(d => d.join(',')); A.step('Read parent, child, and side (1 = left).', A.arr('descriptions', V())); const roots = () => Object.values(n).filter(x => !ch.has(x.val)); D.forEach(([p, c, l], i) => { n[p] ||= A.node(p); n[c] ||= A.node(c); n[p][l ? 'left' : 'right'] = n[c]; ch.add(c); A.step(`${c} is the ${l ? 'left' : 'right'} child of ${p}.`, A.arr('descriptions', V(), { hl: { [i]: 'cur' } }), roots().map((r, k) => A.tree(roots().length > 1 ? `part ${k + 1}` : 'tree', r, { hl: { [n[p].id]: 'cur', [n[c].id]: 'ok' } }))); }); const r = roots()[0]; A.step(`${r.val} is never a child: it is the root.`, A.tree('Result', r, { hl: { [r.id]: 'ok' } }));
}
A.scenario('LeetCode example', '5 descriptions', () => run([[20, 15, 1], [20, 17, 0], [50, 20, 1], [50, 80, 0], [80, 19, 1]]));
A.scenario('Parts join later', '4 descriptions', () => run([[2, 4, 1], [3, 5, 0], [1, 2, 1], [1, 3, 0]]));
'''),
]
