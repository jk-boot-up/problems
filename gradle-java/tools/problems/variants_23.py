"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
841: {"variants": [dict(
name="Open doors until nothing changes",
idea="Go through all open rooms again and again and collect their keys.",
approach=r'''
**Repeated passes.** In each pass, every open room opens the rooms of its keys. If a pass opens nothing new, the state is final. Rooms are read again in each pass, although their keys do not change.

* Time: **O(n · (n + k))** — up to `n` passes over `n` rooms with `k` keys.
* Space: **O(n)** — one mark per room.
''',
tc="n2", sc="n",
java=r'''
public class KeysAndRooms {

    public boolean canVisitAllRooms(List<List<Integer>> rooms) {
        boolean[] open = new boolean[rooms.size()];
        open[0] = true;
        int count = 1, before = 0;
        while (count > before) {
            before = count;
            for (int room = 0; room < open.length; room++) {
                if (!open[room]) continue;
                for (int key : rooms.get(room)) {
                    if (!open[key]) count++;
                    open[key] = true;
                }
            }
        }
        return count == open.length;
    }
}
''',
trace=r'''
function run(R) {
  const O = R.map(() => ''); O[0] = 'open'; const K = R.map(k => k.join(', ') || 'none'); const V = h => [A.arr('keys in each room', K, { hl: h }), A.arr('rooms', O, { hl: h })]; A.step('Only room 0 is open.', V({ 0: 'ok' })); let c = 1, b = 0, p = 0; while (c > b) { b = c; p++; for (let r = 0; r < R.length; r++) { if (!O[r]) continue; const N = R[r].filter(k => !O[k]); N.forEach(k => { if (!O[k]) c++; O[k] = 'open'; }); A.step(N.length ? `Pass ${p}, room ${r}: open ${N.join(' and ')}.` : `Pass ${p}, room ${r}: no new key.`, V({ ...Object.fromEntries(N.map(k => [k, 'ok'])), [r]: 'cur' }), A.vars({ open: c })); } } const o = c === R.length; A.step(o ? 'All rooms are open.' : `${R.length - c} room${R.length - c > 1 ? 's stay' : ' stays'} closed.`, V({}), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Keys against the direction', '[[2],[],[1]]', () => run([[2], [], [1]]));
A.scenario('One room stays closed', '[[1,3],[3,0,1],[2],[0]]', () => run([[1, 3], [3, 0, 1], [2], [0]]));
''',
)], },
1926: {"variants": [dict(
name="Search from all exits",
idea="Begin at every exit at the same time and stop at the entrance.",
approach=r'''
**Multi-source BFS.** All free cells on the border except the entrance have distance 0. The search spreads in rings; when it reaches the entrance, the distance of the nearest exit is known. This direction is useful if there are many questions for the same maze.

* Time: **O(m · n)** — each cell enters the queue at most once.
* Space: **O(m · n)** — distances and queue.
''',
tc="n2", sc="n2",
java=r'''
public class NearestExit {

    public int nearestExit(char[][] maze, int[] entrance) {
        int m = maze.length, n = maze[0].length, goal = entrance[0] * n + entrance[1];
        int[] distance = new int[m * n];
        Arrays.fill(distance, -1);
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < m * n; i++) {
            int r = i / n, c = i % n;
            boolean border = r == 0 || c == 0 || r == m - 1 || c == n - 1;
            if (!border || maze[r][c] == '+' || i == goal) continue;
            distance[i] = 0;
            queue.add(i);
        }
        while (!queue.isEmpty()) {
            int cell = queue.poll();
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || maze[r][c] == '+' || distance[r * n + c] >= 0) continue;
                distance[r * n + c] = distance[cell] + 1;
                queue.add(r * n + c);
            }
        }
        return distance[goal];
    }
}
''',
trace=r'''
function run(M, [a, b]) {
  M = M.map(r => [...r]); const m = M.length, n = M[0].length, D = M.map(r => r.map(x => (x === '+' ? '+' : ''))), Q = []; M.forEach((q, r) => q.forEach((x, c) => { if (x === '.' && (!r || !c || r === m - 1 || c === n - 1) && !(r === a && c === b)) { D[r][c] = 0; Q.push([r, c]); } })); const E = { [`${a},${b}`]: 'alt' }; A.step('The entrance.', A.grid('maze', M, { hl: E })); A.step(`${Q.length} exit${Q.length === 1 ? ' has' : 's have'} the distance 0.`, A.grid('distance', D, { hl: { ...E, ...Object.fromEntries(Q.map(k => [k.join(','), 'ok'])) } })); while (Q.length) { const [r, c] = Q.shift(), N = []; for (const [x, y] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (D[x]?.[y] === '') { D[x][y] = D[r][c] + 1; Q.push([x, y]); N.push(`${x},${y}`); } if (N.length) A.step(`From (${r}, ${c}): ${N.length} cell${N.length > 1 ? 's' : ''} with distance ${D[r][c] + 1}.`, A.grid('distance', D, { hl: { ...E, [`${r},${c}`]: 'cur', ...Object.fromEntries(N.map(k => [k, 'ok'])) } })); } const v = D[a][b] === '' ? -1 : D[a][b]; A.step(v < 0 ? 'The entrance is never reached.' : `The entrance has the distance ${v}.`, A.text('Result', v, v < 0 ? 'bad' : 'ok'));
}
A.scenario('Several exits', '3 × 5 maze', () => run(['++.++', '+....', '+++++'], [1, 1]));
A.scenario('Corridor', '3 × 3 maze', () => run(['+++', '...', '+++'], [1, 0]));
A.scenario('No exit', '3 × 3 maze', () => run(['+++', '+..', '+++'], [1, 2]));
''',
)], },
374: {"variants": [dict(
name="Two guesses per round",
idea="Divide the range into three parts and ask at both borders.",
approach=r'''
**Ternary search.** Two guesses tell in which third the number is. A round keeps one third, but needs two questions, so it is slightly slower than halving: 2 · log₃ n is more than log₂ n.

* Time: **O(log n)** — up to 2 · log₃ n guesses.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class GuessNumber {

    private final int pick;

    public GuessNumber(int pick) {
        this.pick = pick;
    }

    private int guess(int num) {
        return Integer.compare(pick, num);
    }

    public int guessNumber(int n) {
        int low = 1, high = n;
        while (true) {
            int third = (high - low) / 3, a = low + third, b = high - third;
            int first = guess(a), second = guess(b);
            if (first == 0) return a;
            if (second == 0) return b;
            if (first < 0) high = a - 1;
            else if (second > 0) low = b + 1;
            else {
                low = a + 1;
                high = b - 1;
            }
        }
    }
}
''',
trace=r'''
function run(n, p) {
  const V = [...Array(n).keys()].map(i => i + 1); let l = 1, h = n, g = 0; A.step(`The number is between 1 and ${n}.`, A.arr('numbers', V, { noIdx: true })); for (;;) { const t = Math.floor((h - l) / 3), a = l + t, b = h - t; g += 2; const W = x => (p === x ? 'correct' : p < x ? 'too high' : 'too low'); A.step(`Guess ${a}: ${W(a)}. Guess ${b}: ${W(b)}.`, A.arr('numbers', V, { noIdx: true, range: [l - 1, h - 1], hl: { [a - 1]: p === a ? 'ok' : 'cur', [b - 1]: p === b ? 'ok' : 'cur' } }), A.vars({ guesses: g })); if (p === a || p === b) { A.step(`It is ${p}.`, A.text('Result', p, 'ok')); return; } if (p < a) h = a - 1; else if (p > b) l = b + 1; else { l = a + 1; h = b - 1; } A.step(`Continue between ${l} and ${h}.`, A.arr('numbers', V, { noIdx: true, range: [l - 1, h - 1] }), A.vars({ guesses: g })); }
}
A.scenario('Twenty numbers', 'the number is 13', () => run(20, 13));
A.scenario('Number at the end', '15 numbers, it is 14', () => run(15, 14));
''',
)], },
2300: {"variants": [dict(
name="Test all pairs",
idea="Multiply each spell with each potion.",
approach=r'''
**Brute force.** The product can exceed 32 bits, so calculate with `long`.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class SuccessfulPairs {

    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        int[] pairs = new int[spells.length];
        for (int i = 0; i < spells.length; i++)
            for (int potion : potions) if ((long) spells[i] * potion >= success) pairs[i]++;
        return pairs;
    }
}
''',
trace=r'''
function run(S, P, k) {
  const R = S.map(() => ''); A.step(`A pair is successful from ${k} on.`, A.arr('spells', S), A.arr('potions', P)); S.forEach((s, i) => { const O = P.map(p => s * p), n = O.filter(x => x >= k).length; R[i] = n; A.step(`Spell ${s}: ${n} successful product${n === 1 ? '' : 's'}.`, A.arr('spells', S, { hl: { [i]: 'cur' } }), A.arr('potions', P), A.arr('products', O, { hl: Object.fromEntries(O.map((x, j) => [j, x >= k ? 'ok' : 'bad'])) }), A.arr('pairs', R)); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Success from 7 on', '[5,1,3] and [1,2,3,4,5]', () => run([5, 1, 3], [1, 2, 3, 4, 5], 7));
A.scenario('Success from 16 on', '[3,1,2] and [8,5,8]', () => run([3, 1, 2], [8, 5, 8], 16));
''',
)], },
442: {"variants": [dict(
name="Hash set",
idea="A number that is already in the set is a duplicate.",
approach=r'''
**Remember all numbers.** No number occurs more than twice, so each duplicate is found exactly once.

* Time: **O(n)** — one set access per number.
* Space: **O(n)** — the set.
''',
tc="n", sc="n",
java=r'''
public class FindAllDuplicates {

    public List<Integer> findDuplicates(int[] nums) {
        MyHashSet<Integer> seen = new MyHashSet<>();
        List<Integer> out = new ArrayList<>();
        for (int x : nums) if (!seen.add(x)) out.add(x);
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const S = new Set(), O = []; A.step('Put each number into a set.', A.arr('nums', a)); a.forEach((x, i) => { const d = S.has(x); S.add(x); if (d) O.push(x); A.step(d ? `${x} is already there: a duplicate.` : `${x} is new.`, A.arr('nums', a, { hl: { [i]: d ? 'ok' : 'cur' } }), A.hashTable('seen', S, { hl: x }), A.arr('duplicates', O, { noIdx: true })); }); A.step(`${O.length} duplicate${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two duplicates', '[4,3,2,7,8,2,3,1]', () => run([4, 3, 2, 7, 8, 2, 3, 1]));
A.scenario('One duplicate', '[1,1,2]', () => run([1, 1, 2]));
''',
)], },
557: {"variants": [dict(
name="Split and join",
idea="Reverse each word as a text of its own and join all of them again.",
approach=r'''
**Library functions.** `split` separates the words, `reverse` turns each one around. Many short texts are created on the way.

* Time: **O(n)** — each letter is copied a constant number of times.
* Space: **O(n)** — the words.
''',
tc="n", sc="n",
java=r'''
public class ReverseWordsIII {

    public String reverseWords(String s) {
        StringJoiner out = new StringJoiner(" ");
        for (String word : s.split(" ")) out.add(new StringBuilder(word).reverse());
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  const W = s.split(' '), O = W.slice(); A.step('Split at the spaces.', A.chars('s', s)); A.step(`${W.length} words.`, A.arr('words', O)); W.forEach((w, i) => { O[i] = [...w].reverse().join(''); A.step(`${w} becomes ${O[i]}.`, A.arr('words', O, { hl: { [i]: 'ok' } })); }); A.step('Join them again.', A.text('Result', O.join(' '), 'ok'));
}
A.scenario('Three words', '"Mr Ding here"', () => run('Mr Ding here'));
A.scenario('Four words', '"take the last bus"', () => run('take the last bus'));
''',
)], },
617: {"after": [dict(
name="Stack of pairs",
idea="Merge the second tree into the first one without recursion.",
approach=r'''
**Iterative.** The stack holds pairs of nodes that exist in both trees. Add the values. If only the second tree has a child, hang its whole subtree into the first tree. If both have it, push the pair.

* Time: **O(min(n, m))** — one step per common node.
* Space: **O(min(n, m))** — the stack.
''',
tc="n", sc="n",
java=r'''
public class MergeTwoBinaryTrees {

    private record Pair(TreeNode a, TreeNode b) { }

    public TreeNode mergeTrees(TreeNode root1, TreeNode root2) {
        if (root1 == null) return root2;
        if (root2 == null) return root1;
        Deque<Pair> stack = new ArrayDeque<>(List.of(new Pair(root1, root2)));
        while (!stack.isEmpty()) {
            Pair p = stack.pop();
            p.a().val += p.b().val;
            if (p.a().right == null) p.a().right = p.b().right;
            else if (p.b().right != null) stack.push(new Pair(p.a().right, p.b().right));
            if (p.a().left == null) p.a().left = p.b().left;
            else if (p.b().left != null) stack.push(new Pair(p.a().left, p.b().left));
        }
        return root1;
    }
}
''',
trace=r'''
function run(x, y) {
  const P = A.mkTree(x), Q = A.mkTree(y), S = [[P, Q]]; const V = (a, b, h = {}) => [A.tree('root1', P, { hl: { ...(a ? { [a.id]: 'cur' } : {}), ...h } }), A.tree('root2', Q, { hl: b ? { [b.id]: 'cur' } : {} }), A.stack('pairs', S.map(([m, n]) => `${m.val} and ${n.val}`))]; A.step('Begin with both roots.', V()); while (S.length) { const [a, b] = S.pop(), o = a.val, h = {}, T = []; a.val += b.val; for (const k of ['right', 'left']) { if (!a[k] && b[k]) { a[k] = b[k]; h[b[k].id] = 'ok'; T.push(`take over the ${k} subtree`); } else if (a[k] && b[k]) S.push([a[k], b[k]]); } A.step(`${o} + ${b.val} = ${a.val}${T.length ? `, ${T.join(' and ')}` : ''}.`, V(a, b, h)); } A.step('No pair is left.', A.tree('Result', P));
}
A.scenario('Different shapes', '[1,3,2,5] and [2,1,3,null,4,null,7]', () => run([1, 3, 2, 5], [2, 1, 3, null, 4, null, 7]));
A.scenario('Only the root is common', '[1] and [1,2]', () => run([1], [1, 2]));
''',
)], },
645: {"variants": [dict(
name="Count each number by a search",
idea="Go through the array for every number from 1 to n.",
approach=r'''
**Brute force.** The number that occurs twice is the wrong one, the number that does not occur is missing.

* Time: **O(n²)** — one pass per number.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SetMismatch {

    public int[] findErrorNums(int[] nums) {
        int[] out = new int[2];
        for (int x = 1; x <= nums.length; x++) {
            int count = 0;
            for (int y : nums) if (y == x) count++;
            if (count == 2) out[0] = x;
            if (count == 0) out[1] = x;
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const R = ['?', '?']; A.step(`Count each number from 1 to ${a.length}.`, A.arr('nums', a)); for (let x = 1; x <= a.length; x++) { const I = a.map((_, i) => i).filter(i => a[i] === x), c = I.length; if (c === 2) R[0] = x; if (!c) R[1] = x; A.step(`${x}: ${c === 2 ? 'twice, the duplicate' : c ? 'once' : 'never, the missing number'}.`, A.arr('nums', a, { hl: Object.fromEntries(I.map(i => [i, c === 2 ? 'bad' : 'ok'])) }), A.arr('duplicate, missing', R, { noIdx: true })); } A.step('Done.', A.arr('Result', R));
}
A.scenario('Larger number is missing', '[1,2,2,4]', () => run([1, 2, 2, 4]));
A.scenario('Smaller number is missing', '[3,2,3]', () => run([3, 2, 3]));
''',
)], "after": [dict(
name="Sums and squares",
idea="Two equations lead to the two unknown numbers.",
approach=r'''
**Arithmetic.** With the duplicate `d` and the missing number `m`, the sum differs by `d - m` from the expected one, and the sum of the squares by `d² - m²`. The quotient is `d + m`, so both numbers follow. The squares need `long`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SetMismatch {

    public int[] findErrorNums(int[] nums) {
        long difference = 0, squares = 0;
        for (int i = 0; i < nums.length; i++) {
            long expected = i + 1, x = nums[i];
            difference += x - expected;
            squares += x * x - expected * expected;
        }
        long sum = squares / difference;
        int duplicate = (int) ((sum + difference) / 2);
        return new int[]{duplicate, (int) (sum - duplicate)};
    }
}
''',
trace=r'''
function run(a) {
  let d = 0, q = 0; A.step('Compare the numbers with 1, 2, 3, …', A.arr('nums', a), A.arr('expected', a.map((_, i) => i + 1))); a.forEach((x, i) => { d += x - (i + 1); q += x * x - (i + 1) ** 2; A.step(`${x} instead of ${i + 1}: sums differ by ${d}, squares by ${q}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('expected', a.map((_, k) => k + 1), { hl: { [i]: 'cur' } }), A.vars({ 'd - m': d, 'd² - m²': q })); }); const s = q / d; A.step(`d + m = ${q} / ${d} = ${s}.`, A.vars({ 'd - m': d, 'd + m': s })); const u = (s + d) / 2; A.step(`Duplicate ${u}, missing ${s - u}.`, A.arr('Result', [u, s - u]));
}
A.scenario('Larger number is missing', '[1,2,2,4]', () => run([1, 2, 2, 4]));
A.scenario('Smaller number is missing', '[3,2,3]', () => run([3, 2, 3]));
''',
)], },
653: {"variants": [dict(
name="Search the partner in the tree",
idea="For each node, look up the missing number like in any search tree.",
approach=r'''
**Use the order.** The partner `k - val` is searched from the root. It must be another node, so a number cannot be its own partner.

* Time: **O(n · h)** — one search per node; O(n log n) in a balanced tree, O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="nlogn", sc="n",
java=r'''
public class TwoSumIV {

    public boolean findTarget(TreeNode root, int k) {
        return visit(root, root, k);
    }

    private boolean visit(TreeNode node, TreeNode root, int k) {
        if (node == null) return false;
        int wanted = k - node.val;
        TreeNode partner = root;
        while (partner != null && partner.val != wanted) partner = wanted < partner.val ? partner.left : partner.right;
        return partner != null && partner != node || visit(node.left, root, k) || visit(node.right, root, k);
    }
}
''',
trace=r'''
function run(V, k) {
  const R = A.mkTree(V); A.step(`Search two numbers with the sum ${k}.`, A.tree('tree', R)); const f = x => { if (!x) return false; const w = k - x.val, P = []; let y = R; while (y && y.val !== w) { P.push(y); y = w < y.val ? y.left : y.right; } const o = y && y !== x; A.step(`${x.val} needs ${w}: ${o ? 'found' : y ? 'this is the node itself' : 'not there'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(P.map(p => [p.id, 'sel'])), ...(o ? { [y.id]: 'ok' } : {}), [x.id]: 'cur' } })); return o || f(x.left) || f(x.right); }; const r = !!f(R); A.step(r ? 'A pair exists.' : 'No pair exists.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Pair exists', 'k = 9', () => run([5, 3, 6, 2, 4, null, 7], 9));
A.scenario('No pair', 'k = 28', () => run([5, 3, 6, 2, 4, null, 7], 28));
''',
)], },
1295: {"variants": [dict(
name="Length of the text",
idea="Convert each number to text and look at the length.",
approach=r'''
**Shortest code.** The numbers are positive, so the length of the text is the number of digits.

* Time: **O(n · log M)** — one text with `log M` digits per number, `M` is the largest number; the chart shows the class for bounded numbers.
* Space: **O(log M)** — one text.
''',
tc="n", sc="logn",
java=r'''
public class EvenNumberOfDigits {

    public int findNumbers(int[] nums) {
        int count = 0;
        for (int x : nums) if (String.valueOf(x).length() % 2 == 0) count++;
        return count;
    }
}
''',
trace=r'''
function run(a) {
  let c = 0; A.step('Write each number as text.', A.arr('nums', a)); a.forEach((x, i) => { const l = String(x).length, o = l % 2 === 0; if (o) c++; A.step(`"${x}" has ${l} character${l > 1 ? 's' : ''}: ${o ? 'even' : 'odd'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.chars('text', String(x)), A.vars({ count: c })); }); A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two of five', '[12,345,2,6,7896]', () => run([12, 345, 2, 6, 7896]));
A.scenario('One of four', '[555,901,482,1771]', () => run([555, 901, 482, 1771]));
''',
)], },
29: {"after": [dict(
name="Long division in base 2",
idea="Decide each binary digit of the quotient from the highest to the lowest.",
approach=r'''
**Shift and subtract.** If the shifted divisor `divisor · 2ⁱ` fits into the rest, bit `i` of the quotient is 1 and the amount is subtracted. This always takes 32 steps. Here, `long` is used for simplicity; the original problem allows only 32-bit numbers, where one would calculate with negative values.

* Time: **O(log n)** — 32 steps for 32-bit numbers.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class DivideTwoIntegers {

    public int divide(int dividend, int divisor) {
        long rest = Math.abs((long) dividend), d = Math.abs((long) divisor), quotient = 0;
        for (int i = 31; i >= 0; i--) {
            if (d << i > rest) continue;
            rest -= d << i;
            quotient |= 1L << i;
        }
        if (dividend < 0 != divisor < 0) quotient = -quotient;
        return (int) Math.min(quotient, Integer.MAX_VALUE);
    }
}
''',
trace=r'''
function run(a, b) {
  let r = Math.abs(a), q = 0; const d = Math.abs(b); let k = 0; while (d * 2 ** (k + 1) <= r) k++; A.step(`Divide ${r} by ${d}. The highest bit that can be set is ${k}.`, A.vars({ rest: r, divisor: d })); const B = []; for (let i = k; i >= 0; i--) { const v = d * 2 ** i, o = v <= r; if (o) { r -= v; q += 2 ** i; } B.push(o ? 1 : 0); A.step(`Bit ${i}: ${d} · ${2 ** i} = ${v} ${o ? `fits, ${r} is left` : 'is too large'}.`, A.chars('quotient', B.map(String), { hl: { [B.length - 1]: o ? 'ok' : 'bad' } }), A.vars({ rest: r, quotient: q })); } const s = (a < 0) !== (b < 0) ? -q : q; A.step(`The quotient is ${s}, the rest ${r} is ignored.`, A.text('Result', s, 'ok'));
}
A.scenario('Two positive numbers', '100 / 7', () => run(100, 7));
A.scenario('Different signs', '43 / -3', () => run(43, -3));
''',
)], },
132: {"variants": [dict(
name="Recursion over the first part",
idea="Cut off every palindrome at the front and solve the rest.",
approach=r'''
**Direct translation.** The number of cuts is 1 plus the best result for the rest, or 0 if the whole rest is a palindrome. The same rests are solved many times.

* Time: **O(n · 2ⁿ)** — all ways to cut, each with palindrome tests.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class PalindromePartitioningII {

    public int minCut(String s) {
        return cuts(s, 0);
    }

    private int cuts(String s, int from) {
        if (palindrome(s, from, s.length() - 1)) return 0;
        int best = Integer.MAX_VALUE;
        for (int end = from; end < s.length() - 1; end++)
            if (palindrome(s, from, end)) best = Math.min(best, 1 + cuts(s, end + 1));
        return best;
    }

    private boolean palindrome(String s, int i, int j) {
        while (i < j) if (s.charAt(i++) != s.charAt(j--)) return false;
        return true;
    }
}
''',
trace=r'''
function run(s) {
  const n = s.length, P = (i, j) => { while (i < j) if (s[i++] !== s[j--]) return false; return true; }; let c = 0; A.step('Cut off a palindrome at the front.', A.chars('s', s)); const f = (b, T) => { c++; if (P(b, n - 1)) { A.step(`${[...T, s.slice(b)].join(' | ')}: the rest is a palindrome, ${T.length} cut${T.length === 1 ? '' : 's'}.`, A.arr('parts', [...T, s.slice(b)], { hl: Object.fromEntries([...T, 0].map((_, i) => [i, 'ok'])) }), A.vars({ calls: c })); return 0; } let m = Infinity; for (let e = b; e < n - 1; e++) if (P(b, e)) { A.step(`Cut off ${s.slice(b, e + 1)} and solve ${s.slice(e + 1)}.`, A.arr('parts', [...T, s.slice(b, e + 1), s.slice(e + 1)], { hl: { [T.length]: 'cur' } }), A.vars({ calls: c })); m = Math.min(m, 1 + f(e + 1, [...T, s.slice(b, e + 1)])); } return m; }; const r = f(0, []); A.step(`${r} cut${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two ways', '"aab"', () => run('aab'));
A.scenario('Long end part', '"abacdc"', () => run('abacdc'));
''',
)], },
171: {"variants": [dict(
name="Place values from the right",
idea="Multiply each letter by its power of 26 and add everything.",
approach=r'''
**Like in the decimal system.** The last letter counts 1, the one before 26, then 26² and so on. The power is kept in a separate variable, which must be a `long`, since it is multiplied once more after the last letter.

* Time: **O(n)** — one step per letter.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class ExcelColumnNumber {

    public int titleToNumber(String columnTitle) {
        long number = 0, power = 1;
        for (int i = columnTitle.length() - 1; i >= 0; i--) {
            number += (columnTitle.charAt(i) - 'A' + 1) * power;
            power *= 26;
        }
        return (int) number;
    }
}
''',
trace=r'''
function run(s) {
  let n = 0, p = 1; A.step('Begin with the last letter.', A.chars('columnTitle', s)); for (let i = s.length - 1; i >= 0; i--) { const v = s.charCodeAt(i) - 64; n += v * p; A.step(`${s[i]} = ${v}, place value ${p}: add ${v * p}.`, A.chars('columnTitle', s, { hl: { [i]: 'cur' } }), A.vars({ number: n, 'place value': p })); p *= 26; } A.step(`${n}.`, A.text('Result', n, 'ok'));
}
A.scenario('Two letters', '"AB"', () => run('AB'));
A.scenario('Four letters', '"BEST"', () => run('BEST'));
''',
)], },
260: {"variants": [dict(
name="Set of open numbers",
idea="Put a number into the set at the first time and remove it at the second.",
approach=r'''
**Hash set.** All pairs disappear, so only the two single numbers are left.

* Time: **O(n)** — one set access per number.
* Space: **O(n)** — up to half of the numbers wait for their partner.
''',
tc="n", sc="n",
java=r'''
public class SingleNumberIII {

    public int[] singleNumber(int[] nums) {
        MyHashSet<Integer> open = new MyHashSet<>();
        for (int x : nums) if (!open.add(x)) open.remove(x);
        int[] out = new int[2];
        int i = 0;
        for (int x : open) out[i++] = x;
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const S = new Set(); A.step('Every number waits for its partner.', A.arr('nums', a)); a.forEach((x, i) => { const h = S.has(x); if (h) S.delete(x); else S.add(x); A.step(h ? `${x} again: remove it.` : `${x}: put it into the set.`, A.arr('nums', a, { hl: { [i]: h ? 'bad' : 'cur' } }), A.hashTable('open', S, h ? {} : { hl: x })); }); A.step('Two numbers have no partner.', A.arr('Result', [...S]));
}
A.scenario('Six numbers', '[1,2,1,3,2,5]', () => run([1, 2, 1, 3, 2, 5]));
A.scenario('Negative number', '[7,4,-8,4]', () => run([7, 4, -8, 4]));
''',
)], },
263: {"variants": [dict(
name="Find all prime factors",
idea="Factor the number completely and look for primes above 5.",
approach=r'''
**General factorization.** Try all divisors up to the root of the rest. A divisor above 5 that fits, or a rest above 5, means that the number is not ugly. Only the factors 2, 3 and 5 are interesting, so most of the work is unnecessary.

* Time: **O(√n)** — for a prime number; the chart shows the next larger class.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class UglyNumber {

    public boolean isUgly(int n) {
        if (n <= 0) return false;
        for (int p = 2; (long) p * p <= n; p++) {
            while (n % p == 0) {
                if (p > 5) return false;
                n /= p;
            }
        }
        return n <= 5;
    }
}
''',
trace=r'''
function run(n) {
  const F = []; A.step(`Factor ${n}.`, A.vars({ n })); if (n <= 0) return; let r = n; for (let p = 2; p * p <= r; p++) { if (r % p) { A.step(`${p} does not divide ${r}.`, A.arr('factors', F, { noIdx: true }), A.vars({ rest: r })); continue; } while (r % p === 0 && r > 1) { F.push(p); r /= p; A.step(`${p} is a factor: ${r} is left.`, A.arr('factors', F, { noIdx: true, hl: { [F.length - 1]: p > 5 ? 'bad' : 'ok' } }), A.vars({ rest: r })); if (p > 5) { A.step(`${p} is not allowed.`, A.text('Result', false, 'bad')); return; } } } const o = r <= 5; if (r > 1) F.push(r); A.step(r > 1 ? `The rest ${r} is a prime factor, too.` : 'Nothing is left.', A.arr('factors', F, { noIdx: true })); A.step(o ? 'Only 2, 3 and 5 occur.' : `${r} is not allowed.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Ugly', 'n = 60', () => run(60));
A.scenario('Not ugly', 'n = 154', () => run(154));
''',
)], },
278: {"after": [dict(
name="Jumps by powers of two",
idea="Collect the largest number of good versions bit by bit.",
approach=r'''
**Binary lifting.** Begin at 0, which counts as good. Try jumps of 2³⁰, 2²⁹, … 1 and keep a jump if the version there exists and is good. Afterwards, the position is the last good version, and the next one is the first bad one.

* Time: **O(log n)** — at most 31 questions, independent of `n`.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class FirstBadVersion {

    private final java.util.function.IntPredicate isBadVersion;

    public FirstBadVersion(java.util.function.IntPredicate isBadVersion) {
        this.isBadVersion = isBadVersion;
    }

    public int firstBadVersion(int n) {
        int good = 0;
        for (int jump = 1 << 30; jump > 0; jump /= 2)
            if (jump <= n - good && !isBadVersion.test(good + jump)) good += jump;
        return good + 1;
    }
}
''',
trace=r'''
function run(n, b) {
  const V = [...Array(n + 1).keys()]; let g = 0, q = 0; A.step('Version 0 counts as good.', A.arr('versions', V, { noIdx: true, hl: { 0: 'ok' } })); let j = 1; while (j * 2 <= n) j *= 2; A.step(`Jumps above ${j} would leave the range.`, A.arr('versions', V, { noIdx: true, hl: { 0: 'ok' } }), A.vars({ jump: j })); for (; j > 0; j >>= 1) { const x = g + j; if (x > n) { A.step(`Jump ${j}: version ${x} does not exist.`, A.arr('versions', V, { noIdx: true, hl: { [g]: 'ok' } }), A.vars({ jump: j, questions: q })); continue; } q++; const o = x < b; A.step(`Jump ${j} to version ${x}: ${o ? 'good, stay there' : 'bad, go back'}.`, A.arr('versions', V, { noIdx: true, hl: { [g]: 'sel', [x]: o ? 'ok' : 'bad' } }), A.vars({ jump: j, questions: q })); if (o) g = x; } A.step(`The last good version is ${g}, so ${g + 1} is the first bad one.`, A.text('Result', g + 1, 'ok'));
}
A.scenario('Five versions', 'version 4 is bad', () => run(5, 4));
A.scenario('Sixteen versions', 'version 11 is bad', () => run(16, 11));
''',
)], },
292: {"variants": [dict(
name="Winning positions step by step",
idea="A position wins if one of the three moves leads to a losing position.",
approach=r'''
**Game theory by DP.** With 0 stones left, the player to move has lost. The two positions before that do not exist; they count as won, so that nobody wants to leave them. Compute all positions from small to large. Only the last three positions matter, so three variables are enough. The results show a pattern: every fourth position loses, which leads to the direct formula.

* Time: **O(n)** — one step per position.
* Space: **O(1)** — the last three positions.
''',
tc="n", sc="1",
java=r'''
public class NimGame {

    public boolean canWinNim(int n) {
        boolean one = false, two = true, three = true;
        while (n-- > 0) {
            boolean wins = !one || !two || !three;
            three = two;
            two = one;
            one = wins;
        }
        return one;
    }
}
''',
trace=r'''
function run(n) {
  const W = ['lose']; A.step('No stone is left: the player to move has lost.', A.arr('position', W)); for (let s = 1; s <= n; s++) { const M = [1, 2, 3].filter(t => t <= s), g = M.find(t => W[s - t] === 'lose'); W.push(g ? 'win' : 'lose'); A.step(g ? `${s} stone${s > 1 ? 's' : ''}: take ${g} and leave ${s - g}, a losing position.` : `${s} stones: every move leads to a winning position for the opponent.`, A.arr('position', W, { hl: { ...Object.fromEntries(M.map(t => [s - t, W[s - t] === 'lose' ? 'ok' : 'sel'])), [s]: g ? 'cur' : 'bad' } })); } const o = W[n] === 'win'; A.step(o ? 'The first player wins.' : 'The first player loses.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Losing start', 'n = 8', () => run(8));
A.scenario('Winning start', 'n = 7', () => run(7));
''',
)], },
303: {"variants": [dict(
name="Add for each question",
idea="Go through the range each time.",
approach=r'''
**No preparation.** This is good for few questions or if the numbers change often.

* Time: **O(n)** — for `sumRange`; the constructor takes O(1).
* Space: **O(1)** — only a reference to the array.
''',
tc="n", sc="1",
java=r'''
public class NumArray {

    private final int[] nums;

    public NumArray(int[] nums) {
        this.nums = nums;
    }

    public int sumRange(int left, int right) {
        int sum = 0;
        for (int i = left; i <= right; i++) sum += nums[i];
        return sum;
    }
}
''',
trace=r'''
function run(a, Q) {
  A.step('Keep the numbers as they are.', A.arr('nums', a)); for (const [l, r] of Q) { let s = 0; for (let i = l; i <= r; i++) { s += a[i]; A.step(`sumRange(${l}, ${r}): add ${a[i]}.`, A.arr('nums', a, { range: [l, r], hl: { [i]: 'cur' } }), A.vars({ sum: s })); } A.step(`sumRange(${l}, ${r}) = ${s}.`, A.arr('nums', a, { range: [l, r] }), A.text('Returned', s, 'ok')); }
}
A.scenario('Two overlapping questions', 'ranges 0–2 and 2–5', () => run([-2, 0, 3, -5, 2, -1], [[0, 2], [2, 5]]));
''',
)], },
342: {"variants": [dict(
name="Divide by four",
idea="Divide as long as possible and look at the rest.",
approach=r'''
**Direct test.** A power of four consists only of factors 4, so 1 must be left at the end. Zero and negative numbers are excluded first.

* Time: **O(log n)** — at most 15 divisions.
* Space: **O(1)**
''',
tc="logn", sc="1",
java=r'''
public class PowerOfFour {

    public boolean isPowerOfFour(int n) {
        if (n <= 0) return false;
        while (n % 4 == 0) n /= 4;
        return n == 1;
    }
}
''',
trace=r'''
function run(n) {
  A.step(`Is ${n} a power of four?`, A.vars({ n })); while (n % 4 === 0) { A.step(`${n} / 4 = ${n / 4}.`, A.vars({ n: n / 4 })); n /= 4; } A.step(`${n} is not divisible by 4.`, A.vars({ n })); A.step(n === 1 ? 'Only 1 is left: a power of four.' : `${n} is left: no power of four.`, A.text('Result', n === 1, n === 1 ? 'ok' : 'bad'));
}
A.scenario('Power of four', 'n = 64', () => run(64));
A.scenario('Only a power of two', 'n = 32', () => run(32));
''',
)], },
445: {"after": [dict(
name="Reverse the lists",
idea="Turn both lists around, add from the lowest digit, and build the result backwards.",
approach=r'''
**No extra memory.** After reversing, the lowest digits are in front, as in "Add Two Numbers". Each new digit is put in front of the result, so the result already has the right order. The input lists are changed.

* Time: **O(m + n)** — reversing and adding.
* Space: **O(1)** — besides the result.
''',
tc="n", sc="1",
java=r'''
public class AddTwoNumbersII {

    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode a = reverse(l1), b = reverse(l2), result = null;
        int carry = 0;
        while (a != null || b != null || carry > 0) {
            if (a != null) {
                carry += a.val;
                a = a.next;
            }
            if (b != null) {
                carry += b.val;
                b = b.next;
            }
            result = new ListNode(carry % 10, result);
            carry /= 10;
        }
        return result;
    }

    private ListNode reverse(ListNode node) {
        ListNode before = null;
        while (node != null) {
            ListNode next = node.next;
            node.next = before;
            before = node;
            node = next;
        }
        return before;
    }
}
''',
trace=r'''
function run(x, y) {
  A.step('The highest digits are in front.', A.list('l1', x), A.list('l2', y)); const a = x.slice().reverse(), b = y.slice().reverse(), R = []; let c = 0; A.step('Reverse both lists.', A.list('l1', a), A.list('l2', b)); for (let i = 0; i < Math.max(a.length, b.length) || c; i++) { const p = a[i] ?? 0, q = b[i] ?? 0, s = p + q + c; R.unshift(s % 10); A.step(`${p} + ${q} + ${c} = ${s}: put ${s % 10} in front, carry ${s > 9 ? 1 : 0}.`, A.list('l1', a, { hl: { [i]: 'cur' } }), A.list('l2', b, { hl: { [i]: 'cur' } }), A.list('result', R, { hl: { 0: 'ok' } })); c = s > 9 ? 1 : 0; } A.step('Done.', A.list('Result', R));
}
A.scenario('Different lengths', '7243 + 564', () => run([7, 2, 4, 3], [5, 6, 4]));
A.scenario('One more digit', '999 + 1', () => run([9, 9, 9], [1]));
''',
)], },
}
