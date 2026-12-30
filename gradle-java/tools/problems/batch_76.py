PROBLEMS = [
P(num=1221, slug="split-a-string-in-balanced-strings", title="Split a String in Balanced Strings", diff="Easy", topic="Greedy", cls="BalancedSplit",
idea="Whenever as many L as R were read, a part can be closed.",
vname="Cut at every zero",
variants=[dict(
name="Stack of open letters",
idea="Cancel each letter with an opposite one; an empty stack closes a part.",
approach=r'''
**Like matching brackets.** If the top of the stack is the other letter, both disappear. Otherwise, push the letter. The stack only ever holds equal letters, so its size is the balance.

* Time: **O(n)** — each letter is pushed or cancels another one.
* Space: **O(n)** — the stack.
''',
tc="n", sc="n",
java=r'''
public class BalancedSplit {

    public int balancedStringSplit(String s) {
        Deque<Character> open = new ArrayDeque<>();
        int parts = 0;
        for (char c : s.toCharArray()) {
            if (open.isEmpty() || open.peek() == c) open.push(c);
            else open.pop();
            if (open.isEmpty()) parts++;
        }
        return parts;
    }
}
''',
trace=r'''
function run(s) {
  const S = []; let p = 0; A.step('Opposite letters cancel each other.', A.chars('s', s), A.stack('open', S)); [...s].forEach((c, i) => { const q = !S.length || S.at(-1) === c; if (q) S.push(c); else S.pop(); if (!S.length) p++; A.step(q ? `Push ${c}.` : `${c} cancels the top.${S.length ? '' : ' The stack is empty: a part ends.'}`, A.chars('s', s, { hl: { [i]: S.length ? 'cur' : 'ok' } }), A.stack('open', S), A.vars({ parts: p })); }); A.step(`${p} part${p > 1 ? 's' : ''}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two parts', '"RLRRRLLRLL"', () => run('RLRRRLLRLL'));
''',
)],
spec=r'''
The balanced string `s` has equally many `L` and `R`. Split it into as many balanced parts as possible and return their number.

**Example**
```
"RLRRLLRLRL" → 4   (RL, RRLL, RL, RL)
"RLRRRLLRLL" → 2   (RL, RRRLLRLL)
"LLLLRRRR"   → 1
```

**Constraints**
* `2 <= s.length <= 1000`
''',
approach=r'''
**Cut as early as possible.** Count `L` as +1 and `R` as -1. Each time the balance is 0, a balanced part ends. Cutting there is never bad: the rest is balanced too.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BalancedSplit {

    public int balancedStringSplit(String s) {
        int balance = 0, parts = 0;
        for (char c : s.toCharArray()) {
            balance += c == 'L' ? 1 : -1;
            if (balance == 0) parts++;
        }
        return parts;
    }
}
''',
test=r'''
class BalancedSplitTest {

    private final BalancedSplit solution = new BalancedSplit();

    @Test
    void examples() {
        assertEquals(4, solution.balancedStringSplit("RLRRLLRLRL"));
        assertEquals(2, solution.balancedStringSplit("RLRRRLLRLL"));
        assertEquals(1, solution.balancedStringSplit("LLLLRRRR"));
    }
}
''',
trace=r'''
function run(s) {
  let b = 0, p = 0, f = 0; const h = {}; A.step('L counts +1, R counts −1.', A.chars('s', s)); [...s].forEach((c, i) => { b += c === 'L' ? 1 : -1; const z = b === 0, g = f; if (z) { p++; for (let j = f; j <= i; j++) h[j] = p % 2 ? 'ok' : 'alt'; f = i + 1; } A.step(z ? `${c}: balance 0, "${s.slice(g, i + 1)}" is a part.` : `${c}: balance ${b}.`, A.chars('s', s, { hl: { ...h, ...(z ? {} : { [i]: 'cur' }) } }), A.vars({ balance: b, parts: p })); }); A.step(`${p} part${p > 1 ? 's' : ''}.`, A.text('Result', p, 'ok'));
}
A.scenario('Four parts', '"RLRRLLRLRL"', () => run('RLRRLLRLRL'));
A.scenario('Cannot be split', '"LLLRRR"', () => run('LLLRRR'));
'''),

P(num=2270, slug="number-of-ways-to-split-array", title="Number of Ways to Split Array", diff="Medium", topic="Prefix Sum", cls="WaysToSplit",
idea="The right sum is the total minus the left sum.",
vname="Running left sum",
variants=[dict(
name="Add up both sides again",
idea="Compute both sums from the beginning for each split.",
approach=r'''
**Brute force.** Every split goes through the whole array.

* Time: **O(n²)** — `n - 1` splits with `n` additions.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class WaysToSplit {

    public int waysToSplitArray(int[] nums) {
        int ways = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            long difference = 0;
            for (int j = 0; j < nums.length; j++) difference += j <= i ? nums[j] : -nums[j];
            if (difference >= 0) ways++;
        }
        return ways;
    }
}
''',
trace=r'''
function run(a) {
  let w = 0; const S = (x, y) => a.slice(x, y).reduce((p, q) => p + q, 0); A.step('Add up both sides for each split.', A.arr('nums', a)); for (let i = 0; i < a.length - 1; i++) { const l = S(0, i + 1), r = S(i + 1), o = l >= r; if (o) w++; A.step(`After index ${i}: ${l} and ${r}, ${o ? 'valid' : 'not valid'}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, j <= i ? 'ok' : 'alt'])) }), A.vars({ left: l, right: r, ways: w })); } A.step(`${w} valid split${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('With a negative number', '[10,4,-8,7]', () => run([10, 4, -8, 7]));
''',
)],
spec=r'''
A split at index `i` (with `0 <= i < n - 1`) is valid if the sum of the first `i + 1` numbers is at least the sum of the remaining ones. Return the number of valid splits.

**Example**
```
[10,4,-8,7] → 2
[2,3,1,0]   → 2
```

**Constraints**
* `2 <= n <= 10^5`, numbers from `-10^5` to `10^5`
''',
approach=r'''
**Two sums.** Move one number after the other from the right side to the left and compare. The sums can exceed the range of `int`.

* Time: **O(n)** — two passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class WaysToSplit {

    public int waysToSplitArray(int[] nums) {
        long left = 0, right = 0;
        for (int x : nums) right += x;
        int ways = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            left += nums[i];
            right -= nums[i];
            if (left >= right) ways++;
        }
        return ways;
    }
}
''',
test=r'''
class WaysToSplitTest {

    private final WaysToSplit solution = new WaysToSplit();

    @Test
    void examples() {
        assertEquals(2, solution.waysToSplitArray(new int[]{10, 4, -8, 7}));
        assertEquals(2, solution.waysToSplitArray(new int[]{2, 3, 1, 0}));
        assertEquals(0, solution.waysToSplitArray(new int[]{1, 2}));
    }
}
''',
trace=r'''
function run(a) {
  let l = 0, r = a.reduce((x, y) => x + y), w = 0; A.step(`At first, everything is on the right: ${r}.`, A.arr('nums', a), A.vars({ left: l, right: r })); for (let i = 0; i < a.length - 1; i++) { l += a[i]; r -= a[i]; const o = l >= r; if (o) w++; A.step(`Split after index ${i}: ${l} and ${r}, ${o ? 'valid' : 'not valid'}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ left: l, right: r, ways: w })); } A.step(`${w} valid split${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('With a negative number', '[10,4,-8,7]', () => run([10, 4, -8, 7]));
A.scenario('Five numbers', '[2,3,1,0,4]', () => run([2, 3, 1, 0, 4]));
'''),

P(num=421, slug="maximum-xor-of-two-numbers-in-an-array", title="Maximum XOR of Two Numbers in an Array", diff="Medium", topic="Trie", cls="MaximumXor",
idea="In a binary trie, choose the opposite bit at each level whenever it exists.",
vname="Walk against the bits",
variants=[dict(
name="Compare all pairs",
idea="Compute the XOR of every pair.",
approach=r'''
**Brute force.** Simple, but too slow for 200 000 numbers.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumXor {

    public int findMaximumXOR(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < i; j++) best = Math.max(best, nums[i] ^ nums[j]);
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; const W = Math.max(...a).toString(2).length, B = x => [...x.toString(2).padStart(W, '0')]; A.step('Compare each pair.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) { const x = a[i] ^ a[j], o = x > b; b = Math.max(b, x); A.step(`${a[j]} XOR ${a[i]} = ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: 'cur' } }), A.grid('bits and XOR', [B(a[j]), B(a[i]), B(x)], { hl: Object.fromEntries(B(x).flatMap((c, k) => (c === '1' ? [[`2,${k}`, o ? 'ok' : 'sel']] : []))) }), A.vars({ best: b })); } A.step(`Largest XOR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[3,10,5,12]', () => run([3, 10, 5, 12]));
''',
), dict(
name="Bit by bit with a set",
idea="Try to set each bit of the answer, from the highest to the lowest.",
approach=r'''
**Greedy with prefixes.** Assume the next bit can be 1. For this, two number prefixes `p` and `q` with `p XOR q = candidate` must exist, which means that `p XOR candidate` is in the set of prefixes. If not, the bit stays 0.

* Time: **O(31 · n)** — one set per bit.
* Space: **O(n)** — the prefixes of one round.
''',
tc="n", sc="n",
java=r'''
public class MaximumXor {

    public int findMaximumXOR(int[] nums) {
        int best = 0;
        for (int b = 30; b >= 0; b--) {
            int candidate = best >> b | 1; // best has zeros from bit b on
            MyHashSet<Integer> prefixes = new MyHashSet<>();
            for (int x : nums) {
                prefixes.add(x >> b);
                if (!prefixes.contains(x >> b ^ candidate)) continue;
                best |= 1 << b;
                break;
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a, W) {
  const B = (x, w) => x.toString(2).padStart(w, '0'); let b = 0; A.step(`${W} bits are enough for these numbers.`, A.arr('nums', a), A.arr('in binary', a.map(x => B(x, W)))); for (let k = W - 1; k >= 0; k--) { const c = (b >> k) | 1, P = a.map(x => x >> k), w = W - k; let q = null; for (let i = 0; i < a.length && !q; i++) for (let j = 0; j < i; j++) if ((P[i] ^ P[j]) === c) { q = [i, j]; break; } if (q) b |= 1 << k; A.step(q ? `Can the answer begin with ${B(c, w)}? Yes: ${B(P[q[1]], w)} XOR ${B(P[q[0]], w)}.` : `Can the answer begin with ${B(c, w)}? No pair, so this bit is 0.`, A.arr('prefixes', P.map(x => B(x, w)), { hl: q ? { [q[0]]: 'ok', [q[1]]: 'ok' } : {} }), A.vars({ best: B(b, W) })); } A.step(`${B(b, W)} is ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five bits', '[3,10,5,25,2,8]', () => run([3, 10, 5, 25, 2, 8], 5));
''',
)],
spec=r'''
Return the largest value of `nums[i] XOR nums[j]` with `0 <= i <= j < n`.

**Example**
```
[3,10,5,25,2,8]                         → 28   (5 XOR 25)
[14,70,53,83,49,91,36,80,92,51,66,70]   → 127
```

**Constraints**
* `1 <= n <= 2 * 10^5`, `0 <= nums[i] <= 2^31 - 1`
''',
approach=r'''
**Trie of bits.** Insert each number from its highest bit on. The best partner is found by going to the child with the opposite bit at each level: a higher bit in the XOR is worth more than all lower ones together. Only if this child is missing, take the equal bit.

* Time: **O(31 · n)** — 31 levels to insert and to search.
* Space: **O(31 · n)** — up to 31 nodes per number.
''',
tc="n", sc="n",
java=r'''
public class MaximumXor {

    public int findMaximumXOR(int[] nums) {
        int[][] child = new int[31 * nums.length + 1][2];
        int size = 1, best = 0;
        for (int x : nums) {
            int node = 0;
            for (int b = 30; b >= 0; b--) {
                int bit = x >> b & 1;
                if (child[node][bit] == 0) child[node][bit] = size++;
                node = child[node][bit];
            }
            int partner = 0, xor = 0;
            for (int b = 30; b >= 0; b--) {
                int wanted = 1 - (x >> b & 1);
                if (child[partner][wanted] != 0) {
                    xor |= 1 << b;
                    partner = child[partner][wanted];
                } else partner = child[partner][1 - wanted];
            }
            best = Math.max(best, xor);
        }
        return best;
    }
}
''',
test=r'''
class MaximumXorTest {

    private final MaximumXor solution = new MaximumXor();

    @Test
    void examples() {
        assertEquals(28, solution.findMaximumXOR(new int[]{3, 10, 5, 25, 2, 8}));
        assertEquals(127, solution.findMaximumXOR(new int[]{14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70}));
        assertEquals(0, solution.findMaximumXOR(new int[]{7}));
        assertEquals(2147483647, solution.findMaximumXOR(new int[]{0, 2147483647}));
    }
}
''',
trace=r'''
function run(a, W) {
  const R = A.node('·'), B = x => x.toString(2).padStart(W, '0'); let b = 0; A.step(`${W} bits are enough for these numbers. Left child: 0, right child: 1.`, A.arr('nums', a), A.arr('in binary', a.map(B))); for (const x of a) { let n = R; const P = {}; for (const c of B(x)) { const k = c === '0' ? 'left' : 'right'; n[k] ??= A.node(c); n = n[k]; P[n.id] = 'cur'; } A.step(`Insert ${x} = ${B(x)}.`, A.tree('trie', R, { hl: P }), A.vars({ best: b })); if (x === a[0]) continue; n = R; let y = ''; const Q = {}; for (const c of B(x)) { const w = c === '0' ? 'right' : 'left', o = w === 'left' ? 'right' : 'left'; n = n[w] || n[o]; y += n.val; Q[n.id] = n.val !== c ? 'ok' : 'bad'; } const p = parseInt(y, 2); b = Math.max(b, x ^ p); A.step(`Partner for ${B(x)}: ${y} = ${p}, XOR ${x ^ p}. Green levels have the opposite bit.`, A.tree('trie', R, { hl: Q }), A.vars({ best: b })); } A.step(`Largest XOR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four bits', '[3,10,5,12,6]', () => run([3, 10, 5, 12, 6], 4));
A.scenario('Five bits', '[3,10,5,25]', () => run([3, 10, 5, 25], 5));
'''),

P(num=1415, slug="the-k-th-lexicographical-string-of-all-happy-strings-of-length-n", title="The k-th Lexicographical String of All Happy Strings of Length n", diff="Medium", topic="Math", cls="HappyString",
idea="Below every first letter there are equally many strings, so division finds each letter directly.",
vname="Compute each letter",
variants=[dict(
name="Build them in order",
idea="Create the strings in lexicographic order and count down.",
approach=r'''
**Backtracking.** Trying `a`, `b`, `c` in this order produces the strings sorted. Stop at the `k`-th complete one.

* Time: **O(n · 2^n)** — at most all happy strings.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class HappyString {

    private int left;

    public String getHappyString(int n, int k) {
        left = k;
        StringBuilder out = new StringBuilder();
        return build(out, n) ? out.toString() : "";
    }

    private boolean build(StringBuilder out, int n) {
        if (out.length() == n) return --left == 0;
        for (char c = 'a'; c <= 'c'; c++) {
            if (!out.isEmpty() && out.charAt(out.length() - 1) == c) continue;
            out.append(c);
            if (build(out, n)) return true;
            out.setLength(out.length() - 1);
        }
        return false;
    }
}
''',
trace=r'''
function run(n, k) {
  let l = k, r = ''; const D = []; A.step(`Count ${k} strings.`, A.vars({ left: l })); const f = s => { if (s.length === n) { l--; D.push(s); A.step(`${s}${l ? `, ${l} to go` : ' is the one'}.`, A.arr('strings', D, { hl: { [D.length - 1]: l ? 'cur' : 'ok' } }), A.vars({ left: l })); if (!l) { r = s; return true; } return false; } for (const c of 'abc') if (c !== s.at(-1) && f(s + c)) return true; return false; }; f(''); A.step(r ? `${r}.` : 'There are too few strings.', A.text('Result', r || '""', r ? 'ok' : 'bad'));
}
A.scenario('Three letters', 'n = 3, k = 9', () => run(3, 9));
A.scenario('Too few strings', 'n = 2, k = 7', () => run(2, 7));
''',
)],
spec=r'''
A happy string consists only of `a`, `b`, `c` and never has two equal neighbours. Return the `k`-th one of length `n` in lexicographic order, or `""` if there are fewer.

**Example**
```
n = 1, k = 3 → "c"
n = 1, k = 4 → ""
n = 3, k = 9 → "cab"
```

**Constraints**
* `1 <= n <= 10`, `1 <= k <= 100`
''',
approach=r'''
**Blocks of equal size.** The first letter has three choices, all others two. So there are `3 · 2^(n-1)` strings, and each first letter begins a block of `2^(n-1)`. Inside a block, the binary digits of the rest of `k` say at each place whether to take the smaller or the larger allowed letter.

* Time: **O(n)** — one step per letter.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class HappyString {

    public String getHappyString(int n, int k) {
        int block = 1 << n - 1;
        k--;
        if (k >= 3 * block) return "";
        char last = (char) ('a' + k / block);
        StringBuilder out = new StringBuilder().append(last);
        while (out.length() < n) {
            k %= block;
            block /= 2;
            char smaller = last == 'a' ? 'b' : 'a', larger = last == 'c' ? 'b' : 'c';
            last = k < block ? smaller : larger;
            out.append(last);
        }
        return out.toString();
    }
}
''',
test=r'''
class HappyStringTest {

    private final HappyString solution = new HappyString();

    @Test
    void examples() {
        assertEquals("c", solution.getHappyString(1, 3));
        assertEquals("", solution.getHappyString(1, 4));
        assertEquals("cab", solution.getHappyString(3, 9));
        assertEquals("abab", solution.getHappyString(4, 1));
    }
}
''',
trace=r'''
function run(n, k) {
  let b = 1 << (n - 1), q = k - 1; const T = 3 * b; A.step(`${3} · ${b} = ${T} strings of length ${n} exist. Counting from 0, look for number ${q}.`, A.vars({ strings: T, index: q })); if (q >= T) { A.step(`${q} is too large: the last one has number ${T - 1}.`, A.vars({ strings: T, index: q })); A.step('Every first letter has its block.', A.arr('block sizes', [b, b, b])); A.step(`After three blocks, ${T} strings are used up.`, A.vars({ missing: k - T })); A.step('No such string.', A.text('Result', '""', 'bad')); return; } let o = 'abc'[Math.floor(q / b)]; A.step(`Each first letter begins ${b} string${b > 1 ? 's' : ''}: ${q} / ${b} gives ${o}.`, A.arr('blocks', ['a', 'b', 'c'], { hl: { [Math.floor(q / b)]: 'ok' } }), A.chars('string', o)); while (o.length < n) { q %= b; b /= 2; const C = [...'abc'].filter(c => c !== o.at(-1)), i = q < b ? 0 : 1; const p = o.at(-1); o += C[i]; A.step(`After ${p}: ${C[0]} for the first ${b}, ${C[1]} for the next ${b}. Number ${q} gives ${C[i]}.`, A.arr('allowed', C, { hl: { [i]: 'ok' } }), A.chars('string', o, { hl: { [o.length - 1]: 'cur' } }), A.vars({ index: q, 'block size': b })); } A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Four letters', 'n = 4, k = 17', () => run(4, 17));
A.scenario('Too few strings', 'n = 2, k = 7', () => run(2, 7));
'''),

P(num=1814, slug="count-nice-pairs-in-an-array", title="Count Nice Pairs in an Array", diff="Medium", topic="Hashmap", cls="NicePairs",
idea="Move everything that belongs to one index to one side: x − rev(x) must be equal.",
vname="Separate both sides",
variants=[dict(
name="Test all pairs",
idea="Check the condition for each pair directly.",
approach=r'''
**Brute force.** The reversed numbers are computed once in advance.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the reversed numbers.
''',
tc="n2", sc="n",
java=r'''
public class NicePairs {

    public int countNicePairs(int[] nums) {
        int n = nums.length;
        int[] reversed = new int[n];
        for (int i = 0; i < n; i++)
            for (int rest = nums[i]; rest > 0; rest /= 10) reversed[i] = 10 * reversed[i] + rest % 10;
        long pairs = 0;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++) if (nums[i] + reversed[j] == nums[j] + reversed[i]) pairs++;
        return (int) (pairs % 1_000_000_007);
    }
}
''',
trace=r'''
function run(a) {
  const R = a.map(x => +[...String(x)].reverse().join('')); let p = 0; A.step('Reverse all numbers.', A.arr('nums', a), A.arr('reversed', R)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const x = a[i] + R[j], y = a[j] + R[i], o = x === y; if (o) p++; A.step(`${a[i]} + ${R[j]} = ${x}, ${a[j]} + ${R[i]} = ${y}: ${o ? 'nice' : 'not nice'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.arr('reversed', R, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.vars({ pairs: p })); } A.step(`${p} nice pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[42,11,1,97]', () => run([42, 11, 1, 97]));
''',
)],
spec=r'''
`rev(x)` reverses the digits of `x` (rev(120) = 21). Count the pairs `i < j` with `nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])`, modulo `10^9 + 7`.

**Example**
```
[42,11,1,97]     → 2
[13,10,35,24,76] → 4
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^9`
''',
approach=r'''
**Rearranged condition.** It is the same as `nums[i] - rev(nums[i]) == nums[j] - rev(nums[j])`. So compute this difference for each number and count equal ones with a map: each number forms a pair with all earlier ones of the same difference.

* Time: **O(n · d)** — `d` is the number of digits, at most ten.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class NicePairs {

    public int countNicePairs(int[] nums) {
        MyHashMap<Integer, Integer> seen = new MyHashMap<>();
        long pairs = 0;
        for (int x : nums) {
            int reversed = 0;
            for (int rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
            int before = seen.getOrDefault(x - reversed, 0);
            pairs += before;
            seen.put(x - reversed, before + 1);
        }
        return (int) (pairs % 1_000_000_007);
    }
}
''',
test=r'''
class NicePairsTest {

    private final NicePairs solution = new NicePairs();

    @Test
    void examples() {
        assertEquals(2, solution.countNicePairs(new int[]{42, 11, 1, 97}));
        assertEquals(4, solution.countNicePairs(new int[]{13, 10, 35, 24, 76}));
        assertEquals(0, solution.countNicePairs(new int[]{12}));
    }
}
''',
trace=r'''
function run(a) {
  const M = {}, D = a.map(() => ''); let p = 0; A.step('Compute x − rev(x) for each number.', A.arr('nums', a)); a.forEach((x, i) => { const r = +[...String(x)].reverse().join(''), d = x - r, b = M[d] || 0; D[i] = d; p += b; M[d] = b + 1; A.step(`${x} − ${r} = ${d}: ${b} earlier number${b === 1 ? '' : 's'} with the same difference.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('difference', D, { hl: Object.fromEntries(D.map((y, j) => [j, y === d ? 'ok' : ''])) }), A.map('count', M, { hl: d }), A.vars({ pairs: p })); }); A.step(`${p} nice pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[42,11,1,97]', () => run([42, 11, 1, 97]));
A.scenario('Four pairs', '[13,10,35,24,76]', () => run([13, 10, 35, 24, 76]));
'''),

P(num=940, slug="distinct-subsequences-ii", title="Distinct Subsequences II", diff="Hard", topic="Dynamic Programming", cls="DistinctSubsequences",
idea="All subsequences that end with a letter are replaced when this letter appears again.",
vname="Count by last letter",
variants=[dict(
name="Collect them in a set",
idea="Build all subsequences and let a set remove the duplicates.",
approach=r'''
**Brute force.** For each letter, take a copy of the set and append the letter to every string. The empty string is removed at the end.

* Time: **O(n · 2^n)** — up to `2^n` strings.
* Space: **O(n · 2^n)** — the set.
''',
tc="exp", sc="exp",
java=r'''
public class DistinctSubsequences {

    public int distinctSubseqII(String s) {
        MyHashSet<String> all = new MyHashSet<>();
        all.add("");
        for (char c : s.toCharArray()) {
            List<String> longer = new ArrayList<>();
            for (String t : all) longer.add(t + c);
            for (String t : longer) all.add(t);
        }
        return (all.size() - 1) % 1_000_000_007;
    }
}
''',
trace=r'''
function run(s) {
  const S = new Set(['']); const V = h => A.arr('set', [...S].map(x => x || 'empty'), { noIdx: true, hl: h }); A.step('Begin with the empty string.', A.chars('s', s), V({})); [...s].forEach((c, i) => { const b = S.size, a = [...S].map(x => x + c); a.forEach(x => S.add(x)); A.step(`${c}: ${a.length} strings are built, ${S.size - b} of them are new.`, A.chars('s', s, { hl: { [i]: 'cur' } }), V(Object.fromEntries([...Array(S.size - b).keys()].map(k => [b + k, 'ok'])))); }); A.step('Without the empty string.', A.vars({ strings: S.size - 1 })); A.step(`${S.size - 1} different subsequences.`, A.text('Result', S.size - 1, 'ok'));
}
A.scenario('A letter comes back', '"aba"', () => run('aba'));
''',
)],
spec=r'''
Return the number of different non-empty subsequences of `s`, modulo `10^9 + 7`.

**Example**
```
"abc" → 7
"aba" → 6   (a, b, ab, ba, aa, aba)
"aaa" → 3
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters
''',
approach=r'''
**Endings.** `ends[c]` is the number of different subsequences that end with `c`. For a new letter `c`, append it to every subsequence so far and to the empty one: `total + 1` strings. Every old string ending with `c` is among them, so this value replaces the old one instead of being added.

* Time: **O(n)** — constant work per letter.
* Space: **O(1)** — 26 values and the total.
''',
tc="n", sc="1",
java=r'''
public class DistinctSubsequences {

    public int distinctSubseqII(String s) {
        final int mod = 1_000_000_007;
        long[] ends = new long[26];
        long total = 0;
        for (char c : s.toCharArray()) {
            long now = (total + 1) % mod;
            total = (total + now - ends[c - 'a'] + mod) % mod;
            ends[c - 'a'] = now;
        }
        return (int) total;
    }
}
''',
test=r'''
class DistinctSubsequencesTest {

    private final DistinctSubsequences solution = new DistinctSubsequences();

    @Test
    void examples() {
        assertEquals(7, solution.distinctSubseqII("abc"));
        assertEquals(6, solution.distinctSubseqII("aba"));
        assertEquals(3, solution.distinctSubseqII("aaa"));
    }
}
''',
trace=r'''
function run(s) {
  const E = {}, S = new Set(); let t = 0; A.step('Count the subsequences by their last letter.', A.chars('s', s)); [...s].forEach((c, i) => { const n = t + 1, o = E[c] || 0; t = t + n - o; E[c] = n; [...S, ''].forEach(x => S.add(x + c)); A.step(`${c}: append it to all ${n - 1} strings and to the empty one: ${n} ending with ${c}${o ? `, replacing the old ${o}` : ''}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('ending with', E, { hl: c }), A.arr('all strings', [...S].sort((x, y) => x.length - y.length || (x < y ? -1 : 1)), { noIdx: true }), A.vars({ total: t })); }); A.step(`${t} different subsequences.`, A.text('Result', t, 'ok'));
}
A.scenario('A letter comes back', '"abac"', () => run('abac'));
A.scenario('Only equal letters', '"aaa"', () => run('aaa'));
'''),

P(num=1339, slug="maximum-product-of-splitted-binary-tree", title="Maximum Product of Splitted Binary Tree", diff="Medium", topic="Binary Tree DFS", cls="MaximumSplitProduct",
idea="Removing the edge above a node separates exactly its subtree.",
vname="All subtree sums", helpers=["TreeNode"],
variants=[dict(
name="Sum every part again",
idea="Compute the sum of the subtree from the beginning for each edge.",
approach=r'''
**Brute force.** Go to each node and add up its subtree with a separate recursion.

* Time: **O(n²)** — in a chain, all sums together take quadratic time; O(n log n) in a balanced tree.
* Space: **O(n)** — recursion depth in the worst case.
''',
tc="n2", sc="n",
java=r'''
public class MaximumSplitProduct {

    private long best;

    public int maxProduct(TreeNode root) {
        best = 0;
        visit(root, sum(root));
        return (int) (best % 1_000_000_007);
    }

    private void visit(TreeNode node, long total) {
        if (node == null) return;
        long part = sum(node);
        best = Math.max(best, part * (total - part));
        visit(node.left, total);
        visit(node.right, total);
    }

    private long sum(TreeNode node) {
        return node == null ? 0 : node.val + sum(node.left) + sum(node.right);
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a); let b = 0, w = 0; const s = n => { if (!n) return 0; w++; return n.val + s(n.left) + s(n.right); }; const t = s(R); A.step(`The whole tree has the sum ${t}.`, A.tree('tree', R)); const f = n => { if (!n) return; if (n !== R) { const h = {}; (function g(m) { if (!m) return; h[m.id] = 'ok'; g(m.left); g(m.right); })(n); const p = s(n); b = Math.max(b, p * (t - p)); A.step(`Cut above ${n.val}: ${p} · ${t - p} = ${p * (t - p)}.`, A.tree('tree', R, { hl: h }), A.vars({ best: b, 'visited nodes': w })); } f(n.left); f(n.right); }; f(R); A.step(`Largest product ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Complete tree', '6 nodes', () => run([1, 2, 3, 4, 5, 6]));
''',
)],
spec=r'''
Remove one edge of a binary tree. Return the largest product of the sums of both parts, modulo `10^9 + 7` (first maximize, then take the remainder).

**Example**
```
[1,2,3,4,5,6]                   → 110   (11 · 10)
[1,null,2,3,4,null,null,5,6]    → 90    (15 · 6)
```

**Constraints**
* `2` to `5 * 10^4` nodes, values from `1` to `10^4`
''',
approach=r'''
**One traversal, then compare.** A post-order traversal gives the sum of each subtree; the last one is the total. For each sum `p`, the other part has `total - p`. The largest product is at most about `6 · 10^16` and fits into a `long`.

* Time: **O(n)** — one traversal and one pass over the sums.
* Space: **O(n)** — the list of sums.
''',
tc="n", sc="n",
java=r'''
public class MaximumSplitProduct {

    public int maxProduct(TreeNode root) {
        List<Integer> sums = new ArrayList<>();
        long total = sum(root, sums), best = 0;
        for (int part : sums) best = Math.max(best, part * (total - part));
        return (int) (best % 1_000_000_007);
    }

    private int sum(TreeNode node, List<Integer> sums) {
        if (node == null) return 0;
        int s = node.val + sum(node.left, sums) + sum(node.right, sums);
        sums.add(s);
        return s;
    }
}
''',
test=r'''
class MaximumSplitProductTest {

    private final MaximumSplitProduct solution = new MaximumSplitProduct();

    @Test
    void examples() {
        assertEquals(110, solution.maxProduct(TreeNode.of(1, 2, 3, 4, 5, 6)));
        assertEquals(90, solution.maxProduct(TreeNode.of(1, null, 2, 3, 4, null, null, 5, 6)));
        assertEquals(1, solution.maxProduct(TreeNode.of(1, 1)));
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), S = [], D = {}; A.step('First compute the sum of each subtree.', A.tree('tree', R)); const f = n => { if (!n) return 0; const s = n.val + f(n.left) + f(n.right); S.push([s, n]); D[n.id] = 'ok'; A.step(`Subtree of ${n.val}: sum ${s}.`, A.tree('tree', R, { hl: { ...D, [n.id]: 'cur' } }), A.arr('sums', S.map(x => x[0]))); return s; }; const t = f(R); let b = 0, y = null; S.forEach(([s, n], i) => { const p = s * (t - s); if (p > b) { b = p; y = n; } if (n !== R) A.step(`${s} · ${t - s} = ${p}.`, A.arr('sums', S.map(x => x[0]), { hl: { [i]: 'cur' } }), A.vars({ total: t, best: b })); }); const h = {}; (function g(n) { if (!n) return; h[n.id] = 'ok'; g(n.left); g(n.right); })(y); A.step(`Cut off the subtree of ${y.val}: ${b}.`, A.tree('tree', R, { hl: h }), A.text('Result', b, 'ok'));
}
A.scenario('Complete tree', '6 nodes', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Leaning to the right', '6 nodes', () => run([1, null, 2, 3, 4, null, null, 5, 6]));
'''),

P(num=1288, slug="remove-covered-intervals", title="Remove Covered Intervals", diff="Medium", topic="Intervals", cls="CoveredIntervals",
idea="With rising starts, an interval is covered exactly if its end is not beyond the farthest end so far.",
vname="Sort, then one pass",
variants=[dict(
name="Compare all pairs",
idea="Look for a covering interval for each one.",
approach=r'''
**Brute force.** Since all intervals are different, two of them never cover each other.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class CoveredIntervals {

    public int removeCoveredIntervals(int[][] intervals) {
        int left = 0;
        for (int[] a : intervals) {
            boolean covered = false;
            for (int[] b : intervals) covered |= a != b && b[0] <= a[0] && a[1] <= b[1];
            if (!covered) left++;
        }
        return left;
    }
}
''',
trace=r'''
function run(I) {
  const L = I.map(x => `${x[0]}–${x[1]}`); let c = 0; A.step('Who covers whom?', A.arr('intervals', L)); I.forEach((a, i) => { const j = I.findIndex((b, k) => k !== i && b[0] <= a[0] && a[1] <= b[1]); if (j < 0) c++; A.step(j < 0 ? `${L[i]} is not covered.` : `${L[i]} is covered by ${L[j]}.`, A.arr('intervals', L, { hl: { [i]: j < 0 ? 'ok' : 'bad', [j]: 'alt' } }), A.vars({ left: c })); }); A.step(`${c} interval${c > 1 ? 's' : ''} left.`, A.text('Result', c, 'ok'));
}
A.scenario('One is covered', '3 intervals', () => run([[1, 4], [3, 6], [2, 8]]));
''',
)],
spec=r'''
Interval `[a,b)` is covered by `[c,d)` if `c <= a` and `b <= d`. Remove all covered intervals and return how many are left. All intervals are different.

**Example**
```
[[1,4],[3,6],[2,8]] → 2
[[1,4],[2,3]]       → 1
```

**Constraints**
* `1 <= n <= 1000`
''',
approach=r'''
**Order of sorting.** Sort by start; for equal starts, the longer interval comes first, because it covers the others. Then each interval that ends later than all before it is not covered.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class CoveredIntervals {

    public int removeCoveredIntervals(int[][] intervals) {
        int[][] sorted = intervals.clone();
        Arrays.sort(sorted, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int left = 0, end = 0;
        for (int[] interval : sorted) {
            if (interval[1] <= end) continue;
            end = interval[1];
            left++;
        }
        return left;
    }
}
''',
test=r'''
class CoveredIntervalsTest {

    private final CoveredIntervals solution = new CoveredIntervals();

    @Test
    void examples() {
        assertEquals(2, solution.removeCoveredIntervals(new int[][]{{1, 4}, {3, 6}, {2, 8}}));
        assertEquals(1, solution.removeCoveredIntervals(new int[][]{{1, 4}, {2, 3}}));
        assertEquals(1, solution.removeCoveredIntervals(new int[][]{{1, 2}, {1, 4}, {3, 4}}));
        assertEquals(2, solution.removeCoveredIntervals(new int[][]{{1, 3}, {3, 5}}));
    }
}
''',
trace=r'''
function run(I) {
  const L = J => J.map(x => `${x[0]}–${x[1]}`), S = I.slice().sort((a, b) => a[0] - b[0] || b[1] - a[1]), h = {}; let c = 0, e = 0; A.step('The intervals.', A.arr('intervals', L(I))); A.step('Sort by start; for equal starts, the longer one first.', A.arr('sorted', L(S))); S.forEach((x, i) => { const o = x[1] > e; if (o) { e = x[1]; c++; } h[i] = o ? 'ok' : 'bad'; A.step(o ? `${L([x])}: reaches farther than all before, stays.` : `${L([x])}: ends within ${e}, covered.`, A.arr('sorted', L(S), { hl: h }), A.vars({ 'farthest end': e, left: c })); }); A.step(`${c} interval${c > 1 ? 's' : ''} left.`, A.text('Result', c, 'ok'));
}
A.scenario('One is covered', '3 intervals', () => run([[1, 4], [3, 6], [2, 8]]));
A.scenario('Equal starts', '4 intervals', () => run([[1, 2], [1, 4], [3, 4], [2, 7]]));
'''),

P(num=1711, slug="count-good-meals", title="Count Good Meals", diff="Medium", topic="Hash Map", cls="GoodMeals",
idea="Only 22 sums are possible, so ask the map for each missing partner.",
vname="Look up every power of two",
variants=[dict(
name="Test all pairs",
idea="Add up each pair and test for a power of two.",
approach=r'''
**Brute force.** A positive number is a power of two if `sum & (sum - 1)` is 0, because then only one bit is set.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class GoodMeals {

    public int countPairs(int[] deliciousness) {
        long meals = 0;
        for (int i = 0; i < deliciousness.length; i++) {
            for (int j = 0; j < i; j++) {
                int sum = deliciousness[i] + deliciousness[j];
                if (sum > 0 && (sum & sum - 1) == 0) meals++;
            }
        }
        return (int) (meals % 1_000_000_007);
    }
}
''',
trace=r'''
function run(a) {
  let t = 0; A.step('Add up each pair.', A.arr('values', a)); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) { const s = a[i] + a[j], o = s > 0 && !(s & (s - 1)); if (o) t++; A.step(`${a[j]} + ${a[i]} = ${s}, in binary ${s.toString(2)}: ${o ? 'a power of two' : 'no power of two'}.`, A.arr('values', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.vars({ meals: t })); } A.step(`${t} good meals.`, A.text('Result', t, 'ok'));
}
A.scenario('Different values', '[1,3,5,7,9]', () => run([1, 3, 5, 7, 9]));
''',
)],
spec=r'''
Two different items form a good meal if the sum of their values is a power of two. Return the number of good meals modulo `10^9 + 7`; items with equal values count separately.

**Example**
```
[1,3,5,7,9]     → 4
[1,1,1,3,3,3,7] → 15
```

**Constraints**
* `1 <= n <= 10^5`, values from `0` to `2^20`
''',
approach=r'''
**Like Two Sum, 22 times.** The largest sum is `2^21`, so the powers `2^0 … 2^21` are candidates. For each value, look up how many earlier items have the value `power - x`, then add the value to the map.

* Time: **O(22 · n)** — 22 lookups per item.
* Space: **O(n)** — the map.
''',
tc="n", sc="n",
java=r'''
public class GoodMeals {

    public int countPairs(int[] deliciousness) {
        MyHashMap<Integer, Integer> seen = new MyHashMap<>();
        long meals = 0;
        for (int x : deliciousness) {
            for (int power = 1; power <= 1 << 21; power *= 2) meals += seen.getOrDefault(power - x, 0);
            seen.merge(x, 1, Integer::sum);
        }
        return (int) (meals % 1_000_000_007);
    }
}
''',
test=r'''
class GoodMealsTest {

    private final GoodMeals solution = new GoodMeals();

    @Test
    void examples() {
        assertEquals(4, solution.countPairs(new int[]{1, 3, 5, 7, 9}));
        assertEquals(15, solution.countPairs(new int[]{1, 1, 1, 3, 3, 3, 7}));
        assertEquals(1, solution.countPairs(new int[]{0, 1}));
        assertEquals(1, solution.countPairs(new int[]{1048576, 1048576}));
    }
}
''',
trace=r'''
function run(a) {
  const M = {}; let t = 0; A.step('For each item, look for a partner with a sum of 1, 2, 4, 8, 16, …', A.arr('values', a)); a.forEach((x, i) => { const F = []; let n = 0; for (let p = 1; p <= 2 * Math.max(...a) * 2; p *= 2) { const c = M[p - x] || 0; if (c) { F.push(`${c} · ${p - x} for ${p}`); n += c; } } t += n; M[x] = (M[x] || 0) + 1; A.step(`${x}: ${F.length ? F.join(', ') : 'no partner yet'}.`, A.arr('values', a, { hl: { [i]: 'cur' } }), A.map('count', M, { hl: x }), A.vars({ meals: t })); }); A.step(`${t} good meals.`, A.text('Result', t, 'ok'));
}
A.scenario('Different values', '[1,3,5,7,9]', () => run([1, 3, 5, 7, 9]));
A.scenario('Equal values', '[1,1,1,3,3,3,7]', () => run([1, 1, 1, 3, 3, 3, 7]));
'''),

P(num=390, slug="elimination-game", title="Elimination Game", diff="Medium", topic="Math", cls="EliminationGame",
idea="After each round, the rest is described by its first number, the step and the count.",
vname="Track only the first number",
variants=[dict(
name="Remove them really",
idea="Keep the list and build the next one in each round.",
approach=r'''
**Simulation.** A round from the right is a round on the reversed list. The lists get shorter by half, so the total work is `n + n/2 + n/4 + …`.

* Time: **O(n)** — less than `2n` steps together.
* Space: **O(n)** — the list.
''',
tc="n", sc="n",
java=r'''
public class EliminationGame {

    public int lastRemaining(int n) {
        int[] list = new int[n];
        for (int i = 0; i < n; i++) list[i] = i + 1;
        int count = n;
        while (count > 1) {
            count /= 2;
            int[] next = new int[count]; // written in reverse, so the next round starts on the left again
            for (int i = 0; i < count; i++) next[count - 1 - i] = list[2 * i + 1];
            list = next;
        }
        return list[0];
    }
}
''',
trace=r'''
function run(n) {
  let L = [...Array(n).keys()].map(i => i + 1); A.step(`Numbers 1 to ${n}.`, A.arr('list', L, { noIdx: true })); while (L.length > 1) { A.step('Remove the first number and every second one after it.', A.arr('list', L, { noIdx: true, hl: Object.fromEntries(L.map((_, i) => [i, i % 2 ? 'ok' : 'bad'])) })); L = L.filter((_, i) => i % 2).reverse(); if (L.length > 1) A.step('Reverse the rest for the next round.', A.arr('list', L, { noIdx: true })); } A.step(`${L[0]} is left.`, A.text('Result', L[0], 'ok'));
}
A.scenario('Odd count', 'n = 9', () => run(9));
''',
)],
spec=r'''
From the list `1 … n`, remove the first number and every second one after it, from left to right. Then do the same from right to left, and so on, until one number is left. Return it.

**Example**
```
n = 9 → 6
n = 1 → 1
```

**Constraints**
* `1 <= n <= 10^9`
''',
approach=r'''
**Arithmetic sequence.** The remaining numbers always have equal distances. The first number changes if the round starts on the left, or if it starts on the right and the count is odd (then the first one is hit too). In these cases, it moves by one step. After each round, the step doubles and the count is halved.

* Time: **O(log n)** — half of the numbers disappear in each round.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class EliminationGame {

    public int lastRemaining(int n) {
        int first = 1, step = 1;
        boolean fromLeft = true;
        for (int count = n; count > 1; count /= 2) {
            if (fromLeft || count % 2 == 1) first += step;
            step *= 2;
            fromLeft = !fromLeft;
        }
        return first;
    }
}
''',
test=r'''
class EliminationGameTest {

    private final EliminationGame solution = new EliminationGame();

    @Test
    void examples() {
        assertEquals(6, solution.lastRemaining(9));
        assertEquals(1, solution.lastRemaining(1));
        assertEquals(8, solution.lastRemaining(10));
        assertEquals(54, solution.lastRemaining(100));
    }
}
''',
trace=r'''
function run(n) {
  let f = 1, s = 1, c = n, l = true, L = [...Array(n).keys()].map(i => i + 1); const V = () => A.vars({ first: f, step: s, count: c }); A.step(`Numbers 1 to ${n}.`, A.arr('list', L, { noIdx: true }), V()); while (c > 1) { const h = {}; L.forEach((_, i) => { if ((l ? i : c - 1 - i) % 2 === 0) h[i] = 'bad'; }); A.step(`Remove from the ${l ? 'left' : 'right'}.`, A.arr('list', L, { noIdx: true, hl: h }), V()); const m = l || c % 2 === 1; if (m) f += s; L = L.filter((_, i) => !(i in h)); s *= 2; c = Math.floor(c / 2); A.step(`The first number ${m ? 'moved' : 'did not change, because the count was even'}. The step doubles.`, A.arr('list', L, { noIdx: true, hl: { 0: 'ok' } }), V()); l = !l; } A.step(`${f} is left.`, A.text('Result', f, 'ok'));
}
A.scenario('Odd count', 'n = 9', () => run(9));
A.scenario('Even count', 'n = 14', () => run(14));
'''),

P(num=766, slug="toeplitz-matrix", title="Toeplitz Matrix", diff="Easy", topic="Matrix", cls="ToeplitzMatrix",
idea="If every cell equals its upper left neighbour, each diagonal has one value.",
vname="Compare with the upper left neighbour",
variants=[dict(
name="One value per diagonal",
idea="Store the first value of each diagonal and compare all others with it.",
approach=r'''
**Diagonal number.** All cells of a diagonal have the same `row - column`. With `n - 1` added, this is an index into an array.

* Time: **O(m · n)** — each cell once.
* Space: **O(m + n)** — one entry per diagonal.
''',
tc="n2", sc="n",
java=r'''
public class ToeplitzMatrix {

    public boolean isToeplitzMatrix(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        Integer[] value = new Integer[m + n - 1];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int d = r - c + n - 1;
                if (value[d] == null) value[d] = matrix[r][c];
                else if (value[d] != matrix[r][c]) return false;
            }
        }
        return true;
    }
}
''',
trace=r'''
function run(M) {
  const n = M[0].length, V = new Array(M.length + n - 1).fill(''); A.step('Diagonal number: row − column + width − 1.', A.grid('matrix', M), A.grid('diagonal', M.map((r, i) => r.map((_, j) => i - j + n - 1)))); for (let r = 0; r < M.length; r++) for (let c = 0; c < n; c++) { const d = r - c + n - 1, e = V[d] === '', o = e || V[d] === M[r][c]; if (e) V[d] = M[r][c]; A.step(`${M[r][c]} on diagonal ${d}: ${e ? 'first value' : o ? 'equal' : `different from ${V[d]}`}.`, A.grid('matrix', M, { hl: { [`${r},${c}`]: o ? 'ok' : 'bad' } }), A.arr('value of the diagonal', V, { hl: { [d]: o ? 'ok' : 'bad' } })); if (!o) { A.step('Not Toeplitz.', A.text('Result', false, 'bad')); return; } } A.step('Every diagonal has one value.', A.text('Result', true, 'ok'));
}
A.scenario('Toeplitz', '3 × 4', () => run([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]));
A.scenario('Different values', '2 × 3', () => run([[1, 2, 3], [2, 1, 5]]));
''',
)],
spec=r'''
A matrix is Toeplitz if all diagonals from the upper left to the lower right contain equal values. Return whether this is the case.

**Example**
```
[[1,2,3,4],[5,1,2,3],[9,5,1,2]] → true
[[1,2],[2,2]]                   → false
```

**Constraints**
* up to `20 × 20` values
''',
approach=r'''
**Local test.** Equality passes along a diagonal from cell to cell, so comparing neighbours is enough. Row by row, only the previous row is needed, which also helps if the matrix does not fit into memory.

* Time: **O(m · n)** — one comparison per cell.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ToeplitzMatrix {

    public boolean isToeplitzMatrix(int[][] matrix) {
        for (int r = 1; r < matrix.length; r++)
            for (int c = 1; c < matrix[0].length; c++) if (matrix[r][c] != matrix[r - 1][c - 1]) return false;
        return true;
    }
}
''',
test=r'''
class ToeplitzMatrixTest {

    private final ToeplitzMatrix solution = new ToeplitzMatrix();

    @Test
    void examples() {
        assertTrue(solution.isToeplitzMatrix(new int[][]{{1, 2, 3, 4}, {5, 1, 2, 3}, {9, 5, 1, 2}}));
        assertFalse(solution.isToeplitzMatrix(new int[][]{{1, 2}, {2, 2}}));
        assertTrue(solution.isToeplitzMatrix(new int[][]{{7}}));
    }
}
''',
trace=r'''
function run(M) {
  A.step('Compare each cell with its upper left neighbour.', A.grid('matrix', M)); const D = {}; for (let r = 1; r < M.length; r++) for (let c = 1; c < M[0].length; c++) { const o = M[r][c] === M[r - 1][c - 1]; A.step(`${M[r][c]} in row ${r}, column ${c}; upper left ${M[r - 1][c - 1]}: ${o ? 'equal' : 'different'}.`, A.grid('matrix', M, { hl: { ...D, [`${r},${c}`]: o ? 'ok' : 'bad', [`${r - 1},${c - 1}`]: o ? 'ok' : 'bad' } })); D[`${r},${c}`] = 'sel'; if (!o) { A.step('This diagonal has different values.', A.grid('matrix', M)); A.step('Not Toeplitz.', A.text('Result', false, 'bad')); return; } } A.step('Every diagonal has one value.', A.text('Result', true, 'ok'));
}
A.scenario('Toeplitz', '3 × 4', () => run([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]));
A.scenario('Different values', '2 × 3', () => run([[1, 2, 3], [2, 1, 5]]));
'''),

P(num=869, slug="reordered-power-of-2", title="Reordered Power of 2", diff="Medium", topic="Counting", cls="ReorderedPowerOfTwo",
idea="A power of two can be formed exactly if it has the same digits.",
vname="Compare digit counts",
variants=[dict(
name="Try all orders",
idea="Build each permutation of the digits and test it.",
approach=r'''
**Backtracking.** Choose an unused digit for each place, but no zero at the beginning. A number is a power of two if only one bit is set.

* Time: **O(d! · d)** — `d` is the number of digits, at most ten.
* Space: **O(d)** — recursion depth and marks.
''',
tc="exp", sc="n",
java=r'''
public class ReorderedPowerOfTwo {

    public boolean reorderedPowerOf2(int n) {
        char[] digits = String.valueOf(n).toCharArray();
        return build(digits, new boolean[digits.length], 0, 0);
    }

    private boolean build(char[] digits, boolean[] used, int placed, long number) {
        if (placed == digits.length) return (number & number - 1) == 0;
        for (int i = 0; i < digits.length; i++) {
            if (used[i] || placed == 0 && digits[i] == '0') continue;
            used[i] = true;
            if (build(digits, used, placed + 1, 10 * number + digits[i] - '0')) return true;
            used[i] = false;
        }
        return false;
    }
}
''',
trace=r'''
function run(n) {
  const D = [...String(n)], U = []; A.step(`All orders of the digits of ${n}.`, A.chars('digits', D)); const f = () => { if (U.length === D.length) { const x = +U.map(i => D[i]).join(''), o = !(x & (x - 1)); A.step(`${x} is ${o ? 'a power of two' : 'no power of two'}.`, A.chars('order', String(x), { hl: Object.fromEntries(D.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ binary: x.toString(2) })); return o; } for (let i = 0; i < D.length; i++) { if (U.includes(i) || (!U.length && D[i] === '0')) continue; U.push(i); if (f()) return true; U.pop(); } return false; }; const r = f(); A.step(r ? 'Found one.' : 'No order works.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('A match', 'n = 218', () => run(218));
A.scenario('Zero must not lead', 'n = 103', () => run(103));
''',
)],
spec=r'''
Return whether the digits of `n` can be reordered, without a leading zero, to a power of two.

**Example**
```
n = 1  → true
n = 10 → false
```

**Constraints**
* `1 <= n <= 10^9`
''',
approach=r'''
**Signature.** Reordering does not change how often each digit occurs. Only 30 powers of two are possible. Pack the counts into one number: digit `d` adds `10^d`, so each decimal place holds one count (at most 9, or 10 zeros only for `10^9`, which no power of two can match). A power of two has no leading zero.

* Time: **O(log² n)** — 30 powers with at most ten digits each.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class ReorderedPowerOfTwo {

    public boolean reorderedPowerOf2(int n) {
        long wanted = signature(n);
        for (int power = 1; power > 0; power <<= 1) if (signature(power) == wanted) return true;
        return false;
    }

    private long signature(int x) {
        long counts = 0;
        for (; x > 0; x /= 10) counts += (long) Math.pow(10, x % 10);
        return counts;
    }
}
''',
test=r'''
class ReorderedPowerOfTwoTest {

    private final ReorderedPowerOfTwo solution = new ReorderedPowerOfTwo();

    @Test
    void examples() {
        assertTrue(solution.reorderedPowerOf2(1));
        assertFalse(solution.reorderedPowerOf2(10));
        assertTrue(solution.reorderedPowerOf2(61));
        assertTrue(solution.reorderedPowerOf2(821));
        assertFalse(solution.reorderedPowerOf2(1000000000));
    }
}
''',
trace=r'''
function run(n) {
  const S = x => [...String(x)].sort().join(''), C = x => [...Array(10).keys()].map(d => [...String(x)].filter(c => +c === d).length); A.step(`Digit counts of ${n}.`, A.chars('n', String(n)), A.arr('count', C(n))); for (let p = 1; p < 2 ** 31; p *= 2) { const o = S(p) === S(n); if (String(p).length < String(n).length) continue; if (String(p).length > String(n).length) break; A.step(`${p}: ${o ? 'the same digits' : 'other digits'}.`, A.chars('power of two', String(p), { hl: Object.fromEntries([...String(p)].map((_, i) => [i, o ? 'ok' : 'cur'])) }), A.arr('its count', C(p), { hl: Object.fromEntries(C(p).map((c, d) => [d, c === C(n)[d] ? 'ok' : 'bad'])) }), A.arr('count', C(n))); if (o) { A.step(`${n} can be reordered to ${p}.`, A.text('Result', true, 'ok')); return; } } A.step('Powers with another length cannot match.', A.vars({ digits: String(n).length })); A.step('No power of two fits.', A.text('Result', false, 'bad'));
}
A.scenario('A match', 'n = 821', () => run(821));
A.scenario('No match', 'n = 334', () => run(334));
'''),

P(num=1382, slug="balance-a-binary-search-tree", title="Balance a Binary Search Tree", diff="Medium", topic="Binary Search Tree", cls="BalanceTree",
idea="The in-order traversal is sorted; always take the middle node as the root.",
vname="Rebuild from the sorted order", helpers=["TreeNode"],
variants=[dict(
name="Rotations only",
idea="Turn the tree into a chain, then fold the chain several times (Day–Stout–Warren).",
approach=r'''
**In place.** Right rotations remove all left children until only a chain to the right is left. Then left rotations at every second node fold it: first so often that the lowest level gets its remaining nodes, then with half the count each time. No recursion and no list are needed.

* Time: **O(n)** — each phase needs fewer than `n` rotations.
* Space: **O(1)** — a few pointers.
''',
tc="n", sc="1",
java=r'''
public class BalanceTree {

    public TreeNode balanceBST(TreeNode root) {
        TreeNode top = new TreeNode(0);
        top.right = root;
        int size = 0;
        for (TreeNode tail = top; tail.right != null; ) {
            TreeNode node = tail.right, left = node.left;
            if (left == null) {
                tail = node;
                size++;
            } else {
                node.left = left.right; // rotate right
                left.right = node;
                tail.right = left;
            }
        }
        int full = Integer.highestOneBit(size + 1) - 1; // largest perfect tree
        fold(top, size - full);
        for (int count = full / 2; count > 0; count /= 2) fold(top, count);
        return top.right;
    }

    private void fold(TreeNode top, int count) {
        TreeNode above = top;
        for (int i = 0; i < count; i++) {
            TreeNode node = above.right, next = node.right;
            node.right = next.left; // rotate left
            next.left = node;
            above.right = next;
            above = next;
        }
    }
}
''',
trace=r'''
function run(a) {
  const T = A.node(0); T.right = A.mkTree(a); let n = 0; const V = h => A.tree('tree', T.right, { hl: h }); A.step('First remove all left children by right rotations.', V({})); for (let t = T; t.right; ) { const x = t.right, l = x.left; if (!l) { t = x; n++; } else { x.left = l.right; l.right = x; t.right = l; A.step(`Rotate ${x.val} to the right, ${l.val} moves up.`, V({ [l.id]: 'ok', [x.id]: 'cur' })); } } let f = 1; while (2 * f <= n + 1) f *= 2; f--; A.step(`A chain of ${n} nodes. The largest perfect tree has ${f}, so fold ${n - f} time${n - f === 1 ? '' : 's'} first.`, V({})); const g = c => { let u = T; for (let i = 0; i < c; i++) { const x = u.right, y = x.right; x.right = y.left; y.left = x; u.right = y; u = y; A.step(`Rotate ${x.val} to the left, ${y.val} moves up.`, V({ [y.id]: 'ok', [x.id]: 'cur' })); } }; g(n - f); for (let c = f >> 1; c; c >>= 1) g(c); A.step('Balanced.', A.tree('Result', T.right));
}
A.scenario('A chain', '5 nodes', () => run([1, null, 2, null, 3, null, 4, null, 5]));
A.scenario('Leaning to the left', '6 nodes', () => run([9, 7, 10, 5, 8, null, null, 3]));
''',
)],
spec=r'''
Return a balanced binary search tree with the same values: the depths of the two subtrees of each node differ by at most 1. Any such tree is accepted.

**Example**
```
[1,null,2,null,3,null,4] → for example [2,1,3,null,null,null,4]
[2,1,3]                  → [2,1,3]
```

**Constraints**
* `1` to `10^4` nodes
''',
approach=r'''
**Two steps.** Collect the nodes in sorted order. Then the middle node of a range becomes the root, and both halves are built in the same way. Their sizes differ by at most one, so their depths do too. The nodes are reused.

* Time: **O(n)** — each node once per step.
* Space: **O(n)** — the list of nodes.
''',
tc="n", sc="n",
java=r'''
public class BalanceTree {

    public TreeNode balanceBST(TreeNode root) {
        List<TreeNode> sorted = new ArrayList<>();
        collect(root, sorted);
        return build(sorted, 0, sorted.size() - 1);
    }

    private void collect(TreeNode node, List<TreeNode> sorted) {
        if (node == null) return;
        collect(node.left, sorted);
        sorted.add(node);
        collect(node.right, sorted);
    }

    private TreeNode build(List<TreeNode> sorted, int from, int to) {
        if (from > to) return null;
        int mid = (from + to) >>> 1;
        TreeNode root = sorted.get(mid);
        root.left = build(sorted, from, mid - 1);
        root.right = build(sorted, mid + 1, to);
        return root;
    }
}
''',
test=r'''
class BalanceTreeTest {

    private final BalanceTree solution = new BalanceTree();

    private int height(TreeNode n, List<Integer> order) {
        if (n == null) return 0;
        int l = height(n.left, order);
        order.add(n.val);
        int r = height(n.right, order);
        assertTrue(Math.abs(l - r) <= 1);
        return Math.max(l, r) + 1;
    }

    private void check(int height, TreeNode root, Integer... values) {
        List<Integer> order = new ArrayList<>();
        assertEquals(height, height(solution.balanceBST(root), order));
        assertEquals(List.of(values), order);
    }

    @Test
    void examples() {
        check(3, TreeNode.of(1, null, 2, null, 3, null, 4), 1, 2, 3, 4);
        check(2, TreeNode.of(2, 1, 3), 1, 2, 3);
        check(3, TreeNode.of(6, 5, 7, 4, null, null, null, 3), 3, 4, 5, 6, 7);
        check(1, TreeNode.of(8), 8);
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), S = []; A.step('The tree is not balanced.', A.tree('tree', R)); (function f(n) { if (!n) return; f(n.left); S.push(n); f(n.right); })(R); const V = S.map(n => n.val); A.step('In-order traversal gives the sorted values.', A.arr('sorted', V)); S.forEach(n => (n.left = n.right = null)); let T = null; (function b(l, r, p, k) { if (l > r) return; const m = (l + r) >> 1; if (p) p[k] = S[m]; else T = S[m]; A.step(`Range ${l} to ${r}: ${V[m]} is the middle${p ? `, ${k} child of ${p.val}` : ' and becomes the root'}.`, A.arr('sorted', V, { range: [l, r], hl: { [m]: 'cur' } }), A.tree('new tree', T, { hl: { [S[m].id]: 'cur' } })); b(l, m - 1, S[m], 'left'); b(m + 1, r, S[m], 'right'); })(0, S.length - 1, null); A.step('Balanced.', A.tree('Result', T));
}
A.scenario('A chain', '5 nodes', () => run([1, null, 2, null, 3, null, 4, null, 5]));
A.scenario('Leaning to the left', '6 nodes', () => run([9, 7, 10, 5, 8, null, null, 3]));
'''),

P(num=965, slug="univalued-binary-tree", title="Univalued Binary Tree", diff="Easy", topic="Binary Tree DFS", cls="UnivaluedTree",
idea="If each child has the value of its parent, all values are equal.",
vname="Compare with the parent", helpers=["TreeNode"],
variants=[dict(
name="Level by level",
idea="Go through the tree with a queue.",
approach=r'''
**Breadth-first search.** A different value near the root is found quickly, and deep trees need no recursion.

* Time: **O(n)** — each node at most once.
* Space: **O(n)** — the queue.
''',
tc="n", sc="n",
java=r'''
public class UnivaluedTree {

    public boolean isUnivalTree(TreeNode root) {
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (node.val != root.val) return false;
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return true;
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), q = [R], D = {}; A.step('Begin with the root in the queue.', A.tree('tree', R), A.arr('queue', q.map(n => n.val), { noIdx: true })); while (q.length) { const n = q.shift(), o = n.val === R.val; D[n.id] = o ? 'ok' : 'bad'; if (o) q.push(...[n.left, n.right].filter(Boolean)); A.step(`Take ${n.val}: ${o ? 'equal' : 'different'}.`, A.tree('tree', R, { hl: { ...D } }), A.arr('queue', q.map(x => x.val), { noIdx: true })); if (!o) { A.step('Not univalued.', A.text('Result', false, 'bad')); return; } } A.step('Univalued.', A.text('Result', true, 'ok'));
}
A.scenario('Equal values', '6 nodes', () => run([1, 1, 1, 1, 1, null, 1]));
A.scenario('Another value', '5 nodes', () => run([2, 2, 2, 5, 2]));
''',
)],
spec=r'''
Return whether all nodes of a binary tree have the same value.

**Example**
```
[1,1,1,1,1,null,1] → true
[2,2,2,5,2]        → false
```

**Constraints**
* `1` to `100` nodes
''',
approach=r'''
**Recursion.** Pass the value of the root down. An empty subtree is fine; a node with another value ends the search.

* Time: **O(n)** — each node at most once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
''',
tc="n", sc="n",
java=r'''
public class UnivaluedTree {

    public boolean isUnivalTree(TreeNode root) {
        return all(root, root.val);
    }

    private boolean all(TreeNode node, int value) {
        return node == null || node.val == value && all(node.left, value) && all(node.right, value);
    }
}
''',
test=r'''
class UnivaluedTreeTest {

    private final UnivaluedTree solution = new UnivaluedTree();

    @Test
    void examples() {
        assertTrue(solution.isUnivalTree(TreeNode.of(1, 1, 1, 1, 1, null, 1)));
        assertFalse(solution.isUnivalTree(TreeNode.of(2, 2, 2, 5, 2)));
        assertTrue(solution.isUnivalTree(TreeNode.of(3)));
    }
}
''',
trace=r'''
function run(a) {
  const R = A.mkTree(a), D = {}; A.step(`Every node must have the value ${R.val}.`, A.tree('tree', R)); const f = n => { if (!n) return true; const o = n.val === R.val; D[n.id] = o ? 'ok' : 'bad'; A.step(`${n.val}: ${o ? 'equal' : 'different'}.`, A.tree('tree', R, { hl: { ...D } }), A.vars({ value: R.val })); return o && f(n.left) && f(n.right); }; const r = f(R); A.step(r ? 'All values are equal.' : 'Stop: there is another value.', A.tree('tree', R, { hl: D })); A.step(r ? 'Univalued.' : 'Not univalued.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Equal values', '6 nodes', () => run([1, 1, 1, 1, 1, null, 1]));
A.scenario('Another value', '5 nodes', () => run([2, 2, 2, 5, 2]));
'''),

P(num=1458, slug="max-dot-product-of-two-subsequences", title="Max Dot Product of Two Subsequences", diff="Hard", topic="Multidimensional DP", cls="MaxDotProduct",
idea="Either the last two numbers are multiplied, or one of them is left out.",
vname="Pairs of prefixes",
variants=[dict(
name="Choose every next pair",
idea="Take any later pair as the next one and try all of them.",
approach=r'''
**Recursion.** From positions `i` and `j`, each pair further to the right can come next; stopping is allowed after the first pair.

* Time: **O(2^(n+m))** — all pairs of subsequences of equal length.
* Space: **O(n)** — recursion depth, for the shorter array.
''',
tc="exp", sc="n",
java=r'''
public class MaxDotProduct {

    public int maxDotProduct(int[] nums1, int[] nums2) {
        int best = Integer.MIN_VALUE;
        for (int i = 0; i < nums1.length; i++)
            for (int j = 0; j < nums2.length; j++)
                best = Math.max(best, nums1[i] * nums2[j] + Math.max(0, rest(nums1, nums2, i + 1, j + 1)));
        return best;
    }

    private int rest(int[] a, int[] b, int from1, int from2) {
        int best = 0; // stop here
        for (int i = from1; i < a.length; i++)
            for (int j = from2; j < b.length; j++) best = Math.max(best, a[i] * b[j] + rest(a, b, i + 1, j + 1));
        return best;
    }
}
''',
trace=r'''
function run(a, b) {
  let m = -Infinity; const P = []; A.step('Choose pairs from left to right.', A.arr('nums1', a), A.arr('nums2', b)); const f = (i, j, s) => { for (let x = i; x < a.length; x++) for (let y = j; y < b.length; y++) { P.push([x, y]); const t = s + a[x] * b[y], n = t > m; m = Math.max(m, t); A.step(`${P.map(([p, q]) => `${a[p]} · ${b[q]}`).join(' + ')} = ${t}${n ? ', the best so far' : ''}.`, A.arr('nums1', a, { hl: Object.fromEntries(P.map(p => [p[0], n ? 'ok' : 'cur'])) }), A.arr('nums2', b, { hl: Object.fromEntries(P.map(p => [p[1], n ? 'ok' : 'cur'])) }), A.vars({ best: m })); f(x + 1, y + 1, t); P.pop(); } }; f(0, 0, 0); A.step(`Largest dot product ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('One pair is best', '2 and 3 numbers', () => run([3, -2], [2, -6, 7]));
''',
)],
spec=r'''
Choose non-empty subsequences of equal length from `nums1` and `nums2`. Return the largest possible dot product.

**Example**
```
[2,1,-2,5], [3,0,-6] → 18   (2·3 + (-2)·(-6))
[3,-2], [2,-6,7]     → 21
[-1,-1], [1,1]       → -1
```

**Constraints**
* up to `500` numbers each, from `-1000` to `1000`
''',
approach=r'''
**DP with "start here".** `best[i][j]` is the answer for the first `i` and `j` numbers. Pair the last two: their product, plus `best[i-1][j-1]` if that is positive. Or leave out one of them. Because a negative rest is not used, the subsequences are never empty and never made worse. One row is enough.

* Time: **O(n · m)** — constant work per pair of prefixes.
* Space: **O(m)** — one row.
''',
tc="n2", sc="n",
java=r'''
public class MaxDotProduct {

    public int maxDotProduct(int[] nums1, int[] nums2) {
        int m = nums2.length;
        int[] best = new int[m + 1];
        Arrays.fill(best, Integer.MIN_VALUE);
        for (int a : nums1) {
            int diagonal = Integer.MIN_VALUE;
            for (int j = 1; j <= m; j++) {
                int above = best[j];
                int paired = a * nums2[j - 1] + Math.max(0, diagonal);
                best[j] = Math.max(paired, Math.max(above, best[j - 1]));
                diagonal = above;
            }
        }
        return best[m];
    }
}
''',
test=r'''
class MaxDotProductTest {

    private final MaxDotProduct solution = new MaxDotProduct();

    @Test
    void examples() {
        assertEquals(18, solution.maxDotProduct(new int[]{2, 1, -2, 5}, new int[]{3, 0, -6}));
        assertEquals(21, solution.maxDotProduct(new int[]{3, -2}, new int[]{2, -6, 7}));
        assertEquals(-1, solution.maxDotProduct(new int[]{-1, -1}, new int[]{1, 1}));
    }
}
''',
trace=r'''
function run(a, b) {
  const D = a.map(() => b.map(() => '')), g = (i, j) => (i < 0 || j < 0 ? -Infinity : D[i][j]); A.step('Rows: numbers of the first array, columns: numbers of the second.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => b.forEach((y, j) => { const d = g(i - 1, j - 1), p = x * y + Math.max(0, d), r = Math.max(p, g(i - 1, j), g(i, j - 1)); D[i][j] = r; A.step(`${x} · ${y} = ${x * y + 0}${d > 0 ? `, plus ${d}` : ''}: ${r === p ? `use the pair, ${r}` : `better leave one out, ${r}`}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('nums2', b, { hl: { [j]: 'cur' } }), A.grid('best', D, { hl: { [`${i},${j}`]: r === p ? 'ok' : 'cur' } })); })); const r = D.at(-1).at(-1); A.step(`Largest dot product ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two negatives together', '4 and 3 numbers', () => run([2, 1, -2, 5], [3, 0, -6]));
A.scenario('Only negative products', '2 and 2 numbers', () => run([-1, -1], [1, 1]));
'''),

P(num=3532, slug="path-existence-queries-in-a-graph-i", title="Path Existence Queries in a Graph I", diff="Medium", topic="Union Find", cls="PathExistence",
idea="In the sorted array, two neighbours with a large gap separate everything on both sides.",
vname="Number the groups",
variants=[dict(
name="Union-Find",
idea="Unite neighbours with a small gap and compare the roots.",
approach=r'''
**Disjoint sets.** This also works if the edges come in another way. Uniting neighbours is enough: a direct edge between distant nodes means that all gaps in between are small as well.

* Time: **O((n + q) · α(n))** — practically constant per operation.
* Space: **O(n)** — the parents.
''',
tc="n", sc="n",
java=r'''
public class PathExistence {

    public boolean[] pathExistenceQueries(int n, int[] nums, int maxDiff, int[][] queries) {
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int i = 1; i < n; i++) if (nums[i] - nums[i - 1] <= maxDiff) parent[find(parent, i)] = find(parent, i - 1);
        boolean[] out = new boolean[queries.length];
        for (int i = 0; i < out.length; i++) out[i] = find(parent, queries[i][0]) == find(parent, queries[i][1]);
        return out;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
''',
trace=r'''
function run(a, d, Q) {
  const p = a.map((_, i) => i), R = [], F = x => { while (p[x] !== x) x = p[x]; return x; }, X = a.map((_, i) => ({ id: i, label: a[i], x: 40 + 85 * i, y: 45 })), E = []; const V = h => A.graph('nodes', X, E, { hl: h }); A.step('Every node is alone.', V({}), A.arr('parent', p)); for (let i = 1; i < a.length; i++) { const o = a[i] - a[i - 1] <= d; if (o) { p[F(i)] = F(i - 1); E.push([i - 1, i]); } A.step(`${a[i - 1]} and ${a[i]}: gap ${a[i] - a[i - 1]}, ${o ? 'unite' : 'no edge'}.`, V({ [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' }), A.arr('parent', p, { hl: { [i]: 'cur' } })); } for (const [u, v] of Q) { const o = F(u) === F(v); R.push(o); A.step(`Query ${u}, ${v}: roots ${F(u)} and ${F(v)}.`, V({ [u]: o ? 'ok' : 'bad', [v]: o ? 'ok' : 'bad' }), A.arr('answers', R)); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Two groups', 'maxDiff = 2', () => run([2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]]));
''',
)],
spec=r'''
Nodes `i` and `j` are connected if `|nums[i] - nums[j]| <= maxDiff`; `nums` is sorted. For each query `[u, v]`, return whether a path exists between `u` and `v`.

**Example**
```
nums = [1,3], maxDiff = 1, [[0,0],[0,1]]                     → [true,false]
nums = [2,5,6,8], maxDiff = 2, [[0,1],[0,2],[1,3],[2,3]]     → [false,false,true,true]
```

**Constraints**
* up to `10^5` nodes and queries
''',
approach=r'''
**Groups are ranges.** If the gap between two neighbours is larger than `maxDiff`, no edge can jump over it. Otherwise, both are in the same group. So one pass numbers the groups, and a query compares two numbers.

* Time: **O(n + q)** — one pass, then one comparison per query.
* Space: **O(n)** — the group numbers.
''',
tc="n", sc="n",
java=r'''
public class PathExistence {

    public boolean[] pathExistenceQueries(int n, int[] nums, int maxDiff, int[][] queries) {
        int[] group = new int[n];
        for (int i = 1; i < n; i++) group[i] = group[i - 1] + (nums[i] - nums[i - 1] > maxDiff ? 1 : 0);
        boolean[] out = new boolean[queries.length];
        for (int i = 0; i < out.length; i++) out[i] = group[queries[i][0]] == group[queries[i][1]];
        return out;
    }
}
''',
test=r'''
class PathExistenceTest {

    private final PathExistence solution = new PathExistence();

    @Test
    void examples() {
        assertArrayEquals(new boolean[]{true, false}, solution.pathExistenceQueries(2, new int[]{1, 3}, 1, new int[][]{{0, 0}, {0, 1}}));
        assertArrayEquals(new boolean[]{false, false, true, true}, solution.pathExistenceQueries(4, new int[]{2, 5, 6, 8}, 2, new int[][]{{0, 1}, {0, 2}, {1, 3}, {2, 3}}));
        assertArrayEquals(new boolean[]{true}, solution.pathExistenceQueries(3, new int[]{4, 4, 4}, 0, new int[][]{{2, 0}}));
    }
}
''',
trace=r'''
function run(a, d, Q) {
  const g = a.map(() => ''), R = []; g[0] = 0; A.step(`Gaps up to ${d} connect neighbours.`, A.arr('nums', a), A.arr('group', g)); for (let i = 1; i < a.length; i++) { const o = a[i] - a[i - 1] <= d; g[i] = g[i - 1] + (o ? 0 : 1); A.step(`${a[i - 1]} to ${a[i]}: gap ${a[i] - a[i - 1]}, ${o ? 'same group' : 'a new group begins'}.`, A.arr('nums', a, { hl: { [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' } }), A.arr('group', g, { hl: { [i]: 'cur' } })); } for (const [u, v] of Q) { const o = g[u] === g[v]; R.push(o); A.step(`Query ${u}, ${v}: groups ${g[u]} and ${g[v]}.`, A.arr('group', g, { hl: { [u]: o ? 'ok' : 'bad', [v]: o ? 'ok' : 'bad' } }), A.arr('answers', R)); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Two groups', 'maxDiff = 2', () => run([2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]]));
A.scenario('Three groups', 'maxDiff = 1', () => run([1, 2, 4, 5, 6, 9], 1, [[0, 1], [2, 4], [1, 2], [4, 5]]));
'''),

P(num=725, slug="split-linked-list-in-parts", title="Split Linked List in Parts", diff="Medium", topic="Linked List", cls="SplitListToParts",
idea="Length divided by k gives the size of all parts; the remainder gives one extra node to the first ones.",
vname="Divide the length", helpers=["ListNode"],
variants=[dict(
name="Nodes in an array",
idea="Copy the nodes into a list and compute where each part begins.",
approach=r'''
**Direct access.** Part `i` begins at index `i · (n / k) + min(i, n % k)`. The node before each beginning loses its link.

* Time: **O(n + k)** — one pass and one step per part.
* Space: **O(n)** — the array of nodes.
''',
tc="n", sc="n",
java=r'''
public class SplitListToParts {

    public ListNode[] splitListToParts(ListNode head, int k) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        int n = nodes.size();
        ListNode[] parts = new ListNode[k];
        for (int i = 0; i < k; i++) {
            int start = i * (n / k) + Math.min(i, n % k);
            if (start >= n) break;
            parts[i] = nodes.get(start);
            if (start > 0) nodes.get(start - 1).next = null;
        }
        return parts;
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, S = []; A.step('Put all nodes into an array.', A.arr('nodes', a)); for (let i = 0; i < k; i++) { const s = i * Math.floor(n / k) + Math.min(i, n % k); if (s < n) S.push(s); A.step(`Part ${i}: ${i} · ${Math.floor(n / k)} + ${Math.min(i, n % k)} = ${s}${s >= n ? ', behind the end: empty' : `, begins with ${a[s]}`}.`, A.arr('nodes', a, { hl: { ...Object.fromEntries(S.map(x => [x, 'ok'])), [s - 1]: 'bad' } }), A.vars({ start: s })); } const P = S.map((s, i) => a.slice(s, S[i + 1])); while (P.length < k) P.push([]); A.step('Cut before each start.', P.map((q, j) => A.list(`part ${j}`, q))); A.step(`${k} parts.`, A.arr('Result', P.map(q => `[${q.join(',')}]`)));
}
A.scenario('One extra node', 'k = 3', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3));
''',
)],
spec=r'''
Split a linked list into `k` consecutive parts whose lengths differ by at most one; earlier parts are never shorter than later ones. Parts can be empty (`null`).

**Example**
```
[1,2,3], k = 5                → [[1],[2],[3],[],[]]
[1,2,3,4,5,6,7,8,9,10], k = 3 → [[1,2,3,4],[5,6,7],[8,9,10]]
```

**Constraints**
* up to `1000` nodes, `1 <= k <= 50`
''',
approach=r'''
**Count, then cut.** First count the nodes. Every part has `n / k` nodes, the first `n % k` parts one more. Walk to the last node of each part and cut the link behind it.

* Time: **O(n + k)** — two passes over the list.
* Space: **O(1)** — besides the array of parts.
''',
tc="n", sc="1",
java=r'''
public class SplitListToParts {

    public ListNode[] splitListToParts(ListNode head, int k) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode[] parts = new ListNode[k];
        ListNode node = head;
        for (int i = 0; i < k && node != null; i++) {
            parts[i] = node;
            int size = n / k + (i < n % k ? 1 : 0);
            for (int s = 1; s < size; s++) node = node.next;
            ListNode next = node.next;
            node.next = null;
            node = next;
        }
        return parts;
    }
}
''',
test=r'''
class SplitListToPartsTest {

    private final SplitListToParts solution = new SplitListToParts();

    private void check(int[][] expected, ListNode head) {
        ListNode[] parts = solution.splitListToParts(head, expected.length);
        assertEquals(expected.length, parts.length);
        for (int i = 0; i < parts.length; i++) assertArrayEquals(expected[i], parts[i] == null ? new int[0] : ListNode.toArray(parts[i]));
    }

    @Test
    void examples() {
        check(new int[][]{{1}, {2}, {3}, {}, {}}, ListNode.of(1, 2, 3));
        check(new int[][]{{1, 2, 3, 4}, {5, 6, 7}, {8, 9, 10}}, ListNode.of(1, 2, 3, 4, 5, 6, 7, 8, 9, 10));
        check(new int[][]{{}, {}}, null);
    }
}
''',
trace=r'''
function run(a, k) {
  const n = a.length, P = []; let i = 0; A.step('Count the nodes first.', A.list('list', a)); A.step(`${n} nodes in ${k} parts: ${Math.floor(n / k)} each, and one more for the first ${n % k}.`, A.vars({ n, k, size: Math.floor(n / k), extra: n % k })); for (let p = 0; p < k; p++) { const s = Math.floor(n / k) + (p < n % k ? 1 : 0), h = Object.fromEntries(a.map((_, j) => [j, j < i ? 'sel' : j < i + s ? 'ok' : ''])); P.push(a.slice(i, i + s)); A.step(s ? `Part ${p} gets ${s} node${s > 1 ? 's' : ''}. Cut behind ${a[i + s - 1]}.` : `Part ${p} stays empty.`, A.list('list', a, { hl: h }), P.map((q, j) => A.list(`part ${j}`, q))); i += s; } A.step(`${k} parts.`, A.arr('Result', P.map(q => `[${q.join(',')}]`)));
}
A.scenario('One extra node', 'k = 3', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3));
A.scenario('More parts than nodes', 'k = 5', () => run([1, 2, 3], 5));
'''),

P(num=3480, slug="maximize-subarrays-after-removing-one-conflicting-pair", title="Maximize Subarrays After Removing One Conflicting Pair", diff="Hard", topic="Enumeration", cls="RemoveConflictingPair",
idea="For each right end, only the largest left partner limits the start; removing it gives the way to the second largest.",
vname="The two strongest limits",
variants=[dict(
name="Remove each pair and count",
idea="Count all valid subarrays for every choice.",
approach=r'''
**Brute force.** Without the removed pair, one pass over all right ends with the largest left partner is enough.

* Time: **O(p · (n + p))** — one count per pair.
* Space: **O(n)** — the limit for each right end.
''',
tc="n2", sc="n",
java=r'''
public class RemoveConflictingPair {

    public long maxSubarrays(int n, int[][] conflictingPairs) {
        long best = 0;
        for (int[] removed : conflictingPairs) {
            int[] limit = new int[n + 1];
            for (int[] p : conflictingPairs) {
                if (p == removed) continue;
                int b = Math.max(p[0], p[1]);
                limit[b] = Math.max(limit[b], Math.min(p[0], p[1]));
            }
            long count = 0;
            for (int r = 1; r <= n; r++) {
                limit[r] = Math.max(limit[r], limit[r - 1]);
                count += r - limit[r];
            }
            best = Math.max(best, count);
        }
        return best;
    }
}
''',
trace=r'''
function run(n, P) {
  let b = 0; const L = P.map(p => p.join('–')); A.step('Leave out one pair after the other.', A.arr('pairs', L, { noIdx: true })); P.forEach((x, i) => { const l = new Array(n + 1).fill(0); P.forEach((p, j) => { if (j !== i) l[Math.max(...p)] = Math.max(l[Math.max(...p)], Math.min(...p)); }); for (let r = 1; r <= n; r++) l[r] = Math.max(l[r], l[r - 1]); const C = [...Array(n).keys()].map(r => r + 1 - l[r + 1]), c = C.reduce((p, q) => p + q); A.step(`Without ${L[i]}: the start must be after these limits.`, A.arr('pairs', L, { noIdx: true, hl: { [i]: 'bad' } }), A.arr('limit for the ends 1, 2, …', l.slice(1), { noIdx: true })); b = Math.max(b, c); A.step(`${C.join(' + ')} = ${c} subarrays.`, A.arr('subarrays per end', C, { noIdx: true }), A.vars({ best: b })); }); A.step(`${b} subarrays.`, A.text('Result', b, 'ok'));
}
A.scenario('Two pairs', 'n = 4', () => run(4, [[2, 3], [1, 4]]));
''',
)],
spec=r'''
The array contains `1 … n`. Remove exactly one of the conflicting pairs; then count the non-empty subarrays that do not contain both numbers of any remaining pair. Return the largest possible count.

**Example**
```
n = 4, [[2,3],[1,4]]       → 9
n = 5, [[1,2],[2,5],[3,5]] → 12
```

**Constraints**
* `2 <= n <= 10^5`, up to `2n` pairs
''',
approach=r'''
**Gain per removed pair.** Order each pair as `a < b`. For a right end `r`, all pairs with `b <= r` matter; the start must be greater than the largest such `a`, called `first`. This gives `r - first` subarrays. If the pair with `first` is removed, the limit falls to `second`, so this pair gains `first - second` at this end. Add up the gains per left number; if two pairs share the same `a`, then `second = first` and nothing is gained.

* Time: **O(n + p)** — `p` pairs, each processed once.
* Space: **O(n + p)** — the partners by right number and the gains.
''',
tc="n", sc="n",
java=r'''
public class RemoveConflictingPair {

    public long maxSubarrays(int n, int[][] conflictingPairs) {
        List<List<Integer>> partners = new ArrayList<>();
        for (int i = 0; i <= n; i++) partners.add(new ArrayList<>());
        for (int[] p : conflictingPairs) partners.get(Math.max(p[0], p[1])).add(Math.min(p[0], p[1]));
        long total = 0, bestGain = 0;
        long[] gain = new long[n + 1];
        int first = 0, second = 0;
        for (int r = 1; r <= n; r++) {
            for (int a : partners.get(r)) {
                if (a > first) {
                    second = first;
                    first = a;
                } else second = Math.max(second, a);
            }
            total += r - first;
            gain[first] += first - second;
            bestGain = Math.max(bestGain, gain[first]);
        }
        return total + bestGain;
    }
}
''',
test=r'''
class RemoveConflictingPairTest {

    private final RemoveConflictingPair solution = new RemoveConflictingPair();

    @Test
    void examples() {
        assertEquals(9L, solution.maxSubarrays(4, new int[][]{{2, 3}, {1, 4}}));
        assertEquals(12L, solution.maxSubarrays(5, new int[][]{{1, 2}, {2, 5}, {3, 5}}));
        assertEquals(3L, solution.maxSubarrays(2, new int[][]{{2, 1}}));
    }
}
''',
trace=r'''
function run(n, P) {
  const Q = P.map(p => [Math.min(...p), Math.max(...p)]); let f = 0, s = 0, t = 0; const G = {}; A.step('Conflicting pairs, smaller number first.', A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true }), A.arr('pairs', Q.map(p => p.join('–')), { noIdx: true })); for (let r = 1; r <= n; r++) { const N = Q.filter(q => q[1] === r).map(q => q[0]); for (const a of N) { if (a > f) { s = f; f = a; } else s = Math.max(s, a); } t += r - f; if (f) G[f] = (G[f] || 0) + f - s; A.step(`End ${r}: ${f ? `the start must be after ${f}, without this pair after ${s}` : 'every start is allowed'}. ${r - f} subarray${r - f === 1 ? '' : 's'}${f ? `, gain ${f - s}` : ''}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true, range: [f, r - 1], hl: { [r - 1]: 'cur', [f - 1]: 'bad', [s - 1]: 'alt' } }), A.map('gain by left number', G, { hl: f }), A.vars({ total: t })); } const g = Math.max(0, ...Object.values(G)); A.step(`${t} subarrays with all pairs, best gain ${g}.`, A.vars({ total: t, gain: g })); A.step(`${t + g} subarrays.`, A.text('Result', t + g, 'ok'));
}
A.scenario('Two pairs', 'n = 4', () => run(4, [[2, 3], [1, 4]]));
A.scenario('Three pairs', 'n = 5', () => run(5, [[1, 2], [2, 5], [3, 5]]));
'''),

P(num=3507, slug="minimum-pair-removal-to-sort-array-i", title="Minimum Pair Removal to Sort Array I", diff="Easy", topic="Heap", cls="PairRemoval",
idea="A heap finds the smallest pair; links to both neighbours make each merge cheap.",
vname="Heap and linked neighbours",
variants=[dict(
name="Search and shift",
idea="Look for the smallest pair in the whole list in every round.",
approach=r'''
**Simulation.** With at most 50 numbers, this is completely sufficient. Each round tests whether the list is sorted and finds the leftmost smallest pair.

* Time: **O(n²)** — up to `n - 1` rounds over the list.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class PairRemoval {

    public int minimumPairRemoval(int[] nums) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        for (int operations = 0; ; operations++) {
            boolean sorted = true;
            int best = 0;
            for (int i = 0; i + 1 < list.size(); i++) {
                sorted &= list.get(i) <= list.get(i + 1);
                if (list.get(i) + list.get(i + 1) < list.get(best) + list.get(best + 1)) best = i;
            }
            if (sorted) return operations;
            list.set(best, list.get(best) + list.remove(best + 1));
        }
    }
}
''',
trace=r'''
function run(a) {
  let o = 0; a = a.slice(); A.step('Merge the smallest pair until the list is sorted.', A.arr('list', a)); while (a.some((x, i) => i + 1 < a.length && x > a[i + 1])) { const S = a.slice(1).map((x, i) => a[i] + x), m = Math.min(...S), k = S.indexOf(m); A.step(`Not sorted. The smallest sum is ${a[k]} + ${a[k + 1]} = ${m}.`, A.arr('list', a, { hl: { [k]: 'cur', [k + 1]: 'cur' } }), A.arr('sums', S, { hl: { [k]: 'ok' } })); a.splice(k, 2, m); o++; A.step(`Replace both by ${m}.`, A.arr('list', a, { hl: { [k]: 'ok' } }), A.vars({ operations: o })); } A.step('The list is sorted.', A.arr('list', a)); A.step(`${o} operation${o === 1 ? '' : 's'}.`, A.text('Result', o, 'ok'));
}
A.scenario('Two merges', '[5,2,3,1]', () => run([5, 2, 3, 1]));
A.scenario('Negative numbers', '[3,-2,4,-5,1]', () => run([3, -2, 4, -5, 1]));
''',
)],
spec=r'''
One operation takes the neighbouring pair with the smallest sum (the leftmost one on a tie) and replaces it by its sum. Return the number of operations until the array is non-decreasing.

**Example**
```
[5,2,3,1] → 2   ([5,2,4], then [5,6])
[1,2,2]   → 0
```

**Constraints**
* `1 <= n <= 50`, numbers from `-1000` to `1000`
''',
approach=r'''
**Only local changes.** Count the places where a number is larger than the next one; the array is sorted when there are none. A merge changes only the pairs around it. Old heap entries are not removed: when an entry comes up whose left number is gone or whose sum is no longer right, skip it.

* Time: **O(n log n)** — each merge adds at most two heap entries.
* Space: **O(n)** — heap and links.
''',
tc="nlogn", sc="n",
java=r'''
public class PairRemoval {

    public int minimumPairRemoval(int[] nums) {
        int n = nums.length, falls = 0, operations = 0;
        long[] value = new long[n];
        int[] before = new int[n], after = new int[n];
        boolean[] gone = new boolean[n];
        PriorityQueue<long[]> pairs = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Long.compare(a[0], b[0]) : Long.compare(a[1], b[1]));
        for (int i = 0; i < n; i++) {
            value[i] = nums[i];
            before[i] = i - 1;
            after[i] = i + 1;
            if (i + 1 < n) pairs.add(new long[]{(long) nums[i] + nums[i + 1], i});
            if (i + 1 < n && nums[i] > nums[i + 1]) falls++;
        }
        while (falls > 0) {
            long[] pair = pairs.poll();
            int i = (int) pair[1], j = after[i];
            if (gone[i] || j == n || value[i] + value[j] != pair[0]) continue; // outdated
            int left = before[i], right = after[j];
            if (left >= 0 && value[left] > value[i]) falls--;
            if (value[i] > value[j]) falls--;
            if (right < n && value[j] > value[right]) falls--;
            value[i] = pair[0];
            gone[j] = true;
            after[i] = right;
            if (right < n) before[right] = i;
            operations++;
            if (left >= 0) {
                if (value[left] > value[i]) falls++;
                pairs.add(new long[]{value[left] + value[i], left});
            }
            if (right < n) {
                if (value[i] > value[right]) falls++;
                pairs.add(new long[]{value[i] + value[right], i});
            }
        }
        return operations;
    }
}
''',
test=r'''
class PairRemovalTest {

    private final PairRemoval solution = new PairRemoval();

    @Test
    void examples() {
        assertEquals(2, solution.minimumPairRemoval(new int[]{5, 2, 3, 1}));
        assertEquals(0, solution.minimumPairRemoval(new int[]{1, 2, 2}));
        assertEquals(1, solution.minimumPairRemoval(new int[]{2, 1}));
        assertEquals(0, solution.minimumPairRemoval(new int[]{7}));
        assertEquals(4, solution.minimumPairRemoval(new int[]{3, -2, 4, -5, 1}));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, V = a.slice(), G = {}, H = []; let o = 0; const L = () => V.map((_, i) => i).filter(i => !G[i]), F = () => { const l = L(); return l.filter((i, k) => k + 1 < l.length && V[i] > V[l[k + 1]]).length; }, S = (h, p = []) => [A.arr('values', V.map((x, i) => (G[i] ? '' : x)), { hl: h }), A.arr('heap: sum at index', H.slice().sort((x, y) => x[0] - y[0] || x[1] - y[1]).map(e => `${e[0]} at ${e[1]}`), { noIdx: true, hl: { 0: 'cur' } }), A.vars({ falls: F(), operations: o })]; for (let i = 0; i + 1 < n; i++) H.push([a[i] + a[i + 1], i]); A.step('Put all neighbouring sums into the heap.', S({})); while (F()) { H.sort((x, y) => x[0] - y[0] || x[1] - y[1]); const [s, i] = H.shift(), l = L(), k = l.indexOf(i), j = l[k + 1]; if (k < 0 || j === undefined || V[i] + V[j] !== s) { A.step(`The entry ${s} at ${i} is outdated: skip it.`, S({})); continue; } const p = V[i], q = V[j]; V[i] = s; G[j] = true; o++; const m = L(), t = m.indexOf(i); if (t) H.push([V[m[t - 1]] + s, m[t - 1]]); if (t + 1 < m.length) H.push([s + V[m[t + 1]], i]); A.step(`Smallest pair ${p} + ${q} = ${s}. Add the new neighbouring sums.`, S({ [i]: 'ok', [j]: 'bad' })); } A.step('No number is larger than the next one.', A.arr('values', L().map(i => V[i]), { noIdx: true })); A.step(`${o} operation${o === 1 ? '' : 's'}.`, A.text('Result', o, 'ok'));
}
A.scenario('Two merges', '[5,2,3,1]', () => run([5, 2, 3, 1]));
A.scenario('Outdated entries', '[3,-2,4,-5,1]', () => run([3, -2, 4, -5, 1]));
'''),

P(num=401, slug="binary-watch", title="Binary Watch", diff="Easy", topic="Bit Manipulation", cls="BinaryWatch",
idea="There are only 720 times; count the bits of hour and minute for each one.",
vname="Test every time",
variants=[dict(
name="Choose the lamps",
idea="Switch on lamps one by one and keep only valid times.",
approach=r'''
**Backtracking.** The ten lamps stand for the values 8, 4, 2, 1 hours and 32 … 1 minutes. Go through them in order, so that each selection appears once. As soon as the hour exceeds 11 or the minute 59, stop.

* Time: **O(1)** — at most `2^10` selections.
* Space: **O(1)** — recursion depth of at most ten.
''',
tc="1", sc="1",
java=r'''
public class BinaryWatch {

    private static final int[] LAMPS = {8, 4, 2, 1, 32, 16, 8, 4, 2, 1};

    public List<String> readBinaryWatch(int turnedOn) {
        List<String> out = new ArrayList<>();
        choose(0, turnedOn, 0, 0, out);
        return out;
    }

    private void choose(int from, int left, int hour, int minute, List<String> out) {
        if (hour > 11 || minute > 59) return;
        if (left == 0) {
            out.add(String.format("%d:%02d", hour, minute));
            return;
        }
        for (int i = from; i < LAMPS.length; i++) {
            if (i < 4) choose(i + 1, left - 1, hour + LAMPS[i], minute, out);
            else choose(i + 1, left - 1, hour, minute + LAMPS[i], out);
        }
    }
}
''',
trace=r'''
function run(k) {
  const L = [8, 4, 2, 1, 32, 16, 8, 4, 2, 1], O = []; let n = 0, w = 0; A.step('Four lamps for the hour, six for the minute.', A.arr('lamps', L, { hl: { 0: 'alt', 1: 'alt', 2: 'alt', 3: 'alt' } })); const f = (s, l, h, m) => { const b = h > 11 || m > 59; if (b || !l) { if (b) w++; else n++; const t = `${h}:${String(m).padStart(2, '0')}`; if (n + w <= 40) A.step(b ? `${h > 11 ? `Hour ${h}` : `Minute ${m}`} is not possible.` : `${t} is a valid time.`, A.arr('lamps', L, { hl: Object.fromEntries(O.map(i => [i, b ? 'bad' : 'ok'])) }), A.vars({ found: n })); return; } for (let i = s; i < 10; i++) { O.push(i); f(i + 1, l - 1, h + (i < 4 ? L[i] : 0), m + (i < 4 ? 0 : L[i])); O.pop(); } }; f(0, k, 0, 0); A.step(`${n} times in total.`, A.text('Result', `${n} times`, 'ok'));
}
A.scenario('One lamp', 'turnedOn = 1', () => run(1));
A.scenario('Two lamps, beginning of the search', 'turnedOn = 2', () => run(2));
''',
)],
spec=r'''
A binary watch shows the hour (0–11) with 4 lamps and the minute (0–59) with 6 lamps. Return all times with exactly `turnedOn` lamps on, in any order. The hour has no leading zero, the minute always two digits.

**Example**
```
turnedOn = 1 → ["0:01","0:02","0:04","0:08","0:16","0:32","1:00","2:00","4:00","8:00"]
turnedOn = 9 → []
```

**Constraints**
* `0 <= turnedOn <= 10`
''',
approach=r'''
**Turn the question around.** Instead of choosing lamps and checking whether they show a valid time, go through all valid times and count their lamps with `Integer.bitCount`.

* Time: **O(1)** — always 720 times.
* Space: **O(1)** — besides the result.
''',
tc="1", sc="1",
java=r'''
public class BinaryWatch {

    public List<String> readBinaryWatch(int turnedOn) {
        List<String> out = new ArrayList<>();
        for (int h = 0; h < 12; h++)
            for (int m = 0; m < 60; m++) if (Integer.bitCount(h) + Integer.bitCount(m) == turnedOn) out.add(h + (m < 10 ? ":0" : ":") + m);
        return out;
    }
}
''',
test=r'''
class BinaryWatchTest {

    private final BinaryWatch solution = new BinaryWatch();

    @Test
    void examples() {
        assertEquals(Set.of("0:01", "0:02", "0:04", "0:08", "0:16", "0:32", "1:00", "2:00", "4:00", "8:00"), new HashSet<>(solution.readBinaryWatch(1)));
        assertEquals(List.of(), solution.readBinaryWatch(9));
        assertEquals(List.of("0:00"), solution.readBinaryWatch(0));
        assertEquals(44, solution.readBinaryWatch(2).size());
    }
}
''',
trace=r'''
function run(k) {
  const B = x => [...x.toString(2)].filter(c => c === '1').length, R = []; let n = 0; A.step(`Look for all times with ${k} lamp${k === 1 ? '' : 's'}.`, A.vars({ 'lamps on': k })); for (let h = 0; h < 12; h++) { const F = []; for (let m = 0; m < 60; m++) { n++; if (B(h) + B(m) === k) F.push(`${h}:${String(m).padStart(2, '0')}`); } R.push(...F); const L = [...h.toString(2).padStart(4, '0')]; A.step(`Hour ${h} has ${B(h)} lamp${B(h) === 1 ? '' : 's'}: ${F.length ? `${F.length} fitting minute${F.length > 1 ? 's' : ''}` : 'no fitting minute'}.`, A.chars('hour lamps 8 4 2 1', L, { hl: Object.fromEntries(L.map((c, i) => [i, c === '1' ? 'ok' : ''])) }), F.length ? A.arr('times', F, { noIdx: true }) : A.arr('times', [], { noIdx: true }), A.vars({ tested: n, found: R.length })); } A.step(`${R.length} times.`, A.text('Result', R.length ? `${R.length} times` : 'none', R.length ? 'ok' : 'bad'));
}
A.scenario('One lamp', 'turnedOn = 1', () => run(1));
A.scenario('Eight lamps', 'turnedOn = 8', () => run(8));
'''),
]
