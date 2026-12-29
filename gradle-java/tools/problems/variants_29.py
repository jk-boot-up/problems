"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
783: {"variants": [dict(
name="Sorted list",
idea="Write all values in order and compare the neighbours.",
approach=r'''
**Two steps.** The in-order traversal of a search tree delivers sorted values. In a sorted list, the smallest difference lies between two neighbours.

* Time: **O(n)** — traversal and one pass.
* Space: **O(n)** — the values.
''',
tc="n", sc="n",
java=r'''
public class MinimumDistanceBST {

    public int minDiffInBST(TreeNode root) {
        List<Integer> values = new ArrayList<>();
        collect(root, values);
        int best = Integer.MAX_VALUE;
        for (int i = 1; i < values.size(); i++) best = Math.min(best, values.get(i) - values.get(i - 1));
        return best;
    }

    private void collect(TreeNode node, List<Integer> values) {
        if (node == null) return;
        collect(node.left, values);
        values.add(node.val);
        collect(node.right, values);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = []; const f = x => { if (!x) return; f(x.left); L.push(x.val); A.step(`Write ${x.val}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), A.arr('values', L, { hl: { [L.length - 1]: 'ok' } })); f(x.right); }; A.step('Visit the nodes in order.', A.tree('tree', R)); f(R); let b = Infinity; for (let i = 1; i < L.length; i++) { const d = L[i] - L[i - 1], n = d < b; b = Math.min(b, d); A.step(`${L[i]} - ${L[i - 1]} = ${d}${n ? ', a new minimum' : ''}.`, A.arr('values', L, { hl: { [i - 1]: n ? 'ok' : 'cur', [i]: n ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five nodes', '[4,2,6,1,3]', () => run([4, 2, 6, 1, 3]));
A.scenario('Wide gaps', '[20,8,35,null,13]', () => run([20, 8, 35, null, 13]));
''',
)], },
1299: {"variants": [dict(
name="Search the maximum each time",
idea="Go through all numbers on the right for every place.",
approach=r'''
**Brute force.** The old value of a place is not needed by the places behind it, so the array can be changed from left to right.

* Time: **O(n²)** — a search for each place.
* Space: **O(1)** — in place.
''',
tc="n2", sc="1",
java=r'''
public class ReplaceWithGreatestOnRight {

    public int[] replaceElements(int[] arr) {
        for (int i = 0; i < arr.length; i++) {
            int best = -1;
            for (int j = i + 1; j < arr.length; j++) best = Math.max(best, arr[j]);
            arr[i] = best;
        }
        return arr;
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); A.step('Search the largest number behind each place.', A.arr('arr', a)); for (let i = 0; i < a.length; i++) { const r = a.slice(i + 1), m = Math.max(-1, ...r), j = r.length ? i + 1 + r.indexOf(m) : -1, o = a[i]; a[i] = m; A.step(j < 0 ? `Nothing stands behind ${o}: -1.` : `${o} becomes ${m}.`, A.arr('arr', a, { ...(j < 0 ? {} : { range: [i + 1, a.length - 1] }), hl: { [i]: 'ok', ...(j < 0 ? {} : { [j]: 'cur' }) } })); } A.step('Done.', A.arr('Result', a));
}
A.scenario('Six numbers', '[17,18,5,4,6,1]', () => run([17, 18, 5, 4, 6, 1]));
A.scenario('One number', '[400]', () => run([400]));
''',
)], },
216: {"variants": [dict(
name="Test all bit patterns",
idea="The digits 1 to 9 have only 512 subsets.",
approach=r'''
**Brute force.** The highest of nine bits stands for 1. Counting down then delivers the combinations in the usual order. Keep a pattern if it has `k` ones and its digits have the sum `n`.

* Time: **O(2⁹ · 9)** — a fixed number of steps for nine digits.
* Space: **O(1)** — at most nine digits, besides the result.
''',
tc="exp", sc="1",
java=r'''
public class CombinationSumIII {

    public List<List<Integer>> combinationSum3(int k, int n) {
        List<List<Integer>> out = new ArrayList<>();
        for (int mask = 511; mask > 0; mask--) {
            if (Integer.bitCount(mask) != k) continue;
            List<Integer> digits = new ArrayList<>();
            int sum = 0;
            for (int digit = 1; digit <= 9; digit++) {
                if ((mask >> (9 - digit) & 1) == 0) continue;
                digits.add(digit);
                sum += digit;
            }
            if (sum == n) out.add(digits);
        }
        return out;
    }
}
''',
trace=r'''
function run(k, n) {
  const O = []; let t = 0, s = 0; A.step(`Patterns with ${k} ones, digits with the sum ${n}.`, A.chars('digits', '123456789')); for (let m = 511; m > 0; m--) { const b = m.toString(2).padStart(9, '0'), D = [...b].map((c, i) => (c === '1' ? i + 1 : 0)).filter(Boolean); if (D.length !== k) { s++; continue; } t++; const v = D.reduce((x, y) => x + y, 0), o = v === n; if (o) O.push(D.join(' ')); if (o || t <= 4 || t % 9 === 0) A.step(`${D.join(' + ')} = ${v}${o ? ', a hit' : ''}.`, A.chars('pattern', b, { hl: Object.fromEntries(D.map(d => [d - 1, o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true }), A.vars({ 'patterns with the right size': t })); } A.step(`${O.length} combination${O.length === 1 ? '' : 's'} among ${t} patterns with ${k} digits.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three hits', 'k = 3, n = 9', () => run(3, 9));
A.scenario('One hit', 'k = 2, n = 17', () => run(2, 17));
''',
)], },
461: {"variants": [dict(
name="Compare the last bits",
idea="Compare one place after the other from the right.",
approach=r'''
**Bit by bit.** Divide both numbers by 2 until both are 0. The last bits differ if the remainders differ.

* Time: **O(1)** — at most 31 steps.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class HammingDistance {

    public int hammingDistance(int x, int y) {
        int distance = 0;
        for (; x > 0 || y > 0; x /= 2, y /= 2) if (x % 2 != y % 2) distance++;
        return distance;
    }
}
''',
trace=r'''
function run(x, y) {
  const w = Math.max(x, y).toString(2).length, B = v => v.toString(2).padStart(w, '0'), H = {}; let d = 0; A.step('Both numbers in binary.', A.chars(`x = ${x}`, B(x)), A.chars(`y = ${y}`, B(y))); for (let i = w - 1; i >= 0; i--) { const e = B(x)[i] === B(y)[i]; if (!e) d++; H[i] = e ? 'sel' : 'bad'; A.step(e ? `Both bits are ${B(x)[i]}.` : `${B(x)[i]} and ${B(y)[i]} are different.`, A.chars(`x = ${x}`, B(x), { hl: { ...H } }), A.chars(`y = ${y}`, B(y), { hl: { ...H } }), A.vars({ distance: d })); } A.step(`${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Three places', 'x = 1, y = 4', () => run(1, 4));
A.scenario('Seven places', 'x = 93, y = 73', () => run(93, 73));
''',
)], },
538: {"variants": [dict(
name="Collect the nodes in order",
idea="Put all nodes into a sorted list and add from the end.",
approach=r'''
**Two steps.** After the in-order traversal, all larger values stand behind a node in the list. Going backwards, each node gets its own value plus the new value of its successor.

* Time: **O(n)** — traversal and one pass.
* Space: **O(n)** — references to all nodes.
''',
tc="n", sc="n",
java=r'''
public class BSTToGreaterTree {

    public TreeNode convertBST(TreeNode root) {
        List<TreeNode> nodes = new ArrayList<>();
        collect(root, nodes);
        for (int i = nodes.size() - 2; i >= 0; i--) nodes.get(i).val += nodes.get(i + 1).val;
        return root;
    }

    private void collect(TreeNode node, List<TreeNode> nodes) {
        if (node == null) return;
        collect(node.left, nodes);
        nodes.add(node);
        collect(node.right, nodes);
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = []; const f = x => { if (!x) return; f(x.left); L.push(x); f(x.right); }; f(R); const W = () => L.map(x => x.val); A.step('The tree.', A.tree('tree', R)); A.step('All nodes in increasing order.', A.tree('tree', R), A.arr('nodes', W())); for (let i = L.length - 2; i >= 0; i--) { const o = L[i].val; L[i].val += L[i + 1].val; A.step(`${o} + ${L[i + 1].val} = ${L[i].val}.`, A.tree('tree', R, { hl: { [L[i].id]: 'ok', [L[i + 1].id]: 'sel' } }), A.arr('nodes', W(), { hl: { [i]: 'ok', [i + 1]: 'sel' } })); } A.step('Done.', A.tree('Result', R));
}
A.scenario('Nine nodes', 'values 0 to 8', () => run([4, 1, 6, 0, 2, 5, 7, null, null, null, 3, null, null, null, 8]));
''',
)], },
950: {"after": [dict(
name="Run the process backwards",
idea="Begin with the largest card and undo each step.",
approach=r'''
**Reverse simulation.** The last revealed card is the largest. Before each earlier step, the last card of the deck was on top and was moved to the end, so take it back to the front. Then put the next smaller card on top.

* Time: **O(n log n)** — sorting; the rest is linear.
* Space: **O(n)** — the deck.
''',
tc="nlogn", sc="n",
java=r'''
public class RevealCardsIncreasing {

    public int[] deckRevealedIncreasing(int[] deck) {
        Arrays.sort(deck);
        Deque<Integer> cards = new ArrayDeque<>();
        for (int i = deck.length - 1; i >= 0; i--) {
            if (!cards.isEmpty()) cards.addFirst(cards.removeLast());
            cards.addFirst(deck[i]);
        }
        int[] out = new int[deck.length];
        for (int i = 0; i < out.length; i++) out[i] = cards.removeFirst();
        return out;
    }
}
''',
trace=r'''
function run(D) {
  const S = D.slice().sort((a, b) => a - b), Q = []; A.step('Sort the cards and begin with the largest.', A.arr('sorted', S)); for (let i = S.length - 1; i >= 0; i--) { const m = Q.length ? Q.pop() : null; if (m !== null) Q.unshift(m); Q.unshift(S[i]); A.step(m === null ? `${S[i]} is the first card of the deck.` : `Move ${m} from the end to the front and put ${S[i]} on top.`, A.arr('sorted', S, { hl: { [i]: 'cur' } }), A.arr('deck', Q, { hl: { 0: 'ok', ...(m === null ? {} : { 1: 'sel' }) } })); } A.step('Done.', A.arr('Result', Q));
}
A.scenario('Seven cards', '[17,13,11,2,3,5,7]', () => run([17, 13, 11, 2, 3, 5, 7]));
A.scenario('Two cards', '[1000,1]', () => run([1000, 1]));
''',
)], },
1376: {"after": [dict(
name="Climb up to the head",
idea="Add the times on the way up and store them, so that no way is walked again.",
approach=r'''
**Reuse the input arrays.** For each employee, the first walk adds the times of all managers above. The second walk stores for every person on the way when their own team is informed, and removes the link to the manager. Later walks end there. The answer is the latest time of all.

* Time: **O(n)** — each link is walked at most twice.
* Space: **O(1)** — the input arrays are overwritten.
''',
tc="n", sc="1",
java=r'''
public class TimeToInform {

    public int numOfMinutes(int n, int headID, int[] manager, int[] informTime) {
        int latest = 0;
        for (int i = 0; i < n; i++) {
            int time = 0;
            for (int p = i; manager[p] >= 0; p = manager[p]) time += informTime[manager[p]];
            latest = Math.max(latest, time);
            for (int p = i; manager[p] >= 0; ) {
                int above = manager[p], timeAbove = time - informTime[above];
                informTime[p] += time;
                manager[p] = -1;
                time = timeAbove;
                p = above;
            }
        }
        return latest;
    }
}
''',
trace=r'''
function run(M, T) {
  M = M.slice(); T = T.slice(); let b = 0; const V = h => [A.arr('manager', M, { hl: h }), A.arr('time', T, { hl: h })]; A.step('time[i]: minutes that i needs to inform the own team.', V({})); for (let i = 0; i < M.length; i++) { let t = 0; const P = [i]; for (let p = i; M[p] >= 0; p = M[p]) { t += T[M[p]]; P.push(M[p]); } b = Math.max(b, t); A.step(P.length > 1 ? `Employee ${i}: the way ${P.join('→')} takes ${t} minute${t === 1 ? '' : 's'}.` : `${i} is the head or already finished.`, V(Object.fromEntries(P.map((p, k) => [p, k ? 'sel' : 'cur']))), A.vars({ latest: b })); if (P.length < 2) continue; for (let p = i; M[p] >= 0; ) { const a = M[p], u = t - T[a]; T[p] += t; M[p] = -1; t = u; p = a; } A.step('Store the times on this way and remove the links.', V(Object.fromEntries(P.slice(0, -1).map(p => [p, 'ok']))), A.vars({ latest: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Chain', 'head 3', () => run([1, 2, 3, -1], [0, 1, 2, 3]));
A.scenario('Two levels', 'head 0', () => run([-1, 0, 0, 1, 1, 2], [3, 2, 4, 0, 0, 0]));
''',
)], },
1424: {"after": [dict(
name="Breadth-first search",
idea="Walk from the first cell down and to the right.",
approach=r'''
**Without buckets.** From a cell in the first column, the cell below is added first; from every cell, its right neighbour follows. So the queue delivers the diagonals one after the other, each from bottom left to top right. No cell is added twice.

* Time: **O(N)** — for `N` numbers in total.
* Space: **O(d)** — the queue holds about one diagonal; up to `N`.
''',
tc="n", sc="n",
java=r'''
public class DiagonalTraverseII {

    public int[] findDiagonalOrder(List<List<Integer>> nums) {
        List<Integer> out = new ArrayList<>();
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0});
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            int r = cell[0], c = cell[1];
            out.add(nums.get(r).get(c));
            if (c == 0 && r + 1 < nums.size()) queue.add(new int[]{r + 1, 0});
            if (c + 1 < nums.get(r).size()) queue.add(new int[]{r, c + 1});
        }
        return out.stream().mapToInt(x -> x).toArray();
    }
}
''',
trace=r'''
function run(M) {
  const w = Math.max(...M.map(r => r.length)), G = M.map(r => [...r, ...Array(w - r.length).fill('')]), Q = [[0, 0]], O = [], D = {}; A.step('Begin at the top left.', A.grid('nums', G, { hl: { '0,0': 'cur' } })); while (Q.length) { const [r, c] = Q.shift(), N = []; O.push(M[r][c]); if (!c && r + 1 < M.length) N.push([r + 1, 0]); if (c + 1 < M[r].length) N.push([r, c + 1]); Q.push(...N); A.step(`Write ${M[r][c]}${N.length ? `, add ${N.map(([x, y]) => M[x][y]).join(' and ')}` : ''}.`, A.grid('nums', G, { hl: { ...D, ...Object.fromEntries(Q.map(p => [p.join(','), 'sel'])), [`${r},${c}`]: 'cur' } }), A.arr('queue', Q.map(([x, y]) => M[x][y]), { noIdx: true }), A.arr('output', O, { noIdx: true })); D[`${r},${c}`] = 'ok'; } A.step('Done.', A.arr('Result', O));
}
A.scenario('Square', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Different lengths', 'three rows', () => run([[1, 2, 3, 4], [5], [6, 7, 8]]));
''',
)], },
1544: {"variants": [dict(
name="Remove one pair after the other",
idea="Search a bad pair, delete it and begin again.",
approach=r'''
**Direct translation.** The two letters of a bad pair differ by exactly 32 in the character table. After a deletion, a new pair can arise, so the search begins at the front again.

* Time: **O(n²)** — up to `n / 2` deletions, each after a search.
* Space: **O(n)** — the changeable text.
''',
tc="n2", sc="n",
java=r'''
public class MakeStringGreat {

    public String makeGood(String s) {
        StringBuilder text = new StringBuilder(s);
        int i = 1;
        while (i < text.length()) {
            if (Math.abs(text.charAt(i) - text.charAt(i - 1)) == 32) {
                text.delete(i - 1, i + 1);
                i = 1;
            } else {
                i++;
            }
        }
        return text.toString();
    }
}
''',
trace=r'''
function run(s) {
  A.step('Search the same letter in both sizes side by side.', A.chars('text', s)); for (;;) { const i = [...s].findIndex((c, k) => k && Math.abs(c.charCodeAt(0) - s.charCodeAt(k - 1)) === 32); if (i < 0) break; A.step(`${s[i - 1]} and ${s[i]} are a bad pair.`, A.chars('text', s, { hl: { [i - 1]: 'bad', [i]: 'bad' } })); s = s.slice(0, i - 1) + s.slice(i + 1); A.step('Delete them and begin again.', A.chars('text', s || ' ')); } A.step('No bad pair is left.', A.text('Result', `"${s}"`, 'ok'));
}
A.scenario('New pairs arise', '"abBAcC"', () => run('abBAcC'));
A.scenario('One pair', '"leEeetcode"', () => run('leEeetcode'));
''',
)], },
1110: {"after": [dict(
name="Level by level",
idea="Cut the links to deleted children and collect the new roots.",
approach=r'''
**Breadth-first search.** Each node decides about its children. A child to be deleted loses its link. A child that stays becomes a root if its parent is deleted. Every child enters the queue, also a deleted one, because its own children must be checked.

* Time: **O(n + d)** — `n` nodes and `d` values to delete.
* Space: **O(n + d)** — queue and set.
''',
tc="n", sc="n",
java=r'''
public class DeleteNodesForest {

    public List<TreeNode> delNodes(TreeNode root, int[] toDelete) {
        MyHashSet<Integer> deleted = new MyHashSet<>();
        for (int x : toDelete) deleted.add(x);
        List<TreeNode> roots = new ArrayList<>();
        if (!deleted.contains(root.val)) roots.add(root);
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            for (TreeNode child : new TreeNode[]{node.left, node.right}) {
                if (child == null) continue;
                queue.add(child);
                if (deleted.contains(child.val)) {
                    if (child == node.left) node.left = null;
                    else node.right = null;
                } else if (deleted.contains(node.val)) {
                    roots.add(child);
                }
            }
        }
        return roots;
    }
}
''',
trace=r'''
function run(V, D) {
  const R = A.mkTree(V), F = new Set(D), O = F.has(R.val) ? [] : [R], Q = [R]; const B = {}, P = []; const W = h => [A.tree('tree', R, { hl: { ...B, ...h } }), A.arr('queue', Q.map(x => x.val), { noIdx: true }), A.arr('roots', O.map(x => x.val), { noIdx: true })]; const all = x => { if (!x) return; if (F.has(x.val)) B[x.id] = 'bad'; all(x.left); all(x.right); }; all(R); A.step(`Delete ${D.join(' and ')}.`, W({})); while (Q.length) { const x = Q.shift(), T = []; for (const k of ['left', 'right']) { const c = x[k]; if (!c) continue; Q.push(c); if (F.has(c.val)) { P.push([x, k]); T.push(`cut the link to ${c.val}`); } else if (F.has(x.val)) { O.push(c); T.push(`${c.val} becomes a root`); } } A.step(`${x.val}: ${T.join(', ') || 'nothing to do'}.`, W({ [x.id]: 'cur' })); } P.forEach(([x, k]) => (x[k] = null)); A.step(`${O.length} tree${O.length === 1 ? '' : 's'}.`, O.map(x => A.tree(`root ${x.val}`, x)));
}
A.scenario('Delete two nodes', '[1,2,3,4,5,6,7], delete 3 and 5', () => run([1, 2, 3, 4, 5, 6, 7], [3, 5]));
A.scenario('Delete the root', '[1,2,3], delete 1', () => run([1, 2, 3], [1]));
''',
)], },
1155: {"variants": [dict(
name="Recursion with memory",
idea="Choose the first die and solve the rest with one die less.",
approach=r'''
**Top-down.** The number of ways depends only on the number of dice and the missing sum. Without the memory, there would be `kⁿ` ways to follow. A value of `null` means "not computed yet", because 0 is a possible result.

* Time: **O(n · target · k)** — `k` faces for each pair of dice and sum.
* Space: **O(n · target)** — the memory.
''',
tc="n3", sc="n2",
java=r'''
public class DiceRollsTargetSum {

    public int numRollsToTarget(int n, int k, int target) {
        return count(n, k, target, new Integer[n + 1][target + 1]);
    }

    private int count(int dice, int k, int rest, Integer[][] memo) {
        if (rest < 0) return 0;
        if (dice == 0) return rest == 0 ? 1 : 0;
        if (memo[dice][rest] != null) return memo[dice][rest];
        int ways = 0;
        for (int face = 1; face <= k; face++) ways = (ways + count(dice - 1, k, rest - face, memo)) % 1_000_000_007;
        return memo[dice][rest] = ways;
    }
}
''',
trace=r'''
function run(n, k, t) {
  const M = Array.from({ length: n + 1 }, () => Array(t + 1).fill('')); const V = (d, r) => A.grid('ways, row: dice, column: missing sum', M, { hl: { [`${d},${r}`]: 'cur' } }); A.step(`${n} dice with ${k} faces, sum ${t}.`, V(n, t)); let u = 0; const f = (d, r) => { if (r < 0) return 0; if (!d) return r ? 0 : 1; if (M[d][r] !== '') { u++; A.step(`${d} ${d > 1 ? 'dice' : 'die'}, sum ${r}: ${M[d][r]} is already stored.`, V(d, r), A.vars({ reused: u })); return M[d][r]; } let w = 0; for (let x = 1; x <= k; x++) w += f(d - 1, r - x); M[d][r] = w; A.step(`${d} ${d > 1 ? 'dice' : 'die'}, sum ${r}: ${w} way${w === 1 ? '' : 's'}.`, V(d, r), A.vars({ reused: u })); return w; }, r = f(n, t); A.step(`${r}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two dice', 'n = 2, k = 6, target 7', () => run(2, 6, 7));
A.scenario('Three small dice', 'n = 3, k = 3, target 6', () => run(3, 3, 6));
''',
)], },
530: {"variants": [dict(
name="Compare all pairs",
idea="Collect the values and test every difference.",
approach=r'''
**Brute force.** This works for any tree, since the order of a search tree is not used.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the values.
''',
tc="n2", sc="n",
java=r'''
public class MinimumDifferenceBST {

    public int getMinimumDifference(TreeNode root) {
        List<Integer> values = TreeNode.toList(root);
        values.removeIf(Objects::isNull);
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < values.size(); i++)
            for (int j = i + 1; j < values.size(); j++) best = Math.min(best, Math.abs(values.get(i) - values.get(j)));
        return best;
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V), L = V.filter(x => x !== null); let b = Infinity; A.step('Collect the values.', A.tree('tree', R), A.arr('values', L)); for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const d = Math.abs(L[i] - L[j]), n = d < b; b = Math.min(b, d); A.step(`${L[i]} and ${L[j]}: difference ${d}${n ? ', a new minimum' : ''}.`, A.arr('values', L, { hl: { [i]: n ? 'ok' : 'cur', [j]: n ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five nodes', '[4,2,6,1,3]', () => run([4, 2, 6, 1, 3]));
A.scenario('Wide gaps', '[1,0,48,null,null,12,49]', () => run([1, 0, 48, null, null, 12, 49]));
''',
)], },
2390: {"after": [dict(
name="Read from the end",
idea="Count the stars and skip as many letters.",
approach=r'''
**Backwards.** Seen from the right, a star comes before the letter it removes. So each letter knows immediately whether it stays, and no written letter has to be deleted.

* Time: **O(n)** — one pass; reversing takes the same.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class RemovingStars {

    public String removeStars(String s) {
        StringBuilder out = new StringBuilder();
        int stars = 0;
        for (int i = s.length() - 1; i >= 0; i--) {
            if (s.charAt(i) == '*') stars++;
            else if (stars > 0) stars--;
            else out.append(s.charAt(i));
        }
        return out.reverse().toString();
    }
}
''',
trace=r'''
function run(s) {
  let k = 0, o = ''; const H = {}; A.step('Begin at the end.', A.chars('s', s)); for (let i = s.length - 1; i >= 0; i--) { let m; if (s[i] === '*') { k++; H[i] = 'alt'; m = 'A star: one more letter must go'; } else if (k) { k--; H[i] = 'bad'; m = `${s[i]} is removed by a star`; } else { o = s[i] + o; H[i] = 'ok'; m = `${s[i]} stays`; } A.step(`${m}.`, A.chars('s', s, { hl: { ...H } }), A.chars('kept', o || ' '), A.vars({ stars: k })); } A.step(`"${o}".`, A.text('Result', `"${o}"`, 'ok'));
}
A.scenario('Stars inside', '"leet**cod*e"', () => run('leet**cod*e'));
A.scenario('Everything goes', '"erase*****"', () => run('erase*****'));
''',
)], },
2462: {"variants": [dict(
name="Search the candidates each time",
idea="Go through both ends of the list for every hire.",
approach=r'''
**Direct simulation.** Read the first and the last `candidates` workers and take the cheapest one. Comparing with "less than" from left to right chooses the smaller index for equal costs. The list closes the gap by itself.

* Time: **O(k · n)** — each round reads the candidates and moves the list.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class TotalCostToHire {

    public long totalCost(int[] costs, int k, int candidates) {
        List<Integer> workers = new ArrayList<>();
        for (int cost : costs) workers.add(cost);
        long total = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < workers.size(); i++) {
                boolean candidate = i < candidates || i >= workers.size() - candidates;
                if (candidate && workers.get(i) < workers.get(best)) best = i;
            }
            total += workers.remove(best);
        }
        return total;
    }
}
''',
trace=r'''
function run(W, k, c) {
  W = W.slice(); let t = 0; const n = k; A.step(`Hire ${k} workers from the first and the last ${c}.`, A.arr('costs', W)); for (let r = 1; r <= n; r++) { let b = 0; const H = {}; W.forEach((x, i) => { if (i < c || i >= W.length - c) { H[i] = 'sel'; if (x < W[b]) b = i; } }); t += W[b]; A.step(`Round ${r}: the cheapest candidate costs ${W[b]}.`, A.arr('costs', W, { hl: { ...H, [b]: 'ok' } }), A.vars({ total: t })); W.splice(b, 1); A.step(`${W.length} worker${W.length === 1 ? ' is' : 's are'} left.`, A.arr('costs', W), A.vars({ total: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Nine workers', 'k = 3, candidates = 4', () => run([17, 12, 10, 2, 7, 2, 11, 20, 8], 3, 4));
A.scenario('Few workers', '[1,2,4,1], k = 3, candidates = 3', () => run([1, 2, 4, 1], 3, 3));
''',
)], },
1318: {"after": [dict(
name="Handle all bits at once",
idea="Find the wrong bits by one formula and count them.",
approach=r'''
**Bit patterns.** `(a | b) ^ c` marks each wrong place, which needs at least one change. A second change is needed where `c` has a 0 but both `a` and `b` have a 1.

* Time: **O(1)** — a few processor instructions.
* Space: **O(1)**
''',
tc="1", sc="1",
java=r'''
public class MinimumFlips {

    public int minFlips(int a, int b, int c) {
        return Integer.bitCount((a | b) ^ c) + Integer.bitCount(a & b & ~c);
    }
}
''',
trace=r'''
function run(a, b, c) {
  const w = Math.max(a, b, c).toString(2).length, B = v => v.toString(2).padStart(w, '0'), H = (v, k) => ({ hl: Object.fromEntries([...B(v)].map((x, i) => [i, x]).filter(p => p[1] === '1').map(p => [p[0], k])) }), n = v => B(v).replace(/0/g, '').length; A.step('The three numbers.', A.chars('a', B(a)), A.chars('b', B(b)), A.chars('c', B(c))); const o = a | b, x = o ^ c, y = a & b & ~c; A.step('Combine a and b.', A.chars('a | b', B(o)), A.chars('c', B(c))); A.step(`${n(x)} place${n(x) === 1 ? ' is' : 's are'} wrong.`, A.chars('a | b', B(o)), A.chars('c', B(c)), A.chars('wrong', B(x), H(x, 'bad'))); A.step(`${n(y)} of them need${n(y) === 1 ? 's' : ''} a second change, because both bits are 1.`, A.chars('a', B(a)), A.chars('b', B(b)), A.chars('twice', B(y), H(y, 'alt'))); A.step(`${n(x)} + ${n(y)} = ${n(x) + n(y)}.`, A.text('Result', n(x) + n(y), 'ok'));
}
A.scenario('Two bits to clear', 'a = 2, b = 6, c = 5', () => run(2, 6, 5));
A.scenario('One bit to set', 'a = 4, b = 2, c = 7', () => run(4, 2, 7));
''',
)], },
709: {"variants": [dict(
name="Search in the alphabet",
idea="Look up each letter in the large alphabet and take its partner.",
approach=r'''
**Two alphabets.** This does not need to know how letters are stored. Characters that do not occur among the capital letters stay as they are.

* Time: **O(n)** — at most 26 comparisons per letter.
* Space: **O(n)** — the result.
''',
tc="n", sc="n",
java=r'''
public class ToLowerCase {

    public String toLowerCase(String s) {
        String large = "ABCDEFGHIJKLMNOPQRSTUVWXYZ", small = "abcdefghijklmnopqrstuvwxyz";
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) {
            int i = large.indexOf(c);
            out.append(i < 0 ? c : small.charAt(i));
        }
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  const L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; let o = ''; A.step('Look up each character.', A.chars('s', s), A.chars('capital letters', L)); [...s].forEach((c, i) => { const k = L.indexOf(c); o += k < 0 ? c : L[k].toLowerCase(); A.step(k < 0 ? `${c} is no capital letter: keep it.` : `${c} is at ${k}: write ${o.at(-1)}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('capital letters', L, { hl: k < 0 ? {} : { [k]: 'ok' } }), A.chars('out', o, { hl: { [i]: 'ok' } })); }); A.step(`"${o}".`, A.text('Result', `"${o}"`, 'ok'));
}
A.scenario('Mixed letters', '"HeLLo"', () => run('HeLLo'));
A.scenario('Other characters', '"A1-Z"', () => run('A1-Z'));
''',
)], },
1260: {"variants": [dict(
name="Shift step by step",
idea="Move all numbers by one place and repeat this k times.",
approach=r'''
**Direct simulation.** Carry one number along: put it into the next cell and take the old number from there. The number of the last cell begins the next round at the first cell.

* Time: **O(k · m · n)** — one pass per shift.
* Space: **O(1)** — in place, besides the result.
''',
tc="n3", sc="1",
java=r'''
public class Shift2DGrid {

    public List<List<Integer>> shiftGrid(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        while (k-- > 0) {
            int carried = grid[m - 1][n - 1];
            for (int[] row : grid) {
                for (int c = 0; c < n; c++) {
                    int old = row[c];
                    row[c] = carried;
                    carried = old;
                }
            }
        }
        List<List<Integer>> out = new ArrayList<>();
        for (int[] row : grid) out.add(Arrays.stream(row).boxed().toList());
        return out;
    }
}
''',
trace=r'''
function run(G, k) {
  G = G.map(r => r.slice()); const m = G.length, n = G[0].length; A.step(`Shift ${k} time${k > 1 ? 's' : ''}.`, A.grid('grid', G)); for (let s = 1; s <= k; s++) { let x = G[m - 1][n - 1]; A.step(`Shift ${s}: ${x} leaves the last cell and goes to the first one.`, A.grid('grid', G, { hl: { [`${m - 1},${n - 1}`]: 'cur' } })); for (let r = 0; r < m; r++) { for (let c = 0; c < n; c++) [G[r][c], x] = [x, G[r][c]]; A.step(r < m - 1 ? `Row ${r} is shifted, ${x} goes on to the next row.` : `Row ${r} is shifted.`, A.grid('grid', G, { hl: Object.fromEntries(G[r].map((_, c) => [`${r},${c}`, 'ok'])) })); } } A.step('Done.', A.grid('Result', G));
}
A.scenario('Two shifts', '3 × 3 grid, k = 2', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2));
A.scenario('One shift', '2 × 3 grid, k = 1', () => run([[1, 2, 3], [4, 5, 6]], 1));
''',
)], },
284: {"variants": [dict(
name="Copy everything",
idea="Read all elements into a list and remember a position.",
approach=r'''
**Random access.** In a list, `peek` is just a look at the current position. But all elements are read in advance, which is impossible for endless iterators and wasteful if only a few elements are used.

* Time: **O(n)** — for the constructor; O(1) for the other operations.
* Space: **O(n)** — the copy.
''',
tc="n", sc="n",
java=r'''
public class PeekingIterator {

    private final List<Integer> values = new ArrayList<>();
    private int position;

    public PeekingIterator(Iterator<Integer> iterator) {
        while (iterator.hasNext()) values.add(iterator.next());
    }

    public Integer peek() {
        if (!hasNext()) throw new NoSuchElementException();
        return values.get(position);
    }

    public Integer next() {
        Integer value = peek();
        position++;
        return value;
    }

    public boolean hasNext() {
        return position < values.size();
    }
}
''',
trace=r'''
function run(a, O) {
  let p = 0; const V = (h = 'cur') => [A.arr('values', a, { hl: p < a.length ? { [p]: h } : {} }), A.vars({ position: p })]; A.step('Copy all elements.', V()); for (const o of O) { if (o === 'hasNext') { A.step(`hasNext(): ${p < a.length}.`, V(), A.text('Returned', p < a.length, p < a.length ? 'ok' : 'bad')); continue; } const x = a[p]; if (o === 'next') { A.step(`next() reads ${x}.`, V('ok'), A.text('Returned', x, 'ok')); p++; A.step('Move on by one place.', V()); } else A.step(`peek() reads ${x} and does not move.`, V('ok'), A.text('Returned', x, 'ok')); }
}
A.scenario('Three elements', '[1,2,3]', () => run([1, 2, 3], ['next', 'peek', 'next', 'next', 'hasNext']));
''',
)], },
565: {"variants": [dict(
name="Walk from every start",
idea="Follow the numbers from each index until the start is reached again.",
approach=r'''
**Brute force.** The array is a permutation, so every way returns to its start. All indices of the same circle find the same length.

* Time: **O(n²)** — for one large circle.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ArrayNesting {

    public int arrayNesting(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int length = 1;
            for (int i = nums[start]; i != start; i = nums[i]) length++;
            best = Math.max(best, length);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Each number is the next index.', A.arr('nums', a)); a.forEach((_, s) => { const P = [s]; for (let i = a[s]; i !== s; i = a[i]) P.push(i); const n = P.length > b; b = Math.max(b, P.length); A.step(`From ${s}: ${[...P, s].join('→')}, length ${P.length}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(P.map(i => [i, n ? 'ok' : 'sel'])), [s]: 'cur' } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three circles', '[5,4,0,3,1,6,2]', () => run([5, 4, 0, 3, 1, 6, 2]));
A.scenario('Single numbers', '[0,1,2]', () => run([0, 1, 2]));
''',
)], },
1325: {"variants": [dict(
name="Repeat until nothing changes",
idea="Remove all matching leaves of the current tree and begin again.",
approach=r'''
**Direct translation.** A pass looks at a node before its children, so a node that becomes a leaf by a deletion is found in the next pass only. Looking at the children first needs a single pass.

* Time: **O(n · h)** — one pass per level in the worst case; O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.
''',
tc="n2", sc="n",
java=r'''
public class DeleteLeavesWithValue {

    private boolean changed;

    public TreeNode removeLeafNodes(TreeNode root, int target) {
        do {
            changed = false;
            root = pass(root, target);
        } while (changed);
        return root;
    }

    private TreeNode pass(TreeNode node, int target) {
        if (node == null) return null;
        if (node.left == null && node.right == null && node.val == target) {
            changed = true;
            return null;
        }
        node.left = pass(node.left, target);
        node.right = pass(node.right, target);
        return node;
    }
}
''',
trace=r'''
function run(V, t) {
  let R = A.mkTree(V), p = 0; A.step(`Remove the leaves with the value ${t}.`, A.tree('tree', R)); for (;;) { p++; const L = []; const f = x => { if (!x) return; if (!x.left && !x.right && x.val === t) L.push(x); f(x.left); f(x.right); }; f(R); A.step(L.length ? `Pass ${p}: ${L.length} matching ${L.length > 1 ? 'leaves' : 'leaf'}.` : `Pass ${p}: no matching leaf.`, A.tree('tree', R, { hl: Object.fromEntries(L.map(x => [x.id, 'bad'])) })); if (!L.length) break; const c = x => { if (!x || L.includes(x)) return null; x.left = c(x.left); x.right = c(x.right); return x; }; R = c(R); if (!R) { A.step('The whole tree is removed.', A.text('Result', 'null', 'bad')); return; } A.step('Remove them.', A.tree('tree', R)); } A.step('Done.', A.tree('Result', R));
}
A.scenario('New leaves arise', '[1,2,3,2,null,2,4], target 2', () => run([1, 2, 3, 2, null, 2, 4], 2));
A.scenario('Chain', '[1,2,null,2,null,2], target 2', () => run([1, 2, null, 2, null, 2], 2));
''',
)], },
}
