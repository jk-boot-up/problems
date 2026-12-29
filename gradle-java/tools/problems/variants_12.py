"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
2: {"variants": [dict(
name="Convert to large integers",
idea="Read both lists as numbers, add them, and split the sum into digits.",
approach=r'''
**Library arithmetic.** The lists hold the digits in reverse order, so each new digit goes to the front of the text. The numbers can have 100 digits, too many for a `long`, so `BigInteger` is needed.

* Time: **O(n²)** — converting long numbers to and from decimal text; `n` is the longer length.
* Space: **O(n)** — texts and numbers.
''',
tc="n2", sc="n",
java=r'''
public class AddTwoNumbers {

    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        String sum = number(l1).add(number(l2)).toString();
        ListNode head = null;
        for (char c : sum.toCharArray()) {
            ListNode node = new ListNode(c - '0');
            node.next = head;
            head = node;
        }
        return head;
    }

    private java.math.BigInteger number(ListNode list) {
        StringBuilder digits = new StringBuilder();
        for (; list != null; list = list.next) digits.append(list.val);
        return new java.math.BigInteger(digits.reverse().toString());
    }
}
''',
trace=r'''
function run(a, b) {
  const N = x => BigInt([...x].reverse().join('')), p = N(a), q = N(b), s = String(p + q); let L = []; A.step('The last digit comes first in each list.', A.list('l1', a), A.list('l2', b)); A.step(`Read backwards: ${p} and ${q}.`, A.vars({ 'number 1': String(p), 'number 2': String(q) })); A.step(`Add them: ${s}.`, A.chars('sum', s)); [...s].forEach((c, i) => { L = [+c, ...L]; A.step(`Put ${c} in front of the list.`, A.chars('sum', s, { hl: { [i]: 'cur' } }), A.list('result', L, { hl: { 0: 'ok' } })); }); A.step('Done.', A.list('Result', L));
}
A.scenario('Equal length', '342 + 465', () => run([2, 4, 3], [5, 6, 4]));
A.scenario('One digit more', '9999 + 99', () => run([9, 9, 9, 9], [9, 9]));
''',
)], },
22: {"variants": [dict(
name="Generate everything and test",
idea="Build all strings of 2n brackets and keep the balanced ones.",
approach=r'''
**Brute force.** At each place, try both brackets. Only complete strings are tested: the balance must never be negative and must end at 0. Almost all strings fail.

* Time: **O(4ⁿ · n)** — all strings of length `2n`, each tested once.
* Space: **O(n)** — the current string, besides the result.
''',
tc="exp", sc="n",
java=r'''
public class GenerateParentheses {

    public List<String> generateParenthesis(int n) {
        List<String> out = new ArrayList<>();
        build(new char[2 * n], 0, out);
        return out;
    }

    private void build(char[] text, int i, List<String> out) {
        if (i == text.length) {
            if (balanced(text)) out.add(new String(text));
            return;
        }
        for (char c : new char[]{'(', ')'}) {
            text[i] = c;
            build(text, i + 1, out);
        }
    }

    private boolean balanced(char[] text) {
        int open = 0;
        for (char c : text) {
            open += c == '(' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
}
''',
trace=r'''
function run(n) {
  const O = []; let t = 0; A.step(`All strings with ${2 * n} brackets.`, A.vars({ strings: 4 ** n })); for (let m = 0; m < 4 ** n; m++) { const s = [...Array(2 * n).keys()].map(i => ((m >> (2 * n - 1 - i)) & 1 ? ')' : '(')).join(''); let b = 0, k = -1; for (let i = 0; i < s.length && k < 0; i++) { b += s[i] === '(' ? 1 : -1; if (b < 0) k = i; } const o = k < 0 && !b; t++; if (o) O.push(s); A.step(`${s}: ${o ? 'balanced' : k >= 0 ? `bracket ${k} closes nothing` : `${b} not closed`}.`, A.chars('text', s, { hl: o ? Object.fromEntries([...s].map((_, i) => [i, 'ok'])) : k >= 0 ? { [k]: 'bad' } : {} }), A.arr('found', O, { noIdx: true }), A.vars({ tested: t })); } A.step(`${O.length} strings are balanced.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two pairs', 'n = 2', () => run(2));
''',
)], },
981: {"variants": [dict(
name="Scan the entries of a key",
idea="Store all entries of a key in a list and go through it from the end.",
approach=r'''
**Linear search.** Timestamps arrive in ascending order, so the first entry from the end that is not too new is the answer. For keys with many entries, this can take long.

* Time: **O(n)** — for `get`; `set` takes O(1).
* Space: **O(n)** — all entries.
''',
tc="n", sc="n",
java=r'''
public class TimeMap {

    private record Entry(int timestamp, String value) { }

    private final MyHashMap<String, List<Entry>> entries = new MyHashMap<>();

    public void set(String key, String value, int timestamp) {
        entries.computeIfAbsent(key, k -> new ArrayList<>()).add(new Entry(timestamp, value));
    }

    public String get(String key, int timestamp) {
        List<Entry> list = entries.getOrDefault(key, List.of());
        for (int i = list.size() - 1; i >= 0; i--) if (list.get(i).timestamp() <= timestamp) return list.get(i).value();
        return "";
    }
}
''',
trace=r'''
function run(E, Q) {
  const L = []; const V = h => A.arr('entries of "x"', L.map(([t, v]) => `${t}: ${v}`), { hl: h }); A.step('One list per key.', V({})); for (const [t, v] of E) { L.push([t, v]); A.step(`set at ${t}: append ${v}.`, V({ [L.length - 1]: 'cur' })); } for (const q of Q) { let i = L.length - 1; for (; i >= 0 && L[i][0] > q; i--) A.step(`get at ${q}: ${L[i][0]} is too new.`, V({ [i]: 'bad' })); A.step(i >= 0 ? `get at ${q}: ${L[i][0]} fits, return ${L[i][1]}.` : `get at ${q}: nothing is old enough, return "".`, V({ [i]: 'ok' })); }
}
A.scenario('One key, many times', 'set at 1, 4, 7, 10 · get at 5 and 0', () => run([[1, 'a'], [4, 'b'], [7, 'c'], [10, 'd']], [5, 0]));
''',
)], },
75: {"variants": [dict(
name="Count the colors",
idea="Count 0, 1 and 2, then overwrite the array.",
approach=r'''
**Counting sort.** With only three different values, it is enough to know how often each one occurs. A second pass writes them in order.

* Time: **O(n)** — two passes.
* Space: **O(1)** — three counters.
''',
tc="n", sc="1",
java=r'''
public class SortColors {

    public void sortColors(int[] nums) {
        int[] count = new int[3];
        for (int x : nums) count[x]++;
        int i = 0;
        for (int color = 0; color < 3; color++) while (count[color]-- > 0) nums[i++] = color;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const C = [0, 0, 0]; A.step('Count the colors.', A.arr('nums', a), A.arr('count', C)); a.forEach((x, i) => { C[x]++; A.step(`Color ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('count', C, { hl: { [x]: 'ok' } })); }); let k = 0; C.forEach((c, x) => { const h = {}; for (let j = 0; j < c; j++) { h[k] = 'ok'; a[k++] = x; } A.step(`Write ${c} time${c === 1 ? '' : 's'} ${x}.`, A.arr('nums', a, { hl: h }), A.arr('count', C, { hl: { [x]: 'cur' } })); }); A.step('Sorted.', A.arr('Result', a));
}
A.scenario('Six numbers', '[2,0,2,1,1,0]', () => run([2, 0, 2, 1, 1, 0]));
A.scenario('One color is missing', '[2,0,2,0]', () => run([2, 0, 2, 0]));
''',
)], },
13: {"variants": [dict(
name="Add everything, then correct",
idea="Sum all symbols and subtract twice the small one for each special pair.",
approach=r'''
**Correction afterwards.** In `IV`, the plain sum counts 1 + 5 = 6 instead of 4: twice the smaller value too much. Each of the six pairs occurs at most once in a valid number, so `contains` is enough to find them.

* Time: **O(n)** — one pass and six searches.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class RomanToInteger {

    public int romanToInt(String s) {
        int sum = 0;
        for (char c : s.toCharArray()) {
            sum += switch (c) {
                case 'I' -> 1;
                case 'V' -> 5;
                case 'X' -> 10;
                case 'L' -> 50;
                case 'C' -> 100;
                case 'D' -> 500;
                default -> 1000;
            };
        }
        if (s.contains("IV") || s.contains("IX")) sum -= 2;
        if (s.contains("XL") || s.contains("XC")) sum -= 20;
        if (s.contains("CD") || s.contains("CM")) sum -= 200;
        return sum;
    }
}
''',
trace=r'''
function run(s) {
  const V = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 }; let t = 0; A.step('First add all values.', A.chars('s', s)); [...s].forEach((c, i) => { t += V[c]; A.step(`${c} = ${V[c]}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.vars({ sum: t })); }); for (const [P, d] of [[['IV', 'IX'], 2], [['XL', 'XC'], 20], [['CD', 'CM'], 200]]) { const p = P.find(x => s.includes(x)), k = p ? s.indexOf(p) : -1; if (p) t -= d; A.step(p ? `${p} occurs: subtract ${d}.` : `Neither ${P.join(' nor ')}.`, A.chars('s', s, { hl: p ? { [k]: 'ok', [k + 1]: 'ok' } : {} }), A.vars({ sum: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three special pairs', 'MCMXCIV', () => run('MCMXCIV'));
A.scenario('No special pair', 'LVIII', () => run('LVIII'));
''',
)], },
79: {"variants": [dict(
name="Extend all paths at the same time",
idea="Keep every path that spells the first letters, and lengthen all of them by one letter.",
approach=r'''
**Level by level.** The board has at most 36 cells, so the visited cells of a path fit into the bits of a `long`. Begin with one path for each cell that holds the first letter. For every further letter, continue each path to all fitting unvisited neighbours. If paths are left at the end, the word exists. In contrast to backtracking, all partial paths are stored.

* Time: **O(m · n · 3^L)** — `L` is the length of the word.
* Space: **O(m · n · 3^L)** — all paths of one length.
''',
tc="exp", sc="exp",
java=r'''
public class WordSearch {

    private record Path(int cell, long visited) { }

    public boolean exist(char[][] board, String word) {
        int m = board.length, n = board[0].length;
        List<Path> paths = new ArrayList<>();
        for (int i = 0; i < m * n; i++) if (board[i / n][i % n] == word.charAt(0)) paths.add(new Path(i, 1L << i));
        for (int k = 1; k < word.length(); k++) {
            List<Path> longer = new ArrayList<>();
            for (Path p : paths) {
                for (int d = 0; d < 4; d++) {
                    int r = p.cell() / n + (d - 1) % 2, c = p.cell() % n + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || board[r][c] != word.charAt(k)) continue;
                    long bit = 1L << r * n + c;
                    if ((p.visited() & bit) == 0) longer.add(new Path(r * n + c, p.visited() | bit));
                }
            }
            paths = longer;
        }
        return !paths.isEmpty();
    }
}
''',
trace=r'''
function run(B, w) {
  B = B.map(r => [...r]); let P = []; B.forEach((r, i) => r.forEach((c, j) => { if (c === w[0]) P.push([`${i},${j}`]); })); const V = () => { const h = {}; P.forEach(p => { p.forEach(k => (h[k] = 'sel')); }); P.forEach(p => (h[p.at(-1)] = 'cur')); return A.grid('board', B, { hl: h }); }; A.step(`Search ${w}.`, A.grid('board', B)); A.step(`${P.length} path${P.length === 1 ? '' : 's'} for ${w[0]}.`, V(), A.vars({ paths: P.length })); for (let k = 1; k < w.length; k++) { const N = []; for (const p of P) { const [r, c] = p.at(-1).split(',').map(Number); for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (B[a]?.[b] === w[k] && !p.includes(`${a},${b}`)) N.push([...p, `${a},${b}`]); } P = N; A.step(`Letter ${w[k]}: ${P.length} path${P.length === 1 ? '' : 's'} for ${w.slice(0, k + 1)}.`, V(), A.vars({ paths: P.length })); if (!P.length) break; } A.step(P.length ? 'A path spells the whole word.' : 'No path is left.', A.text('Result', !!P.length, P.length ? 'ok' : 'bad'));
}
A.scenario('Found', 'ABCCED', () => run(['ABCE', 'SFCS', 'ADEE'], 'ABCCED'));
A.scenario('Cell needed twice', 'ABCB', () => run(['ABCE', 'SFCS', 'ADEE'], 'ABCB'));
''',
)], },
31: {"variants": [dict(
name="Search the last possible improvement",
idea="Go through the places from the right and look for a larger number behind each.",
approach=r'''
**Direct search.** The next permutation changes as far to the right as possible. For each place from the right, search the smallest larger number behind it. If there is one, swap both and sort everything behind the place. If no place can be improved, the order was the last one: sort the whole array.

* Time: **O(n²)** — one search per place.
* Space: **O(1)** — in place.
''',
tc="n2", sc="1",
java=r'''
public class NextPermutation {

    public void nextPermutation(int[] nums) {
        for (int i = nums.length - 2; i >= 0; i--) {
            int best = -1;
            for (int j = i + 1; j < nums.length; j++)
                if (nums[j] > nums[i] && (best < 0 || nums[j] < nums[best])) best = j;
            if (best < 0) continue;
            int t = nums[i];
            nums[i] = nums[best];
            nums[best] = t;
            Arrays.sort(nums, i + 1, nums.length);
            return;
        }
        Arrays.sort(nums);
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); const n = a.length; A.step('Change a place as far to the right as possible.', A.arr('nums', a)); for (let i = n - 2; i >= 0; i--) { let b = -1; for (let j = i + 1; j < n; j++) if (a[j] > a[i] && (b < 0 || a[j] < a[b])) b = j; A.step(b < 0 ? `Nothing behind index ${i} is larger than ${a[i]}.` : `The smallest number behind index ${i} larger than ${a[i]} is ${a[b]}.`, A.arr('nums', a, { range: [i + 1, n - 1], hl: { [i]: b < 0 ? 'bad' : 'cur', [b]: 'ok' } })); if (b < 0) continue; [a[i], a[b]] = [a[b], a[i]]; A.step('Swap both.', A.arr('nums', a, { hl: { [i]: 'ok', [b]: 'cur' } })); a = [...a.slice(0, i + 1), ...a.slice(i + 1).sort((x, y) => x - y)]; A.step('Sort everything behind it.', A.arr('nums', a, { range: [i + 1, n - 1] })); A.step('Next permutation.', A.arr('Result', a)); return; } a.sort((x, y) => x - y); A.step('It was the last permutation: begin again with the first.', A.arr('Result', a));
}
A.scenario('Change in the middle', '[1,2,3,1]', () => run([1, 2, 3, 1]));
A.scenario('Last permutation', '[4,3,2,1]', () => run([4, 3, 2, 1]));
''',
)], },
55: {"variants": [dict(
name="Mark all reachable places",
idea="From each reachable index, mark every index within its jump.",
approach=r'''
**DP forward.** Index 0 is reachable. Go from left to right; each reachable index `i` makes `i + 1 … i + nums[i]` reachable. Many places are marked several times.

* Time: **O(n²)** — up to `n` marks per index.
* Space: **O(n)** — the marks.
''',
tc="n2", sc="n",
java=r'''
public class JumpGame {

    public boolean canJump(int[] nums) {
        int n = nums.length;
        boolean[] reachable = new boolean[n];
        reachable[0] = true;
        for (int i = 0; i < n; i++) {
            if (!reachable[i]) continue;
            for (int j = i + 1; j < n && j <= i + nums[i]; j++) reachable[j] = true;
        }
        return reachable[n - 1];
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, R = new Array(n).fill(''); R[0] = '✓'; A.step('Only index 0 is reachable.', A.arr('nums', a), A.arr('reachable', R, { hl: { 0: 'ok' } })); for (let i = 0; i < n; i++) { if (!R[i]) { A.step(`Index ${i} is not reachable: skip it.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.arr('reachable', R)); continue; } const e = Math.min(n - 1, i + a[i]), h = {}; for (let j = i + 1; j <= e; j++) { R[j] = '✓'; h[j] = 'ok'; } A.step(e > i ? `From index ${i}, mark up to index ${e}.` : i === n - 1 ? 'The last index is reachable.' : `Index ${i} allows no jump.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('reachable', R, { hl: h })); } const o = !!R[n - 1]; A.step(o ? 'The end can be reached.' : 'The end cannot be reached.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Reachable', '[2,3,1,1,4]', () => run([2, 3, 1, 1, 4]));
A.scenario('Stuck at a zero', '[3,2,1,0,4]', () => run([3, 2, 1, 0, 4]));
''',
)], },
12: {"variants": [dict(
name="One table per decimal place",
idea="Look up the symbols for thousands, hundreds, tens and ones.",
approach=r'''
**Digits are independent.** Each decimal digit is written on its own, always after the same pattern. Four small tables hold all results, so the special cases such as 4 and 9 need no logic.

* Time: **O(1)** — four lookups.
* Space: **O(1)** — 34 short texts.
''',
tc="1", sc="1",
java=r'''
public class IntegerToRoman {

    private static final String[] THOUSANDS = {"", "M", "MM", "MMM"};
    private static final String[] HUNDREDS = {"", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"};
    private static final String[] TENS = {"", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"};
    private static final String[] ONES = {"", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"};

    public String intToRoman(int num) {
        return THOUSANDS[num / 1000] + HUNDREDS[num / 100 % 10] + TENS[num / 10 % 10] + ONES[num % 10];
    }
}
''',
trace=r'''
function run(n) {
  const T = [['thousands', ['', 'M', 'MM', 'MMM'], 1000], ['hundreds', ['', 'C', 'CC', 'CCC', 'CD', 'D', 'DC', 'DCC', 'DCCC', 'CM'], 100], ['tens', ['', 'X', 'XX', 'XXX', 'XL', 'L', 'LX', 'LXX', 'LXXX', 'XC'], 10], ['ones', ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'], 1]]; let o = ''; const D = String(n).padStart(4, '0'); A.step('Split the number into its digits.', A.chars('num', D)); T.forEach(([w, t, p], i) => { const d = Math.floor(n / p) % 10; o += t[d]; A.step(d ? `${d} ${w}: ${t[d]}.` : `No ${w}.`, A.chars('num', D, { hl: { [i]: 'cur' } }), A.arr(`table of ${w}`, t, { hl: { [d]: 'ok' } }), A.text('roman', o || '(empty)')); }); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('All places are used', '3749', () => run(3749));
A.scenario('Zero in the middle', '2094', () => run(2094));
''',
)], },
34: {"variants": [dict(
name="One pass",
idea="Go through the array and note the first and the last hit.",
approach=r'''
**Linear search.** It does not use that the array is sorted, so it also works for unsorted ones.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FirstAndLastPosition {

    public int[] searchRange(int[] nums, int target) {
        int[] range = {-1, -1};
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != target) continue;
            if (range[0] < 0) range[0] = i;
            range[1] = i;
        }
        return range;
    }
}
''',
trace=r'''
function run(a, t) {
  const R = [-1, -1]; A.step(`Search ${t}.`, A.arr('nums', a), A.arr('range', R)); a.forEach((x, i) => { const o = x === t, f = o && R[0] < 0; if (f) R[0] = i; if (o) R[1] = i; A.step(o ? (f ? `First hit at ${i}.` : `Another hit: the last one is now ${i}.`) : `${x} is not ${t}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('range', R)); }); A.step(R[0] < 0 ? 'Not found.' : `From ${R[0]} to ${R[1]}.`, A.arr('Result', R));
}
A.scenario('Present twice', 'target = 8', () => run([5, 7, 7, 8, 8, 10], 8));
A.scenario('Absent', 'target = 6', () => run([5, 7, 7, 8, 8, 10], 6));
''',
)], },
39: {"variants": [dict(
name="Build up by sums",
idea="Collect all combinations for every sum from 0 to the target.",
approach=r'''
**Table of combinations.** `ways[s]` holds all combinations with the sum `s`. Take the candidates one after the other; each combination for `s - candidate` plus the candidate is one for `s`. Since candidates are added in order, no combination appears twice. All smaller sums are stored as well, also those that never lead to the target.

* Time: **O(T · C)** — `T` is the target, `C` the number of stored combinations with their lengths; exponential in the worst case.
* Space: **O(T · C)** — all combinations of all sums.
''',
tc="exp", sc="exp",
java=r'''
public class CombinationSum {

    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        int[] sorted = candidates.clone();
        Arrays.sort(sorted);
        List<List<List<Integer>>> ways = new ArrayList<>();
        for (int s = 0; s <= target; s++) ways.add(new ArrayList<>());
        ways.get(0).add(List.of());
        for (int candidate : sorted) {
            for (int s = candidate; s <= target; s++) {
                for (List<Integer> smaller : ways.get(s - candidate)) {
                    List<Integer> longer = new ArrayList<>(smaller);
                    longer.add(candidate);
                    ways.get(s).add(longer);
                }
            }
        }
        return ways.get(target);
    }
}
''',
trace=r'''
function run(C, t) {
  const W = [...Array(t + 1)].map(() => []); W[0].push([]); const F = () => A.map('combinations by sum', Object.fromEntries(W.map((l, s) => [s, l.map(c => c.join('+') || 'empty').join(', ') || '–']))); A.step('Only the sum 0 is possible: with nothing.', A.arr('candidates', C), F()); for (const c of C.slice().sort((a, b) => a - b)) { for (let s = c; s <= t; s++) { if (!W[s - c].length) continue; for (const w of W[s - c].slice()) W[s].push([...w, c]); A.step(`Add ${c} to the combinations of ${s - c}: sum ${s}.`, A.arr('candidates', C, { hl: { [C.indexOf(c)]: 'cur' } }), F()); } } A.step(`${W[t].length} combination${W[t].length === 1 ? '' : 's'} for ${t}.`, A.arr('Result', W[t].map(c => c.join('+')), { noIdx: true }));
}
A.scenario('Target 7', '[2,3,6,7]', () => run([2, 3, 6, 7], 7));
A.scenario('Target 8', '[2,3,5]', () => run([2, 3, 5], 8));
''',
)], },
139: {"variants": [dict(
name="Search over positions",
idea="Each position is a node, and each fitting word leads to a later position.",
approach=r'''
**Breadth-first search.** Begin at position 0. From each position, try every word of the dictionary; if it fits, its end is the next position. Marks make sure that each position is handled once. The word can be split if the end is reached.

* Time: **O(n · W)** — `W` is the total length of all words in the dictionary.
* Space: **O(n)** — queue and marks.
''',
tc="n2", sc="n",
java=r'''
public class WordBreak {

    public boolean wordBreak(String s, List<String> wordDict) {
        boolean[] seen = new boolean[s.length() + 1];
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        while (!queue.isEmpty()) {
            int from = queue.poll();
            for (String word : wordDict) {
                int to = from + word.length();
                if (!s.startsWith(word, from) || seen[to]) continue;
                if (to == s.length()) return true;
                seen[to] = true;
                queue.add(to);
            }
        }
        return false;
    }
}
''',
trace=r'''
function run(s, D) {
  const S = new Set(), q = [0]; A.step('Begin at position 0.', A.chars('s', s, { hl: { 0: 'cur' } }), A.arr('words', D, { noIdx: true }), A.arr('queue', q, { noIdx: true })); while (q.length) { const f = q.shift(), F = D.filter(w => s.startsWith(w, f)), N = F.map(w => f + w.length).filter(t => !S.has(t)); N.forEach(t => { S.add(t); q.push(t); }); A.step(F.length ? `At ${f}: ${F.join(' and ')} fit${F.length === 1 ? 's' : ''}${N.length ? `, continue at ${N.join(' and ')}` : ', but the end is already known'}.` : `At ${f}: no word fits.`, A.chars('s', s, { hl: { [f]: F.length ? 'cur' : 'bad', ...Object.fromEntries(N.map(t => [t, 'ok'])) } }), A.arr('words', D, { noIdx: true, hl: Object.fromEntries(F.map(w => [D.indexOf(w), 'ok'])) }), A.arr('queue', q, { noIdx: true })); if (S.has(s.length)) { A.step('The end is reached.', A.text('Result', true, 'ok')); return; } } A.step('No position is left.', A.vars({ reached: [...S].join(', ') || 'nothing' })); A.step('It cannot be split.', A.text('Result', false, 'bad'));
}
A.scenario('Splits', 'applepenapple', () => run('applepenapple', ['apple', 'pen']));
A.scenario('No split', 'catsandog', () => run('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']));
''',
)], },
84: {"variants": [dict(
name="Extend from each bar",
idea="For every left end, go right and keep the lowest bar.",
approach=r'''
**Brute force.** A rectangle from `left` to `right` is as high as the lowest bar in between. For a fixed left end, the lowest bar is updated in one step.

* Time: **O(n²)** — all pairs of ends.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LargestRectangleHistogram {

    public int largestRectangleArea(int[] heights) {
        int best = 0;
        for (int left = 0; left < heights.length; left++) {
            int lowest = heights[left];
            for (int right = left; right < heights.length; right++) {
                lowest = Math.min(lowest, heights[right]);
                best = Math.max(best, lowest * (right - left + 1));
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Try every left end.', A.arr('heights', a)); for (let l = 0; l < a.length; l++) { let m = a[l]; for (let r = l; r < a.length; r++) { m = Math.min(m, a[r]); const v = m * (r - l + 1), n = v > b; b = Math.max(b, v); A.step(`${l} to ${r}: ${r - l + 1} wide, ${m} high, area ${v}${n ? ', a new maximum' : ''}.`, A.arr('heights', a, { range: [l, r], hl: { [r]: n ? 'ok' : 'cur' } }), A.vars({ lowest: m, best: b })); } } A.step(`Largest area ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two high bars', '[2,1,5,6,2,3]', () => run([2, 1, 5, 6, 2, 3]));
A.scenario('Rising bars', '[2,4,6]', () => run([2, 4, 6]));
''',
)], },
739: {"variants": [dict(
name="Look ahead from each day",
idea="Go forward until a warmer day appears.",
approach=r'''
**Brute force.** For falling temperatures, every day looks at all later ones.

* Time: **O(n²)** — up to `n` steps per day.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class DailyTemperatures {

    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.length;
        int[] wait = new int[n];
        for (int day = 0; day < n; day++) {
            int next = day + 1;
            while (next < n && temperatures[next] <= temperatures[day]) next++;
            if (next < n) wait[day] = next - day;
        }
        return wait;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, R = a.map(() => ''); A.step('Search the next warmer day for each day.', A.arr('temperatures', a)); a.forEach((x, i) => { let j = i + 1; while (j < n && a[j] <= x) j++; R[i] = j < n ? j - i : 0; A.step(j < n ? `Day ${i} with ${x}: day ${j} is warmer, wait ${j - i}.` : `Day ${i} with ${x}: no warmer day follows.`, A.arr('temperatures', a, { range: [i, Math.min(j, n - 1)], hl: { [i]: 'cur', [j]: 'ok' } }), A.arr('wait', R, { hl: { [i]: 'ok' } })); }); A.step('All days.', A.arr('Result', R));
}
A.scenario('Eight days', '73, 74, 75, 71, 69, 72, 76, 73', () => run([73, 74, 75, 71, 69, 72, 76, 73]));
A.scenario('Getting colder', '60, 50, 40, 70', () => run([60, 50, 40, 70]));
''',
)], },
647: {"variants": [dict(
name="Table of all substrings",
idea="A substring is a palindrome if its ends are equal and its inner part is a palindrome.",
approach=r'''
**DP by start and end.** `pal[i][j]` depends on `pal[i+1][j-1]`, so go through the starts from right to left. Substrings with up to two letters between equal ends need no inner part.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(n²)** — the table.
''',
tc="n2", sc="n2",
java=r'''
public class PalindromicSubstrings {

    public int countSubstrings(String s) {
        int n = s.length(), count = 0;
        boolean[][] pal = new boolean[n][n];
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) {
                pal[i][j] = s.charAt(i) == s.charAt(j) && (j - i < 3 || pal[i + 1][j - 1]);
                if (pal[i][j]) count++;
            }
        }
        return count;
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, P = [...Array(n)].map(() => new Array(n).fill('')); let c = 0; A.step('Rows are starts, columns are ends.', A.chars('s', s), A.grid('palindrome', P)); for (let i = n - 1; i >= 0; i--) for (let j = i; j < n; j++) { const e = s[i] === s[j], o = e && (j - i < 3 || P[i + 1][j - 1] === 1); P[i][j] = o ? 1 : 0; if (o) c++; A.step(`${s.slice(i, j + 1)}: ${!e ? 'different ends' : o ? 'palindrome' : 'the inner part is none'}.`, A.chars('s', s, { range: [i, j] }), A.grid('palindrome', P, { hl: { [`${i},${j}`]: o ? 'ok' : 'bad', ...(e && j - i > 2 ? { [`${i + 1},${j - 1}`]: 'cur' } : {}) } }), A.vars({ count: c })); } A.step(`${c} palindromic substrings.`, A.text('Result', c, 'ok'));
}
A.scenario('Even length', 'abba', () => run('abba'));
A.scenario('Odd length', 'abcba', () => run('abcba'));
''',
)], },
36: {"variants": [dict(
name="Three separate checks",
idea="Test all rows, then all columns, then all boxes.",
approach=r'''
**One helper for all groups.** Each of the 27 groups consists of nine cells. A single method gets the position of the first cell and the step pattern, and looks for a repeated digit. The board is read three times.

* Time: **O(1)** — 3 · 81 cells.
* Space: **O(1)** — nine marks.
''',
tc="1", sc="1",
java=r'''
public class ValidSudoku {

    public boolean isValidSudoku(char[][] board) {
        for (int i = 0; i < 9; i++) {
            char[] column = new char[9], box = new char[9];
            for (int k = 0; k < 9; k++) {
                column[k] = board[k][i];
                box[k] = board[i / 3 * 3 + k / 3][i % 3 * 3 + k % 3];
            }
            if (repeats(board[i]) || repeats(column) || repeats(box)) return false;
        }
        return true;
    }

    private boolean repeats(char[] group) {
        boolean[] seen = new boolean[10];
        for (char c : group) {
            if (c == '.') continue;
            if (seen[c - '0']) return true;
            seen[c - '0'] = true;
        }
        return false;
    }
}
''',
trace=r'''
function run(B) {
  const G = B.map(r => [...r]), X = [...Array(9).keys()]; A.step('Collect row, column and box with the same number.', A.grid('board', G)); for (const i of X) for (const [n, K] of [['Row', X.map(k => [i, k])], ['Column', X.map(k => [k, i])], ['Box', X.map(k => [Math.floor(i / 3) * 3 + Math.floor(k / 3), i % 3 * 3 + k % 3])]]) { const v = K.map(([r, c]) => G[r][c]), d = v.find((x, j) => x !== '.' && v.indexOf(x) !== j); A.step(d ? `${n} ${i}: ${d} occurs twice.` : `${n} ${i}: no repetition.`, A.grid('board', G, { hl: Object.fromEntries(K.map(([r, c]) => [`${r},${c}`, d ? (G[r][c] === d ? 'bad' : 'sel') : 'ok'])) })); if (d) { A.step('The board is not valid.', A.vars({ digit: d })); A.step('Not valid.', A.text('Result', false, 'bad')); return; } } A.step('All 27 groups are fine.', A.text('Result', true, 'ok'));
}
const good = ['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79'];
A.scenario('Valid board', '30 digits', () => run(good));
A.scenario('Digit twice in a box', 'second row 6.5195...', () => run([good[0], '6.5195...', ...good.slice(2)]));
''',
)], },
221: {"variants": [dict(
name="Widths from the right",
idea="Know how many ones end at each cell, then go up row by row.",
approach=r'''
**Lower right corners.** `width[r][c]` is the number of consecutive ones to the left, including the cell. For a square with its lower right corner at `(r, c)`, go up and keep the smallest width. With `h` rows, a square of side `h` is possible as long as this width is at least `h`.

* Time: **O(m² · n)** — up to `m` steps upwards for each cell.
* Space: **O(m · n)** — the widths.
''',
tc="n3", sc="n2",
java=r'''
public class MaximalSquare {

    public int maximalSquare(char[][] matrix) {
        int m = matrix.length, n = matrix[0].length, best = 0;
        int[][] width = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (matrix[r][c] == '0') continue;
                width[r][c] = c == 0 ? 1 : width[r][c - 1] + 1;
                int narrow = n;
                for (int h = 1; h <= r + 1; h++) {
                    narrow = Math.min(narrow, width[r - h + 1][c]);
                    if (narrow < h) break;
                    best = Math.max(best, h);
                }
            }
        }
        return best * best;
    }
}
''',
trace=r'''
function run(M) {
  M = M.map(r => [...r].map(Number)); const n = M[0].length, W = M.map(r => r.map(() => 0)); let b = 0; A.step('Count the ones to the left for each cell.', A.grid('matrix', M)); M.forEach((q, r) => q.forEach((x, c) => { if (!x) return; W[r][c] = c ? W[r][c - 1] + 1 : 1; let k = n, h = 1; for (; h <= r + 1; h++) { k = Math.min(k, W[r - h + 1][c]); if (k < h) break; } h--; const o = h > b; b = Math.max(b, h); const H = {}; for (let i = 0; i < h; i++) for (let j = 0; j < h; j++) H[`${r - i},${c - j}`] = o ? 'ok' : 'cur'; A.step(`Corner (${r}, ${c}): width ${W[r][c]}, largest side ${h}.`, A.grid('matrix', M, { hl: H }), A.grid('width', W, { hl: { [`${r},${c}`]: 'cur' } }), A.vars({ side: b })); })); A.step(`Largest area ${b * b}.`, A.text('Result', b * b, 'ok'));
}
A.scenario('Side 2', '4 × 5', () => run(['10100', '10111', '11111', '10010']));
A.scenario('Side 3', '3 × 4', () => run(['1110', '1111', '1111']));
''',
)], },
10: {"variants": [dict(
name="Recursion",
idea="Compare the first characters; a star is either skipped or used once more.",
approach=r'''
**Direct translation.** If the second character of the pattern is a star, there are two ways: skip both pattern characters, or use one letter of `s` and keep the pattern. Otherwise the first characters must match, and both sides move on. The same pairs of rests are examined many times.

* Time: **O(2^(m+n))** — two calls for each star in the worst case.
* Space: **O(m + n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class RegularExpressionMatching {

    public boolean isMatch(String s, String p) {
        return match(s, 0, p, 0);
    }

    private boolean match(String s, int i, String p, int j) {
        if (j == p.length()) return i == s.length();
        boolean first = i < s.length() && (p.charAt(j) == '.' || p.charAt(j) == s.charAt(i));
        if (j + 1 < p.length() && p.charAt(j + 1) == '*')
            return match(s, i, p, j + 2) || first && match(s, i + 1, p, j);
        return first && match(s, i + 1, p, j + 1);
    }
}
''',
trace=r'''
function run(s, p) {
  let d = 0; const V = (i, j, c) => [A.chars('s', s, { hl: { [i]: c } }), A.chars('p', p, { hl: { [j]: c, ...(p[j + 1] === '*' ? { [j + 1]: c } : {}) } }), A.vars({ depth: d })]; A.step('Compare from the left.', V(-1, -1, '')); const f = (i, j) => { if (j === p.length) { const o = i === s.length; A.step(o ? 'Both are used up: a match.' : `The pattern is used up, but ${s.slice(i)} is left.`, V(i, j, o ? 'ok' : 'bad')); return o; } const m = i < s.length && (p[j] === '.' || p[j] === s[i]); d++; let r; if (p[j + 1] === '*') { A.step(`${p[j]}*: first try to skip it.`, V(i, j, 'cur')); r = f(i, j + 2); if (!r && m) { A.step(`${p[j]}*: use it for ${s[i]}.`, V(i, j, 'ok')); r = f(i + 1, j); } } else { A.step(m ? `${p[j]} matches ${s[i]}.` : `${p[j]} does not match ${i < s.length ? s[i] : 'the end'}.`, V(i, j, m ? 'ok' : 'bad')); r = m && f(i + 1, j + 1); } d--; return r; }; const r = f(0, 0); A.step(r ? 'It matches.' : 'No way leads to a match.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two stars', 's = "aab", p = "c*a*b"', () => run('aab', 'c*a*b'));
A.scenario('Letter missing at the end', 's = "ab", p = ".*c"', () => run('ab', '.*c'));
''',
)], },
297: {"variants": [dict(
name="Explicit stack",
idea="The same text format, but without recursion.",
approach=r'''
**Write.** A stack holds the nodes still to be written, empty places included. The right child is pushed first, so the left one is written first.
**Read.** The stack holds nodes whose right child is still missing. Each new token belongs to the top: first as its left child, after a `#` as its right child. A node whose right child has been set leaves the stack. Very deep trees cannot overflow the call stack.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — text and stack.
''',
tc="n", sc="n",
java=r'''
public class Codec {

    public String serialize(TreeNode root) {
        StringJoiner out = new StringJoiner(",");
        LinkedList<TreeNode> stack = new LinkedList<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            out.add(node == null ? "#" : String.valueOf(node.val));
            if (node == null) continue;
            stack.push(node.right);
            stack.push(node.left);
        }
        return out.toString();
    }

    public TreeNode deserialize(String data) {
        String[] tokens = data.split(",");
        TreeNode root = node(tokens[0]);
        Deque<TreeNode> open = new ArrayDeque<>();
        if (root != null) open.push(root);
        boolean left = true;
        for (int i = 1; i < tokens.length; i++) {
            TreeNode node = node(tokens[i]);
            if (left) open.peek().left = node;
            else open.pop().right = node;
            if (node != null) open.push(node);
            left = node != null;
        }
        return root;
    }

    private TreeNode node(String token) {
        return token.equals("#") ? null : new TreeNode(Integer.parseInt(token));
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), T = []; let S = [R]; const N = () => A.arr('stack, top first', S.slice().reverse().map(x => (x ? x.val : '#')), { noIdx: true }); A.step('Write: push the root.', A.tree('tree', R), N()); while (S.length) { const x = S.pop(); T.push(x ? String(x.val) : '#'); if (x) S.push(x.right, x.left); A.step(x ? `Write ${x.val} and push both children.` : 'An empty place: write #.', A.tree('tree', R, { hl: x ? { [x.id]: 'cur' } : {} }), N(), A.arr('text', T, { noIdx: true })); } const root = A.node(+T[0]); S = [root]; let l = true; A.step(`Read: ${T[0]} is the root.`, A.arr('text', T, { noIdx: true, hl: { 0: 'cur' } }), A.tree('new tree', root), N()); for (let i = 1; i < T.length; i++) { const x = T[i] === '#' ? null : A.node(+T[i]), p = S.at(-1), w = l ? 'left' : 'right'; if (l) p.left = x; else S.pop().right = x; if (x) S.push(x); l = !!x; A.step(`${T[i]} is the ${w} child of ${p.val}.`, A.arr('text', T, { noIdx: true, hl: { [i]: 'cur' } }), A.tree('new tree', root, { hl: x ? { [x.id]: 'ok' } : {} }), N()); } A.step('The tree is complete again.', A.tree('Result', root));
}
A.scenario('Five nodes', '[1,2,3,null,null,4,5]', () => run([1, 2, 3, null, null, 4, 5]));
''',
)], },
387: {"variants": [dict(
name="First equals last",
idea="A letter is unique if its first and its last position are the same.",
approach=r'''
**Library search.** For each index, ask for the first and the last occurrence of its letter. No counters are needed, but each question may read the whole string.

* Time: **O(n²)** — up to `n` steps per letter.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FirstUniqueCharacter {

    public int firstUniqChar(String s) {
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (s.indexOf(c) == s.lastIndexOf(c)) return i;
        }
        return -1;
    }
}
''',
trace=r'''
function run(s) {
  A.step('Ask for the first and last position of each letter.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { const f = s.indexOf(s[i]), l = s.lastIndexOf(s[i]), o = f === l; A.step(`${s[i]}: first ${f}, last ${l}${o ? '. It is unique' : ''}.`, A.chars('s', s, { hl: { [f]: o ? 'ok' : 'bad', [l]: o ? 'ok' : 'bad' } })); if (o) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('No letter is unique.', A.text('Result', -1, 'bad'));
}
A.scenario('Found after some letters', 'loveleetcode', () => run('loveleetcode'));
A.scenario('No unique letter', 'aabb', () => run('aabb'));
''',
)], },
}
