PROBLEMS = [
P(num=2131, slug="longest-palindrome-by-concatenating-two-letter-words", title="Longest Palindrome by Concatenating Two Letter Words", diff="Medium", topic="Greedy", cls="PalindromeFromWords",
idea="Each word either finds its waiting mirror word or waits itself.",
vname="Table of waiting words",
variants=[dict(
name="Search a partner",
idea="For each unused word, look for its reverse further right.",
approach=r'''
**Marking.** Mark both words as used when a pair is found. Any unused twin word can be the middle.

* Time: **O(n²)** — a search per word.
* Space: **O(n)** — the marks.
''',
tc="n2", sc="n",
java=r'''
public class PalindromeFromWords {

    public int longestPalindrome(String[] words) {
        int n = words.length, length = 0, middle = 0;
        boolean[] used = new boolean[n];
        for (int i = 0; i < n; i++) {
            if (used[i]) continue;
            String w = words[i];
            for (int j = i + 1; j < n && !used[i]; j++) {
                if (used[j] || w.charAt(0) != words[j].charAt(1) || w.charAt(1) != words[j].charAt(0)) continue;
                used[i] = used[j] = true;
                length += 4;
            }
            if (!used[i] && w.charAt(0) == w.charAt(1)) middle = 2;
        }
        return length + middle;
    }
}
''',
trace=r'''
function run(W) {
  const U = {}; let s = 0, m = 0; A.step('Look for a partner for each word.', A.arr('words', W)); W.forEach((w, i) => { if (U[i]) return; let k = -1; for (let j = i + 1; j < W.length && k < 0; j++) if (!U[j] && W[j] === w[1] + w[0]) k = j; if (k >= 0) { U[i] = U[k] = 'ok'; s += 4; } else if (w[0] === w[1]) m = 2; A.step(k >= 0 ? `${w} pairs with ${W[k]} at index ${k}.` : `${w} has no partner${w[0] === w[1] ? ', but can stand in the middle' : ''}.`, A.arr('words', W, { hl: { ...U, ...(k < 0 ? { [i]: w[0] === w[1] ? 'alt' : 'bad' } : {}) } }), A.vars({ pairs: s, middle: m })); }); A.step(`Length ${s} + ${m} = ${s + m}.`, A.text('Result', s + m, 'ok'));
}
A.scenario('Pairs only', '6 words', () => run(['ab', 'ty', 'yt', 'lc', 'cl', 'ab']));
''',
)],
spec=r'''
All words have two letters. Choose some of them and join them in any order to get the longest possible palindrome; each can be used once. Return its length.

**Example**
```
["lc","cl","gg"]                → 6   ("lcggcl")
["ab","ty","yt","lc","cl","ab"] → 8
["cc","ll","xx"]                → 2
```

**Constraints**
* `1 <= words.length <= 10^5`
''',
approach=r'''
**Pairs outside, one twin in the middle.** A word and its reverse go to opposite sides and add 4. This also holds for two equal twins like `gg`. In the end, one unpaired twin word may stand in the middle and adds 2. A 26 × 26 table counts the waiting words.

* Time: **O(n)** — one table access per word.
* Space: **O(1)** — 676 counters.
''',
tc="n", sc="1",
java=r'''
public class PalindromeFromWords {

    public int longestPalindrome(String[] words) {
        int[][] waiting = new int[26][26];
        int length = 0, twins = 0;
        for (String w : words) {
            int a = w.charAt(0) - 'a', b = w.charAt(1) - 'a';
            if (waiting[b][a] > 0) {
                waiting[b][a]--;
                length += 4;
                if (a == b) twins--;
            } else {
                waiting[a][b]++;
                if (a == b) twins++;
            }
        }
        return length + (twins > 0 ? 2 : 0);
    }
}
''',
test=r'''
class PalindromeFromWordsTest {

    private final PalindromeFromWords solution = new PalindromeFromWords();

    @Test
    void examples() {
        assertEquals(6, solution.longestPalindrome(new String[]{"lc","cl","gg"}));
        assertEquals(8, solution.longestPalindrome(new String[]{"ab","ty","yt","lc","cl","ab"}));
        assertEquals(2, solution.longestPalindrome(new String[]{"cc","ll","xx"}));
        assertEquals(6, solution.longestPalindrome(new String[]{"aa","aa","aa"}));
        assertEquals(0, solution.longestPalindrome(new String[]{"ab","ab"}));
    }
}
''',
trace=r'''
function run(W) {
  const M = {}, L = [], R = []; let s = 0; const V = h => [A.arr('words', W, { noIdx: true, hl: h }), A.map('waiting', M)]; A.step('Each word looks for its mirror word.', V({})); W.forEach((w, i) => { const r = w[1] + w[0]; if (M[r]) { if (!--M[r]) delete M[r]; s += 4; L.push(r); R.unshift(w); A.step(`${w}: ${r} is waiting, put both on opposite sides.`, V({ [i]: 'ok' }), A.text('palindrome', `${L.join('')} … ${R.join('')}`), A.vars({ length: s })); } else { M[w] = (M[w] || 0) + 1; A.step(`${w}: no ${r} is waiting, so it waits.`, V({ [i]: 'cur' }), A.vars({ length: s })); } }); const t = Object.keys(M).find(w => w[0] === w[1]); if (t) { s += 2; A.step(`${t} can stand in the middle.`, V({}), A.vars({ length: s })); } const p = L.join('') + (t || '') + R.join(''); A.step(`Length ${s}${p ? `: ${p}` : ''}.`, A.text('Result', s, 'ok'));
}
A.scenario('Twin word in the middle', '["lc","cl","gg"]', () => run(['lc', 'cl', 'gg']));
A.scenario('Pairs only', '6 words', () => run(['ab', 'ty', 'yt', 'lc', 'cl', 'ab']));
'''),

P(num=2523, slug="closest-prime-numbers-in-range", title="Closest Prime Numbers in Range", diff="Medium", topic="Number Theory", cls="ClosestPrimes",
idea="Find all primes up to the right border at once and compare neighbours.",
vname="Sieve of Eratosthenes",
variants=[dict(
name="Test each number",
idea="Divide each number of the range by all candidates up to its square root.",
approach=r'''
**Stop early.** A distance of 1 (only 2 and 3) or 2 cannot be beaten by a later pair, so the search can stop there. Such twin primes are frequent; most ranges end after a few numbers.

* Time: **O(L · √R)** — `L` numbers in the range, if no twins appear.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ClosestPrimes {

    public int[] closestPrimes(int left, int right) {
        int[] best = {-1, -1};
        int last = -1;
        for (int x = Math.max(2, left); x <= right; x++) {
            if (!isPrime(x)) continue;
            if (last > 0 && (best[0] < 0 || x - last < best[1] - best[0])) best = new int[]{last, x};
            if (best[0] > 0 && best[1] - best[0] <= 2) break;
            last = x;
        }
        return best;
    }

    private boolean isPrime(int x) {
        for (int d = 2; d * d <= x; d++) if (x % d == 0) return false;
        return true;
    }
}
''',
trace=r'''
function run(l, r) {
  let q = -1, b = null; const N = [...Array(r - l + 1).keys()].map(i => l + i), H = {}; A.step('Test the numbers one after another.', A.arr('numbers', N, { noIdx: true })); for (let x = Math.max(2, l); x <= r; x++) { let d = 2; while (d * d <= x && x % d) d++; const p = d * d > x; H[x - l] = p ? 'ok' : 'bad'; let t = `${x} is divisible by ${d}.`; if (p) { t = `${x} is prime.`; if (q > 0) { t += ` Distance to ${q}: ${x - q}.`; if (!b || x - q < b[1] - b[0]) b = [q, x]; } q = x; } A.step(t, A.arr('numbers', N, { noIdx: true, hl: H }), A.vars({ best: b ? b.join(', ') : '–' })); if (b && b[1] - b[0] <= 2) { A.step('No later pair can be closer: stop.', A.arr('numbers', N, { noIdx: true, hl: H })); break; } } A.step(b ? `Closest primes: ${b.join(' and ')}.` : 'There are fewer than two primes.', A.arr('Result', b || [-1, -1]));
}
A.scenario('Stops at twin primes', 'left = 10, right = 19', () => run(10, 19));
A.scenario('No pair', 'left = 4, right = 6', () => run(4, 6));
''',
)],
spec=r'''
Return the two primes `num1 < num2` in `[left, right]` with the smallest difference; for ties, the pair with the smallest `num1`. If there are fewer than two primes, return `[-1,-1]`.

**Example**
```
left = 10, right = 19 → [11,13]
left = 4, right = 6   → [-1,-1]
```

**Constraints**
* `1 <= left <= right <= 10^6`
''',
approach=r'''
**Sieve.** Cross out the multiples of each prime, starting at its square. Then walk through the range, remember the last prime and compare. Only neighbouring primes can be closest.

* Time: **O(R log log R)** — the sieve up to `R = right`.
* Space: **O(R)** — one mark per number.
''',
tc="nlogn", sc="n",
java=r'''
public class ClosestPrimes {

    public int[] closestPrimes(int left, int right) {
        boolean[] composite = new boolean[right + 1];
        for (int p = 2; p * p <= right; p++)
            if (!composite[p]) for (int m = p * p; m <= right; m += p) composite[m] = true;
        int[] best = {-1, -1};
        int last = -1;
        for (int x = Math.max(2, left); x <= right; x++) {
            if (composite[x]) continue;
            if (last > 0 && (best[0] < 0 || x - last < best[1] - best[0])) best = new int[]{last, x};
            last = x;
        }
        return best;
    }
}
''',
test=r'''
class ClosestPrimesTest {

    private final ClosestPrimes solution = new ClosestPrimes();

    @Test
    void examples() {
        assertArrayEquals(new int[]{11, 13}, solution.closestPrimes(10, 19));
        assertArrayEquals(new int[]{-1, -1}, solution.closestPrimes(4, 6));
        assertArrayEquals(new int[]{2, 3}, solution.closestPrimes(1, 1000000));
        assertArrayEquals(new int[]{29, 31}, solution.closestPrimes(19, 31));
        assertArrayEquals(new int[]{-1, -1}, solution.closestPrimes(1, 1));
    }
}
''',
trace=r'''
function run(l, r) {
  const N = [...Array(r - 1).keys()].map(i => i + 2), C = {}; const V = h => A.arr('numbers', N, { noIdx: true, hl: { ...Object.fromEntries(Object.keys(C).map(x => [x - 2, 'bad'])), ...h } }); A.step(`Write down the numbers from 2 to ${r}.`, V({})); for (let p = 2; p * p <= r; p++) { if (C[p]) continue; for (let m = p * p; m <= r; m += p) C[m] = 1; A.step(`Cross out the multiples of ${p}, starting at ${p * p}.`, V({ [p - 2]: 'ok' })); } let q = -1, b = null; for (let x = Math.max(2, l); x <= r; x++) { if (C[x]) continue; const n = q > 0 && (!b || x - q < b[1] - b[0]); if (n) b = [q, x]; A.step(q < 0 ? `First prime in the range: ${x}.` : `${x} − ${q} = ${x - q}${n ? ', the closest so far' : ''}.`, V({ [x - 2]: 'cur', ...(q > 0 ? { [q - 2]: 'alt' } : {}) }), A.vars({ best: b ? b.join(', ') : '–' })); q = x; } A.step(b ? `Closest primes: ${b.join(' and ')}.` : 'There are fewer than two primes.', A.arr('Result', b || [-1, -1]));
}
A.scenario('Primes 10 to 19', 'left = 10, right = 19', () => run(10, 19));
A.scenario('Later pair is closer', 'left = 19, right = 31', () => run(19, 31));
'''),

P(num=2929, slug="distribute-candies-among-children-ii", title="Distribute Candies Among Children II", diff="Medium", topic="Math", cls="DistributeCandies",
idea="Count all distributions, subtract those in which a child gets too much, and correct for double counting.",
vname="Inclusion and exclusion",
variants=[dict(
name="Loop over the first child",
idea="For a fixed first share, the possible shares of the second child form an interval.",
approach=r'''
**One loop, one formula.** With `rest` candies left, the second child gets between `max(0, rest - limit)` and `min(rest, limit)`. The third gets what remains.

* Time: **O(min(n, limit))** — one step per share of the first child.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class DistributeCandies {

    public long distributeCandies(int n, int limit) {
        long total = 0;
        for (int first = 0; first <= Math.min(n, limit); first++) {
            int rest = n - first;
            total += Math.max(0, Math.min(rest, limit) - Math.max(0, rest - limit) + 1);
        }
        return total;
    }
}
''',
trace=r'''
function run(n, l) {
  let s = 0; A.step(`${n} candies, at most ${l} per child.`, A.vars({ n, limit: l })); for (let f = 0; f <= Math.min(n, l); f++) { const r = n - f, a = Math.max(0, r - l), b = Math.min(r, l), w = Math.max(0, b - a + 1); s += w; const L = []; for (let x = a; x <= b; x++) L.push(`${f}+${x}+${r - x}`); A.step(w ? `First child ${f}: the second gets ${a === b ? a : `${a} to ${b}`}, ${w} way${w > 1 ? 's' : ''}.` : `First child ${f}: ${r} candies are too many for two children.`, A.arr('distributions', L, { noIdx: true }), A.vars({ total: s })); } A.step(`${s} ways.`, A.text('Result', s, 'ok'));
}
A.scenario('Every split allowed', 'n = 3, limit = 3', () => run(3, 3));
A.scenario('Two may exceed', 'n = 8, limit = 3', () => run(8, 3));
''',
)],
spec=r'''
Return in how many ways `n` candies can be given to 3 children so that nobody gets more than `limit`.

**Example**
```
n = 5, limit = 2 → 3
n = 3, limit = 3 → 10
```

**Constraints**
* `1 <= n, limit <= 10^6`
''',
approach=r'''
**Stars and bars.** `n` candies can be split among 3 children in `(n + 2)(n + 1) / 2` ways. If one child surely gets more than the limit, give `limit + 1` candies in advance and distribute the rest freely. Subtract this 3 times, add back the cases with two such children 3 times, and subtract the case with all three.

* Time: **O(1)** — four terms.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class DistributeCandies {

    public long distributeCandies(int n, int limit) {
        int over = limit + 1;
        return ways(n) - 3 * ways(n - over) + 3 * ways(n - 2L * over) - ways(n - 3L * over);
    }

    private long ways(long candies) {
        return candies < 0 ? 0 : (candies + 2) * (candies + 1) / 2;
    }
}
''',
test=r'''
class DistributeCandiesTest {

    private final DistributeCandies solution = new DistributeCandies();

    @Test
    void examples() {
        assertEquals(3L, solution.distributeCandies(5, 2));
        assertEquals(10L, solution.distributeCandies(3, 3));
        assertEquals(0L, solution.distributeCandies(7, 2));
        assertEquals(500001500001L, solution.distributeCandies(1000000, 1000000));
    }
}
''',
trace=r'''
function run(n, l) {
  const W = c => (c < 0 ? 0 : (c + 2) * (c + 1) / 2); let s = 0; A.step(`${n} candies, at most ${l} per child.`, A.vars({ n, limit: l })); [[1, 'without a limit'], [-3, 'one child has too much (3 choices)'], [3, 'two children have too much (3 choices)'], [-1, 'all three have too much']].forEach(([f, t], i) => { const c = n - i * (l + 1), w = W(c); s += f * w; A.step(`${t[0].toUpperCase() + t.slice(1)}: ${c < 0 ? 'not enough candies, 0 ways' : `${c} free candies, ${w} ways`}.`, A.vars({ 'free candies': Math.max(c, 0), ways: w, factor: f, total: s })); }); A.step(`${s} ways.`, A.text('Result', s, 'ok'));
}
A.scenario('Tight limit', 'n = 5, limit = 2', () => run(5, 2));
A.scenario('Two may exceed', 'n = 8, limit = 3', () => run(8, 3));
'''),

P(num=1432, slug="max-difference-you-can-get-from-changing-an-integer", title="Max Difference You Can Get From Changing an Integer", diff="Medium", topic="Greedy", cls="MaxDifferenceDigits",
idea="The leftmost digit that can be improved decides.",
vname="Choose the best digit directly",
variants=[dict(
name="Try all replacements",
idea="There are only 100 pairs of digits.",
approach=r'''
**Brute force.** Replace `x` by `y` for all pairs, skip results with a leading zero, and keep the largest and smallest one.

* Time: **O(log num)** — 100 replacements of all digits.
* Space: **O(log num)** — the digits as text.
''',
tc="logn", sc="logn",
java=r'''
public class MaxDifferenceDigits {

    public int maxDiff(int num) {
        String s = String.valueOf(num);
        int high = num, low = num;
        for (char x = '0'; x <= '9'; x++) {
            for (char y = '0'; y <= '9'; y++) {
                String t = s.replace(x, y);
                if (t.charAt(0) == '0') continue;
                high = Math.max(high, Integer.parseInt(t));
                low = Math.min(low, Integer.parseInt(t));
            }
        }
        return high - low;
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n); let H = n, L = n; A.step('Replace each digit by all others.', A.chars('num', s)); for (const x of [...new Set(s)].sort()) { const R = [...'0123456789'].map(y => s.replaceAll(x, y)), o = R.map(t => t[0] !== '0'); R.forEach((t, i) => { if (o[i]) { H = Math.max(H, t); L = Math.min(L, t); } }); A.step(`Replace ${x} by 0 to 9.`, A.arr('results', R, { hl: Object.fromEntries(R.map((t, i) => [i, !o[i] ? 'bad' : +t === H ? 'ok' : +t === L ? 'alt' : ''])) }), A.vars({ largest: H, smallest: L })); } A.step('Replacing a digit that does not occur changes nothing.', A.vars({ largest: H, smallest: L })); A.step(`${H} − ${L} = ${H - L}.`, A.text('Result', H - L, 'ok'));
}
A.scenario('Leading 9', '9288', () => run(9288));
''',
)],
spec=r'''
Choose a digit `x` and a digit `y` and replace every `x` in `num` by `y`. Do this twice independently, giving `a` and `b`; no leading zero is allowed. Return the largest `a - b`.

**Example**
```
555 → 888   (999 − 111)
9   → 8
```

**Constraints**
* `1 <= num <= 10^8`
''',
approach=r'''
**Largest and smallest result.** For the largest, turn the first digit that is not 9 into 9. For the smallest, turn the first digit into 1 if it is not 1 already. If it is, turn the first later digit above 1 into 0; the digit 1 itself must not become 0, because it leads the number.

* Time: **O(log num)** — a few passes over the digits.
* Space: **O(log num)** — the digits as text.
''',
tc="logn", sc="logn",
java=r'''
public class MaxDifferenceDigits {

    public int maxDiff(int num) {
        String s = String.valueOf(num), high = s, low = s;
        for (char c : s.toCharArray()) {
            if (c == '9') continue;
            high = s.replace(c, '9');
            break;
        }
        if (s.charAt(0) != '1') low = s.replace(s.charAt(0), '1');
        else for (char c : s.toCharArray()) {
            if (c <= '1') continue;
            low = s.replace(c, '0');
            break;
        }
        return Integer.parseInt(high) - Integer.parseInt(low);
    }
}
''',
test=r'''
class MaxDifferenceDigitsTest {

    private final MaxDifferenceDigits solution = new MaxDifferenceDigits();

    @Test
    void examples() {
        assertEquals(888, solution.maxDiff(555));
        assertEquals(8, solution.maxDiff(9));
        assertEquals(820000, solution.maxDiff(123456));
        assertEquals(80000, solution.maxDiff(10000));
        assertEquals(8700, solution.maxDiff(9288));
    }
}
''',
trace=r'''
function run(n) {
  const s = String(n), i = [...s].findIndex(c => c !== '9'), H = i < 0 ? s : s.replaceAll(s[i], '9'); const M = (t, c) => A.chars('num', t, { hl: Object.fromEntries([...s].map((x, k) => [k, x === c ? 'ok' : ''])) }); A.step('Look for the largest and the smallest result.', A.chars('num', s)); A.step(i < 0 ? 'All digits are 9: nothing to raise.' : `Largest: the first digit that is not 9 is ${s[i]}.`, M(s, i < 0 ? '' : s[i])); A.step(`Largest result: ${H}.`, A.chars('a', H)); const f = s[0] !== '1', j = f ? 0 : [...s].findIndex(c => c > '1'), L = j < 0 ? s : s.replaceAll(s[j], f ? '1' : '0'); A.step(f ? `Smallest: the first digit ${s[0]} becomes 1.` : j < 0 ? 'Smallest: only 0 and 1 occur, nothing to lower.' : `Smallest: the first digit is 1 already, so ${s[j]} becomes 0.`, M(s, j < 0 ? '' : s[j])); A.step(`Smallest result: ${L}.`, A.chars('b', L)); A.step(`${H} − ${L} = ${H - L}.`, A.text('Result', H - L, 'ok'));
}
A.scenario('Leading 1', '123456', () => run(123456));
A.scenario('Leading 9', '9288', () => run(9288));
'''),

P(num=1717, slug="maximum-score-from-removing-substrings", title="Maximum Score From Removing Substrings", diff="Medium", topic="Stack", cls="MaximumGain",
idea="Remove the more valuable pair wherever possible, then the other one from what is left.",
vname="Two counters",
variants=[dict(
name="Two passes with a stack",
idea="First remove all expensive pairs with a stack, then all cheap ones from the result.",
approach=r'''
**Like matching brackets.** The stack holds the letters that are left. If the top and the new letter form the pair, pop. The second pass works on what the first one left.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the remaining letters.
''',
tc="n", sc="n",
java=r'''
public class MaximumGain {

    private int gain;

    public int maximumGain(String s, int x, int y) {
        gain = 0;
        String high = x >= y ? "ab" : "ba", low = x >= y ? "ba" : "ab";
        remove(remove(s, high, Math.max(x, y)), low, Math.min(x, y));
        return gain;
    }

    private String remove(String s, String pair, int points) {
        StringBuilder stack = new StringBuilder();
        for (char c : s.toCharArray()) {
            int top = stack.length() - 1;
            if (top >= 0 && stack.charAt(top) == pair.charAt(0) && c == pair.charAt(1)) {
                stack.setLength(top);
                gain += points;
            } else stack.append(c);
        }
        return stack.toString();
    }
}
''',
trace=r'''
function run(s, x, y) {
  let t = 0; const f = (u, p, v) => { const k = []; A.step(`Remove all ${p} for ${v} points each.`, A.chars('text', u), A.vars({ points: t })); [...u].forEach((c, i) => { const o = k.at(-1) === p[0] && c === p[1]; if (o) { k.pop(); t += v; } else k.push(c); A.step(o ? `${p[0]} on top and ${c}: remove the pair.` : `Push ${c}.`, A.chars('text', u, { hl: { [i]: o ? 'ok' : 'cur' } }), A.stack('stack', k), A.vars({ points: t })); }); return k.join(''); }; const h = x >= y; const r = f(f(s, h ? 'ab' : 'ba', Math.max(x, y)), h ? 'ba' : 'ab', Math.min(x, y)); A.step(`Left over: ${r || 'nothing'}. ${t} points.`, A.text('Result', t, 'ok'));
}
A.scenario('ba is worth more', 'x = 4, y = 5', () => run('cdbcbbaaabab', 4, 5));
''',
)],
spec=r'''
Removing a substring `"ab"` gives `x` points, removing `"ba"` gives `y` points. Repeat as often as possible. Return the largest total.

**Example**
```
"cdbcbbaaabab", x = 4, y = 5   → 19
"aabbaaxybbaabb", x = 5, y = 4 → 20
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= x, y <= 10^4`
''',
approach=r'''
**Greedy.** Between other letters, the number of removable pairs is always `min(#a, #b)`, in any order. So get as many expensive pairs as possible. For the expensive pair `first second`: count waiting `first` letters; a `second` either completes a pair or stays. When the part ends, the letters left have the form `second…first…`; they form `min` cheap pairs.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
''',
tc="n", sc="1",
java=r'''
public class MaximumGain {

    public int maximumGain(String s, int x, int y) {
        char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
        int high = Math.max(x, y), low = Math.min(x, y), open = 0, rest = 0, gain = 0;
        for (char c : s.toCharArray()) {
            if (c == first) open++;
            else if (c == second) {
                if (open > 0) {
                    open--;
                    gain += high;
                } else rest++;
            } else {
                gain += low * Math.min(open, rest);
                open = rest = 0;
            }
        }
        return gain + low * Math.min(open, rest);
    }
}
''',
test=r'''
class MaximumGainTest {

    private final MaximumGain solution = new MaximumGain();

    @Test
    void examples() {
        assertEquals(19, solution.maximumGain("cdbcbbaaabab", 4, 5));
        assertEquals(20, solution.maximumGain("aabbaaxybbaabb", 5, 4));
        assertEquals(0, solution.maximumGain("aaa", 1, 1));
        assertEquals(7, solution.maximumGain("ab", 7, 9));
    }
}
''',
trace=r'''
function run(s, x, y) {
  const [f, g] = x >= y ? 'ab' : 'ba', H = Math.max(x, y), L = Math.min(x, y); let o = 0, r = 0, t = 0; A.step(`${f}${g} is worth ${H}, ${g}${f} is worth ${L}. Prefer ${f}${g}.`, A.chars('s', s)); [...s].forEach((c, i) => { let m, k = 'cur'; if (c === f) { o++; m = `${f} waits`; } else if (c === g) { if (o) { o--; t += H; m = `${g} completes ${f}${g}: +${H}`; k = 'ok'; } else { r++; m = `no ${f} is waiting, ${g} is left over`; } } else { const q = Math.min(o, r); t += q * L; m = `${c} ends the part${q ? `: ${q} × ${L} for ${g}${f}` : ''}`; o = r = 0; k = 'bad'; } A.step(`${m}.`, A.chars('s', s, { hl: { [i]: k } }), A.vars({ [`${f} waiting`]: o, [`${g} left over`]: r, points: t })); }); const q = Math.min(o, r); t += q * L; A.step(`At the end: ${q} × ${L} for ${g}${f}.`, A.vars({ points: t })); A.step(`${t} points.`, A.text('Result', t, 'ok'));
}
A.scenario('ba is worth more', 'x = 4, y = 5', () => run('cdbcbbaaabab', 4, 5));
A.scenario('ab is worth more', 'x = 5, y = 4', () => run('aabbaaxybbaabb', 5, 4));
'''),

P(num=3203, slug="find-minimum-diameter-after-merging-two-trees", title="Find Minimum Diameter After Merging Two Trees", diff="Hard", topic="Tree", cls="MergeTreesDiameter",
idea="Connect the middle nodes of both trees; only the two diameters matter.",
vname="Two searches per tree",
variants=[dict(
name="Search from every node",
idea="Compute the largest distance from every node; the minimum belongs to the center, the maximum is the diameter.",
approach=r'''
**Radius and diameter.** The best node to connect is the one whose largest distance is smallest. The result is the maximum of both diameters and `radius1 + 1 + radius2`.

* Time: **O(n² + m²)** — a search from every node.
* Space: **O(n + m)** — adjacency lists and queue.
''',
tc="n2", sc="n",
java=r'''
public class MergeTreesDiameter {

    public int minimumDiameterAfterMerge(int[][] edges1, int[][] edges2) {
        int[] a = radiusAndDiameter(edges1), b = radiusAndDiameter(edges2);
        return Math.max(Math.max(a[1], b[1]), a[0] + 1 + b[0]);
    }

    private int[] radiusAndDiameter(int[][] edges) {
        int n = edges.length + 1, radius = n, diameter = 0;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        for (int start = 0; start < n; start++) {
            int far = 0;
            Deque<int[]> queue = new ArrayDeque<>(); // node, parent, distance
            queue.add(new int[]{start, -1, 0});
            while (!queue.isEmpty()) {
                int[] p = queue.poll();
                far = p[2];
                for (int to : next.get(p[0])) if (to != p[1]) queue.add(new int[]{to, p[0], p[2] + 1});
            }
            radius = Math.min(radius, far);
            diameter = Math.max(diameter, far);
        }
        return new int[]{radius, diameter};
    }
}
''',
trace=r'''
function run(T) {
  const L = T.map(t => t.p.map((_, i) => String(i))), E = T.flatMap((t, k) => t.e.map(([a, b]) => [`${k}:${a}`, `${k}:${b}`])), N = () => T.flatMap((t, k) => t.p.map(([x, y], i) => ({ id: `${k}:${i}`, label: L[k][i], x: x + k * 210, y }))), R = [], D = [], C = []; A.step('How far is the farthest node from each node?', A.graph('trees', N(), E)); T.forEach((t, k) => { const F = t.p.map((_, s) => { const v = t.p.map(() => -1), q = [s]; v[s] = 0; for (const u of q) for (const [a, b] of t.e) { const w = a === u ? b : b === u ? a : -1; if (w >= 0 && v[w] < 0) { v[w] = v[u] + 1; q.push(w); } } const m = Math.max(...v); L[k][s] = `→${m}`; A.step(`${k ? 'Second' : 'First'} tree, node ${s}: the farthest node is ${m} away.`, A.graph('largest distances', N(), E, { hl: { [`${k}:${s}`]: 'cur' } })); return m; }); R.push(Math.min(...F)); D.push(Math.max(...F)); C.push(F.indexOf(R[k])); }); const m = R[0] + R[1] + 1, r = Math.max(...D, m); A.step(`Connect the nodes with the smallest values: ${R[0]} + 1 + ${R[1]} = ${m}.`, A.graph('merged', N(), [...E, [`0:${C[0]}`, `1:${C[1]}`]], { hl: { [`0:${C[0]}`]: 'ok', [`1:${C[1]}`]: 'ok' } }), A.vars({ 'diameter 1': D[0], 'diameter 2': D[1] })); A.step(`Smallest possible diameter: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Star and edge', '4 and 2 nodes', () => run([{ e: [[0, 1], [0, 2], [0, 3]], p: [[90, 110], [90, 30], [30, 190], [150, 190]] }, { e: [[0, 1]], p: [[60, 60], [60, 170]] }]));
''',
)],
spec=r'''
Two trees are given by their edges. Connect one node of the first with one node of the second by a new edge. Return the smallest possible diameter (longest path, in edges) of the result.

**Example**
```
edges1 = [[0,1],[0,2],[0,3]], edges2 = [[0,1]] → 3
```

**Constraints**
* up to `10^5` nodes each
''',
approach=r'''
**Centers.** From the center of a tree with diameter `d`, every node is at most `⌈d / 2⌉` away. A path over the new edge therefore has at most `⌈d1 / 2⌉ + 1 + ⌈d2 / 2⌉` edges, and no connection is better. The old diameters remain, so take the maximum of the three. A diameter needs two searches: the farthest node from anywhere is one end of a longest path; the farthest from there is the other.

* Time: **O(n + m)** — two breadth-first searches per tree.
* Space: **O(n + m)** — adjacency lists.
''',
tc="n", sc="n",
java=r'''
public class MergeTreesDiameter {

    public int minimumDiameterAfterMerge(int[][] edges1, int[][] edges2) {
        int a = diameter(edges1), b = diameter(edges2);
        return Math.max(Math.max(a, b), (a + 1) / 2 + (b + 1) / 2 + 1);
    }

    private int diameter(int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i <= edges.length; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] end = farthest(next, 0);
        return farthest(next, end[0])[1];
    }

    private int[] farthest(List<List<Integer>> next, int start) {
        int[] distance = new int[next.size()];
        Arrays.fill(distance, -1);
        distance[start] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(start));
        int node = start;
        while (!queue.isEmpty()) {
            node = queue.poll();
            for (int to : next.get(node)) {
                if (distance[to] >= 0) continue;
                distance[to] = distance[node] + 1;
                queue.add(to);
            }
        }
        return new int[]{node, distance[node]};
    }
}
''',
test=r'''
class MergeTreesDiameterTest {

    private final MergeTreesDiameter solution = new MergeTreesDiameter();

    @Test
    void examples() {
        assertEquals(3, solution.minimumDiameterAfterMerge(new int[][]{{0, 1}, {0, 2}, {0, 3}}, new int[][]{{0, 1}}));
        assertEquals(5, solution.minimumDiameterAfterMerge(new int[][]{{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}}, new int[][]{{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}}));
        assertEquals(1, solution.minimumDiameterAfterMerge(new int[][]{}, new int[][]{}));
        assertEquals(5, solution.minimumDiameterAfterMerge(new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}, new int[][]{}));
    }
}
''',
trace=r'''
function run(T) {
  const D = []; const N = d => T.flatMap((t, k) => t.p.map(([x, y], i) => ({ id: `${k}:${i}`, label: d && d.k === k ? d.v[i] : i, x: x + k * 210, y }))), E = T.flatMap((t, k) => t.e.map(([a, b]) => [`${k}:${a}`, `${k}:${b}`])); const S = (k, s) => { const v = T[k].p.map(() => -1), q = [s]; v[s] = 0; for (const u of q) for (const [a, b] of T[k].e) { const w = a === u ? b : b === u ? a : -1; if (w >= 0 && v[w] < 0) { v[w] = v[u] + 1; q.push(w); } } return { v, f: q.at(-1), k }; }; A.step('Two trees.', A.graph('trees', N(), E)); T.forEach((t, k) => { const a = S(k, 0), b = S(k, a.f); A.step(`${k ? 'Second' : 'First'} tree: distances from node 0. Node ${a.f} is farthest.`, A.graph('distances', N(a), E, { hl: { [`${k}:0`]: 'cur', [`${k}:${a.f}`]: 'ok' } })); D.push(b.v[b.f]); A.step(`Distances from node ${a.f}: the diameter is ${D[k]}.`, A.graph('distances', N(b), E, { hl: { [`${k}:${a.f}`]: 'cur', [`${k}:${b.f}`]: 'ok' } }), A.vars(Object.fromEntries(D.map((d, i) => [`diameter ${i + 1}`, d])))); const r = Math.ceil(D[k] / 2), c = t.p.findIndex((_, i) => Math.max(...S(k, i).v) === r); t.c = c; }); const [a, b] = D, m = Math.ceil(a / 2) + Math.ceil(b / 2) + 1, r = Math.max(a, b, m); A.step(`Connect the centers: ⌈${a}/2⌉ + 1 + ⌈${b}/2⌉ = ${m}.`, A.graph('merged', N(), [...E, [`0:${T[0].c}`, `1:${T[1].c}`]], { hl: { [`0:${T[0].c}`]: 'ok', [`1:${T[1].c}`]: 'ok' } })); A.step(`Maximum of ${a}, ${b} and ${m}: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Star and edge', '4 and 2 nodes', () => run([{ e: [[0, 1], [0, 2], [0, 3]], p: [[90, 110], [90, 30], [30, 190], [150, 190]] }, { e: [[0, 1]], p: [[60, 60], [60, 170]] }]));
A.scenario('A long path decides', '6 and 2 nodes', () => run([{ e: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], p: [[30, 40], [90, 40], [150, 40], [150, 120], [90, 120], [30, 120]] }, { e: [[0, 1]], p: [[60, 60], [60, 170]] }]));
'''),

P(num=1411, slug="number-of-ways-to-paint-n-3-grid", title="Number of Ways to Paint N × 3 Grid", diff="Hard", topic="Dynamic Programming", cls="PaintGrid",
idea="Rows have only two kinds of patterns, and the step to the next row is always the same matrix.",
vname="Matrix power",
variants=[dict(
name="Row by row",
idea="Keep the number of ways that end in each kind of row.",
approach=r'''
**Two numbers.** `aba = 3 · aba + 2 · abc` and `abc = 2 · aba + 2 · abc`. For example, below RGR fit GRG, GYG, YRY (kind ABA) and GRY, YRG (kind ABC).

* Time: **O(n)** — one step per row.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class PaintGrid {

    public int numOfWays(int n) {
        long aba = 6, abc = 6;
        for (int row = 1; row < n; row++) {
            long next = (3 * aba + 2 * abc) % 1_000_000_007;
            abc = 2 * (aba + abc) % 1_000_000_007;
            aba = next;
        }
        return (int) ((aba + abc) % 1_000_000_007);
    }
}
''',
trace=r'''
function run(n) {
  let a = 6, b = 6; const r = (p, l) => { const o = []; for (const x of 'RGY') for (const y of 'RGY') for (const z of 'RGY') if (x !== y && y !== z && x !== p[0] && y !== p[1] && z !== p[2]) o.push(x + y + z); return o; }; for (const p of ['RGR', 'RGY']) { const o = r(p); A.step(`Below ${p} fit ${o.length} rows: ${o.filter(q => q[0] === q[2]).length} of kind ABA, ${o.filter(q => q[0] !== q[2]).length} of kind ABC.`, A.chars('row', p), A.arr('rows below', o, { noIdx: true, hl: Object.fromEntries(o.map((q, i) => [i, q[0] === q[2] ? 'ok' : 'alt'])) })); } A.step('First row: 6 of each kind.', A.vars({ row: 1, ABA: a, ABC: b })); for (let i = 2; i <= n; i++) { const c = 3 * a + 2 * b, d = 2 * a + 2 * b; A.step(`Row ${i}: 3 · ${a} + 2 · ${b} = ${c} and 2 · ${a} + 2 · ${b} = ${d}.`, A.vars({ row: i, ABA: c, ABC: d })); a = c; b = d; } A.step(`${a} + ${b} = ${a + b} ways.`, A.text('Result', a + b, 'ok'));
}
A.scenario('Four rows', 'n = 4', () => run(4));
''',
)],
spec=r'''
Paint an `n × 3` grid with three colors so that neighbouring cells differ, horizontally and vertically. Return the number of ways modulo `10^9 + 7`.

**Example**
```
n = 1    → 12
n = 5000 → 30228214
```

**Constraints**
* `1 <= n <= 5000`
''',
approach=r'''
**Two kinds of rows.** ABA uses two colors, ABC all three; there are 6 rows of each kind. Below an ABA row fit 3 of kind ABA and 2 of kind ABC; below an ABC row fit 2 and 2. With the matrix `[[3,2],[2,2]]`, the counts after `n` rows are its power `n - 1` times `(6, 6)`. Repeated squaring computes the power in few steps.

* Time: **O(log n)** — one squaring per bit of `n`.
* Space: **O(1)** — 2 × 2 matrices.
''',
tc="logn", sc="1",
java=r'''
public class PaintGrid {

    private static final int MOD = 1_000_000_007;

    public int numOfWays(int n) {
        long[][] power = {{3, 2}, {2, 2}}, result = {{1, 0}, {0, 1}};
        for (int e = n - 1; e > 0; e >>= 1) {
            if ((e & 1) == 1) result = multiply(result, power);
            power = multiply(power, power);
        }
        return (int) (6 * (result[0][0] + result[0][1] + result[1][0] + result[1][1]) % MOD);
    }

    private long[][] multiply(long[][] a, long[][] b) {
        long[][] c = new long[2][2];
        for (int i = 0; i < 2; i++)
            for (int j = 0; j < 2; j++) c[i][j] = (a[i][0] * b[0][j] + a[i][1] * b[1][j]) % MOD;
        return c;
    }
}
''',
test=r'''
class PaintGridTest {

    private final PaintGrid solution = new PaintGrid();

    @Test
    void examples() {
        assertEquals(12, solution.numOfWays(1));
        assertEquals(54, solution.numOfWays(2));
        assertEquals(246, solution.numOfWays(3));
        assertEquals(30228214, solution.numOfWays(5000));
    }
}
''',
trace=r'''
function run(n) {
  const X = (a, b) => [0, 1].map(i => [0, 1].map(j => a[i][0] * b[0][j] + a[i][1] * b[1][j])); let P = [[3, 2], [2, 2]], R = [[1, 0], [0, 1]], e = n - 1, k = 1; A.step(`Going to the next row multiplies by this matrix. It is needed ${e} times.`, A.grid('one row further', P), A.vars({ exponent: e, binary: e.toString(2) })); while (e) { if (e & 1) { R = X(R, P); A.step(`Bit is 1: multiply the result by the power ${k}.`, A.grid(`power ${k}`, P), A.grid('result', R, { hl: { '0,0': 'ok', '0,1': 'ok', '1,0': 'ok', '1,1': 'ok' } }), A.vars({ 'bits left': e.toString(2) })); } else A.step('Bit is 0: the result stays.', A.grid(`power ${k}`, P), A.grid('result', R), A.vars({ 'bits left': e.toString(2) })); e >>= 1; if (e) { P = X(P, P); k *= 2; A.step(`Square: this is ${k} rows at once.`, A.grid(`power ${k}`, P), A.grid('result', R)); } } const s = R.flat().reduce((a, b) => a + b); A.step(`6 × (${R.flat().join(' + ')}) = ${6 * s} ways for ${n} rows.`, A.text('Result', 6 * s, 'ok'));
}
A.scenario('Six rows', 'n = 6', () => run(6));
A.scenario('Four rows', 'n = 4', () => run(4));
'''),

P(num=888, slug="fair-candy-swap", title="Fair Candy Swap", diff="Easy", topic="Hash Map", cls="FairCandySwap",
idea="The difference of the sums fixes which box Bob must give for each of Alice's.",
vname="Look up the needed partner",
variants=[dict(
name="Try all pairs",
idea="Compare the difference of each pair with the needed one.",
approach=r'''
**Brute force.** Compute both sums once; then each pair takes constant time.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FairCandySwap {

    public int[] fairCandySwap(int[] aliceSizes, int[] bobSizes) {
        int difference = 0;
        for (int y : bobSizes) difference += y;
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes)
            for (int y : bobSizes) if (2 * (y - x) == difference) return new int[]{x, y};
        throw new IllegalArgumentException("no fair swap");
    }
}
''',
trace=r'''
function run(a, b) {
  const S = v => v.reduce((x, y) => x + y), p = S(a), q = S(b); A.step(`Alice has ${p}, Bob has ${q}.`, A.arr('alice', a), A.arr('bob', b)); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) { const u = p - a[i] + b[j], v = q - b[j] + a[i], o = u === v; A.step(`Swap ${a[i]} and ${b[j]}: ${u} and ${v}.`, A.arr('alice', a, { hl: { [i]: o ? 'ok' : 'cur' } }), A.arr('bob', b, { hl: { [j]: o ? 'ok' : 'cur' } })); if (o) { A.step('Both have the same.', A.arr('Result', [a[i], b[j]])); return; } }
}
A.scenario('Bob has more', '[2,6,1] and [5,4,6]', () => run([2, 6, 1], [5, 4, 6]));
''',
)],
spec=r'''
Alice and Bob have boxes with candies and different totals. Each gives one box to the other so that both have the same total afterwards. Return `[Alice's box, Bob's box]`; any valid answer will do.

**Example**
```
alice = [1,1], bob = [2,2] → [1,2]
alice = [1,2], bob = [2,3] → [1,2]
alice = [2], bob = [1,3]   → [2,3]
```

**Constraints**
* up to `10^4` boxes each; an answer exists
''',
approach=r'''
**Solve for y.** Alice gives `x` and gets `y`: `A - x + y = B - y + x`, so `y = x + (B - A) / 2`. Store Bob's sizes in a set and test each `x`.

* Time: **O(n + m)** — sums, set and one lookup per box.
* Space: **O(m)** — Bob's sizes.
''',
tc="n", sc="n",
java=r'''
public class FairCandySwap {

    public int[] fairCandySwap(int[] aliceSizes, int[] bobSizes) {
        int difference = 0;
        MyHashSet<Integer> bob = new MyHashSet<>();
        for (int y : bobSizes) {
            difference += y;
            bob.add(y);
        }
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes) if (bob.contains(x + difference / 2)) return new int[]{x, x + difference / 2};
        throw new IllegalArgumentException("no fair swap");
    }
}
''',
test=r'''
class FairCandySwapTest {

    private final FairCandySwap solution = new FairCandySwap();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2}, solution.fairCandySwap(new int[]{1, 1}, new int[]{2, 2}));
        assertArrayEquals(new int[]{1, 2}, solution.fairCandySwap(new int[]{1, 2}, new int[]{2, 3}));
        assertArrayEquals(new int[]{2, 3}, solution.fairCandySwap(new int[]{2}, new int[]{1, 3}));
        assertArrayEquals(new int[]{5, 4}, solution.fairCandySwap(new int[]{1, 2, 5}, new int[]{2, 4}));
    }
}
''',
trace=r'''
function run(a, b) {
  const S = v => v.reduce((x, y) => x + y), p = S(a), q = S(b), d = (q - p) / 2, B = new Set(b); A.step(`Alice has ${p}, Bob has ${q}.`, A.arr('alice', a), A.arr('bob', b)); A.step(`Bob's box must be ${d < 0 ? `${-d} smaller` : `${d} larger`} than Alice's.`, A.hashTable("Bob's sizes", B), A.vars({ difference: d })); for (let i = 0; i < a.length; i++) { const y = a[i] + d, o = B.has(y); A.step(`Alice gives ${a[i]}: she needs ${y}, ${o ? 'Bob has it' : 'Bob has no such box'}.`, A.arr('alice', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable("Bob's sizes", B, { hl: y })); if (o) { A.step(`Both have ${p - a[i] + y} now.`, A.arr('Result', [a[i], y])); return; } }
}
A.scenario('Alice has more', '[1,2,5] and [2,4]', () => run([1, 2, 5], [2, 4]));
A.scenario('Bob has more', '[2,6,1] and [5,4,6]', () => run([2, 6, 1], [5, 4, 6]));
'''),

P(num=990, slug="satisfiability-of-equality-equations", title="Satisfiability of Equality Equations", diff="Medium", topic="Union Find", cls="EquationsPossible",
idea="All == equations form groups; a != within a group is a contradiction.",
vname="Join equals, then check",
variants=[dict(
name="Color the groups",
idea="Letters are nodes, equalities are edges; a depth-first search colors each connected group.",
approach=r'''
**Connected components.** Build the graph from the `==` equations and give each component a number. In every `!=` equation, the numbers must differ.

* Time: **O(n)** — every edge is visited twice.
* Space: **O(n)** — the adjacency lists.
''',
tc="n", sc="n",
java=r'''
public class EquationsPossible {

    public boolean equationsPossible(String[] equations) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < 26; i++) next.add(new ArrayList<>());
        for (String e : equations) {
            if (e.charAt(1) == '!') continue;
            next.get(e.charAt(0) - 'a').add(e.charAt(3) - 'a');
            next.get(e.charAt(3) - 'a').add(e.charAt(0) - 'a');
        }
        int[] color = new int[26];
        for (int i = 0; i < 26; i++) paint(next, color, i, i + 1);
        for (String e : equations)
            if (e.charAt(1) == '!' && color[e.charAt(0) - 'a'] == color[e.charAt(3) - 'a']) return false;
        return true;
    }

    private void paint(List<List<Integer>> next, int[] color, int node, int c) {
        if (color[node] != 0) return;
        color[node] = c;
        for (int to : next.get(node)) paint(next, color, to, c);
    }
}
''',
trace=r'''
function run(Q) {
  const L = [...new Set(Q.flatMap(e => [e[0], e[3]]))].sort(), n = L.length, N = L.map((x, i) => ({ id: x, label: x, x: 170 + 110 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), y: 125 + 90 * Math.sin(2 * Math.PI * i / n - Math.PI / 2) })), E = Q.filter(e => e[1] === '=').map(e => [e[0], e[3]]), C = {}, K = ['ok', 'alt', 'cur', 'sel', 'bad']; const V = () => A.graph('equalities', N, E, { hl: Object.fromEntries(Object.entries(C).map(([x, c]) => [x, K[c % 5]])) }); A.step('Equalities are edges.', A.arr('equations', Q, { noIdx: true }), V()); let c = 0; for (const s of L) { if (s in C) continue; const g = []; (function f(x) { if (x in C) return; C[x] = c; g.push(x); E.forEach(([a, b]) => { if (a === x) f(b); if (b === x) f(a); }); })(s); A.step(`Group ${c}: ${g.join(', ')}.`, V(), A.map('group', C)); c++; } for (let i = 0; i < Q.length; i++) { const e = Q[i]; if (e[1] === '=') continue; const o = C[e[0]] !== C[e[3]]; A.step(`${e}: groups ${C[e[0]]} and ${C[e[3]]}.`, A.arr('equations', Q, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } }), V()); if (!o) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } A.step('All equations can hold.', A.text('Result', true, 'ok'));
}
A.scenario('Possible', '4 equations', () => run(['a==b', 'c!=d', 'b==e', 'e!=c']));
A.scenario('Contradiction', '4 equations', () => run(['a==b', 'c==d', 'b==c', 'a!=d']));
''',
)],
spec=r'''
Each equation is `"x==y"` or `"x!=y"` with single letters. Return whether numbers can be assigned to the letters so that all equations hold.

**Example**
```
["a==b","b!=a"] → false
["b==a","a==b"] → true
```

**Constraints**
* `1 <= equations.length <= 500`
''',
approach=r'''
**Order matters.** First process all equalities with union-find. Then check the inequalities: both letters must have different roots. Otherwise, give each group its own number.

* Time: **O(n)** — two passes; the chains have at most 26 letters.
* Space: **O(1)** — 26 parents.
''',
tc="n", sc="1",
java=r'''
public class EquationsPossible {

    public boolean equationsPossible(String[] equations) {
        int[] parent = new int[26];
        for (int i = 0; i < 26; i++) parent[i] = i;
        for (String e : equations)
            if (e.charAt(1) == '=') parent[find(parent, e.charAt(0) - 'a')] = find(parent, e.charAt(3) - 'a');
        for (String e : equations)
            if (e.charAt(1) == '!' && find(parent, e.charAt(0) - 'a') == find(parent, e.charAt(3) - 'a')) return false;
        return true;
    }

    private int find(int[] parent, int x) {
        return parent[x] == x ? x : (parent[x] = find(parent, parent[x]));
    }
}
''',
test=r'''
class EquationsPossibleTest {

    private final EquationsPossible solution = new EquationsPossible();

    @Test
    void examples() {
        assertFalse(solution.equationsPossible(new String[]{"a==b","b!=a"}));
        assertTrue(solution.equationsPossible(new String[]{"b==a","a==b"}));
        assertFalse(solution.equationsPossible(new String[]{"a!=a"}));
        assertFalse(solution.equationsPossible(new String[]{"a==b","b!=c","c==a"}));
        assertTrue(solution.equationsPossible(new String[]{"a==b","c!=d","b==e"}));
    }
}
''',
trace=r'''
function run(Q) {
  const P = {}; Q.forEach(e => { P[e[0]] = e[0]; P[e[3]] = e[3]; }); const f = x => (P[x] === x ? x : f(P[x])); const V = (i, c) => [A.arr('equations', Q, { noIdx: true, hl: { [i]: c } }), A.map('parent', P)]; A.step('Every letter is its own group.', V(-1, '')); Q.forEach((e, i) => { if (e[1] !== '=') return; const a = f(e[0]), b = f(e[3]); P[a] = b; A.step(a === b ? `${e}: already in one group.` : `${e}: join the groups of ${a} and ${b}.`, V(i, 'cur')); }); for (let i = 0; i < Q.length; i++) { const e = Q[i]; if (e[1] === '=') continue; const a = f(e[0]), b = f(e[3]), o = a !== b; A.step(`${e}: roots ${a} and ${b}${o ? ' differ' : ', a contradiction'}.`, V(i, o ? 'ok' : 'bad')); if (!o) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } A.step('All equations can hold.', A.text('Result', true, 'ok'));
}
A.scenario('Contradiction over three letters', '3 equations', () => run(['a==b', 'b!=c', 'c==a']));
A.scenario('Possible', '4 equations', () => run(['a==b', 'c!=d', 'b==e', 'e!=c']));
'''),

P(num=894, slug="all-possible-full-binary-trees", title="All Possible Full Binary Trees", diff="Medium", topic="Dynamic Programming", cls="FullBinaryTrees",
idea="A full tree is a root with two smaller full trees; compute all sizes in rising order.",
vname="Build from smaller sizes", helpers=["TreeNode"],
variants=[dict(
name="Plain recursion",
idea="Split the nodes in all ways and build the subtrees anew each time.",
approach=r'''
**Straight from the definition.** The same sizes are requested again and again, but no table is needed.

* Time: **O(3^(n/2) + trees)** — repeated calls for equal sizes, plus the trees that are built.
* Space: **O(2^n)** — the trees.
''',
tc="exp", sc="exp",
java=r'''
public class FullBinaryTrees {

    public List<TreeNode> allPossibleFBT(int n) {
        if (n == 1) return List.of(new TreeNode(0));
        List<TreeNode> trees = new ArrayList<>();
        for (int left = 1; left < n - 1 && n % 2 == 1; left += 2) {
            List<TreeNode> rights = allPossibleFBT(n - 1 - left);
            for (TreeNode l : allPossibleFBT(left)) {
                for (TreeNode r : rights) {
                    TreeNode root = new TreeNode(0);
                    root.left = l;
                    root.right = r;
                    trees.add(root);
                }
            }
        }
        return trees;
    }
}
''',
trace=r'''
function run(n) {
  const C = {}, K = []; A.step(`How many trees have ${n} nodes?`, A.vars({ n })); const f = m => { C[m] = (C[m] || 0) + 1; if (m === 1) return 1; K.push(m); let t = 0; const p = []; for (let l = 1; l < m - 1; l += 2) { const r = f(m - 1 - l), a = f(l); t += a * r; p.push(`${l}+${m - 1 - l}: ${a} × ${r}`); } A.step(`Size ${m}: ${t} tree${t > 1 ? 's' : ''}.`, A.stack('open calls', K.slice()), A.arr('splits', p, { noIdx: true }), A.map('calls by size', C, { hl: m })); K.pop(); return t; }; const r = f(n); A.step(`Size 3 was computed ${C[3]} times.`, A.map('calls by size', C, { hl: 3 })); A.step(`${r} trees.`, A.text('Result', r, 'ok'));
}
A.scenario('Seven nodes', 'n = 7', () => run(7));
''',
)],
spec=r'''
In a full binary tree, every node has 0 or 2 children. Return all full binary trees with `n` nodes; all values are 0.

**Example**
```
n = 7 → 5 trees
n = 3 → [[0,0,0]]
```

**Constraints**
* `1 <= n <= 20`
''',
approach=r'''
**Combine subtrees.** One node is the root, the other `n - 1` are split into an odd number on the left and an odd number on the right. For even `n`, there is no tree. Lists of smaller sizes are computed once, and the trees share their subtrees, since these are never changed.

* Time: **O(2^n)** — the number of trees is a Catalan number; each takes constant time thanks to sharing.
* Space: **O(2^n)** — one root per tree.
''',
tc="exp", sc="exp",
java=r'''
public class FullBinaryTrees {

    public List<TreeNode> allPossibleFBT(int n) {
        if (n % 2 == 0) return List.of();
        List<List<TreeNode>> bySize = new ArrayList<>(); // index k holds the size 2k + 1
        bySize.add(List.of(new TreeNode(0)));
        for (int k = 1; 2 * k + 1 <= n; k++) {
            List<TreeNode> trees = new ArrayList<>();
            for (int left = 0; left < k; left++) {
                for (TreeNode l : bySize.get(left)) {
                    for (TreeNode r : bySize.get(k - 1 - left)) {
                        TreeNode root = new TreeNode(0);
                        root.left = l;
                        root.right = r;
                        trees.add(root);
                    }
                }
            }
            bySize.add(trees);
        }
        return bySize.getLast();
    }
}
''',
test=r'''
class FullBinaryTreesTest {

    private final FullBinaryTrees solution = new FullBinaryTrees();

    @Test
    void examples() {
        assertEquals(5, solution.allPossibleFBT(7).size());
        assertEquals(1, solution.allPossibleFBT(3).size());
        assertEquals(TreeNode.toList(TreeNode.of(0, 0, 0)), TreeNode.toList(solution.allPossibleFBT(3).get(0)));
        assertEquals(0, solution.allPossibleFBT(4).size());
        assertEquals(1, solution.allPossibleFBT(1).size());
        assertEquals(429, solution.allPossibleFBT(15).size());
    }
}
''',
trace=r'''
function run(n) {
  const F = t => { const o = [], q = [t]; while (q.length) { const x = q.shift(); if (!x) { o.push(null); continue; } o.push(0); q.push(x[0] || null, x[1] || null); } while (o.at(-1) === null) o.pop(); return A.tree('tree', A.mkTree(o)); }; const B = [[[]]], C = { 1: 1 }; A.step('Size 1: a single node.', F([]), A.map('trees by size', C)); for (let k = 1; 2 * k + 1 <= n; k++) { const T = [], z = 2 * k + 1; for (let l = 0; l < k; l++) for (const a of B[l]) for (const b of B[k - 1 - l]) { T.push([a, b]); C[z] = T.length; A.step(`Size ${z}: ${2 * l + 1} on the left, ${2 * (k - 1 - l) + 1} on the right.`, F([a, b]), A.map('trees by size', C, { hl: z })); } B.push(T); } A.step(`${B.at(-1).length} trees with ${n} nodes.`, A.text('Result', B.at(-1).length, 'ok'));
}
A.scenario('Seven nodes', 'n = 7', () => run(7));
A.scenario('Five nodes', 'n = 5', () => run(5));
'''),

P(num=3494, slug="find-the-minimum-amount-of-time-to-brew-potions", title="Find the Minimum Amount of Time to Brew Potions", diff="Medium", topic="Prefix Sum", cls="BrewPotions",
idea="A potion may start as soon as it never catches up with the one before it.",
vname="Shortest distance between starts",
variants=[dict(
name="Finish time of every wizard",
idea="Go forward to find the finish of the potion and backward to correct the times of all wizards.",
approach=r'''
**Simulation in two passes.** Going forward, each wizard begins when both the potion and the wizard are ready. This may contain waiting, but the time at the last wizard is right. Going backward from there, every wizard must finish exactly when the next one begins.

* Time: **O(n · m)** — two passes per potion.
* Space: **O(n)** — one time per wizard.
''',
tc="n2", sc="n",
java=r'''
public class BrewPotions {

    public long minTime(int[] skill, int[] mana) {
        int n = skill.length;
        long[] done = new long[n];
        for (int m : mana) {
            long t = 0;
            for (int i = 0; i < n; i++) t = Math.max(t, done[i]) + (long) skill[i] * m;
            done[n - 1] = t;
            for (int i = n - 2; i >= 0; i--) done[i] = done[i + 1] - (long) skill[i + 1] * m;
        }
        return done[n - 1];
    }
}
''',
trace=r'''
function run(S, M) {
  const n = S.length, D = new Array(n).fill(0); A.step('Nobody has worked yet.', A.arr('skill', S), A.arr('mana', M), A.arr('done at', D)); M.forEach((m, j) => { let t = 0; const F = S.map((s, i) => (t = Math.max(t, D[i]) + s * m)); A.step(`Potion ${j}, forward: the last wizard finishes at ${t}.`, A.arr('mana', M, { hl: { [j]: 'cur' } }), A.arr('done with waiting', F, { hl: { [n - 1]: 'ok' } })); D[n - 1] = t; for (let i = n - 2; i >= 0; i--) D[i] = D[i + 1] - S[i + 1] * m; A.step(`Potion ${j}, backward: times without waiting.`, A.arr('mana', M, { hl: { [j]: 'cur' } }), A.arr('done at', D, { hl: Object.fromEntries(D.map((x, i) => [i, x === F[i] ? '' : 'alt'])) })); }); A.step(`All potions are ready at ${D[n - 1]}.`, A.text('Result', D[n - 1], 'ok'));
}
A.scenario('Four potions', 'four wizards', () => run([1, 5, 2, 4], [5, 1, 4, 2]));
''',
)],
spec=r'''
Wizard `i` needs `skill[i] * mana[j]` for potion `j`. Every potion goes through all wizards in order without waiting anywhere, and the potions are brewed in order. Return the smallest total time.

**Example**
```
skill = [1,5,2,4], mana = [5,1,4,2] → 110
skill = [1,1,1], mana = [1,1,1]     → 5
skill = [1,2,3,4], mana = [1,2]     → 21
```

**Constraints**
* `1 <= n, m <= 5000`, values up to `5000`
''',
approach=r'''
**Compare two neighbouring potions.** Let `before(i)` be the sum of the skills before wizard `i`. If potion `j` starts `d` after potion `j - 1`, then wizard `i` is free in time if `d + before(i) · mana[j] >= before(i + 1) · mana[j-1]`. The largest of these differences is the smallest valid `d`. The total is the sum of all `d` plus the duration of the last potion.

* Time: **O(n · m)** — all wizards for each potion.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BrewPotions {

    public long minTime(int[] skill, int[] mana) {
        long start = 0, sum = 0;
        for (int s : skill) sum += s;
        for (int j = 1; j < mana.length; j++) {
            long before = 0, wait = 0;
            for (int s : skill) {
                wait = Math.max(wait, (before + s) * mana[j - 1] - before * mana[j]);
                before += s;
            }
            start += wait;
        }
        return start + sum * mana[mana.length - 1];
    }
}
''',
test=r'''
class BrewPotionsTest {

    private final BrewPotions solution = new BrewPotions();

    @Test
    void examples() {
        assertEquals(110L, solution.minTime(new int[]{1, 5, 2, 4}, new int[]{5, 1, 4, 2}));
        assertEquals(5L, solution.minTime(new int[]{1, 1, 1}, new int[]{1, 1, 1}));
        assertEquals(21L, solution.minTime(new int[]{1, 2, 3, 4}, new int[]{1, 2}));
        assertEquals(25000000L, solution.minTime(new int[]{5000}, new int[]{5000}));
    }
}
''',
trace=r'''
function run(S, M) {
  const P = [0]; S.forEach(s => P.push(P.at(-1) + s)); const sum = P.at(-1); let t = 0; A.step('Potions follow each other through all wizards.', A.arr('skill', S), A.arr('mana', M)); A.step('Skill sum before each wizard.', A.arr('skill', S), A.arr('sum before', P.slice(0, -1))); for (let j = 1; j < M.length; j++) { const D = S.map((s, i) => P[i + 1] * M[j - 1] - P[i] * M[j]), w = Math.max(...D), k = D.indexOf(w); A.step(`Potion ${j}: the wizards finish potion ${j - 1} at these times after its start and get the new one after these.`, A.arr('previous potion finished', S.map((_, i) => P[i + 1] * M[j - 1])), A.arr('new potion on the way for', S.map((_, i) => P[i] * M[j])), A.arr('mana', M, { hl: { [j]: 'cur', [j - 1]: 'alt' } })); t += w; A.step(`The largest difference is ${w} at wizard ${k}: start potion ${j} at ${t}.`, A.arr('difference', D, { hl: { [k]: 'ok' } }), A.vars({ start: t })); } A.step(`The last potion takes ${sum} × ${M.at(-1)} = ${sum * M.at(-1)}: ${t} + ${sum * M.at(-1)} = ${t + sum * M.at(-1)}.`, A.text('Result', t + sum * M.at(-1), 'ok'));
}
A.scenario('Four potions', 'four wizards', () => run([1, 5, 2, 4], [5, 1, 4, 2]));
A.scenario('Two potions', 'four wizards', () => run([1, 2, 3, 4], [1, 2]));
'''),

P(num=1015, slug="smallest-integer-divisible-by-k", title="Smallest Integer Divisible by K", diff="Medium", topic="Math", cls="SmallestRepunit",
idea="Appending a 1 changes only the remainder, and there are at most k of them.",
vname="Follow the remainder",
variants=[dict(
name="Remember all remainders",
idea="Stop when a remainder comes back.",
approach=r'''
**Cycle detection.** No knowledge about 2 and 5 is needed: if a remainder repeats before 0 appears, everything after it repeats too.

* Time: **O(k)** — at most `k` different remainders.
* Space: **O(k)** — the marks.
''',
tc="n", sc="n",
java=r'''
public class SmallestRepunit {

    public int smallestRepunitDivByK(int k) {
        boolean[] seen = new boolean[k];
        int remainder = 0;
        for (int length = 1; ; length++) {
            remainder = (10 * remainder + 1) % k;
            if (remainder == 0) return length;
            if (seen[remainder]) return -1;
            seen[remainder] = true;
        }
    }
}
''',
trace=r'''
function run(k) {
  const S = []; let r = 0; A.step(`Mark the remainders for ${k}.`, A.vars({ k })); for (let l = 1; ; l++) { r = (10 * r + 1) % k; const d = S.indexOf(r); if (d < 0) S.push(r); A.step(`${'1'.repeat(l)} mod ${k} = ${r}${d >= 0 ? ': seen before' : ''}.`, A.arr('remainders', S, { hl: { [d >= 0 ? d : S.length - 1]: d >= 0 ? 'bad' : r ? 'cur' : 'ok' } })); if (!r) { A.step(`Divisible: length ${l}.`, A.text('Result', l, 'ok')); return; } if (d >= 0) { A.step('From here on, everything repeats.', A.text('Result', -1, 'bad')); return; } }
}
A.scenario('Remainders repeat', 'k = 12', () => run(12));
A.scenario('Six ones', 'k = 7', () => run(7));
''',
)],
spec=r'''
Return the length of the smallest number that consists only of the digit 1 and is divisible by `k`, or -1.

**Example**
```
1 → 1
2 → -1
3 → 3   (111)
```

**Constraints**
* `1 <= k <= 10^5`
''',
approach=r'''
**Keep the number small.** From `n` to `10n + 1`, the remainder goes from `r` to `(10r + 1) mod k`. After `k` steps without a 0, some remainder has occurred twice, so the sequence repeats and never reaches 0. This happens exactly if `k` is divisible by 2 or 5.

* Time: **O(k)** — at most `k` steps.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SmallestRepunit {

    public int smallestRepunitDivByK(int k) {
        if (k % 2 == 0 || k % 5 == 0) return -1;
        int remainder = 1 % k, length = 1;
        while (remainder != 0) {
            remainder = (10 * remainder + 1) % k;
            length++;
        }
        return length;
    }
}
''',
test=r'''
class SmallestRepunitTest {

    private final SmallestRepunit solution = new SmallestRepunit();

    @Test
    void examples() {
        assertEquals(1, solution.smallestRepunitDivByK(1));
        assertEquals(-1, solution.smallestRepunitDivByK(2));
        assertEquals(3, solution.smallestRepunitDivByK(3));
        assertEquals(6, solution.smallestRepunitDivByK(7));
        assertEquals(-1, solution.smallestRepunitDivByK(5));
        assertEquals(45, solution.smallestRepunitDivByK(99999));
    }
}
''',
trace=r'''
function run(k) {
  A.step(`Find a number of ones that is divisible by ${k}.`, A.vars({ k })); A.step(`${k} is ${k % 2 && k % 5 ? 'not ' : ''}divisible by 2 or 5.`, A.vars({ 'k mod 2': k % 2, 'k mod 5': k % 5 })); if (k % 2 === 0 || k % 5 === 0) { A.step('Numbers of ones end in 1, multiples of 2 and 5 do not.', A.vars({ k })); A.step('So there is no such number.', A.vars({ k })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } let r = 1 % k, l = 1; const R = [r]; A.step(`1 mod ${k} = ${r}.`, A.chars('number', '1'), A.arr('remainders', R)); while (r) { const q = r; r = (10 * r + 1) % k; l++; R.push(r); A.step(`(10 · ${q} + 1) mod ${k} = ${r}.`, A.chars('number', '1'.repeat(l)), A.arr('remainders', R, { hl: { [l - 1]: r ? 'cur' : 'ok' } })); } A.step(`${'1'.repeat(l)} is divisible by ${k}: length ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Six ones', 'k = 7', () => run(7));
A.scenario('Sixteen ones', 'k = 17', () => run(17));
A.scenario('Impossible', 'k = 10', () => run(10));
'''),

P(num=929, slug="unique-email-addresses", title="Unique Email Addresses", diff="Easy", topic="Hash Map", cls="UniqueEmails",
idea="Bring each address into its normal form and count the different ones.",
vname="Normal form in a set",
variants=[dict(
name="Compare with all earlier ones",
idea="Compare two addresses character by character and skip what is ignored.",
approach=r'''
**Two pointers instead of a set.** While both pointers are in the local names, skip dots, and jump from a plus sign to the `@`. An address counts if it differs from all earlier ones.

* Time: **O(n² · l)** — all pairs of `n` addresses of length `l`.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class UniqueEmails {

    public int numUniqueEmails(String[] emails) {
        int count = 0;
        for (int i = 0; i < emails.length; i++) {
            int j = 0;
            while (j < i && !same(emails[i], emails[j])) j++;
            if (j == i) count++;
        }
        return count;
    }

    private boolean same(String a, String b) {
        int i = 0, j = 0;
        while (true) {
            i = skip(a, i);
            j = skip(b, j);
            if (a.charAt(i) != b.charAt(j)) return false;
            if (a.charAt(i) == '@') return a.substring(i).equals(b.substring(j));
            i++;
            j++;
        }
    }

    private int skip(String s, int i) {
        while (s.charAt(i) == '.') i++;
        return s.charAt(i) == '+' ? s.indexOf('@') : i;
    }
}
''',
trace=r'''
function run(M) {
  const N = e => { const [l, d] = e.split('@'); return `${l.split('+')[0].replaceAll('.', '')}@${d}`; }; let c = 0; const H = {}; A.step('Compare each address with the earlier ones.', A.arr('emails', M, { noIdx: true })); M.forEach((e, i) => { let j = 0; while (j < i && N(M[j]) !== N(e)) { A.step(`${e} differs from ${M[j]}.`, A.arr('emails', M, { noIdx: true, hl: { ...H, [i]: 'cur', [j]: 'alt' } }), A.vars({ count: c })); j++; } const o = j === i; if (o) c++; H[i] = o ? 'ok' : 'bad'; A.step(o ? `${e} is new.` : `${e} is the same as ${M[j]}.`, A.arr('emails', M, { noIdx: true, hl: H }), A.vars({ count: c })); }); A.step(`${c} different addresses.`, A.text('Result', c, 'ok'));
}
A.scenario('Two receivers', '3 addresses', () => run(['test.email+alex@leetcode.com', 'test.e.mail+bob.cathy@leetcode.com', 'testemail+david@lee.tcode.com']));
''',
)],
spec=r'''
In the part before `@`, dots are ignored and everything from the first `+` on is ignored. The domain counts as it is. Return how many different addresses receive mail.

**Example**
```
["test.email+alex@leetcode.com","test.e.mail+bob.cathy@leetcode.com","testemail+david@lee.tcode.com"] → 2
["a@leetcode.com","b@leetcode.com","c@leetcode.com"] → 3
```

**Constraints**
* up to `100` addresses with up to `100` characters
''',
approach=r'''
**Normalize.** Cut the local name at the first `+`, remove its dots and append the domain. A set keeps each normal form once.

* Time: **O(L)** — `L` is the number of all characters.
* Space: **O(L)** — the set.
''',
tc="n", sc="n",
java=r'''
public class UniqueEmails {

    public int numUniqueEmails(String[] emails) {
        MyHashSet<String> seen = new MyHashSet<>();
        for (String e : emails) {
            int at = e.indexOf('@'), plus = e.indexOf('+');
            String local = e.substring(0, plus < 0 || plus > at ? at : plus).replace(".", "");
            seen.add(local + e.substring(at));
        }
        return seen.size();
    }
}
''',
test=r'''
class UniqueEmailsTest {

    private final UniqueEmails solution = new UniqueEmails();

    @Test
    void examples() {
        assertEquals(2, solution.numUniqueEmails(new String[]{"test.email+alex@leetcode.com","test.e.mail+bob.cathy@leetcode.com","testemail+david@lee.tcode.com"}));
        assertEquals(3, solution.numUniqueEmails(new String[]{"a@leetcode.com","b@leetcode.com","c@leetcode.com"}));
        assertEquals(1, solution.numUniqueEmails(new String[]{"a.b@x.com","ab+@x.com","a.b.+c.d@x.com"}));
    }
}
''',
trace=r'''
function run(M) {
  const S = new Set(); A.step('Bring each address into its normal form.', A.arr('emails', M, { noIdx: true })); M.forEach((e, i) => { const [l, d] = e.split('@'), c = l.split('+')[0]; A.step(`${e}: ${c === l ? 'no plus sign' : `cut at the plus sign, ${c} is left`}.`, A.arr('emails', M, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ local: c, domain: d })); const n = `${c.replaceAll('.', '')}@${d}`, o = S.has(n); S.add(n); A.step(`Without dots: ${n}${o ? ', known already' : ', new'}.`, A.arr('emails', M, { noIdx: true, hl: { [i]: o ? 'bad' : 'ok' } }), A.hashTable('normal forms', S, { hl: n })); }); A.step(`${S.size} different addresses.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Two receivers', '3 addresses', () => run(['test.email+alex@leetcode.com', 'test.e.mail+bob.cathy@leetcode.com', 'testemail+david@lee.tcode.com']));
A.scenario('Dots in the domain count', '3 addresses', () => run(['a.b@x.com', 'ab+c@x.com', 'ab@xc.om']));
'''),

P(num=686, slug="repeated-string-match", title="Repeated String Match", diff="Medium", topic="String Matching", cls="RepeatedStringMatch",
idea="Read a in a circle and search b; the match must begin within the first copy.",
vname="KMP on a circular text",
variants=[dict(
name="Repeat and search",
idea="Repeat a until it is long enough, search, and try once more with one additional copy.",
approach=r'''
**Two attempts.** At least `⌈m / n⌉` copies are needed for the length. If `b` begins in the middle of `a`, one more may be needed, but never two.

* Time: **O((n + m) · m)** — `contains` in the worst case.
* Space: **O(n + m)** — the repeated string.
''',
tc="n2", sc="n",
java=r'''
public class RepeatedStringMatch {

    public int repeatedStringMatch(String a, String b) {
        int copies = (b.length() + a.length() - 1) / a.length();
        if (a.repeat(copies).contains(b)) return copies;
        return a.repeat(copies + 1).contains(b) ? copies + 1 : -1;
    }
}
''',
trace=r'''
function run(a, b) {
  const c = Math.ceil(b.length / a.length); A.step('How long must the text be?', A.chars('a', a), A.chars('b', b)); A.step(`⌈${b.length} / ${a.length}⌉ = ${c} copies reach the length of b.`, A.vars({ copies: c })); for (const k of [c, c + 1]) { const t = a.repeat(k), i = t.indexOf(b); A.step(`${k} copies: b ${i < 0 ? 'does not occur' : `occurs at index ${i}`}.`, A.chars('text', t, { hl: i < 0 ? {} : Object.fromEntries([...b].map((_, j) => [i + j, 'ok'])) })); if (i >= 0) { A.step(`${k} copies are needed.`, A.text('Result', k, 'ok')); return; } } A.step('More copies would not help.', A.text('Result', -1, 'bad'));
}
A.scenario('One more copy', 'a = "abcd"', () => run('abcd', 'cdabcdab'));
A.scenario('Impossible', 'a = "abc"', () => run('abc', 'cac'));
''',
)],
spec=r'''
Return how often `a` must be repeated so that `b` is a substring of the result, or -1.

**Example**
```
a = "abcd", b = "cdabcdab" → 3
a = "a", b = "aa"          → 2
```

**Constraints**
* up to `10^4` letters each
''',
approach=r'''
**No repeated string needed.** The character at position `i` is `a[i mod n]`. The border table of KMP avoids going back in the text. A match that begins at `n` or later would also begin earlier by `n`, so stop when the current start reaches `n`. If the match ends at index `i`, `i / n + 1` copies are used.

* Time: **O(n + m)** — table and search.
* Space: **O(m)** — the border table.
''',
tc="n", sc="n",
java=r'''
public class RepeatedStringMatch {

    public int repeatedStringMatch(String a, String b) {
        int n = a.length(), m = b.length();
        int[] border = new int[m];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && b.charAt(i) != b.charAt(k)) k = border[k - 1];
            if (b.charAt(i) == b.charAt(k)) k++;
            border[i] = k;
        }
        for (int i = 0, k = 0; i - k < n; i++) {
            char c = a.charAt(i % n);
            while (k > 0 && c != b.charAt(k)) k = border[k - 1];
            if (c == b.charAt(k)) k++;
            if (k == m) return i / n + 1;
        }
        return -1;
    }
}
''',
test=r'''
class RepeatedStringMatchTest {

    private final RepeatedStringMatch solution = new RepeatedStringMatch();

    @Test
    void examples() {
        assertEquals(3, solution.repeatedStringMatch("abcd", "cdabcdab"));
        assertEquals(2, solution.repeatedStringMatch("a", "aa"));
        assertEquals(-1, solution.repeatedStringMatch("abc", "wxyz"));
        assertEquals(4, solution.repeatedStringMatch("abc", "cabcabca"));
        assertEquals(1, solution.repeatedStringMatch("abc", "b"));
        assertEquals(-1, solution.repeatedStringMatch("aaab", "bb"));
    }
}
''',
trace=r'''
function run(a, b) {
  const n = a.length, m = b.length, B = [0]; for (let i = 1, k = 0; i < m; i++) { while (k && b[i] !== b[k]) k = B[k - 1]; if (b[i] === b[k]) k++; B[i] = k; } A.step('Search b while reading a in a circle.', A.chars('a', a), A.chars('b', b)); A.step('Border table of b.', A.chars('b', b), A.arr('border', B)); let k = 0; for (let i = 0; i - k < n; i++) { const c = a[i % n], o = k; while (k && c !== b[k]) k = B[k - 1]; const f = k !== o; if (c === b[k]) k++; A.step(`Copy ${Math.floor(i / n) + 1}, ${c}: ${f ? 'fall back, ' : ''}${k} character${k === 1 ? '' : 's'} matched.`, A.chars('a', a, { hl: { [i % n]: k ? 'cur' : 'bad' } }), A.chars('b', b, { hl: Object.fromEntries([...Array(k).keys()].map(j => [j, 'ok'])) }), A.vars({ position: i, 'match begins at': i - k + 1 })); if (k === m) { A.step(`${Math.floor(i / n) + 1} copies are needed.`, A.text('Result', Math.floor(i / n) + 1, 'ok')); return; } } A.step('The start has left the first copy: impossible.', A.text('Result', -1, 'bad'));
}
A.scenario('Three copies', 'a = "abcd"', () => run('abcd', 'cdabcdab'));
A.scenario('With falling back', 'a = "aab"', () => run('aab', 'abaaba'));
A.scenario('Impossible', 'a = "abc"', () => run('abc', 'cac'));
'''),

P(num=2038, slug="remove-colored-pieces-if-both-neighbors-are-the-same-color", title="Remove Colored Pieces if Both Neighbors are the Same Color", diff="Medium", topic="Greedy", cls="ColoredPieces",
idea="No move creates or destroys a move of the opponent, so only the numbers count.",
vname="Count the moves of both",
variants=[dict(
name="Play the game",
idea="Really remove the pieces until somebody cannot move.",
approach=r'''
**Simulation.** Which piece a player chooses does not matter, so take the first possible one. This confirms the counting argument, but searches the line again for every move.

* Time: **O(n²)** — up to `n` moves with a search each.
* Space: **O(n)** — the current line.
''',
tc="n2", sc="n",
java=r'''
public class ColoredPieces {

    public boolean winnerOfGame(String colors) {
        StringBuilder line = new StringBuilder(colors);
        for (boolean alice = true; ; alice = !alice) {
            int at = line.indexOf(alice ? "AAA" : "BBB");
            if (at < 0) return !alice;
            line.deleteCharAt(at + 1);
        }
    }
}
''',
trace=r'''
function run(s) {
  A.step('Alice begins.', A.chars('line', s)); for (let a = true; ; a = !a) { const n = a ? 'Alice' : 'Bob', i = s.indexOf(a ? 'AAA' : 'BBB'); if (i < 0) { A.step(`${n} cannot move.`, A.chars('line', s)); A.step(`${a ? 'Bob' : 'Alice'} wins.`, A.text('Result', !a, a ? 'bad' : 'ok')); return; } A.step(`${n} removes the piece at index ${i + 1}.`, A.chars('line', s, { hl: { [i + 1]: 'cur' } })); s = s.slice(0, i + 1) + s.slice(i + 2); A.step('The line closes.', A.chars('line', s)); }
}
A.scenario('Several rounds', '"AAAABBBAB"', () => run('AAAABBBAB'));
A.scenario('Bob has more moves', '"ABBBBBAAA"', () => run('ABBBBBAAA'));
''',
)],
spec=r'''
Pieces with the colors `A` and `B` lie in a line. Alice may only remove an `A` whose two neighbours are both `A`, Bob only a `B` between two `B`; end pieces stay. Alice begins; who cannot move loses. Return whether Alice wins.

**Example**
```
"AAABABB"     → true
"AA"          → false
"ABBBBBBBAAA" → false
```

**Constraints**
* `1 <= colors.length <= 10^5`
''',
approach=r'''
**Independent moves.** Removing a piece from a group of equal letters leaves the group with at least two pieces, so groups never merge. A group of length `L` allows exactly `L - 2` moves, which is the number of its inner pieces. Alice begins, so she needs strictly more moves than Bob.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ColoredPieces {

    public boolean winnerOfGame(String colors) {
        int difference = 0;
        for (int i = 1; i + 1 < colors.length(); i++) {
            char c = colors.charAt(i);
            if (c == colors.charAt(i - 1) && c == colors.charAt(i + 1)) difference += c == 'A' ? 1 : -1;
        }
        return difference > 0;
    }
}
''',
test=r'''
class ColoredPiecesTest {

    private final ColoredPieces solution = new ColoredPieces();

    @Test
    void examples() {
        assertTrue(solution.winnerOfGame("AAABABB"));
        assertFalse(solution.winnerOfGame("AA"));
        assertFalse(solution.winnerOfGame("ABBBBBBBAAA"));
        assertFalse(solution.winnerOfGame("AAABBB"));
        assertTrue(solution.winnerOfGame("AAAAABBB"));
    }
}
''',
trace=r'''
function run(s) {
  let a = 0, b = 0; A.step('Count the pieces between two equal ones.', A.chars('colors', s)); for (let i = 1; i + 1 < s.length; i++) { const o = s[i] === s[i - 1] && s[i] === s[i + 1]; if (o) s[i] === 'A' ? a++ : b++; A.step(`${s.slice(i - 1, i + 2)}: ${o ? `a move for ${s[i] === 'A' ? 'Alice' : 'Bob'}` : 'no move'}.`, A.chars('colors', s, { hl: { [i]: o ? 'ok' : 'bad', [i - 1]: 'sel', [i + 1]: 'sel' } }), A.vars({ Alice: a, Bob: b })); } A.step(`${a} against ${b}: ${a > b ? 'Alice' : 'Bob'} wins.`, A.text('Result', a > b, a > b ? 'ok' : 'bad'));
}
A.scenario('Alice wins', '"AAABABB"', () => run('AAABABB'));
A.scenario('Bob has more moves', '"ABBBBBAAA"', () => run('ABBBBBAAA'));
'''),

P(num=1703, slug="minimum-adjacent-swaps-for-k-consecutive-ones", title="Minimum Adjacent Swaps for K Consecutive Ones", diff="Hard", topic="Sliding Window", cls="ConsecutiveOnes",
idea="Subtract from each position its rank; then all ones must move to the same place, best to the median.",
vname="Median with prefix sums",
variants=[dict(
name="Add up every window",
idea="For each group of k neighbouring ones, add the distances to the middle one.",
approach=r'''
**Without prefix sums.** The middle one stays; the others move next to it. A one that is `d` ranks away saves `d` steps, because its target is `d` cells from the middle.

* Time: **O(n · k)** — `k` distances per window.
* Space: **O(n)** — the positions.
''',
tc="n2", sc="n",
java=r'''
public class ConsecutiveOnes {

    public int minMoves(int[] nums, int k) {
        List<Integer> at = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) if (nums[i] == 1) at.add(i);
        int best = Integer.MAX_VALUE;
        for (int i = 0; i + k <= at.size(); i++) {
            int mid = i + k / 2, cost = 0;
            for (int j = i; j < i + k; j++) cost += Math.abs(at.get(j) - at.get(mid)) - Math.abs(j - mid);
            best = Math.min(best, cost);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  const p = a.flatMap((x, i) => (x ? [i] : [])); let b = Infinity; A.step('Positions of the ones.', A.arr('nums', a), A.arr('position', p)); for (let i = 0; i + k <= p.length; i++) { const m = i + (k >> 1), c = p.slice(i, i + k).map((x, j) => Math.abs(x - p[m]) - Math.abs(i + j - m)), s = c.reduce((x, y) => x + y), r = a.slice(); p.slice(i, i + k).forEach(j => (r[j] = 0)); for (let j = 0; j < k; j++) r[p[m] - m + i + j] = 1; b = Math.min(b, s); A.step(`Gather ones ${i} to ${i + k - 1} around index ${p[m]}: ${c.join(' + ')} = ${s}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(p.slice(i, i + k).map(j => [j, 'cur'])), [p[m]]: 'ok' } }), A.arr('afterwards', r, { range: [p[m] - m + i, p[m] - m + i + k - 1] }), A.vars({ best: b })); } A.step(`${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three of five ones', 'k = 3', () => run([1, 0, 0, 1, 0, 1, 1, 0, 0, 1], 3));
''',
)],
spec=r'''
`nums` contains only 0 and 1. A move swaps two neighbours. Return the fewest moves so that `k` ones stand next to each other.

**Example**
```
[1,0,0,1,0,1], k = 2     → 1
[1,0,0,0,0,0,1,1], k = 3 → 5
[1,1,0,1], k = 2         → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= number of ones`
''',
approach=r'''
**Remove the offsets.** The chosen ones are neighbours in the list of positions `p`. Their targets are `t, t + 1, t + 2, …`, so with `q[i] = p[i] - i` all have to reach the same value. The sum of distances is smallest at the median. Prefix sums over `q` give the cost of each window in constant time: sum on the right minus sum on the left, corrected by the median if `k` is even.

* Time: **O(n)** — one pass for `q`, one over the windows.
* Space: **O(n)** — prefix sums.
''',
tc="n", sc="n",
java=r'''
public class ConsecutiveOnes {

    public int minMoves(int[] nums, int k) {
        List<Integer> q = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) if (nums[i] == 1) q.add(i - q.size());
        long[] sum = new long[q.size() + 1];
        for (int i = 0; i < q.size(); i++) sum[i + 1] = sum[i] + q.get(i);
        int left = k / 2, right = k - 1 - left;
        long best = Long.MAX_VALUE;
        for (int i = 0; i + k <= q.size(); i++) {
            int mid = i + left;
            long cost = (sum[i + k] - sum[mid + 1]) - (sum[mid] - sum[i]) + (long) (left - right) * q.get(mid);
            best = Math.min(best, cost);
        }
        return (int) best;
    }
}
''',
test=r'''
class ConsecutiveOnesTest {

    private final ConsecutiveOnes solution = new ConsecutiveOnes();

    @Test
    void examples() {
        assertEquals(1, solution.minMoves(new int[]{1, 0, 0, 1, 0, 1}, 2));
        assertEquals(5, solution.minMoves(new int[]{1, 0, 0, 0, 0, 0, 1, 1}, 3));
        assertEquals(0, solution.minMoves(new int[]{1, 1, 0, 1}, 2));
        assertEquals(0, solution.minMoves(new int[]{0, 1}, 1));
        assertEquals(4, solution.minMoves(new int[]{1, 0, 1, 0, 1, 0, 1}, 4));
    }
}
''',
trace=r'''
function run(a, k) {
  const p = a.flatMap((x, i) => (x ? [i] : [])), q = p.map((x, i) => x - i), S = [0]; q.forEach(x => S.push(S.at(-1) + x)); A.step(`Bring ${k} ones together.`, A.arr('nums', a, { hl: Object.fromEntries(p.map(i => [i, 'sel'])) })); A.step('Positions of the ones, and the same minus their rank.', A.arr('position', p), A.arr('position − rank', q)); A.step('Prefix sums of these values.', A.arr('position − rank', q), A.arr('prefix sum', S)); let b = Infinity; for (let i = 0; i + k <= q.length; i++) { const m = i + (k >> 1), c = q.slice(i, i + k).map(x => Math.abs(x - q[m])), s = c.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Ones ${i} to ${i + k - 1}: all go to the median ${q[m]}, cost ${s}.`, A.arr('position − rank', q, { range: [i, i + k - 1], hl: { [m]: 'ok' } }), A.arr('nums', a, { hl: Object.fromEntries(p.slice(i, i + k).map(j => [j, 'cur'])) }), A.vars({ cost: s, best: b })); } A.step(`${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([1, 0, 0, 1, 0, 1], 2));
A.scenario('Three of five ones', 'k = 3', () => run([1, 0, 0, 1, 0, 1, 1, 0, 0, 1], 3));
'''),

P(num=1217, slug="minimum-cost-to-move-chips-to-the-same-position", title="Minimum Cost to Move Chips to The Same Position", diff="Easy", topic="Math", cls="MoveChips",
idea="Moves by 2 are free, so only the parity of a position matters.",
vname="Count odd and even",
variants=[dict(
name="Try each position as target",
idea="Compute the cost of moving all chips to the place of each chip.",
approach=r'''
**Direct from the rules.** An odd distance costs 1, an even one nothing. The target can always be the position of some chip.

* Time: **O(n²)** — `n` targets, `n` chips each.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MoveChips {

    public int minCostToMoveChips(int[] position) {
        int best = position.length;
        for (int target : position) {
            int cost = 0;
            for (int p : position) cost += Math.abs(p - target) % 2;
            best = Math.min(best, cost);
        }
        return best;
    }
}
''',
trace=r'''
function run(p) {
  let b = p.length; A.step('Every chip position is a possible target.', A.arr('position', p)); p.forEach((t, i) => { const c = p.map(x => Math.abs(x - t) % 2), s = c.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Target ${t}: cost ${s}.`, A.arr('position', p, { hl: { [i]: 'cur' } }), A.arr('cost per chip', c, { hl: Object.fromEntries(c.map((x, j) => [j, x ? 'bad' : 'ok'])) }), A.vars({ best: b })); }); A.step(`Lowest cost: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two odd chips', '[2,2,2,3,3]', () => run([2, 2, 2, 3, 3]));
''',
)],
spec=r'''
Moving a chip by 2 costs 0, moving it by 1 costs 1. Return the lowest cost to bring all chips to one position.

**Example**
```
[1,2,3]        → 1
[2,2,2,3,3]    → 2
[1,1000000000] → 1
```

**Constraints**
* `1 <= position.length <= 100`, positions up to `10^9`
''',
approach=r'''
**Two piles.** All chips on even positions can gather for free, and so can the odd ones. Then the smaller pile moves by 1.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MoveChips {

    public int minCostToMoveChips(int[] position) {
        int odd = 0;
        for (int p : position) odd += p % 2;
        return Math.min(odd, position.length - odd);
    }
}
''',
test=r'''
class MoveChipsTest {

    private final MoveChips solution = new MoveChips();

    @Test
    void examples() {
        assertEquals(1, solution.minCostToMoveChips(new int[]{1, 2, 3}));
        assertEquals(2, solution.minCostToMoveChips(new int[]{2, 2, 2, 3, 3}));
        assertEquals(1, solution.minCostToMoveChips(new int[]{1, 1000000000}));
        assertEquals(0, solution.minCostToMoveChips(new int[]{4, 8}));
    }
}
''',
trace=r'''
function run(p) {
  let o = 0, e = 0; A.step('Moves by 2 are free.', A.arr('position', p)); p.forEach((x, i) => { x % 2 ? o++ : e++; A.step(`Position ${x} is ${x % 2 ? 'odd' : 'even'}.`, A.arr('position', p, { hl: { [i]: x % 2 ? 'alt' : 'ok' } }), A.vars({ odd: o, even: e })); }); A.step(`Gather both piles for free, then move the smaller one: ${Math.min(o, e)}.`, A.vars({ odd: o, even: e }), A.text('Result', Math.min(o, e), 'ok'));
}
A.scenario('Two odd chips', '[2,2,2,3,3]', () => run([2, 2, 2, 3, 3]));
A.scenario('Far apart', '[1,7,10,1000]', () => run([1, 7, 10, 1000]));
'''),

P(num=1930, slug="unique-length-3-palindromic-subsequences", title="Unique Length-3 Palindromic Subsequences", diff="Medium", topic="Bit Manipulation", cls="PalindromicSubsequences",
idea="For each middle position, every letter that occurs both left and right gives a palindrome.",
vname="Letters on both sides",
variants=[dict(
name="First and last occurrence",
idea="For each outer letter, count the different letters between its first and last occurrence.",
approach=r'''
**Outer letter first.** The widest possible frame contains all possible middle letters. There are only 26 frames.

* Time: **O(26 · n)** — one pass per letter.
* Space: **O(1)** — a mask of 26 bits.
''',
tc="n", sc="1",
java=r'''
public class PalindromicSubsequences {

    public int countPalindromicSubsequence(String s) {
        int total = 0;
        for (char c = 'a'; c <= 'z'; c++) {
            int first = s.indexOf(c), last = s.lastIndexOf(c), middle = 0;
            for (int i = first + 1; i < last; i++) middle |= 1 << s.charAt(i) - 'a';
            total += Integer.bitCount(middle);
        }
        return total;
    }
}
''',
trace=r'''
function run(s) {
  let t = 0; A.step('Frame the text with each letter.', A.chars('s', s)); for (const c of [...new Set(s)].sort()) { const f = s.indexOf(c), l = s.lastIndexOf(c), m = [...new Set(s.slice(f + 1, l))].sort(); const n = l - f > 1 ? m.length : 0; t += n; A.step(f === l ? `${c} occurs only once.` : `${c} from ${f} to ${l}: ${n ? `inside are ${m.join(', ')}` : 'nothing inside'}.`, A.chars('s', s, { range: [f, l], hl: { [f]: 'ok', [l]: 'ok' } }), A.arr('palindromes', n ? m.map(x => c + x + c) : [], { noIdx: true }), A.vars({ total: t })); } A.step('All other letters do not occur.', A.vars({ total: t })); A.step(`${t} different palindromes.`, A.text('Result', t, 'ok'));
}
A.scenario('Three palindromes', '"aabca"', () => run('aabca'));
A.scenario('Repeated palindromes', '"bbcbaba"', () => run('bbcbaba'));
''',
)],
spec=r'''
Return how many different palindromes of length 3 are subsequences of `s`.

**Example**
```
"aabca"   → 3   (aba, aaa, aca)
"adc"     → 0
"bbcbaba" → 4
```

**Constraints**
* `3 <= s.length <= 10^5`, lowercase letters
''',
approach=r'''
**Sets as bits.** `left` holds the letters before the middle, `right` those after it. Counters tell when a letter disappears from the right side. For the middle letter `c`, all letters of `left & right` can be the outer ones; collect them in `outer[c]`, so that repeated palindromes count once.

* Time: **O(n)** — constant work per position.
* Space: **O(1)** — 26 counters and masks.
''',
tc="n", sc="1",
java=r'''
public class PalindromicSubsequences {

    public int countPalindromicSubsequence(String s) {
        int[] count = new int[26], outer = new int[26];
        int left = 0, right = 0;
        for (char c : s.toCharArray()) {
            count[c - 'a']++;
            right |= 1 << c - 'a';
        }
        for (char c : s.toCharArray()) {
            int i = c - 'a';
            if (--count[i] == 0) right &= ~(1 << i);
            outer[i] |= left & right;
            left |= 1 << i;
        }
        int total = 0;
        for (int mask : outer) total += Integer.bitCount(mask);
        return total;
    }
}
''',
test=r'''
class PalindromicSubsequencesTest {

    private final PalindromicSubsequences solution = new PalindromicSubsequences();

    @Test
    void examples() {
        assertEquals(3, solution.countPalindromicSubsequence("aabca"));
        assertEquals(0, solution.countPalindromicSubsequence("adc"));
        assertEquals(4, solution.countPalindromicSubsequence("bbcbaba"));
        assertEquals(1, solution.countPalindromicSubsequence("aaaa"));
    }
}
''',
trace=r'''
function run(s) {
  const O = {}, U = x => [...new Set(x)].sort(); let t = 0; A.step('Each position is the middle once.', A.chars('s', s)); [...s].forEach((c, i) => { const l = U(s.slice(0, i)), r = U(s.slice(i + 1)), b = l.filter(x => r.includes(x)), o = new Set(O[c] ? O[c].split(' ') : []), n = b.filter(x => !o.has(x)); n.forEach(x => o.add(x)); t += n.length; if (o.size) O[c] = [...o].join(' '); A.step(`Middle ${c}: ${b.length ? `${b.join(', ')} on both sides` : 'no letter on both sides'}${b.length ? (n.length ? `, new: ${n.map(x => x + c + x).join(', ')}` : ', nothing new') : ''}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.vars({ left: l.join(' ') || '∅', right: r.join(' ') || '∅', total: t }), A.map('outer letters by middle', O, { hl: c })); }); A.step(`${t} different palindromes.`, A.text('Result', t, 'ok'));
}
A.scenario('Three palindromes', '"aabca"', () => run('aabca'));
A.scenario('Repeated palindromes', '"bbcbaba"', () => run('bbcbaba'));
'''),

P(num=470, slug="implement-rand10-using-rand7", title="Implement Rand10() Using Rand7()", diff="Medium", topic="Randomized", cls="Rand10FromRand7",
idea="Two calls give 49 equally likely numbers; use 40 of them and throw the rest away.",
vname="Two calls as one of 49",
variants=[dict(
name="Half and fifth separately",
idea="One call decides between the lower and the upper half, another one chooses within five numbers.",
approach=r'''
**Two small decisions.** Reject 7, then odd or even is a fair coin. Reject 6 and 7, then 1 to 5 are equally likely. For the upper half, add 5.

* Time: **O(1)** — expected: 7/6 + 7/5, about 2.57 calls of `rand7`.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class Rand10FromRand7 {

    private final Random random = new Random();

    public int rand10() {
        int coin, five;
        do coin = rand7(); while (coin == 7);
        do five = rand7(); while (five > 5);
        return coin % 2 == 0 ? five + 5 : five;
    }

    int rand7() {
        return random.nextInt(7) + 1;
    }
}
''',
trace=r'''
function run(D) {
  let i = 0; const o = [], S = [1, 2, 3, 4, 5, 6, 7]; A.step('First a fair coin, then a number from 1 to 5.', A.arr('rand7', S, { noIdx: true })); while (i < D.length) { while (D[i] === 7) { A.step('Coin: 7 is rejected.', A.arr('rand7', S, { noIdx: true, hl: { 6: 'bad' } })); i++; } const c = D[i++]; A.step(`Coin: ${c} is ${c % 2 ? 'odd, lower half' : 'even, upper half'}.`, A.arr('rand7', S, { noIdx: true, hl: { [c - 1]: 'ok' } })); while (D[i] > 5) { A.step(`Number: ${D[i]} is rejected.`, A.arr('rand7', S, { noIdx: true, hl: { [D[i] - 1]: 'bad' } })); i++; } const f = D[i++], r = c % 2 ? f : f + 5; o.push(r); A.step(`Number ${f}${c % 2 ? '' : ' + 5'}: result ${r}.`, A.arr('rand7', S, { noIdx: true, hl: { [f - 1]: 'ok' } }), A.arr('results', o)); } A.step('Each number from 1 to 10 has the same chance.', A.arr('results', o));
}
A.scenario('With rejections', 'rand7: 7, 4, 6, 3, 1, 5', () => run([7, 4, 6, 3, 1, 5]));
''',
)],
spec=r'''
`rand7()` returns each number from 1 to 7 with equal probability. Build `rand10()` from it, which returns each number from 1 to 10 with equal probability. No other source of randomness is allowed.

**Example**
```
three calls → for example 3, 8, 10
```

**Constraints**
* up to `10^5` calls
''',
approach=r'''
**Rejection sampling.** `7 · (rand7() - 1) + rand7()` is uniform from 1 to 49. The first 40 values are four complete groups of ten; taken modulo 10, they are uniform. For 41 to 49, try again. Adding two calls directly would not work, because sums in the middle are more likely.

* Time: **O(1)** — expected: 49/40 rounds of 2 calls, so 2.45 calls of `rand7`.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class Rand10FromRand7 {

    private final Random random = new Random();

    public int rand10() {
        int x;
        do x = 7 * (rand7() - 1) + rand7(); while (x > 40);
        return x % 10 + 1;
    }

    int rand7() {
        return random.nextInt(7) + 1;
    }
}
''',
test=r'''
class Rand10FromRand7Test {

    private final Rand10FromRand7 solution = new Rand10FromRand7();

    @Test
    void examples() {
        int[] count = new int[11];
        for (int i = 0; i < 100_000; i++) count[solution.rand10()]++;
        assertEquals(0, count[0]);
        for (int v = 1; v <= 10; v++) assertTrue(Math.abs(count[v] - 10_000) < 800, v + " occurred " + count[v] + " times");
    }
}
''',
trace=r'''
function run(D) {
  const G = [...Array(7)].map((_, r) => [...Array(7)].map((_, c) => { const x = 7 * r + c + 1; return x > 40 ? '×' : x % 10 + 1; })); A.step('Row: first call. Column: second call. Each result fills exactly 4 of the 49 cells.', A.grid('result of rand10', G)); const o = []; for (let i = 0; i < D.length; i += 2) { const [a, b] = [D[i], D[i + 1]], x = 7 * (a - 1) + b; A.step(`rand7 gives ${a} and ${b}: 7 · ${a - 1} + ${b} = ${x}.`, A.grid('result of rand10', G, { hl: { [`${a - 1},${b - 1}`]: 'cur' } })); if (x > 40) A.step(`${x} is above 40: try again.`, A.grid('result of rand10', G, { hl: { [`${a - 1},${b - 1}`]: 'bad' } })); else { o.push(x % 10 + 1); A.step(`${x} mod 10 + 1 = ${x % 10 + 1}.`, A.grid('result of rand10', G, { hl: { [`${a - 1},${b - 1}`]: 'ok' } }), A.arr('results', o)); } } A.step('Each number from 1 to 10 has the same chance.', A.arr('results', o));
}
A.scenario('Immediate hits', 'rand7: 3, 5, 1, 7', () => run([3, 5, 1, 7]));
A.scenario('Rejected once', 'rand7: 7, 2, 4, 4', () => run([7, 2, 4, 4]));
'''),

P(num=1802, slug="maximum-value-at-a-given-index-in-a-bounded-array", title="Maximum Value at a Given Index in a Bounded Array", diff="Medium", topic="Binary Search", cls="BoundedArrayMaximum",
idea="Fall by 1 on both sides of the peak, down to 1; the sum of this shape is a formula.",
vname="Search the peak value",
variants=[dict(
name="Raise layer by layer",
idea="Start with ones everywhere and put wider and wider layers below the peak.",
approach=r'''
**Pyramid.** The first extra unit goes to the peak alone, the next layer covers three cells, then five, cut off at the borders. When a layer covers the whole array, the rest is divided by `n`.

* Time: **O(min(n, √maxSum))** — the layers get wider with each step; at most `n` until all cells are covered.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class BoundedArrayMaximum {

    public int maxValue(int n, int index, int maxSum) {
        int value = 1, left = index, right = index, rest = maxSum - n;
        while (right - left + 1 < n && rest >= right - left + 1) {
            rest -= right - left + 1;
            value++;
            left = Math.max(0, left - 1);
            right = Math.min(n - 1, right + 1);
        }
        return right - left + 1 == n ? value + rest / n : value;
    }
}
''',
trace=r'''
function run(n, x, s) {
  const a = new Array(n).fill(1); let l = x, r = x, q = s - n; A.step(`Ones everywhere: ${q} units are left.`, A.arr('nums', a, { hl: { [x]: 'cur' } }), A.vars({ rest: q })); while (r - l + 1 < n && q >= r - l + 1) { q -= r - l + 1; for (let i = l; i <= r; i++) a[i]++; A.step(`Raise ${r - l + 1} cell${r > l ? 's' : ''}.`, A.arr('nums', a, { range: [l, r], hl: { [x]: 'ok' } }), A.vars({ rest: q })); l = Math.max(0, l - 1); r = Math.min(n - 1, r + 1); } if (r - l + 1 === n) { const k = Math.floor(q / n); for (let i = 0; i < n; i++) a[i] += k; A.step(`The layers cover everything: raise all by ⌊${q} / ${n}⌋ = ${k}.`, A.arr('nums', a, { hl: { [x]: 'ok' } }), A.vars({ rest: q - k * n })); } else A.step(`${q} unit${q === 1 ? ' is' : 's are'} not enough for ${r - l + 1} cells.`, A.arr('nums', a), A.vars({ rest: q })); A.step(`Largest value: ${a[x]}.`, A.text('Result', a[x], 'ok'));
}
A.scenario('Six cells', 'n = 6, index = 1, maxSum = 10', () => run(6, 1, 10));
A.scenario('Whole array covered', 'n = 3, index = 2, maxSum = 18', () => run(3, 2, 18));
''',
)],
spec=r'''
Build an array of `n` positive integers in which neighbours differ by at most 1 and the sum is at most `maxSum`. Return the largest possible `nums[index]`.

**Example**
```
n = 4, index = 2, maxSum = 6  → 2   ([1,2,2,1] or [1,1,2,1])
n = 6, index = 1, maxSum = 10 → 3
```

**Constraints**
* `1 <= n <= maxSum <= 10^9`
''',
approach=r'''
**Smallest sum for a given peak.** With peak `v`, the cheapest array falls by 1 per step and stays at 1. On a side with `len` cells, this is an arithmetic series: `v - 1, v - 2, …`, possibly filled up with ones. The sum grows with `v`, so search the largest `v` that is affordable.

* Time: **O(log maxSum)** — each test takes constant time.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class BoundedArrayMaximum {

    public int maxValue(int n, int index, int maxSum) {
        int lo = 1, hi = maxSum;
        while (lo < hi) {
            int v = hi - (hi - lo) / 2;
            if (v + side(v, index) + side(v, n - 1 - index) <= maxSum) lo = v;
            else hi = v - 1;
        }
        return lo;
    }

    private long side(long peak, long length) {
        long falling = Math.min(peak - 1, length);
        return falling * (peak - 1 + peak - falling) / 2 + (length - falling);
    }
}
''',
test=r'''
class BoundedArrayMaximumTest {

    private final BoundedArrayMaximum solution = new BoundedArrayMaximum();

    @Test
    void examples() {
        assertEquals(2, solution.maxValue(4, 2, 6));
        assertEquals(3, solution.maxValue(6, 1, 10));
        assertEquals(24, solution.maxValue(1, 0, 24));
        assertEquals(7, solution.maxValue(3, 2, 18));
        assertEquals(1, solution.maxValue(5, 0, 5));
    }
}
''',
trace=r'''
function run(n, x, s) {
  let l = 1, h = s; A.step(`Which value at index ${x} is possible with the sum ${s}?`, A.vars({ low: l, high: h })); while (l < h) { const v = h - Math.floor((h - l) / 2), a = [...Array(n).keys()].map(i => Math.max(1, v - Math.abs(i - x))), t = a.reduce((p, q) => p + q), o = t <= s; A.step(`Peak ${v}: the smallest sum is ${t}. ${o ? 'Possible, try more.' : 'Too much.'}`, A.arr('nums', a, { hl: { [x]: o ? 'ok' : 'bad' } }), A.vars({ low: l, high: h, sum: t })); if (o) l = v; else h = v - 1; } A.step(`Largest value: ${l}.`, A.arr('nums', [...Array(n).keys()].map(i => Math.max(1, l - Math.abs(i - x))), { hl: { [x]: 'ok' } }), A.text('Result', l, 'ok'));
}
A.scenario('Six cells', 'n = 6, index = 1, maxSum = 10', () => run(6, 1, 10));
A.scenario('Peak at the end', 'n = 3, index = 2, maxSum = 18', () => run(3, 2, 18));
'''),
]
