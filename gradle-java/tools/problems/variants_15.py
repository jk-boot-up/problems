"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
92: {"variants": [dict(
name="Swap the values",
idea="Store the nodes in an array and exchange the values between both positions.",
approach=r'''
**Two pointers on an array.** With all nodes in a list, start at `left` and `right` and swap values towards the middle. The links stay unchanged. This is simple, but it changes the contents of nodes, which is not always allowed.

* Time: **O(n)** — one pass and at most `n / 2` swaps.
* Space: **O(n)** — the list of nodes.
''',
tc="n", sc="n",
java=r'''
public class ReverseLinkedListII {

    public ListNode reverseBetween(ListNode head, int left, int right) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        for (int i = left - 1, j = right - 1; i < j; i++, j--) {
            int t = nodes.get(i).val;
            nodes.get(i).val = nodes.get(j).val;
            nodes.get(j).val = t;
        }
        return head;
    }
}
''',
trace=r'''
function run(L, l, r) {
  const a = L.slice(); A.step('Store all nodes in an array.', A.list('list', a)); A.step(`Reverse the values from position ${l} to ${r}.`, A.arr('nodes', a, { range: [l - 1, r - 1] })); let i = l - 1, j = r - 1; for (; i < j; i++, j--) { A.step(`Swap ${a[i]} and ${a[j]}.`, A.arr('nodes', a, { hl: { [i]: 'cur', [j]: 'cur' } })); [a[i], a[j]] = [a[j], a[i]]; A.step('Both are in place.', A.arr('nodes', a, { hl: { [i]: 'ok', [j]: 'ok' } })); } A.step(i === j ? `The middle ${a[i]} stays.` : 'Both pointers have met.', A.arr('nodes', a, { range: [l - 1, r - 1] })); A.step('Done.', A.list('Result', a));
}
A.scenario('Middle section', 'left = 2, right = 4', () => run([1, 2, 3, 4, 5], 2, 4));
A.scenario('Whole list', 'left = 1, right = 4', () => run([1, 2, 3, 4], 1, 4));
''',
)], },
213: {"variants": [dict(
name="Recursion for both rows",
idea="Leave out one end, then decide for each house whether to rob it.",
approach=r'''
**Direct translation.** The first and the last house are neighbours, so one of them stays untouched. Solve the row without the last and the row without the first house. In a row, the best is either robbing this house and skipping the next one, or going on.

* Time: **O(2ⁿ)** — two calls per house.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class HouseRobberII {

    public int rob(int[] nums) {
        if (nums.length == 1) return nums[0];
        return Math.max(best(nums, 0, nums.length - 1), best(nums, 1, nums.length));
    }

    private int best(int[] nums, int from, int end) {
        if (from >= end) return 0;
        return Math.max(nums[from] + best(nums, from + 2, end), best(nums, from + 1, end));
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length; let calls = 0; A.step('First and last house are neighbours: leave one of them out.', A.arr('nums', a)); const R = []; for (const [f, e] of [[0, n - 1], [1, n]]) { A.step(`The row from ${f} to ${e - 1}.`, A.arr('nums', a, { range: [f, e - 1] })); const g = i => { calls++; if (i >= e) return [0, []]; const [x, P] = g(i + 2), [y, Q] = g(i + 1), t = a[i] + x >= y, r = t ? [a[i] + x, [i, ...P]] : [y, Q]; A.step(`From house ${i}: rob it for ${a[i]} + ${x}, or skip it for ${y}. Best ${r[0]}.`, A.arr('nums', a, { range: [f, e - 1], hl: { ...Object.fromEntries(r[1].map(k => [k, 'ok'])), ...(t ? {} : { [i]: 'bad' }) } }), A.vars({ calls })); return r; }; R.push(g(f)[0]); } A.step(`The larger of ${R[0]} and ${R[1]}.`, A.text('Result', Math.max(...R), 'ok'));
}
A.scenario('Four houses', '[1,2,3,1]', () => run([1, 2, 3, 1]));
A.scenario('Both ends are attractive', '[2,3,2]', () => run([2, 3, 2]));
''',
)], },
412: {"after": [dict(
name="Append the words",
idea="Build the text from one rule per word instead of testing 15.",
approach=r'''
**Rules as data.** Divisors and words stand in two arrays. For each number, append the word of every divisor that fits. If the text stays empty, use the number. A new rule such as 7 → `Jazz` needs only one more entry.

* Time: **O(n)** — two tests per number.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class FizzBuzz {

    private static final int[] DIVISORS = {3, 5};
    private static final String[] WORDS = {"Fizz", "Buzz"};

    public List<String> fizzBuzz(int n) {
        List<String> out = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            StringBuilder text = new StringBuilder();
            for (int k = 0; k < DIVISORS.length; k++) if (i % DIVISORS[k] == 0) text.append(WORDS[k]);
            out.add(text.isEmpty() ? String.valueOf(i) : text.toString());
        }
        return out;
    }
}
''',
trace=r'''
function run(n) {
  const D = [[3, 'Fizz'], [5, 'Buzz']], O = []; A.step('Each rule has a divisor and a word.', A.map('rules', Object.fromEntries(D))); for (let i = 1; i <= n; i++) { const F = D.filter(d => i % d[0] === 0); O.push(F.map(d => d[1]).join('') || String(i)); A.step(F.length ? `${i} is divisible by ${F.map(d => d[0]).join(' and ')}: ${O.at(-1)}.` : `No rule fits ${i}.`, A.arr('result', O, { noIdx: true, hl: { [i - 1]: F.length ? 'ok' : 'cur' } }), A.vars({ i })); } A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Up to the first FizzBuzz', 'n = 15', () => run(15));
''',
)], },
658: {"variants": [dict(
name="Sort by distance",
idea="Order all numbers by their distance to x and take the first k.",
approach=r'''
**Complete sorting.** Compare by distance; if equal, the smaller number comes first. Because the sort is stable and the array is ascending, this happens by itself. The chosen numbers must be sorted again at the end.

* Time: **O(n log n)** — sorting all numbers.
* Space: **O(n)** — a list of all numbers.
''',
tc="nlogn", sc="n",
java=r'''
public class FindKClosestElements {

    public List<Integer> findClosestElements(int[] arr, int k, int x) {
        List<Integer> list = new ArrayList<>();
        for (int value : arr) list.add(value);
        list.sort(Comparator.comparingInt(value -> Math.abs(value - x)));
        List<Integer> closest = new ArrayList<>(list.subList(0, k));
        Collections.sort(closest);
        return closest;
    }
}
''',
trace=r'''
function run(a, k, x) {
  A.step(`Distances to ${x}.`, A.arr('arr', a)); const D = []; a.forEach((v, i) => { D.push(`${v}: ${Math.abs(v - x)}`); A.step(`${v} has the distance ${Math.abs(v - x)}.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('value: distance', D)); }); const S = a.slice().sort((p, q) => Math.abs(p - x) - Math.abs(q - x) || p - q); A.step('Sort by distance.', A.arr('sorted', S)); A.step(`Take the first ${k}.`, A.arr('sorted', S, { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'ok'])) })); A.step('Sort them by value.', A.arr('Result', S.slice(0, k).sort((p, q) => p - q)));
}
A.scenario('Between two numbers', 'k = 3, x = 6', () => run([1, 2, 3, 4, 5, 7, 9, 11], 3, 6));
A.scenario('Equal distances', 'k = 2, x = 3', () => run([1, 2, 4, 5], 2, 3));
''',
), dict(
name="Shrink from both ends",
idea="Remove the farther end until k numbers are left.",
approach=r'''
**Two pointers.** The answer is a contiguous part. The farthest number is always one of the two ends. With equal distances, the larger number is removed.

* Time: **O(n)** — `n - k` removals and `k` copies.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class FindKClosestElements {

    public List<Integer> findClosestElements(int[] arr, int k, int x) {
        int left = 0, right = arr.length - 1;
        while (right - left >= k) {
            if (Math.abs(arr[left] - x) > Math.abs(arr[right] - x)) left++;
            else right--;
        }
        List<Integer> out = new ArrayList<>();
        for (int i = left; i <= right; i++) out.add(arr[i]);
        return out;
    }
}
''',
trace=r'''
function run(a, k, x) {
  let l = 0, r = a.length - 1; A.step(`Keep ${k} numbers close to ${x}.`, A.arr('arr', a)); while (r - l >= k) { const p = Math.abs(a[l] - x), q = Math.abs(a[r] - x), L = p > q; A.step(`Distances ${p} and ${q}: remove ${L ? a[l] : a[r]}${p === q ? ', the larger one' : ''}.`, A.arr('arr', a, { range: [l, r], hl: { [l]: L ? 'bad' : 'cur', [r]: L ? 'cur' : 'bad' } })); if (L) l++; else r--; } A.step(`${k} numbers are left.`, A.arr('arr', a, { range: [l, r], hl: Object.fromEntries([...Array(k).keys()].map(i => [l + i, 'ok'])) })); A.step('Done.', A.arr('Result', a.slice(l, r + 1)));
}
A.scenario('Between two numbers', 'k = 3, x = 6', () => run([1, 2, 3, 4, 5, 7, 9, 11], 3, 6));
A.scenario('Smaller than all', 'k = 4, x = -1', () => run([1, 1, 2, 3, 4, 5], 4, -1));
''',
)], },
205: {"variants": [dict(
name="Compare first positions",
idea="Both strings must show the same pattern of repetitions.",
approach=r'''
**Library search.** Two strings are isomorphic if for each index, both letters occurred for the first time at the same position. `indexOf` finds this position without any map. As the alphabet is limited, the search usually ends early.

* Time: **O(n · a)** — `a` different characters; `indexOf` is only slow if a letter appears late, so at most O(n²).
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class IsomorphicStrings {

    public boolean isIsomorphic(String s, String t) {
        for (int i = 0; i < s.length(); i++)
            if (s.indexOf(s.charAt(i)) != t.indexOf(t.charAt(i))) return false;
        return true;
    }
}
''',
trace=r'''
function run(s, t) {
  A.step('Compare the first positions of the letters.', A.chars('s', s), A.chars('t', t)); for (let i = 0; i < s.length; i++) { const a = s.indexOf(s[i]), b = t.indexOf(t[i]), o = a === b; A.step(`Index ${i}: ${s[i]} first at ${a}, ${t[i]} first at ${b}${o ? '' : ': different patterns'}.`, A.chars('s', s, { hl: { [a]: 'sel', [i]: o ? 'ok' : 'bad' } }), A.chars('t', t, { hl: { [b]: 'sel', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('Not isomorphic.', A.text('Result', false, 'bad')); return; } } A.step('The patterns are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Same pattern', 'paper and title', () => run('paper', 'title'));
A.scenario('Two letters with one image', 'badc and baba', () => run('badc', 'baba'));
''',
)], },
102: {"variants": [dict(
name="Recursion with depth",
idea="Pass the depth along and append each value to the list of its level.",
approach=r'''
**Depth-first search.** The left subtree is visited before the right one, so the values of each level arrive from left to right. If a depth is reached for the first time, a new list is created.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — recursion depth, up to `n` for a chain.
''',
tc="n", sc="n",
java=r'''
public class LevelOrderTraversal {

    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> levels = new ArrayList<>();
        collect(root, 0, levels);
        return levels;
    }

    private void collect(TreeNode node, int depth, List<List<Integer>> levels) {
        if (node == null) return;
        if (depth == levels.size()) levels.add(new ArrayList<>());
        levels.get(depth).add(node.val);
        collect(node.left, depth + 1, levels);
        collect(node.right, depth + 1, levels);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = [], D = {}; const M = () => A.map('levels', Object.fromEntries(L.map((l, i) => [i, l.join(', ')]))); A.step('Begin at the root with depth 0.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; const n = !L[d]; (L[d] ??= []).push(x.val); A.step(`${x.val} has depth ${d}${n ? ': open a new list' : ''}.`, A.tree('tree', R, { hl: { ...D, [x.id]: 'cur' } }), M()); D[x.id] = 'ok'; f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); A.step('All levels are complete.', A.arr('Result', L.map(l => `[${l}]`), { noIdx: true }));
}
A.scenario('Three levels', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Uneven depth', '[1,2,3,4,null,null,null,5]', () => run([1, 2, 3, 4, null, null, null, 5]));
''',
)], },
149: {"variants": [dict(
name="Test every line",
idea="Draw a line through each pair and count the points on it.",
approach=r'''
**Brute force.** Three points are on a line if the cross product of the two directions is 0. This needs no division, so there are no rounding errors.

* Time: **O(n³)** — all pairs with all further points.
* Space: **O(1)**
''',
tc="n3", sc="1",
java=r'''
public class MaxPointsOnALine {

    public int maxPoints(int[][] points) {
        int n = points.length, best = Math.min(n, 2);
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                long dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int count = 2;
                for (int k = j + 1; k < n; k++)
                    if (dx * (points[k][1] - points[i][1]) == dy * (points[k][0] - points[i][0])) count++;
                best = Math.max(best, count);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(P) {
  const n = P.length, N = P.map(p => `${p[0]},${p[1]}`); let b = Math.min(n, 2); A.step('Each pair defines a line.', A.arr('points', N), A.vars({ best: b })); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const dx = P[j][0] - P[i][0], dy = P[j][1] - P[i][1], K = []; for (let k = j + 1; k < n; k++) if (dx * (P[k][1] - P[i][1]) === dy * (P[k][0] - P[i][0])) K.push(k); const c = K.length + 2, m = c > b; b = Math.max(b, c); A.step(`(${N[i]}) and (${N[j]}): ${K.length ? `${K.map(k => `(${N[k]})`).join(' and ')} on the same line, ${c} points${m ? ', a new maximum' : ''}` : 'no later point on this line'}.`, A.arr('points', N, { hl: { [i]: 'cur', [j]: 'cur', ...Object.fromEntries(K.map(k => [k, 'ok'])) } }), A.vars({ best: b })); } A.step(`At most ${b} points on a line.`, A.text('Result', b, 'ok'));
}
A.scenario('Six points', 'four on one line', () => run([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]));
A.scenario('Vertical line', 'three above each other', () => run([[0, 0], [0, 5], [0, -3], [1, 1]]));
''',
)], },
37: {"variants": [dict(
name="Try the next empty cell",
idea="Fill the empty cells in order and scan row, column and box for every digit.",
approach=r'''
**Plain backtracking.** For each candidate, compare the 27 cells of its three groups. If no digit fits, go back to the previous cell. Nothing is remembered between the tests.

* Time: **O(9^E · 27)** — `E` is the number of empty cells; in practice, conflicts cut off most branches.
* Space: **O(E)** — recursion depth.
''',
tc="exp", sc="1",
java=r'''
public class SudokuSolver {

    public void solveSudoku(char[][] board) {
        solve(board, 0);
    }

    private boolean solve(char[][] board, int cell) {
        if (cell == 81) return true;
        int r = cell / 9, c = cell % 9;
        if (board[r][c] != '.') return solve(board, cell + 1);
        for (char digit = '1'; digit <= '9'; digit++) {
            if (!fits(board, r, c, digit)) continue;
            board[r][c] = digit;
            if (solve(board, cell + 1)) return true;
            board[r][c] = '.';
        }
        return false;
    }

    private boolean fits(char[][] board, int r, int c, char digit) {
        for (int k = 0; k < 9; k++) {
            if (board[r][k] == digit || board[k][c] == digit) return false;
            if (board[r / 3 * 3 + k / 3][c / 3 * 3 + k % 3] == digit) return false;
        }
        return true;
    }
}
''',
trace=r'''
function run(B, max) {
  const G = B.map(r => [...r]); let n = 0, back = 0; const show = () => n <= max; const fit = (r, c, d) => { for (let k = 0; k < 9; k++) if (G[r][k] === d || G[k][c] === d || G[Math.floor(r / 3) * 3 + Math.floor(k / 3)][Math.floor(c / 3) * 3 + k % 3] === d) return false; return true; }; A.step('Fill the empty cells from the top left.', A.grid('board', G)); const f = p => { if (p === 81) return true; const r = Math.floor(p / 9), c = p % 9; if (G[r][c] !== '.') return f(p + 1); for (let d = 1; d <= 9; d++) { if (!fit(r, c, String(d))) continue; G[r][c] = String(d); n++; if (show()) A.step(`Row ${r}, column ${c}: ${d} fits.`, A.grid('board', G, { hl: { [`${r},${c}`]: 'ok' } }), A.vars({ placed: n, 'steps back': back })); if (f(p + 1)) return true; G[r][c] = '.'; back++; if (show()) A.step(`Take ${d} back.`, A.grid('board', G, { hl: { [`${r},${c}`]: 'bad' } }), A.vars({ placed: n, 'steps back': back })); } return false; }; f(0); A.step(`Skip ahead: after ${n} attempts and ${back} steps back, the board is full.`, A.grid('board', G), A.vars({ placed: n, 'steps back': back })); A.step('Solved.', A.grid('Result', G));
}
A.scenario('Classic puzzle', '30 given digits', () => run(['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79'], 24));
''',
)], },
312: {"variants": [dict(
name="Try all orders",
idea="Burst each remaining balloon first and solve the rest.",
approach=r'''
**Brute force.** Choose a balloon, multiply it with its present neighbours, remove it, and continue with the shorter row. The value depends on which balloons are left, not on a simple range, so this direction does not lead to a small table.

* Time: **O(n! · n)** — all orders with copies of the row.
* Space: **O(n²)** — recursion depth with one copy each.
''',
tc="exp", sc="n",
java=r'''
public class BurstBalloons {

    public int maxCoins(int[] nums) {
        List<Integer> row = new ArrayList<>();
        for (int x : nums) row.add(x);
        return best(row);
    }

    private int best(List<Integer> row) {
        int most = 0;
        for (int i = 0; i < row.size(); i++) {
            int coins = row.get(i) * (i > 0 ? row.get(i - 1) : 1) * (i + 1 < row.size() ? row.get(i + 1) : 1);
            List<Integer> rest = new ArrayList<>(row);
            rest.remove(i);
            most = Math.max(most, coins + best(rest));
        }
        return most;
    }
}
''',
trace=r'''
function run(a) {
  let n = 0, b = 0, W = []; A.step('Try every order.', A.arr('nums', a)); const f = (r, t, P) => { if (!r.length) { n++; const m = t > b; if (m) { b = t; W = P; } A.step(`Order ${P.join(', ')}: ${t} coins${m ? ', a new maximum' : ''}.`, A.arr('order of bursting', P, { hl: m ? Object.fromEntries(P.map((_, i) => [i, 'ok'])) : {} }), A.vars({ orders: n, best: b })); return; } r.forEach((x, i) => f([...r.slice(0, i), ...r.slice(i + 1)], t + x * (r[i - 1] ?? 1) * (r[i + 1] ?? 1), [...P, x])); }; f(a, 0, []); let r = a.slice(), t = 0; for (const x of W) { const i = r.indexOf(x), c = x * (r[i - 1] ?? 1) * (r[i + 1] ?? 1); t += c; A.step(`Best order: burst ${x} for ${r[i - 1] ?? 1} · ${x} · ${r[i + 1] ?? 1} = ${c}.`, A.arr('row', r, { hl: { [i]: 'cur' } }), A.vars({ coins: t })); r.splice(i, 1); } A.step(`${b} coins.`, A.text('Result', b, 'ok'));
}
A.scenario('Four balloons', '[3,1,5,8]', () => run([3, 1, 5, 8]));
A.scenario('Three balloons', '[2,4,3]', () => run([2, 4, 3]));
''',
)], },
438: {"variants": [dict(
name="Sort each part",
idea="Compare the sorted letters of every part with the sorted pattern.",
approach=r'''
**Brute force.** Two texts are anagrams if their sorted letters are equal. Cut out each part of the length of `p` and sort it. Neighbouring parts share almost all letters, but nothing is reused.

* Time: **O(n · m log m)** — `m` is the length of `p`.
* Space: **O(m)** — one part.
''',
tc="nlogn", sc="n",
java=r'''
public class FindAllAnagrams {

    public List<Integer> findAnagrams(String s, String p) {
        char[] wanted = sorted(p);
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i + p.length() <= s.length(); i++)
            if (Arrays.equals(sorted(s.substring(i, i + p.length())), wanted)) out.add(i);
        return out;
    }

    private char[] sorted(String text) {
        char[] letters = text.toCharArray();
        Arrays.sort(letters);
        return letters;
    }
}
''',
trace=r'''
function run(s, p) {
  const m = p.length, w = [...p].sort().join(''), O = []; A.step(`Sorted pattern: ${w}.`, A.chars('s', s), A.text('sorted p', w)); for (let i = 0; i + m <= s.length; i++) { const q = s.slice(i, i + m), t = [...q].sort().join(''), o = t === w; if (o) O.push(i); A.step(`${q} sorted is ${t}${o ? ': an anagram' : ''}.`, A.chars('s', s, { range: [i, i + m - 1], hl: Object.fromEntries([...Array(m).keys()].map(k => [i + k, o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} anagram${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two hits', '"cbaebabacd", "abc"', () => run('cbaebabacd', 'abc'));
A.scenario('Overlapping hits', '"abab", "ab"', () => run('abab', 'ab'));
''',
)], },
567: {"variants": [dict(
name="Remove found letters",
idea="For each start, strike out the letters of s1 one after the other.",
approach=r'''
**Brute force.** Begin a new list of the wanted letters at every index of `s2`. Each following letter must still be in the list and is removed. If the list becomes empty, a permutation is found.

* Time: **O(n · m²)** — `m` is the length of `s1`; each removal searches the list.
* Space: **O(m)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class PermutationInString {

    public boolean checkInclusion(String s1, String s2) {
        for (int start = 0; start + s1.length() <= s2.length(); start++) {
            StringBuilder rest = new StringBuilder(s1);
            for (int i = start; !rest.isEmpty(); i++) {
                int found = rest.indexOf(s2.substring(i, i + 1));
                if (found < 0) break;
                rest.deleteCharAt(found);
            }
            if (rest.isEmpty()) return true;
        }
        return false;
    }
}
''',
trace=r'''
function run(p, s) {
  A.step(`Search a permutation of ${p}.`, A.chars('s2', s)); for (let b = 0; b + p.length <= s.length; b++) { let r = [...p], i = b; while (r.length) { const k = r.indexOf(s[i]); if (k < 0) break; r.splice(k, 1); i++; } const o = !r.length; A.step(o ? `From ${b}: all letters are struck out.` : `From ${b}: ${s[i]} is not among the wanted letters ${r.join(', ')}.`, A.chars('s2', s, { range: [b, b + p.length - 1], hl: { ...Object.fromEntries([...Array(i - b).keys()].map(k => [b + k, 'ok'])), ...(o ? {} : { [i]: 'bad' }) } }), A.arr('still wanted', r, { noIdx: true })); if (o) { A.step('Contained.', A.text('Result', true, 'ok')); return; } } A.step('No start works.', A.text('Result', false, 'bad'));
}
A.scenario('Found', '"ab" in "eidbaooo"', () => run('ab', 'eidbaooo'));
A.scenario('Not found', '"ab" in "eidboaoo"', () => run('ab', 'eidboaoo'));
''',
)], },
787: {"variants": [dict(
name="Follow all routes",
idea="Continue each flight until the stops are used up.",
approach=r'''
**Depth-first search.** From a city, try every departing flight with one stop less. At most `k + 1` flights are allowed, so circles end by themselves. The same city with the same rest of stops may be visited many times.

* Time: **O(E · d^k)** — `d` is the largest number of flights from one city; each call scans all `E` flights.
* Space: **O(k)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class CheapestFlights {

    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        long price = cheapest(flights, src, dst, k + 1);
        return price >= Integer.MAX_VALUE ? -1 : (int) price;
    }

    private long cheapest(int[][] flights, int city, int dst, int left) {
        if (city == dst) return 0;
        long best = Integer.MAX_VALUE;
        if (left == 0) return best;
        for (int[] f : flights) if (f[0] == city) best = Math.min(best, f[2] + cheapest(flights, f[1], dst, left - 1));
        return best;
    }
}
''',
trace=r'''
function run(n, F, s, d, k, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })); let b = Infinity; const V = (h, c) => [A.graph('flights', N, F.map(([a, t, p], i) => [a, t, String(p), h.includes(i) ? c : '']), { directed: true, hl: { [s]: 'cur', [d]: 'alt' } }), A.vars({ best: b === Infinity ? 'none' : b })]; A.step(`From ${s} to ${d} with at most ${k} stop${k === 1 ? '' : 's'}.`, V([], 'ok')); const f = (c, l, t, W, R) => { if (c === d) { const m = t < b; b = Math.min(b, t); A.step(`Route ${R.join(' → ')}: ${t}${m ? ', the best so far' : ', not better'}.`, V(W, 'ok')); return; } if (!l) { A.step(`Route ${R.join(' → ')}: no more stops allowed.`, V(W, 'bad')); return; } F.forEach(([a, x, p], i) => { if (a !== c) return; A.step(`Fly from ${a} to ${x} for ${p}.`, V([...W, i], 'cur')); f(x, l - 1, t + p, [...W, i], [...R, x]); }); }; f(s, k + 1, 0, [], [s]); const r = b === Infinity ? -1 : b; A.step(`Cheapest price ${r}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('One stop', 'from 0 to 3', () => run(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1, [[60, 40], [220, 40], [140, 150], [320, 150]]));
A.scenario('No stop', 'from 0 to 2', () => run(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0, [[60, 100], [180, 30], [300, 100]]));
''',
)], },
7: {"variants": [dict(
name="Reverse the text",
idea="Turn the digits around as text and check the range with a larger type.",
approach=r'''
**Conversion.** Take the absolute value as a `long`, since `-2147483648` has no positive counterpart in `int`. Reverse its text, parse it, and restore the sign. This breaks the rule of the original problem that no 64-bit numbers may be used, but it is easy to understand.

* Time: **O(log x)** — one step per digit.
* Space: **O(log x)** — the text.
''',
tc="logn", sc="logn",
java=r'''
public class ReverseInteger {

    public int reverse(int x) {
        String digits = String.valueOf(Math.abs((long) x));
        long value = Long.parseLong(new StringBuilder(digits).reverse().toString());
        if (x < 0) value = -value;
        return value < Integer.MIN_VALUE || value > Integer.MAX_VALUE ? 0 : (int) value;
    }
}
''',
trace=r'''
function run(x) {
  const s = String(Math.abs(x)); A.step('Leave the sign aside.', A.vars({ x }), A.chars('digits', s)); const r = [...s].reverse(); A.step('Reverse the text.', A.chars('digits', r)); const v = +r.join(''); A.step(r[0] === '0' && r.length > 1 ? `As a number: ${v}. Leading zeros disappear.` : `As a number: ${v}.`, A.vars({ value: v })); const w = x < 0 ? -v : v, o = w >= -2147483648 && w <= 2147483647; A.step(`With the sign: ${w}.`, A.vars({ value: w, smallest: -2147483648, largest: 2147483647 })); A.step(o ? 'It fits into the range.' : 'It is outside of the range: return 0.', A.text('Result', o ? w : 0, o ? 'ok' : 'bad'));
}
A.scenario('Negative number', '-123', () => run(-123));
A.scenario('Too large', '1534236469', () => run(1534236469));
A.scenario('Zero at the end', '120', () => run(120));
''',
)], },
724: {"variants": [dict(
name="Sum both sides each time",
idea="For every index, add up everything on the left and on the right.",
approach=r'''
**Brute force.** Neighbouring indices have almost the same sums, but they are computed again.

* Time: **O(n²)** — `n` additions per index.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class FindPivotIndex {

    public int pivotIndex(int[] nums) {
        for (int i = 0; i < nums.length; i++) {
            int left = 0, right = 0;
            for (int j = 0; j < i; j++) left += nums[j];
            for (int j = i + 1; j < nums.length; j++) right += nums[j];
            if (left == right) return i;
        }
        return -1;
    }
}
''',
trace=r'''
function run(a) {
  const S = v => v.reduce((x, y) => x + y, 0); A.step('Compare both sides of every index.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const l = S(a.slice(0, i)), r = S(a.slice(i + 1)), o = l === r; A.step(`Index ${i}: left ${l}, right ${r}${o ? ', equal' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((_, j) => [j, j < i ? 'sel' : 'alt'])), [i]: o ? 'ok' : 'cur' } }), A.vars({ left: l, right: r })); if (o) { A.step(`Pivot ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('No index fits.', A.text('Result', -1, 'bad'));
}
A.scenario('In the middle', '[1,7,3,6,5,6]', () => run([1, 7, 3, 6, 5, 6]));
A.scenario('No pivot', '[1,2,3]', () => run([1, 2, 3]));
''',
)], },
1268: {"variants": [dict(
name="Test all products",
idea="Sort once and scan the whole list for each prefix.",
approach=r'''
**Linear search.** In the sorted list, the first three products with the prefix are the suggestions. For each typed letter, begin again from the front.

* Time: **O(n log n + L · n)** — sorting and one scan per letter; comparing texts costs their length in addition.
* Space: **O(n)** — a sorted copy.
''',
tc="nlogn", sc="n",
java=r'''
public class SearchSuggestions {

    public List<List<String>> suggestedProducts(String[] products, String searchWord) {
        String[] sorted = products.clone();
        Arrays.sort(sorted);
        List<List<String>> out = new ArrayList<>();
        for (int length = 1; length <= searchWord.length(); length++) {
            String prefix = searchWord.substring(0, length);
            out.add(Arrays.stream(sorted).filter(p -> p.startsWith(prefix)).limit(3).toList());
        }
        return out;
    }
}
''',
trace=r'''
function run(P, w) {
  P = P.slice().sort(); const O = {}; A.step('Sort the products.', A.arr('products', P)); for (let l = 1; l <= w.length; l++) { const p = w.slice(0, l), H = P.map((_, i) => i).filter(i => P[i].startsWith(p)), T = H.slice(0, 3); O[p] = T.map(i => P[i]).join(', ') || 'nothing'; A.step(`"${p}": ${H.length} product${H.length === 1 ? ' fits' : 's fit'}${H.length > 3 ? ', take the first three' : ''}.`, A.arr('products', P, { hl: Object.fromEntries(H.map((i, k) => [i, k < 3 ? 'ok' : 'sel'])) }), A.map('suggestions', O, { hl: p })); } A.step('The whole word is typed.', A.map('Result', O));
}
A.scenario('Word mouse', 'five products', () => run(['mobile', 'mouse', 'moneypot', 'monitor', 'mousepad'], 'mouse'));
A.scenario('No suggestion at the end', 'tax', () => run(['tap', 'tar', 'top', 'cap'], 'tax'));
''',
)], },
977: {"variants": [dict(
name="Square and sort",
idea="Compute all squares and sort them.",
approach=r'''
**Library sort.** It does not use that the input is sorted already.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — stack of the sort, besides the result.
''',
tc="nlogn", sc="logn",
java=r'''
public class SquaresOfSortedArray {

    public int[] sortedSquares(int[] nums) {
        int[] squares = new int[nums.length];
        for (int i = 0; i < nums.length; i++) squares[i] = nums[i] * nums[i];
        Arrays.sort(squares);
        return squares;
    }
}
''',
trace=r'''
function run(a) {
  const S = a.map(() => ''); A.step('Square each number.', A.arr('nums', a)); a.forEach((x, i) => { S[i] = x * x; A.step(`${x} · ${x} = ${x * x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('squares', S, { hl: { [i]: 'ok' } })); }); A.step('The squares of negative numbers are in the wrong order.', A.arr('squares', S)); S.sort((x, y) => x - y); A.step('Sort them.', A.arr('Result', S));
}
A.scenario('With negative numbers', '[-4,-1,0,3,10]', () => run([-4, -1, 0, 3, 10]));
A.scenario('Only negative numbers', '[-5,-3,-2]', () => run([-5, -3, -2]));
''',
)], },
140: {"variants": [dict(
name="Backtracking without memory",
idea="Choose a fitting word, continue with the rest, and take it back.",
approach=r'''
**Direct search.** At each position, try all prefixes that are in the dictionary. A sentence is complete at the end of the text. Rests that cannot be split are examined again for each way that leads to them.

* Time: **O(2ⁿ · n)** — up to two choices at every gap.
* Space: **O(n + W)** — recursion depth and the dictionary with `W` letters.
''',
tc="exp", sc="n",
java=r'''
public class WordBreakII {

    public List<String> wordBreak(String s, List<String> wordDict) {
        MyHashSet<String> words = new MyHashSet<>();
        for (String word : wordDict) words.add(word);
        List<String> out = new ArrayList<>();
        split(s, 0, words, new ArrayList<>(), out);
        return out;
    }

    private void split(String s, int from, MyHashSet<String> words, List<String> sentence, List<String> out) {
        if (from == s.length()) {
            out.add(String.join(" ", sentence));
            return;
        }
        for (int to = from + 1; to <= s.length(); to++) {
            String word = s.substring(from, to);
            if (!words.contains(word)) continue;
            sentence.add(word);
            split(s, to, words, sentence, out);
            sentence.removeLast();
        }
    }
}
''',
trace=r'''
function run(s, D) {
  const O = [], P = []; const V = (a, b, c) => [A.chars('s', s, { hl: Object.fromEntries([...Array(b - a).keys()].map(i => [a + i, c])) }), A.arr('sentence', P, { noIdx: true }), A.arr('found', O, { noIdx: true })]; A.step(`Words: ${D.join(', ')}.`, V(0, 0, '')); const f = a => { if (a === s.length) { O.push(P.join(' ')); A.step('The text is used up: a sentence.', V(0, s.length, 'ok')); return; } let any = false; for (let b = a + 1; b <= s.length; b++) { const w = s.slice(a, b); if (!D.includes(w)) continue; any = true; P.push(w); A.step(`At ${a}: take ${w}.`, V(a, b, 'cur')); f(b); P.pop(); } if (!any) A.step(`No word fits at ${a}: go back.`, V(a, s.length, 'bad')); }; f(0); A.step(`${O.length} sentence${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two sentences', 'catsanddog', () => run('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog']));
A.scenario('No sentence', 'catsandog', () => run('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']));
''',
)], },
40: {"variants": [dict(
name="All selections and a set",
idea="Take or leave each number and remove duplicate results with a set.",
approach=r'''
**Subsets with deduplication.** Sort first, so equal selections have the same order. Each number is taken or left; the branch ends when the sum is too large. Since equal numbers are different elements, the same combination can arise several times, and the set keeps only one.

* Time: **O(2ⁿ · n)** — all selections, copied at a hit.
* Space: **O(2ⁿ · n)** — all hits in the set in the worst case.
''',
tc="exp", sc="exp",
java=r'''
public class CombinationSumII {

    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        int[] sorted = candidates.clone();
        Arrays.sort(sorted);
        List<List<Integer>> out = new ArrayList<>();
        choose(sorted, 0, target, new ArrayList<>(), new MyHashSet<>(), out);
        return out;
    }

    private void choose(int[] a, int i, int left, List<Integer> chosen, MyHashSet<List<Integer>> seen, List<List<Integer>> out) {
        if (left == 0) {
            List<Integer> copy = new ArrayList<>(chosen);
            if (seen.add(copy)) out.add(copy);
            return;
        }
        if (i == a.length || left < 0) return;
        chosen.add(a[i]);
        choose(a, i + 1, left - a[i], chosen, seen, out);
        chosen.removeLast();
        choose(a, i + 1, left, chosen, seen, out);
    }
}
''',
trace=r'''
function run(C, t) {
  const a = C.slice().sort((x, y) => x - y), S = [], P = []; let d = 0; A.step(`Sort and search the sum ${t}.`, A.arr('candidates', a)); const V = c => [A.arr('candidates', a, { hl: Object.fromEntries(P.map(i => [i, c])) }), A.arr('set', S, { noIdx: true })]; const f = (i, l) => { if (!l) { const k = P.map(x => a[x]).join('+'), n = !S.includes(k); if (n) S.push(k); else d++; A.step(n ? `${k}: a new combination.` : `${k}: already in the set.`, V(n ? 'ok' : 'alt')); return; } if (i === a.length || l < 0) { if (l < 0) A.step(`${P.map(x => a[x]).join('+')} is too large.`, V('bad')); return; } P.push(i); f(i + 1, l - a[i]); P.pop(); f(i + 1, l); }; f(0, t); A.step(`${S.length} combinations, ${d} duplicate${d === 1 ? '' : 's'} removed.`, A.arr('Result', S, { noIdx: true }));
}
A.scenario('Sum 5', '[2,5,2,1,2]', () => run([2, 5, 2, 1, 2], 5));
A.scenario('Sum 4', '[1,1,2,3]', () => run([1, 1, 2, 3], 4));
''',
)], },
118: {"after": [dict(
name="Direct formula",
idea="Compute each entry from its left neighbour in the same row.",
approach=r'''
**Binomial coefficients.** Entry `k` in row `n` is `C(n, k)`, and `C(n, k) = C(n, k-1) · (n - k + 1) / k`. The division always comes out even. No previous row is needed, so a single row can also be computed alone.

* Time: **O(n²)** — one step per entry.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class PascalsTriangle {

    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> triangle = new ArrayList<>();
        for (int n = 0; n < numRows; n++) {
            List<Integer> row = new ArrayList<>(List.of(1));
            long value = 1;
            for (int k = 1; k <= n; k++) {
                value = value * (n - k + 1) / k;
                row.add((int) value);
            }
            triangle.add(row);
        }
        return triangle;
    }
}
''',
trace=r'''
function run(m) {
  const T = []; A.step('Each row begins with 1.', A.vars({ rows: m })); for (let n = 0; n < m; n++) { const r = [1]; T.push(r); let v = 1; const M = () => A.map('triangle', Object.fromEntries(T.map((q, i) => [i, q.join('  ')])), { hl: String(n) }); if (!n) A.step('Row 0 is complete.', M()); for (let k = 1; k <= n; k++) { const w = v * (n - k + 1) / k; r.push(w); A.step(`Row ${n}, entry ${k}: ${v} · ${n - k + 1} / ${k} = ${w}.`, A.arr(`row ${n}`, r, { hl: { [k - 1]: 'sel', [k]: 'ok' } }), M()); v = w; } } A.step(`${m} rows.`, A.arr('Result', T.map(r => `[${r}]`), { noIdx: true }));
}
A.scenario('Five rows', 'numRows = 5', () => run(5));
''',
)], },
234: {"variants": [dict(
name="Copy the values",
idea="Put the values into an array and compare from both ends.",
approach=r'''
**Two pointers.** A singly linked list cannot be read backwards, but an array can. The list stays unchanged.

* Time: **O(n)** — one copy and half a comparison.
* Space: **O(n)** — the array.
''',
tc="n", sc="n",
java=r'''
public class PalindromeLinkedList {

    public boolean isPalindrome(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) values.add(node.val);
        for (int i = 0, j = values.size() - 1; i < j; i++, j--)
            if (!values.get(i).equals(values.get(j))) return false;
        return true;
    }
}
''',
trace=r'''
function run(L) {
  const V = []; A.step('Copy the values into an array.', A.list('list', L)); L.forEach((x, i) => { V.push(x); A.step(`Copy ${x}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.arr('values', V)); }); for (let i = 0, j = L.length - 1; i < j; i++, j--) { const o = L[i] === L[j]; A.step(`${L[i]} and ${L[j]} are ${o ? 'equal' : 'different'}.`, A.arr('values', V, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad' } })); if (!o) { A.step('No palindrome.', A.text('Result', false, 'bad')); return; } } A.step('All pairs are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Odd length', '1→2→3→2→1', () => run([1, 2, 3, 2, 1]));
A.scenario('No palindrome', '1→2→3→1', () => run([1, 2, 3, 1]));
''',
)], },
}
