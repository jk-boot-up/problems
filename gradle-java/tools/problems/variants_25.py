"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
901: {"variants": [dict(
name="Look back day by day",
idea="Store all prices and count backwards for each new one.",
approach=r'''
**Direct translation.** Go back as long as the prices are not higher. Rising prices make every call walk through all days.

* Time: **O(n)** — for one call of `next` after `n` days, O(n²) for all.
* Space: **O(n)** — all prices.
''',
tc="n", sc="n",
java=r'''
public class StockSpanner {

    private final List<Integer> prices = new ArrayList<>();

    public int next(int price) {
        prices.add(price);
        int span = 0;
        for (int i = prices.size() - 1; i >= 0 && prices.get(i) <= price; i--) span++;
        return span;
    }
}
''',
trace=r'''
function run(P) {
  const L = [], O = []; A.step('No price is known yet.', A.arr('prices', L)); for (const p of P) { L.push(p); let i = L.length - 1; while (i >= 0 && L[i] <= p) i--; const s = L.length - 1 - i; O.push(s); A.step(`next(${p}): ${i >= 0 ? `the price ${L[i]} stops the search` : 'all days fit'}, span ${s}.`, A.arr('prices', L, { range: [i + 1, L.length - 1], hl: { ...(i >= 0 ? { [i]: 'bad' } : {}), [L.length - 1]: 'cur' } }), A.arr('spans', O)); } A.step('Done.', A.arr('Result', O));
}
A.scenario('Seven days', '100, 80, 60, 70, 60, 75, 85', () => run([100, 80, 60, 70, 60, 75, 85]));
''',
)], },
389: {"variants": [dict(
name="Sort both texts",
idea="The first difference in the sorted texts is the added letter.",
approach=r'''
**Comparison after sorting.** If all letters of `s` agree, the last letter of `t` is the new one.

* Time: **O(n log n)** — two sorts.
* Space: **O(n)** — two arrays.
''',
tc="nlogn", sc="n",
java=r'''
public class FindTheDifference {

    public char findTheDifference(String s, String t) {
        char[] a = s.toCharArray(), b = t.toCharArray();
        Arrays.sort(a);
        Arrays.sort(b);
        for (int i = 0; i < a.length; i++) if (a[i] != b[i]) return b[i];
        return b[b.length - 1];
    }
}
''',
trace=r'''
function run(s, t) {
  A.step('The texts before sorting.', A.chars('s', s || ' '), A.chars('t', t)); const a = [...s].sort(), b = [...t].sort(); A.step('Sort both.', A.chars('s', a.length ? a : ' '), A.chars('t', b)); for (let i = 0; i < b.length; i++) { const o = a[i] === b[i]; A.step(o ? `Both have ${b[i]}.` : i < a.length ? `${b[i]} instead of ${a[i]}: the added letter.` : `Only ${b[i]} is left: the added letter.`, A.chars('s', a.length ? a : ' ', { hl: i < a.length ? { [i]: o ? 'ok' : 'bad' } : {} }), A.chars('t', b, { hl: { [i]: o ? 'ok' : 'cur' } })); if (!o) { A.step(`${b[i]}.`, A.text('Result', b[i], 'ok')); return; } }
}
A.scenario('Added e', '"dfa" and "faed"', () => run('dfa', 'faed'));
A.scenario('Last letter', '"abc" and "cbae"', () => run('abc', 'cbae'));
''',
), dict(
name="Count the letters",
idea="Count up for t and down for s; one counter stays at 1.",
approach=r'''
**Counters.** All letters of `s` cancel the same letters of `t`.

* Time: **O(n)** — one pass over each text.
* Space: **O(1)** — 26 counters.
''',
tc="n", sc="1",
java=r'''
public class FindTheDifference {

    public char findTheDifference(String s, String t) {
        int[] count = new int[26];
        for (char c : t.toCharArray()) count[c - 'a']++;
        for (char c : s.toCharArray()) count[c - 'a']--;
        char c = 'a';
        while (count[c - 'a'] == 0) c++;
        return c;
    }
}
''',
trace=r'''
function run(s, t) {
  const C = {}; A.step('Count the letters of t.', A.chars('s', s || ' '), A.chars('t', t)); [...t].forEach((c, i) => { C[c] = (C[c] || 0) + 1; A.step(`${c} in t: up to ${C[c]}.`, A.chars('t', t, { hl: { [i]: 'cur' } }), A.map('count', C, { hl: c })); }); [...s].forEach((c, i) => { C[c]--; A.step(`${c} in s: down to ${C[c]}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('count', C, { hl: c })); }); const r = Object.keys(C).find(c => C[c]); A.step(`Only ${r} is left.`, A.map('count', C, { hl: r }), A.text('Result', r, 'ok'));
}
A.scenario('Added e', '"abc" and "cbae"', () => run('abc', 'cbae'));
A.scenario('Letter occurs already', '"aa" and "aaa"', () => run('aa', 'aaa'));
''',
)], },
448: {"variants": [dict(
name="Mark the numbers in a table",
idea="Write down which numbers occur and collect the others.",
approach=r'''
**Presence table.** The numbers lie between 1 and `n`, so a boolean array is enough.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the table.
''',
tc="n", sc="n",
java=r'''
public class FindDisappearedNumbers {

    public List<Integer> findDisappearedNumbers(int[] nums) {
        boolean[] seen = new boolean[nums.length + 1];
        for (int x : nums) seen[x] = true;
        List<Integer> out = new ArrayList<>();
        for (int x = 1; x <= nums.length; x++) if (!seen[x]) out.add(x);
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, S = Array(n + 1).fill(''); S[0] = '–'; A.step(`The numbers lie between 1 and ${n}.`, A.arr('nums', a), A.arr('seen', S)); a.forEach((x, i) => { const w = S[x]; S[x] = '✓'; A.step(w ? `${x} is already marked.` : `Mark ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('seen', S, { hl: { [x]: 'ok' } })); }); const M = S.map((_, i) => i).filter(i => !S[i]); A.step(`${M.length} place${M.length === 1 ? ' is' : 's are'} empty.`, A.arr('seen', S, { hl: Object.fromEntries(M.map(i => [i, 'bad'])) })); A.step('Done.', A.arr('Result', M, { noIdx: true }));
}
A.scenario('Two missing', '[4,3,2,7,8,2,3,1]', () => run([4, 3, 2, 7, 8, 2, 3, 1]));
A.scenario('One missing', '[1,1]', () => run([1, 1]));
''',
)], },
594: {"variants": [dict(
name="Try each number as the smaller one",
idea="For each value x, count how often x and x + 1 occur.",
approach=r'''
**Brute force.** The subsequence may skip elements, so only the counts matter. It must contain both values.

* Time: **O(n²)** — one pass per number.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LongestHarmoniousSubsequence {

    public int findLHS(int[] nums) {
        int best = 0;
        for (int x : nums) {
            int same = 0, larger = 0;
            for (int y : nums) {
                if (y == x) same++;
                else if (y - 1 == x) larger++;
            }
            if (larger > 0) best = Math.max(best, same + larger);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Test each number as the smaller value.', A.arr('nums', a)); a.forEach((x, i) => { const S = a.map((_, j) => j).filter(j => a[j] === x), L = a.map((_, j) => j).filter(j => a[j] === x + 1), n = L.length ? S.length + L.length : 0; b = Math.max(b, n); A.step(n ? `${x} and ${x + 1} occur ${S.length} + ${L.length} = ${n} times.` : `${x + 1} does not occur.`, A.arr('nums', a, { hl: { ...Object.fromEntries(S.map(j => [j, 'sel'])), ...Object.fromEntries(L.map(j => [j, 'ok'])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five numbers', '[1,3,2,2,5,2,3,7]', () => run([1, 3, 2, 2, 5, 2, 3, 7]));
A.scenario('Neighbours only', '[1,2,3,4]', () => run([1, 2, 3, 4]));
''',
), dict(
name="Sort and slide a window",
idea="In sorted order, the wanted numbers stand side by side.",
approach=r'''
**Two pointers.** Move the left end as long as the difference is larger than 1. If it is exactly 1, the window is a candidate.

* Time: **O(n log n)** — sorting; the window moves in O(n).
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
''',
tc="nlogn", sc="1",
java=r'''
public class LongestHarmoniousSubsequence {

    public int findLHS(int[] nums) {
        Arrays.sort(nums);
        int best = 0;
        for (int left = 0, right = 0; right < nums.length; right++) {
            while (nums[right] - nums[left] > 1) left++;
            if (nums[right] - nums[left] == 1) best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice().sort((x, y) => x - y); A.step('Sort the numbers.', A.arr('nums', a)); let b = 0, l = 0; a.forEach((x, r) => { while (x - a[l] > 1) l++; const d = x - a[l]; if (d) b = Math.max(b, r - l + 1); A.step(d ? `${a[l]} and ${x} differ by 1: length ${r - l + 1}.` : `Only the value ${x}: no candidate.`, A.arr('nums', a, { range: [l, r], hl: { [l]: 'sel', [r]: d ? 'ok' : 'cur' } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five numbers', '[1,3,2,2,5,2,3,7]', () => run([1, 3, 2, 2, 5, 2, 3, 7]));
A.scenario('Only equal numbers', '[1,1,1,1]', () => run([1, 1, 1, 1]));
''',
)], },
682: {"after": [dict(
name="Array with a pointer",
idea="Keep the scores and the total in plain variables.",
approach=r'''
**Without a second pass.** The number of operations limits the number of scores, so an array is large enough. The total is updated with every operation.

* Time: **O(n)** — one step per operation.
* Space: **O(n)** — the array.
''',
tc="n", sc="n",
java=r'''
public class BaseballGame {

    public int calPoints(String[] operations) {
        int[] scores = new int[operations.length];
        int size = 0, total = 0;
        for (String op : operations) {
            if (op.equals("C")) {
                total -= scores[--size];
                continue;
            }
            scores[size] = switch (op) {
                case "D" -> 2 * scores[size - 1];
                case "+" -> scores[size - 1] + scores[size - 2];
                default -> Integer.parseInt(op);
            };
            total += scores[size++];
        }
        return total;
    }
}
''',
trace=r'''
function run(O) {
  const S = Array(O.length).fill(''); let k = 0, t = 0; A.step('Handle the operations in order.', A.arr('operations', O), A.arr('scores', S)); O.forEach((o, i) => { let m; if (o === 'C') { k--; t -= S[k]; m = `C removes ${S[k]}`; S[k] = ''; } else { S[k] = o === 'D' ? 2 * S[k - 1] : o === '+' ? S[k - 1] + S[k - 2] : +o; m = o === 'D' ? `D doubles ${S[k - 1]}: ${S[k]}` : o === '+' ? `+ adds ${S[k - 2]} and ${S[k - 1]}: ${S[k]}` : `New score ${o}`; t += S[k++]; } A.step(`${m}. Total ${t}.`, A.arr('operations', O, { hl: { [i]: 'cur' } }), A.arr('scores', S, { hl: k ? { [k - 1]: 'ok' } : {} }), A.vars({ size: k, total: t })); }); A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('All operations', '5, 2, C, D, +', () => run(['5', '2', 'C', 'D', '+']));
A.scenario('Negative score', '5, -2, 4, C, D, 9, +, +', () => run(['5', '-2', '4', 'C', 'D', '9', '+', '+']));
''',
)], },
705: {"variants": [dict(
name="Unsorted list",
idea="Keep all keys in one list and search it.",
approach=r'''
**Simplest structure.** Each operation goes through the list. The last key fills the gap of a removed one, so nothing has to move.

* Time: **O(n)** — for each operation.
* Space: **O(n)** — the keys.
''',
tc="n", sc="n",
java=r'''
public class DesignHashSet {

    private int[] keys = new int[16];
    private int size;

    public void add(int key) {
        if (find(key) >= 0) return;
        if (size == keys.length) keys = Arrays.copyOf(keys, 2 * size);
        keys[size++] = key;
    }

    public void remove(int key) {
        int i = find(key);
        if (i >= 0) keys[i] = keys[--size];
    }

    public boolean contains(int key) {
        return find(key) >= 0;
    }

    private int find(int key) {
        int i = size - 1;
        while (i >= 0 && keys[i] != key) i--;
        return i;
    }
}
''',
trace=r'''
function run(O) {
  const K = []; A.step('The list is empty.', A.arr('keys', K)); for (const [o, k] of O) { const i = K.indexOf(k); if (o === 'add') { if (i < 0) K.push(k); A.step(i < 0 ? `add(${k}): not found, append it.` : `add(${k}): already there.`, A.arr('keys', K, { hl: { [i < 0 ? K.length - 1 : i]: i < 0 ? 'ok' : 'cur' } })); } else if (o === 'contains') A.step(`contains(${k}): ${i < 0 ? 'not found' : `found at ${i}`}.`, A.arr('keys', K, { hl: i < 0 ? {} : { [i]: 'ok' } }), A.text('Returned', i >= 0, i < 0 ? 'bad' : 'ok')); else if (i < 0) A.step(`remove(${k}): not found.`, A.arr('keys', K)); else { A.step(`remove(${k}): found at ${i}.`, A.arr('keys', K, { hl: { [i]: 'bad' } })); const l = K.pop(); if (i < K.length) K[i] = l; A.step(i < K.length ? `The last key ${l} fills the gap.` : 'It was the last key.', A.arr('keys', K, { hl: i < K.length ? { [i]: 'ok' } : {} })); } }
}
A.scenario('Add, check, remove', 'keys 1, 9, 17 and 2', () => run([['add', 1], ['add', 9], ['add', 17], ['add', 2], ['contains', 9], ['add', 17], ['remove', 9], ['contains', 9]]));
''',
)], "after": [dict(
name="One bit per possible key",
idea="Use the key itself as the position in a bit field.",
approach=r'''
**Direct addressing.** The problem limits the keys to 0 … 1,000,000. One `long` stores 64 keys, so about 125 KB are enough for all of them. No collisions, no resizing.

* Time: **O(1)** — one access per operation.
* Space: **O(R)** — one bit for each of the `R` possible keys, even if the set is empty.
''',
tc="1", sc="n",
java=r'''
public class DesignHashSet {

    private final long[] bits = new long[1_000_001 / 64 + 1];

    public void add(int key) {
        bits[key / 64] |= 1L << key % 64;
    }

    public void remove(int key) {
        bits[key / 64] &= ~(1L << key % 64);
    }

    public boolean contains(int key) {
        return (bits[key / 64] >> key % 64 & 1) == 1;
    }
}
''',
trace=r'''
function run(O) {
  const B = Array(4).fill(0).map(() => Array(8).fill(0)); const V = (h) => A.grid('bits, here 8 per word', B, { hl: h || {} }); A.step('All bits are 0.', V()); for (const [o, k] of O) { const r = k >> 3, c = k % 8, w = B[r][c]; if (o === 'add') B[r][c] = 1; if (o === 'remove') B[r][c] = 0; A.step(`${o}(${k}): word ${r}, bit ${c}${o === 'contains' ? ` is ${w}, so ${!!w}` : ` becomes ${B[r][c]}`}.`, V({ [`${r},${c}`]: o === 'remove' ? 'bad' : o === 'add' ? 'ok' : 'cur' })); } A.step('Every operation needs one access.', V());
}
A.scenario('Add, check, remove', 'keys 1, 9 and 17', () => run([['add', 1], ['add', 9], ['add', 17], ['contains', 9], ['remove', 9], ['contains', 9], ['contains', 17]]));
''',
)], },
744: {"variants": [dict(
name="Linear search",
idea="Return the first letter that is larger than the target.",
approach=r'''
**One pass.** The letters are sorted, so the first larger one is also the smallest. If there is none, the search begins again at the first letter.

* Time: **O(n)** — up to all letters.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SmallestLetterGreaterThanTarget {

    public char nextGreatestLetter(char[] letters, char target) {
        for (char c : letters) if (c > target) return c;
        return letters[0];
    }
}
''',
trace=r'''
function run(L, t) {
  A.step(`Search the first letter after ${t}.`, A.arr('letters', L)); for (let i = 0; i < L.length; i++) { const o = L[i] > t; A.step(`${L[i]} is ${o ? 'larger' : 'not larger'}.`, A.arr('letters', L, { hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step(`${L[i]}.`, A.text('Result', L[i], 'ok')); return; } } A.step(`No letter is larger: begin again with ${L[0]}.`, A.arr('letters', L, { hl: { 0: 'ok' } }), A.text('Result', L[0], 'ok'));
}
A.scenario('Between two letters', 'target d', () => run(['c', 'f', 'j', 'm', 'p'], 'd'));
A.scenario('Start again', 'target z', () => run(['x', 'x', 'y', 'y'], 'z'));
''',
)], },
997: {"variants": [dict(
name="Matrix of trust",
idea="Test for each person whether the row is empty and the column is full.",
approach=r'''
**Direct translation.** The judge trusts nobody, so the row contains no mark. All others trust the judge, so the column contains `n - 1` marks.

* Time: **O(n² + t)** — for `t` pairs of trust.
* Space: **O(n²)** — the matrix.
''',
tc="n2", sc="n2",
java=r'''
public class FindTheTownJudge {

    public int findJudge(int n, int[][] trust) {
        boolean[][] trusts = new boolean[n + 1][n + 1];
        for (int[] t : trust) trusts[t[0]][t[1]] = true;
        for (int judge = 1; judge <= n; judge++) {
            boolean fits = true;
            for (int other = 1; other <= n; other++)
                if (other != judge && (trusts[judge][other] || !trusts[other][judge])) fits = false;
            if (fits) return judge;
        }
        return -1;
    }
}
''',
trace=r'''
function run(n, T) {
  const M = Array.from({ length: n }, () => Array(n).fill('')); T.forEach(([a, b]) => (M[a - 1][b - 1] = '✓')); A.step('Row a, column b: person a + 1 trusts person b + 1.', A.grid('trust', M)); for (let j = 0; j < n; j++) { const H = {}; let o = true; for (let k = 0; k < n; k++) { if (k === j) continue; const p = !M[j][k], q = !!M[k][j]; H[`${j},${k}`] = p ? 'sel' : 'bad'; H[`${k},${j}`] = q ? 'ok' : 'bad'; if (!p || !q) o = false; } A.step(`Person ${j + 1}: ${o ? 'trusts nobody and is trusted by all others' : M[j].some(Boolean) ? 'trusts somebody' : 'is not trusted by everybody'}.`, A.grid('trust', M, { hl: H })); if (o) { A.step(`${j + 1} is the judge.`, A.text('Result', j + 1, 'ok')); return; } } A.step('There is no judge.', A.text('Result', -1, 'bad'));
}
A.scenario('Judge exists', '4 people', () => run(4, [[1, 3], [1, 4], [2, 3], [2, 4], [4, 3]]));
A.scenario('No judge', '3 people', () => run(3, [[1, 3], [2, 3], [3, 1]]));
''',
)], },
1189: {"variants": [dict(
name="Take out one word after the other",
idea="Remove the letters of \"balloon\" from the text until one is missing.",
approach=r'''
**Simulation.** `indexOf` searches each letter. If one is not found, the last word cannot be completed.

* Time: **O(n²)** — up to `n` removals with a search and a shift; the counters of the next version avoid this.
* Space: **O(n)** — the changeable text.
''',
tc="n2", sc="n",
java=r'''
public class MaximumBalloons {

    public int maxNumberOfBalloons(String text) {
        StringBuilder letters = new StringBuilder(text);
        for (int words = 0; ; words++) {
            for (char c : "balloon".toCharArray()) {
                int i = letters.indexOf(String.valueOf(c));
                if (i < 0) return words;
                letters.deleteCharAt(i);
            }
        }
    }
}
''',
trace=r'''
function run(s) {
  let L = [...s], w = 0; A.step('Take out the letters of balloon.', A.chars('letters', L)); for (;;) { const U = new Set(); let m = null; for (const c of 'balloon') { const i = L.findIndex((x, k) => x === c && !U.has(k)); if (i < 0) { m = c; break; } U.add(i); } const H = Object.fromEntries([...U].map(i => [i, m ? 'sel' : 'ok'])); if (m) { A.step(`The letter ${m} is missing for another word.`, A.chars('letters', L.length ? L : ' ', { hl: H }), A.vars({ words: w })); break; } w++; A.step('A complete word is found.', A.chars('letters', L, { hl: H }), A.vars({ words: w })); L = L.filter((_, i) => !U.has(i)); A.step(`${L.length} letter${L.length === 1 ? ' is' : 's are'} left.`, A.chars('letters', L.length ? L : ' '), A.vars({ words: w })); } A.step(`${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Two balloons', '"loonbalxballpoon"', () => run('loonbalxballpoon'));
A.scenario('One balloon', '"nlaebolko"', () => run('nlaebolko'));
''',
)], },
1342: {"after": [dict(
name="Read the bits",
idea="Each 1 costs a subtraction, each place after the first one a division.",
approach=r'''
**Formula.** Dividing removes the last bit, which must be 0; subtracting turns a last 1 into 0. So the number of steps is the number of ones plus the length of the binary number minus 1. Zero needs no step.

* Time: **O(1)** — two processor instructions.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class StepsToZero {

    public int numberOfSteps(int num) {
        if (num == 0) return 0;
        return Integer.bitCount(num) + 31 - Integer.numberOfLeadingZeros(num);
    }
}
''',
trace=r'''
function run(n) {
  const b = n.toString(2), k = [...b].filter(c => c === '1').length; A.step(`${n} in binary.`, A.chars('bits', b)); A.step(`${k} one${k === 1 ? '' : 's'}: ${k} subtraction${k === 1 ? '' : 's'}.`, A.chars('bits', b, { hl: Object.fromEntries([...b].map((c, i) => [i, c]).filter(p => p[1] === '1').map(p => [p[0], 'ok'])) })); A.step(`${b.length} places: ${b.length - 1} division${b.length === 2 ? '' : 's'} until one place is left.`, A.chars('bits', b, { hl: Object.fromEntries([...b].map((_, i) => [i, 'cur']).slice(1)) })); A.step(`${k} + ${b.length - 1} = ${k + b.length - 1}.`, A.text('Result', k + b.length - 1, 'ok'));
}
A.scenario('Even number', 'num = 14', () => run(14));
A.scenario('Larger number', 'num = 123', () => run(123));
''',
)], },
1365: {"variants": [dict(
name="Compare all pairs",
idea="Count the smaller numbers for each number separately.",
approach=r'''
**Brute force.** Equal numbers do not count.

* Time: **O(n²)** — `n` comparisons per number.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class SmallerThanCurrent {

    public int[] smallerNumbersThanCurrent(int[] nums) {
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) for (int x : nums) if (x < nums[i]) out[i]++;
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const O = a.map(() => ''); A.step('Compare each number with all others.', A.arr('nums', a)); a.forEach((x, i) => { const S = a.map((_, j) => j).filter(j => a[j] < x); O[i] = S.length; A.step(`${x}: ${S.length} smaller number${S.length === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(S.map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('result', O, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Repeated number', '[8,1,2,2,3]', () => run([8, 1, 2, 2, 3]));
A.scenario('Different numbers', '[6,5,4,8]', () => run([6, 5, 4, 8]));
''',
), dict(
name="Position in sorted order",
idea="The first position of a number in the sorted array is its result.",
approach=r'''
**Sorting.** Exactly the smaller numbers stand before the first occurrence. A map stores this position for each value.

* Time: **O(n log n)** — sorting a copy.
* Space: **O(n)** — copy and map.
''',
tc="nlogn", sc="n",
java=r'''
public class SmallerThanCurrent {

    public int[] smallerNumbersThanCurrent(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        MyHashMap<Integer, Integer> first = new MyHashMap<>();
        for (int i = 0; i < sorted.length; i++) first.putIfAbsent(sorted[i], i);
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) out[i] = first.get(nums[i]);
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const S = a.slice().sort((x, y) => x - y), F = new Map(), O = a.map(() => ''); A.step('Sort a copy.', A.arr('nums', a), A.arr('sorted', S)); S.forEach((x, i) => { const n = !F.has(x); if (n) F.set(x, i); A.step(n ? `${x} is first at ${i}.` : `${x} is already stored.`, A.arr('sorted', S, { hl: { [i]: n ? 'ok' : 'cur' } }), A.hashTable('first', F, { hl: x })); }); a.forEach((x, i) => { O[i] = F.get(x); A.step(`${x}: ${O[i]} smaller number${O[i] === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('first', F, { hl: x }), A.arr('result', O, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Repeated number', '[8,1,2,2,3]', () => run([8, 1, 2, 2, 3]));
''',
)], },
1480: {"variants": [dict(
name="Add from the beginning each time",
idea="Compute every sum on its own.",
approach=r'''
**Brute force.** Each sum repeats all additions of the one before.

* Time: **O(n²)** — `i` additions for the sum at `i`.
* Space: **O(n)** — the result, because the original numbers are still needed.
''',
tc="n2", sc="n",
java=r'''
public class RunningSum {

    public int[] runningSum(int[] nums) {
        int[] sums = new int[nums.length];
        for (int i = 0; i < nums.length; i++) for (int j = 0; j <= i; j++) sums[i] += nums[j];
        return sums;
    }
}
''',
trace=r'''
function run(a) {
  const S = a.map(() => ''); let k = 0; A.step('One sum per place.', A.arr('nums', a)); a.forEach((_, i) => { S[i] = a.slice(0, i + 1).reduce((x, y) => x + y, 0); k += i + 1; A.step(`${a.slice(0, i + 1).join(' + ')} = ${S[i]}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('sums', S, { hl: { [i]: 'ok' } }), A.vars({ 'numbers read': k })); }); A.step('Done.', A.arr('Result', S));
}
A.scenario('Five numbers', '[3,1,2,10,1]', () => run([3, 1, 2, 10, 1]));
A.scenario('Negative number', '[4,-6,3]', () => run([4, -6, 3]));
''',
)], },
89: {"variants": [dict(
name="Mirror the list",
idea="Append the codes in reverse order with one more bit.",
approach=r'''
**Doubling.** The last code and its mirrored copy differ only in the new bit, and so do the first and the last of the whole list. Inside both halves, the neighbours differ in one bit as before.

* Time: **O(2ⁿ)** — one step per code.
* Space: **O(1)** — besides the result.
''',
tc="exp", sc="1",
java=r'''
public class GrayCode {

    public List<Integer> grayCode(int n) {
        List<Integer> codes = new ArrayList<>(List.of(0));
        for (int bit = 1; bit < 1 << n; bit <<= 1)
            for (int i = codes.size() - 1; i >= 0; i--) codes.add(codes.get(i) | bit);
        return codes;
    }
}
''',
trace=r'''
function run(n) {
  const C = [0], f = x => x.toString(2).padStart(n, '0'); A.step('Begin with 0.', A.arr('codes', C.map(f))); for (let b = 1; b < 1 << n; b <<= 1) { const m = C.length; for (let i = m - 1; i >= 0; i--) { C.push(C[i] | b); A.step(`Take ${f(C[i])} and set the new bit: ${f(C.at(-1))}.`, A.arr('codes', C.map(f), { hl: { [i]: 'sel', [C.length - 1]: 'ok' } })); } } A.step(`${C.length} codes.`, A.arr('Result', C));
}
A.scenario('Three bits', 'n = 3', () => run(3));
A.scenario('Two bits', 'n = 2', () => run(2));
''',
)], },
107: {"after": [dict(
name="Depth-first search",
idea="Add each node to the list of its depth and reverse the levels at the end.",
approach=r'''
**Recursion.** Visiting the left child first keeps the order inside a level. The first node of a level creates its list.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion depth, up to `n`, besides the result.
''',
tc="n", sc="n",
java=r'''
public class LevelOrderBottom {

    public List<List<Integer>> levelOrderBottom(TreeNode root) {
        List<List<Integer>> levels = new ArrayList<>();
        visit(root, 0, levels);
        Collections.reverse(levels);
        return levels;
    }

    private void visit(TreeNode node, int depth, List<List<Integer>> levels) {
        if (node == null) return;
        if (depth == levels.size()) levels.add(new ArrayList<>());
        levels.get(depth).add(node.val);
        visit(node.left, depth + 1, levels);
        visit(node.right, depth + 1, levels);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = []; const W = () => L.map((l, i) => A.arr(`level ${i}`, l, { noIdx: true })); A.step('One list per level.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; if (d === L.length) L.push([]); L[d].push(x.val); A.step(`${x.val} belongs to level ${d}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), W()); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('Reverse the order of the levels.', L.map((l, i) => A.arr(`level ${i}`, l, { noIdx: true })).reverse());
}
A.scenario('Three levels', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Left side is deeper', '[1,2,3,4,null,null,null,5]', () => run([1, 2, 3, 4, null, null, null, 5]));
''',
)], },
119: {"variants": [dict(
name="Build the whole triangle",
idea="Compute all rows and return the last one.",
approach=r'''
**Direct translation.** Each inner number is the sum of the two above. All rows are stored, although only the last one is needed.

* Time: **O(k²)** — all numbers of the triangle.
* Space: **O(k²)** — all rows.
''',
tc="n2", sc="n2",
java=r'''
public class PascalsTriangleII {

    public List<Integer> getRow(int rowIndex) {
        List<List<Integer>> rows = new ArrayList<>();
        for (int r = 0; r <= rowIndex; r++) {
            List<Integer> row = new ArrayList<>();
            for (int c = 0; c <= r; c++) row.add(c == 0 || c == r ? 1 : rows.get(r - 1).get(c - 1) + rows.get(r - 1).get(c));
            rows.add(row);
        }
        return rows.get(rowIndex);
    }
}
''',
trace=r'''
function run(k) {
  const T = []; const G = () => T.map(r => [...r, ...Array(k + 1 - r.length).fill('')]); for (let r = 0; r <= k; r++) { T.push([]); for (let c = 0; c <= r; c++) T[r].push(c === 0 || c === r ? 1 : T[r - 1][c - 1] + T[r - 1][c]); A.step(r < 2 ? `Row ${r} contains only ones.` : `Row ${r}: add neighbours of row ${r - 1}.`, A.grid('triangle', G(), { hl: Object.fromEntries(T[r].map((_, c) => [`${r},${c}`, 'cur'])) })); } A.step(`Return row ${k}.`, A.arr('Result', T[k]));
}
A.scenario('Row 5', 'rowIndex = 5', () => run(5));
A.scenario('Row 3', 'rowIndex = 3', () => run(3));
''',
)], "after": [dict(
name="Direct formula",
idea="Each number follows from its left neighbour.",
approach=r'''
**Binomial coefficients.** The number at `c` in row `k` is the one before it, multiplied by `k - c + 1` and divided by `c`. The division always leaves no rest. The product needs a `long`.

* Time: **O(k)** — one step per number.
* Space: **O(k)** — the row.
''',
tc="n", sc="n",
java=r'''
public class PascalsTriangleII {

    public List<Integer> getRow(int rowIndex) {
        List<Integer> row = new ArrayList<>();
        long value = 1;
        row.add(1);
        for (int c = 1; c <= rowIndex; c++) {
            value = value * (rowIndex - c + 1) / c;
            row.add((int) value);
        }
        return row;
    }
}
''',
trace=r'''
function run(k) {
  const R = [1]; A.step('Every row begins with 1.', A.arr(`row ${k}`, R)); for (let c = 1; c <= k; c++) { R.push(R[c - 1] * (k - c + 1) / c); A.step(`${R[c - 1]} · ${k - c + 1} / ${c} = ${R[c]}.`, A.arr(`row ${k}`, R, { hl: { [c - 1]: 'sel', [c]: 'ok' } })); } A.step('Done.', A.arr('Result', R));
}
A.scenario('Row 5', 'rowIndex = 5', () => run(5));
A.scenario('Row 8', 'rowIndex = 8', () => run(8));
''',
)], },
282: {"variants": [dict(
name="Build and evaluate all expressions",
idea="Create every expression first and compute its value afterwards.",
approach=r'''
**Brute force.** In each gap, there are four choices: nothing, `+`, `-` or `*`. The evaluation goes through the finished text and multiplies before adding. It repeats the work for equal beginnings.

* Time: **O(4ⁿ · n)** — all expressions, each evaluated completely.
* Space: **O(n)** — one expression, besides the result.
''',
tc="exp", sc="n",
java=r'''
public class ExpressionAddOperators {

    public List<String> addOperators(String num, int target) {
        List<String> out = new ArrayList<>();
        build(num, 1, new StringBuilder(num.substring(0, 1)), target, out);
        return out;
    }

    private void build(String num, int i, StringBuilder text, int target, List<String> out) {
        if (i == num.length()) {
            if (hits(text, target)) out.add(text.toString());
            return;
        }
        int length = text.length();
        for (String op : new String[]{"", "+", "-", "*"}) {
            text.append(op).append(num.charAt(i));
            build(num, i + 1, text, target, out);
            text.setLength(length);
        }
    }

    private boolean hits(StringBuilder text, int target) {
        long sum = 0, product = 1;
        char before = '+';
        for (int i = 0; i < text.length(); i++) {
            int start = i;
            long number = 0;
            while (i < text.length() && Character.isDigit(text.charAt(i))) number = 10 * number + text.charAt(i++) - '0';
            if (i - start > 1 && text.charAt(start) == '0') return false;
            if (before == '*') product *= number;
            else {
                if (start > 0) sum += product;
                product = before == '+' ? number : -number;
            }
            if (i < text.length()) before = text.charAt(i);
        }
        return sum + product == target;
    }
}
''',
trace=r'''
function run(s, t) {
  const O = []; let k = 0; A.step(`Fill the ${s.length - 1} gap${s.length === 2 ? '' : 's'} in all ways.`, A.chars('num', s)); const f = (i, x) => { if (i === s.length) { k++; const z = x.split(/[-+*]/).some(p => p.length > 1 && p[0] === '0'); const v = z ? null : Function(`return ${x}`)(); const o = v === t; if (o) O.push(x); A.step(z ? `${x}: a number begins with 0, not allowed.` : `${x} = ${v}${o ? ', a hit' : ''}.`, A.text('expression', x, o ? 'ok' : 'bad'), A.arr('found', O, { noIdx: true }), A.vars({ tested: k })); return; } for (const o of ['', '+', '-', '*']) f(i + 1, x + o + s[i]); }; f(1, s[0]); A.step(`${O.length} expression${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two hits', '"123", target 6', () => run('123', 6));
A.scenario('Zero inside', '"105", target 5', () => run('105', 5));
''',
)], },
299: {"variants": [dict(
name="Bulls first, then cows",
idea="Mark the bulls, then search a free partner for each other digit.",
approach=r'''
**Two passes with marks.** A digit of the secret can be used once only. Bulls must be found first, so that no cow takes their partner.

* Time: **O(n²)** — a search per digit.
* Space: **O(n)** — the marks.
''',
tc="n2", sc="n",
java=r'''
public class BullsAndCows {

    public String getHint(String secret, String guess) {
        int n = secret.length(), bulls = 0, cows = 0;
        boolean[] used = new boolean[n];
        for (int i = 0; i < n; i++) if (secret.charAt(i) == guess.charAt(i)) {
            used[i] = true;
            bulls++;
        }
        for (int i = 0; i < n; i++) {
            if (secret.charAt(i) == guess.charAt(i)) continue;
            int j = 0;
            while (j < n && (used[j] || secret.charAt(j) != guess.charAt(i))) j++;
            if (j == n) continue;
            used[j] = true;
            cows++;
        }
        return bulls + "A" + cows + "B";
    }
}
''',
trace=r'''
function run(s, g) {
  const U = {}; let b = 0, c = 0; A.step('Search the bulls first.', A.chars('secret', s), A.chars('guess', g)); [...s].forEach((x, i) => { if (x === g[i]) { U[i] = 'ok'; b++; } }); A.step(`${b} bull${b === 1 ? '' : 's'}.`, A.chars('secret', s, { hl: U }), A.chars('guess', g, { hl: U })); const B = { ...U }; [...g].forEach((x, i) => { if (B[i]) return; const j = [...s].findIndex((y, k) => !U[k] && y === x); if (j >= 0) c++; A.step(j < 0 ? `${x}: no free partner.` : `${x}: a cow, its partner is at ${j}.`, A.chars('secret', s, { hl: { ...U, ...(j < 0 ? {} : { [j]: 'cur' }) } }), A.chars('guess', g, { hl: { ...B, [i]: j < 0 ? 'bad' : 'cur' } }), A.vars({ bulls: b, cows: c })); if (j >= 0) U[j] = 'sel'; }); A.step(`${b}A${c}B.`, A.text('Result', `${b}A${c}B`, 'ok'));
}
A.scenario('One bull, three cows', '1807 and 7810', () => run('1807', '7810'));
A.scenario('Repeated digits', '1123 and 0111', () => run('1123', '0111'));
''',
)], },
404: {"after": [dict(
name="Stack of nodes",
idea="Look at the left child of every node.",
approach=r'''
**Iterative.** The parent knows which child is on the left, so no flag is necessary. A left child without children of its own is added.

* Time: **O(n)** — every node once.
* Space: **O(h)** — the stack holds at most one waiting node per level, up to `n`.
''',
tc="n", sc="n",
java=r'''
public class SumOfLeftLeaves {

    public int sumOfLeftLeaves(TreeNode root) {
        int sum = 0;
        Deque<TreeNode> stack = new ArrayDeque<>(List.of(root));
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop(), left = node.left;
            if (left != null && left.left == null && left.right == null) sum += left.val;
            if (node.right != null) stack.push(node.right);
            if (left != null) stack.push(left);
        }
        return sum;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), S = [R], L = {}; let s = 0; const W = h => [A.tree('tree', R, { hl: { ...L, ...h } }), A.stack('waiting', S.map(x => x.val)), A.vars({ sum: s })]; A.step('Begin with the root.', W({})); while (S.length) { const x = S.pop(), l = x.left, o = l && !l.left && !l.right; if (x.right) S.push(x.right); if (l) S.push(l); if (o) { s += l.val; L[l.id] = 'ok'; } A.step(`${x.val}: ${o ? `the left child ${l.val} is a leaf, add it` : l ? 'the left child is no leaf' : 'no left child'}.`, W({ [x.id]: L[x.id] || 'cur' })); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Two left leaves', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('One left leaf', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
''',
)], },
409: {"after": [dict(
name="Set of open letters",
idea="Every second occurrence completes a pair.",
approach=r'''
**Pairs directly.** A letter waits in the set until the same letter comes again; then both are used, one on each side. One letter that is still waiting can stand in the middle.

* Time: **O(n)** — one set access per letter.
* Space: **O(1)** — at most 52 different letters.
''',
tc="n", sc="1",
java=r'''
public class LongestPalindrome {

    public int longestPalindrome(String s) {
        MyHashSet<Character> open = new MyHashSet<>();
        int length = 0;
        for (char c : s.toCharArray()) {
            if (open.add(c)) continue;
            open.remove(c);
            length += 2;
        }
        return open.isEmpty() ? length : length + 1;
    }
}
''',
trace=r'''
function run(s) {
  const S = new Set(); let l = 0; A.step('Search pairs of equal letters.', A.chars('s', s)); [...s].forEach((c, i) => { const h = S.has(c); if (h) { S.delete(c); l += 2; } else S.add(c); A.step(h ? `${c} completes a pair.` : `${c} waits for a partner.`, A.chars('s', s, { hl: { [i]: h ? 'ok' : 'cur' } }), A.hashTable('open', S, h ? {} : { hl: c }), A.vars({ length: l })); }); if (S.size) { l++; A.step(`One waiting letter goes to the middle: ${l}.`, A.hashTable('open', S), A.vars({ length: l })); } else A.step('No letter is left for the middle.', A.vars({ length: l })); A.step(`${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Letter in the middle', '"abccccdd"', () => run('abccccdd'));
A.scenario('Only pairs', '"abab"', () => run('abab'));
''',
)], },
413: {"variants": [dict(
name="Extend from every start",
idea="Lengthen each slice as long as the difference stays the same.",
approach=r'''
**Brute force with early end.** Every extension beyond two numbers is one more slice. The first different step ends the search, since all longer slices contain it.

* Time: **O(n²)** — for one long run.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ArithmeticSlices {

    public int numberOfArithmeticSlices(int[] nums) {
        int count = 0;
        for (int i = 0; i + 2 < nums.length; i++)
            for (int j = i + 2; j < nums.length && nums[j] - nums[j - 1] == nums[i + 1] - nums[i]; j++) count++;
        return count;
    }
}
''',
trace=r'''
function run(a) {
  let c = 0; A.step('Begin a slice at each place.', A.arr('nums', a)); for (let i = 0; i + 2 < a.length; i++) { const d = a[i + 1] - a[i]; for (let j = i + 2; j < a.length; j++) { const o = a[j] - a[j - 1] === d; if (o) c++; A.step(o ? `${a.slice(i, j + 1).join(', ')}: difference ${d}, a slice.` : `${a[j]} breaks the difference ${d}.`, A.arr('nums', a, { range: [i, j], hl: { [i]: 'sel', [j]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); if (!o) break; } } A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('One run', '[1,3,5,7,9]', () => run([1, 3, 5, 7, 9]));
A.scenario('Two runs', '[1,2,3,8,9,10]', () => run([1, 2, 3, 8, 9, 10]));
''',
)], },
}
