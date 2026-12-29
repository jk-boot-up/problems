"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
122: {"variants": [dict(
name="With and without a share",
idea="Keep the best balance for both situations at the end of each day.",
approach=r'''
**DP with two states.** `cash` is the best balance without a share, `share` the best one with a share. Each day, either nothing happens, or you sell (`share + price`), or you buy (`cash - price`). This pattern also works if fees or waiting days are added.

* Time: **O(n)** — constant work per day.
* Space: **O(1)** — two values.
''',
tc="n", sc="1",
java=r'''
public class BestTimeToBuyAndSellStockII {

    public int maxProfit(int[] prices) {
        int cash = 0, share = -prices[0];
        for (int price : prices) {
            cash = Math.max(cash, share + price);
            share = Math.max(share, cash - price);
        }
        return cash;
    }
}
''',
trace=r'''
function run(P) {
  let c = 0, s = -P[0]; A.step(`Buying on day 0 leads to a balance of ${s}.`, A.arr('prices', P), A.vars({ cash: c, share: s })); P.forEach((p, i) => { const a = Math.max(c, s + p), b = Math.max(s, a - p), x = a > c, y = b > s; c = a; s = b; A.step(`Price ${p}: ${x ? `selling raises the balance to ${c}` : 'selling does not help'}, ${y ? `buying is better than before: ${s}` : 'keep the old share value'}.`, A.arr('prices', P, { hl: { [i]: x ? 'ok' : 'cur' } }), A.vars({ cash: c, share: s })); }); A.step(`Largest profit ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two trades', '[7,1,5,3,6,4]', () => run([7, 1, 5, 3, 6, 4]));
A.scenario('Only falling', '[7,6,4,3,1]', () => run([7, 6, 4, 3, 1]));
''',
)], },
124: {"variants": [dict(
name="Test every node as the top",
idea="For each node, compute the best way down on both sides from the beginning.",
approach=r'''
**Brute force.** Every path has a highest node. For each node, add its value and the best non-negative ways down to the left and to the right. The ways down are computed again for every node, although they were already visited.

* Time: **O(n · h)** — each node is visited once for each of its ancestors; O(n²) for a chain.
* Space: **O(h)** — recursion depth, `h` is the height.
''',
tc="n2", sc="n",
java=r'''
public class MaximumPathSum {

    public int maxPathSum(TreeNode root) {
        int best = root.val + Math.max(0, down(root.left)) + Math.max(0, down(root.right));
        if (root.left != null) best = Math.max(best, maxPathSum(root.left));
        if (root.right != null) best = Math.max(best, maxPathSum(root.right));
        return best;
    }

    private int down(TreeNode node) {
        if (node == null) return 0;
        return node.val + Math.max(0, Math.max(down(node.left), down(node.right)));
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let b = -Infinity, w = 0; const d = (x, H) => { if (!x) return 0; w++; const l = d(x.left, []), r = d(x.right, []); return x.val + Math.max(0, l, r); }; const way = x => { const P = []; while (x) { P.push(x.id); const l = d2(x.left), r = d2(x.right); if (Math.max(l, r) <= 0) break; x = l > r ? x.left : x.right; } return P; }, d2 = x => (x ? x.val + Math.max(0, d2(x.left), d2(x.right)) : 0); A.step('Every node can be the top of the path.', A.tree('tree', R)); const f = x => { if (!x) return; const l = Math.max(0, d(x.left)), r = Math.max(0, d(x.right)), s = x.val + l + r; b = Math.max(b, s); const H = {}; if (l) way(x.left).forEach(i => (H[i] = 'ok')); if (r) way(x.right).forEach(i => (H[i] = 'ok')); A.step(`Top ${x.val}: ${x.val} + ${l} + ${r} = ${s}.`, A.tree('tree', R, { hl: { ...H, [x.id]: 'cur' } }), A.vars({ best: b, 'nodes visited': w })); f(x.left); f(x.right); }; f(R); A.step(`Largest sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Path avoids the root', '[-10,9,20,null,null,15,7]', () => run([-10, 9, 20, null, null, 15, 7]));
A.scenario('Path through the root', '[4,11,-3,7,2,null,8]', () => run([4, 11, -3, 7, 2, null, 8]));
''',
)], },
72: {"variants": [dict(
name="Recursion",
idea="Compare the last characters and try all three operations if they differ.",
approach=r'''
**Direct translation.** If the last characters are equal, both words get shorter for free. Otherwise, take the cheapest of deleting, inserting and replacing, plus 1. The same pairs of prefixes are solved again and again.

* Time: **O(3^(m+n))** — three calls for each pair of different characters.
* Space: **O(m + n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class EditDistance {

    public int minDistance(String word1, String word2) {
        return distance(word1, word1.length(), word2, word2.length());
    }

    private int distance(String a, int i, String b, int j) {
        if (i == 0 || j == 0) return i + j;
        if (a.charAt(i - 1) == b.charAt(j - 1)) return distance(a, i - 1, b, j - 1);
        int delete = distance(a, i - 1, b, j), insert = distance(a, i, b, j - 1), replace = distance(a, i - 1, b, j - 1);
        return 1 + Math.min(replace, Math.min(delete, insert));
    }
}
''',
trace=r'''
function run(a, b) {
  let n = 0; const C = {}; A.step('Compare the ends of both words.', A.chars('word1', a), A.chars('word2', b)); const f = (i, j) => { n++; const k = `${a.slice(0, i) || '""'} → ${b.slice(0, j) || '""'}`; C[k] = (C[k] || 0) + 1; const V = () => [A.chars('word1', a, { range: i ? [0, i - 1] : [-1, -1], hl: { [i - 1]: 'cur' } }), A.chars('word2', b, { range: j ? [0, j - 1] : [-1, -1], hl: { [j - 1]: 'cur' } }), A.vars({ calls: n })]; if (!i || !j) { A.step(`${k}: ${i + j} operation${i + j === 1 ? '' : 's'}.`, V()); return i + j; } if (a[i - 1] === b[j - 1]) { A.step(`${k}: equal ends, nothing to do.`, V()); return f(i - 1, j - 1); } A.step(`${k}: different ends, try all three operations.${C[k] > 1 ? ' This was already solved before.' : ''}`, V()); const r = 1 + Math.min(f(i - 1, j), f(i, j - 1), f(i - 1, j - 1)); A.step(`${k}: ${r}.`, V()); return r; }; const r = f(a.length, b.length); A.step(`${r} operation${r === 1 ? "" : "s"}.`, A.text('Result', r, 'ok'));
}
A.scenario('Short words', 'cat → ut', () => run('cat', 'ut'));
A.scenario('One word is longer', 'ab → acb', () => run('ab', 'acb'));
''',
)], },
41: {"variants": [dict(
name="Hash set",
idea="Store all numbers and ask for 1, 2, 3, …",
approach=r'''
**Count upwards.** Among `n` numbers, one of the values 1 to `n + 1` must be missing, so the search ends after at most `n + 1` questions.

* Time: **O(n)** — building the set and the questions.
* Space: **O(n)** — the set.
''',
tc="n", sc="n",
java=r'''
public class FirstMissingPositive {

    public int firstMissingPositive(int[] nums) {
        MyHashSet<Integer> present = new MyHashSet<>();
        for (int x : nums) present.add(x);
        int candidate = 1;
        while (present.contains(candidate)) candidate++;
        return candidate;
    }
}
''',
trace=r'''
function run(a) {
  const S = new Set(); A.step('Put all numbers into a set.', A.arr('nums', a)); a.forEach((x, i) => { S.add(x); A.step(`Add ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('present', S, { hl: x })); }); for (let c = 1; ; c++) { const o = S.has(c); A.step(o ? `${c} is there.` : `${c} is missing.`, A.hashTable('present', S, { hl: o ? c : undefined }), A.vars({ candidate: c })); if (!o) { A.step(`${c}.`, A.text('Result', c, 'ok')); return; } }
}
A.scenario('Gap', '[3,4,-1,1]', () => run([3, 4, -1, 1]));
A.scenario('No gap', '[2,1,3]', () => run([2, 1, 3]));
''',
)], },
32: {"after": [dict(
name="Two passes with counters",
idea="Count opening and closing brackets from the left, then from the right.",
approach=r'''
**Without a stack.** Going from left to right, equal counts mean a valid part. If there are more closing ones, begin again. This misses parts where opening brackets are left over, such as `(()`. The second pass from right to left, with swapped roles, finds exactly these.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two counters.
''',
tc="n", sc="1",
java=r'''
public class LongestValidParentheses {

    public int longestValidParentheses(String s) {
        return Math.max(scan(s, 0, 1), scan(s, s.length() - 1, -1));
    }

    private int scan(String s, int from, int step) {
        int open = 0, close = 0, best = 0;
        for (int i = from; i >= 0 && i < s.length(); i += step) {
            if (s.charAt(i) == '(') open++;
            else close++;
            if (open == close) best = Math.max(best, 2 * open);
            if (step * (close - open) > 0) open = close = 0;
        }
        return best;
    }
}
''',
trace=r'''
function run(s) {
  let b = 0; A.step('First from left to right.', A.chars('s', s)); for (const d of [1, -1]) { let o = 0, c = 0, st = d > 0 ? 0 : s.length - 1; for (let i = st; i >= 0 && i < s.length; i += d) { if (s[i] === '(') o++; else c++; const e = o === c, x = d * (c - o) > 0; if (e) b = Math.max(b, 2 * o); A.step(`${d > 0 ? 'To the right' : 'To the left'}, ${i}: ${o} open, ${c} closed${e ? `, a valid part of length ${2 * o}` : x ? ', this cannot become valid: begin again' : ''}.`, A.chars('s', s, { range: [Math.min(st, i), Math.max(st, i)], hl: { [i]: e ? 'ok' : x ? 'bad' : 'cur' } }), A.vars({ open: o, close: c, best: b })); if (x) { o = c = 0; st = i + d; } } } A.step(`Longest valid part: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Bracket too many at the start', ')()())', () => run(')()())'));
A.scenario('Only the second pass finds it', '(()', () => run('(()'));
''',
)], },
26: {"variants": [dict(
name="Sorted set",
idea="Collect the different numbers in a set and write them back.",
approach=r'''
**Use a collection.** A `TreeSet` removes duplicates and keeps the order. It does not use that the input is already sorted.

* Time: **O(n log n)** — `n` insertions.
* Space: **O(n)** — the set.
''',
tc="nlogn", sc="n",
java=r'''
public class RemoveDuplicates {

    public int removeDuplicates(int[] nums) {
        TreeSet<Integer> unique = new TreeSet<>();
        for (int x : nums) unique.add(x);
        int k = 0;
        for (int x : unique) nums[k++] = x;
        return k;
    }
}
''',
trace=r'''
function run(a) {
  const U = []; A.step('Collect the different numbers.', A.arr('nums', a), A.arr('set', U, { noIdx: true })); a.forEach((x, i) => { const n = !U.includes(x); if (n) U.push(x); A.step(n ? `${x} is new.` : `${x} is already in the set.`, A.arr('nums', a, { hl: { [i]: n ? 'ok' : 'bad' } }), A.arr('set', U, { noIdx: true })); }); const R = a.slice(); U.forEach((x, i) => (R[i] = x)); A.step('Write the set to the beginning of the array.', A.arr('nums', R, { hl: Object.fromEntries(U.map((_, i) => [i, 'ok'])) })); A.step(`${U.length} different numbers.`, A.text('Result', U.length, 'ok'));
}
A.scenario('Runs of duplicates', '[0,0,1,1,1,2,2,3]', () => run([0, 0, 1, 1, 1, 2, 2, 3]));
A.scenario('Already unique', '[1,2,3]', () => run([1, 2, 3]));
''',
)], },
25: {"variants": [dict(
name="Nodes in an array",
idea="Put all nodes into a list, reverse each complete group there, and link them again.",
approach=r'''
**Index instead of pointers.** With direct access to every node, reversing a group is a loop with two indices. Afterwards, connect each node to the next one. The nodes themselves are moved, not their values.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the list of nodes.
''',
tc="n", sc="n",
java=r'''
public class ReverseKGroup {

    public ListNode reverseKGroup(ListNode head, int k) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        for (int start = 0; start + k <= nodes.size(); start += k) Collections.reverse(nodes.subList(start, start + k));
        for (int i = 0; i < nodes.size(); i++) nodes.get(i).next = i + 1 < nodes.size() ? nodes.get(i + 1) : null;
        return nodes.isEmpty() ? null : nodes.getFirst();
    }
}
''',
trace=r'''
function run(L, k) {
  const a = L.slice(), H = {}; A.step('Collect all nodes in an array.', A.list('list', L)); A.step(`Reverse complete groups of ${k}.`, A.arr('nodes', a)); for (let s = 0; s < a.length; s += k) { if (s + k > a.length) { A.step(`Only ${a.length - s} node${a.length - s > 1 ? 's are' : ' is'} left: keep the order.`, A.arr('nodes', a, { range: [s, a.length - 1], hl: H })); break; } a.splice(s, k, ...a.slice(s, s + k).reverse()); for (let i = s; i < s + k; i++) H[i] = 'ok'; A.step(`Group from ${s} to ${s + k - 1} is reversed.`, A.arr('nodes', a, { range: [s, s + k - 1], hl: H })); } A.step('Link each node to the next one.', A.list('Result', a));
}
A.scenario('Groups of two', 'k = 2', () => run([1, 2, 3, 4, 5], 2));
A.scenario('Groups of three', 'k = 3', () => run([1, 2, 3, 4, 5, 6, 7], 3));
''',
)], },
1004: {"variants": [dict(
name="Extend from each start",
idea="Go right until more than k zeros have been seen.",
approach=r'''
**Brute force.** Every start counts its zeros again.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaxConsecutiveOnesIII {

    public int longestOnes(int[] nums, int k) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int zeros = 0, end = start;
            while (end < nums.length && zeros + 1 - nums[end] <= k) zeros += 1 - nums[end++];
            best = Math.max(best, end - start);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = 0; A.step(`At most ${k} zeros may be flipped.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let z = 0, e = i; while (e < a.length && z + 1 - a[e] <= k) z += 1 - a[e++]; const n = e - i > b; b = Math.max(b, e - i); A.step(`Start ${i}: length ${e - i}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, Math.max(i, e - 1)], hl: { ...Object.fromEntries(a.flatMap((x, j) => (j >= i && j < e && !x ? [[j, 'alt']] : []))), [e]: 'bad' } }), A.vars({ zeros: z, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two flips', 'k = 2', () => run([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2));
A.scenario('No flips', 'k = 0', () => run([1, 0, 1, 1, 0], 0));
''',
)], },
692: {"variants": [dict(
name="Sort all words",
idea="Count, then sort the different words by frequency and name.",
approach=r'''
**Complete sorting.** The comparator puts higher counts first and orders equal counts alphabetically. This sorts all words, although only `k` are needed.

* Time: **O(n log n)** — all words may be different.
* Space: **O(n)** — counts and the list.
''',
tc="nlogn", sc="n",
java=r'''
public class TopKFrequentWords {

    public List<String> topKFrequent(String[] words, int k) {
        MyHashMap<String, Integer> count = new MyHashMap<>();
        for (String word : words) count.merge(word, 1, Integer::sum);
        List<String> unique = new ArrayList<>();
        for (String word : count.keys()) unique.add(word);
        unique.sort((a, b) -> {
            int byCount = count.get(b) - count.get(a);
            return byCount != 0 ? byCount : a.compareTo(b);
        });
        return new ArrayList<>(unique.subList(0, k));
    }
}
''',
trace=r'''
function run(W, k) {
  const C = new Map(); A.step('Count each word.', A.arr('words', W)); W.forEach((w, i) => { C.set(w, (C.get(w) || 0) + 1); A.step(`${w}: ${C.get(w)}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.map('count', Object.fromEntries(C), { hl: w })); }); const U = [...C.keys()].sort((a, b) => C.get(b) - C.get(a) || (a < b ? -1 : 1)); A.step('Sort by count, equal counts by name.', A.arr('sorted', U.map(w => `${w}: ${C.get(w)}`))); A.step(`Take the first ${k}.`, A.arr('Result', U.slice(0, k)));
}
A.scenario('Equal counts', 'k = 2', () => run(['i', 'love', 'code', 'i', 'love', 'java'], 2));
A.scenario('Four words', 'k = 4', () => run(['the', 'day', 'is', 'sunny', 'the', 'the', 'the', 'sunny', 'is', 'is'], 4));
''',
)], },
713: {"variants": [dict(
name="Extend from each start",
idea="Multiply from every start as long as the product is small enough.",
approach=r'''
**Brute force.** All numbers are at least 1, so the product never gets smaller; stop at the first product that is too large.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class SubarrayProductLessThanK {

    public int numSubarrayProductLessThanK(int[] nums, int k) {
        int count = 0;
        for (int start = 0; start < nums.length; start++) {
            long product = 1;
            for (int end = start; end < nums.length; end++) {
                product *= nums[end];
                if (product >= k) break;
                count++;
            }
        }
        return count;
    }
}
''',
trace=r'''
function run(a, k) {
  let c = 0; A.step(`Products below ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let p = 1; for (let j = i; j < a.length; j++) { p *= a[j]; const o = p < k; if (o) c++; A.step(`${a.slice(i, j + 1).join(' · ')} = ${p}${o ? '' : ': too large, stop'}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); if (!o) break; } } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Limit 100', '[10,5,2,6]', () => run([10, 5, 2, 6], 100));
A.scenario('Many ones', '[1,1,3,1], k = 3', () => run([1, 1, 3, 1], 3));
''',
)], },
622: {"variants": [dict(
name="Linked nodes",
idea="Append at the tail, remove at the head, and count the nodes.",
approach=r'''
**No fixed array.** Each value gets its own node. The queue is full when the counter reaches `k`. This needs memory only for existing values, but one object for each of them.

* Time: **O(1)** — for every method.
* Space: **O(k)** — one node per value.
''',
tc="1", sc="n",
java=r'''
public class MyCircularQueue {

    private static class Node {
        final int value;
        Node next;

        Node(int value) {
            this.value = value;
        }
    }

    private final int capacity;
    private Node head, tail;
    private int size;

    public MyCircularQueue(int k) {
        capacity = k;
    }

    public boolean enQueue(int value) {
        if (isFull()) return false;
        Node node = new Node(value);
        if (size++ == 0) head = node;
        else tail.next = node;
        tail = node;
        return true;
    }

    public boolean deQueue() {
        if (isEmpty()) return false;
        head = head.next;
        size--;
        return true;
    }

    public int Front() {
        return isEmpty() ? -1 : head.value;
    }

    public int Rear() {
        return isEmpty() ? -1 : tail.value;
    }

    public boolean isEmpty() {
        return size == 0;
    }

    public boolean isFull() {
        return size == capacity;
    }
}
''',
trace=r'''
function run(k, O) {
  const L = []; const V = h => [A.list('head → tail', L, { hl: h }), A.vars({ size: L.length, capacity: k })]; A.step(`At most ${k} nodes.`, V({})); for (const [o, x] of O) { if (o === 'enQueue') { const f = L.length === k; if (!f) L.push(x); A.step(f ? `enQueue ${x}: full, return false.` : `enQueue ${x}: append a node.`, V(f ? {} : { [L.length - 1]: 'ok' })); } else if (o === 'deQueue') { const y = L.shift(); A.step(y === undefined ? 'deQueue: empty, return false.' : `deQueue: the head ${y} leaves.`, V({ 0: 'cur' })); } else { const i = o === 'Front' ? 0 : L.length - 1; A.step(`${o}: ${L.length ? L[i] : -1}.`, V({ [i]: 'cur' })); } }
}
A.scenario('Full once', 'k = 3', () => run(3, [['enQueue', 1], ['enQueue', 2], ['enQueue', 3], ['enQueue', 4], ['Rear'], ['deQueue'], ['enQueue', 4], ['Rear'], ['Front']]));
A.scenario('Empty queue', 'k = 1', () => run(1, [['Front'], ['deQueue'], ['enQueue', 7], ['Front'], ['deQueue']]));
''',
)], },
224: {"variants": [dict(
name="Recursion for brackets",
idea="Each bracket is an own small calculation with a call of its own.",
approach=r'''
**One method per level.** `sum` adds signed terms until a closing bracket or the end. A term is a number or a bracket, for which `sum` calls itself. The position is shared by all calls.

* Time: **O(n)** — each character is read once.
* Space: **O(n)** — recursion depth for nested brackets.
''',
tc="n", sc="n",
java=r'''
public class BasicCalculator {

    private String s;
    private int pos;

    public int calculate(String s) {
        this.s = s;
        pos = 0;
        return sum();
    }

    private int sum() {
        int total = 0, sign = 1;
        while (pos < s.length()) {
            char c = s.charAt(pos++);
            if (c == ')') break;
            if (c == '+') sign = 1;
            if (c == '-') sign = -1;
            if (c == '(') total += sign * sum();
            if (Character.isDigit(c)) {
                int number = c - '0';
                while (pos < s.length() && Character.isDigit(s.charAt(pos))) number = 10 * number + s.charAt(pos++) - '0';
                total += sign * number;
            }
        }
        return total;
    }
}
''',
trace=r'''
function run(s) {
  let p = 0; const K = []; const V = (t, a) => [A.chars('s', s, { hl: Object.fromEntries([...Array(p - a).keys()].map(i => [a + i, 'cur'])) }), A.stack('waiting totals', K.slice()), A.vars({ total: t })]; const f = () => { let t = 0, g = 1; while (p < s.length) { const a = p, c = s[p++]; if (c === ' ') continue; if (c === ')') { A.step(`The bracket ends with ${t}.`, V(t, a)); break; } if (c === '+' || c === '-') { g = c === '+' ? 1 : -1; continue; } if (c === '(') { A.step('An opening bracket: start a new call.', V(t, a)); K.push(t); const x = f(); K.pop(); t += g * x; A.step(`${g > 0 ? 'Add' : 'Subtract'} the bracket ${x}: ${t}.`, V(t, a)); continue; } while (/\d/.test(s[p] || '')) p++; const n = +s.slice(a, p); t += g * n; A.step(`${g > 0 ? 'Add' : 'Subtract'} ${n}: ${t}.`, V(t, a)); } return t; }; A.step('Begin outside of all brackets.', V(0, 0)); const r = f(); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Nested brackets', '(1+(4+5+2)-3)+(6+8)', () => run('(1+(4+5+2)-3)+(6+8)'));
A.scenario('Minus before a bracket', '-(2 + 3)', () => run('-(2 + 3)'));
''',
)], },
152: {"variants": [dict(
name="All subarrays",
idea="Extend each start and keep the running product.",
approach=r'''
**Brute force.** One more number needs only one multiplication. Do not stop at negative products, because another negative number may turn the sign again.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumProductSubarray {

    public int maxProduct(int[] nums) {
        int best = nums[0];
        for (int start = 0; start < nums.length; start++) {
            int product = 1;
            for (int end = start; end < nums.length; end++) {
                product *= nums[end];
                best = Math.max(best, product);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = a[0]; A.step('Extend from every start.', A.arr('nums', a), A.vars({ best: b })); for (let i = 0; i < a.length; i++) { let p = 1; for (let j = i; j < a.length; j++) { p *= a[j]; p = p || 0; const n = p > b; b = Math.max(b, p); A.step(`${i} to ${j}: product ${p}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: n ? 'ok' : 'cur' } }), A.vars({ product: p, best: b })); } } A.step(`Largest product ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two negatives', '[-2,3,-4]', () => run([-2, 3, -4]));
A.scenario('One negative', '[2,3,-2,4]', () => run([2, 3, -2, 4]));
''',
)], },
332: {"variants": [dict(
name="Try the tickets in order",
idea="Always take the smallest unused destination and go back when stuck.",
approach=r'''
**Backtracking.** Sort the tickets by destination. From the current airport, try every unused ticket in this order. The first way that uses all tickets is the smallest one. In a dead end, give the last ticket back.

* Time: **O(d^E)** — `d` is the largest number of tickets from one airport; in the worst case, all ways are tried.
* Space: **O(E)** — sorted tickets, marks and the way.
''',
tc="exp", sc="n",
java=r'''
public class ReconstructItinerary {

    public List<String> findItinerary(List<List<String>> tickets) {
        List<List<String>> sorted = new ArrayList<>(tickets);
        sorted.sort(Comparator.comparing(t -> t.get(1)));
        List<String> way = new ArrayList<>(List.of("JFK"));
        travel(sorted, new boolean[sorted.size()], way);
        return way;
    }

    private boolean travel(List<List<String>> tickets, boolean[] used, List<String> way) {
        if (way.size() == tickets.size() + 1) return true;
        String here = way.getLast();
        for (int i = 0; i < used.length; i++) {
            if (used[i] || !tickets.get(i).get(0).equals(here)) continue;
            used[i] = true;
            way.add(tickets.get(i).get(1));
            if (travel(tickets, used, way)) return true;
            way.removeLast();
            used[i] = false;
        }
        return false;
    }
}
''',
trace=r'''
function run(T) {
  T = T.slice().sort((a, b) => (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0)); const W = ['JFK'], U = {}; const V = h => [A.arr('tickets by destination', T.map(t => t.join('→')), { hl: { ...Object.fromEntries(Object.keys(U).map(k => [k, 'sel'])), ...h } }), A.arr('way', W, { noIdx: true })]; A.step('Sort the tickets by destination.', V({})); const f = () => { if (W.length === T.length + 1) return true; const c = W.at(-1); let any = false; for (let i = 0; i < T.length; i++) { if (U[i] || T[i][0] !== c) continue; any = true; U[i] = 1; W.push(T[i][1]); A.step(`Fly ${T[i].join(' to ')}.`, V({ [i]: 'ok' })); if (f()) return true; W.pop(); delete U[i]; A.step(`Give the ticket to ${T[i][1]} back.`, V({ [i]: 'bad' })); } if (!any) A.step(`${c} is a dead end, ${T.length - Object.keys(U).length} ticket${T.length - Object.keys(U).length > 1 ? 's are' : ' is'} unused.`, V({})); return false; }; f(); A.step('All tickets are used.', A.arr('Result', W, { noIdx: true }));
}
A.scenario('Dead end first', 'JFK→KUL, JFK→NRT, NRT→JFK', () => run([['JFK', 'KUL'], ['JFK', 'NRT'], ['NRT', 'JFK']]));
A.scenario('Without going back', 'five tickets', () => run([['JFK', 'SFO'], ['JFK', 'ATL'], ['SFO', 'ATL'], ['ATL', 'JFK'], ['ATL', 'SFO']]));
''',
)], },
273: {"variants": [dict(
name="Recursion by the largest unit",
idea="Split at the largest unit that fits and call the method for both parts.",
approach=r'''
**One rule for all sizes.** For a unit such as Million, Thousand or Hundred, the text is: words of the quotient, the unit, words of the remainder. Below 100, tens and small numbers come from two tables. Empty parts add nothing.

* Time: **O(1)** — at most ten digits.
* Space: **O(1)** — short texts and a small recursion depth.
''',
tc="1", sc="1",
java=r'''
public class IntegerToEnglish {

    private static final String[] SMALL = {"", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
            "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    private static final String[] TENS = {"", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    private static final int[] VALUES = {1_000_000_000, 1_000_000, 1000, 100};
    private static final String[] UNITS = {"Billion", "Million", "Thousand", "Hundred"};

    public String numberToWords(int num) {
        return num == 0 ? "Zero" : words(num);
    }

    private String words(int num) {
        for (int i = 0; i < VALUES.length; i++)
            if (num >= VALUES[i]) return (words(num / VALUES[i]) + " " + UNITS[i] + " " + words(num % VALUES[i])).trim();
        if (num < 20) return SMALL[num];
        return (TENS[num / 10] + " " + SMALL[num % 10]).trim();
    }
}
''',
trace=r'''
function run(n) {
  const S = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen'], T = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety'], U = [[1e9, 'Billion'], [1e6, 'Million'], [1000, 'Thousand'], [100, 'Hundred']], K = []; A.step(`Write ${n} in words.`, A.vars({ num: n })); const f = x => { const u = U.find(y => x >= y[0]); if (u) { const q = Math.floor(x / u[0]), r = x % u[0]; A.step(`${x} = ${q} ${u[1]}${r ? ` and ${r}` : ''}.`, A.stack('open calls', K.slice()), A.vars({ quotient: q, remainder: r })); K.push(`${x}: ${u[1]}`); const t = `${f(q)} ${u[1]} ${r ? f(r) : ''}`.trim(); K.pop(); A.step(`${x}: ${t}.`, A.stack('open calls', K.slice()), A.text('words', t, 'ok')); return t; } const t = x < 20 ? S[x] : `${T[Math.floor(x / 10)]} ${S[x % 10]}`.trim(); A.step(`${x} is in the tables: ${t}.`, A.stack('open calls', K.slice()), A.text('words', t)); return t; }; const r = f(n); A.step('Done.', A.text('Result', r, 'ok'));
}
A.scenario('Millions', '1234567', () => run(1234567));
A.scenario('Almost only zeros', '1000010', () => run(1000010));
''',
)], },
402: {"variants": [dict(
name="Remove one digit at a time",
idea="Delete the first digit that is larger than its right neighbour, k times.",
approach=r'''
**Greedy rule, repeated.** With equal length, the front digits matter most. The number gets smallest if the first digit with a smaller successor disappears; without one, remove the last digit. Each round searches from the beginning.

* Time: **O(k · n)** — one search and one deletion per round.
* Space: **O(n)** — the digits.
''',
tc="n2", sc="n",
java=r'''
public class RemoveKDigits {

    public String removeKdigits(String num, int k) {
        StringBuilder digits = new StringBuilder(num);
        for (int round = 0; round < k; round++) {
            int i = 0;
            while (i + 1 < digits.length() && digits.charAt(i) <= digits.charAt(i + 1)) i++;
            digits.deleteCharAt(i);
        }
        int zeros = 0;
        while (zeros < digits.length() - 1 && digits.charAt(zeros) == '0') zeros++;
        return digits.isEmpty() ? "0" : digits.substring(zeros);
    }
}
''',
trace=r'''
function run(s, k) {
  let d = [...s]; A.step(`Remove ${k} digit${k > 1 ? 's' : ''}.`, A.chars('num', d)); for (let r = 1; r <= k; r++) { let i = 0; while (i + 1 < d.length && d[i] <= d[i + 1]) i++; A.step(i + 1 < d.length ? `Round ${r}: ${d[i]} is larger than ${d[i + 1]}, remove it.` : `Round ${r}: no digit is larger than the next one, remove the last.`, A.chars('num', d, { hl: { [i]: 'bad', [i + 1]: 'cur' } })); d.splice(i, 1); A.step('Rest.', A.chars('num', d.length ? d : ' ')); } const t = d.join('').replace(/^0+/, '') || '0'; A.step(t === d.join('') ? 'There is no leading zero.' : 'Remove leading zeros.', A.chars('num', t)); A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', '"1432219", k = 3', () => run('1432219', 3));
A.scenario('Leading zeros', '"10200", k = 1', () => run('10200', 1));
''',
)], },
1209: {"variants": [dict(
name="Search the next group again and again",
idea="Find k equal neighbours, delete them, and begin from the front.",
approach=r'''
**Simulation.** After each deletion, new groups can arise at the joint, so the search starts again.

* Time: **O(n² / k)** — up to `n / k` deletions with one pass each.
* Space: **O(n)** — the text.
''',
tc="n2", sc="n",
java=r'''
public class RemoveAdjacentDuplicatesII {

    public String removeDuplicates(String s, int k) {
        StringBuilder text = new StringBuilder(s);
        int start;
        while ((start = findGroup(text, k)) >= 0) text.delete(start, start + k);
        return text.toString();
    }

    private int findGroup(StringBuilder text, int k) {
        int run = 0;
        for (int i = 0; i < text.length(); i++) {
            run = i > 0 && text.charAt(i) == text.charAt(i - 1) ? run + 1 : 1;
            if (run == k) return i - k + 1;
        }
        return -1;
    }
}
''',
trace=r'''
function run(s, k) {
  A.step(`Search ${k} equal neighbours.`, A.chars('s', s)); for (;;) { let r = 0, f = -1; for (let i = 0; i < s.length && f < 0; i++) { r = i && s[i] === s[i - 1] ? r + 1 : 1; if (r === k) f = i - k + 1; } if (f < 0) break; A.step(`${s.slice(f, f + k)} begins at ${f}: delete it.`, A.chars('s', s, { hl: Object.fromEntries([...Array(k).keys()].map(i => [f + i, 'bad'])) })); s = s.slice(0, f) + s.slice(f + k); A.step(`${s.length} letter${s.length === 1 ? '' : 's'} left.`, A.chars('s', s || ' ', { hl: { [f - 1]: 'cur', [f]: 'cur' } })); } A.step('No group is left.', A.chars('s', s || ' ')); A.step(`"${s}".`, A.text('Result', `"${s}"`, 'ok'));
}
A.scenario('One group opens the next', '"deeedbbcccbdaa", k = 3', () => run('deeedbbcccbdaa', 3));
A.scenario('Pairs', '"abba", k = 2', () => run('abba', 2));
''',
)], },
71: {"variants": [dict(
name="From the right",
idea="Read the parts backwards and count how many must be skipped.",
approach=r'''
**Look at the end first.** A `..` removes the next real name to its left. So go from the last part to the first and count the open `..`. A name is dropped if the counter is above 0; otherwise it surely belongs to the result and is put in front.

* Time: **O(n)** — one pass; the names are joined at the end.
* Space: **O(n)** — the parts.
''',
tc="n", sc="n",
java=r'''
public class SimplifyPath {

    public String simplifyPath(String path) {
        String[] parts = path.split("/");
        LinkedList<String> names = new LinkedList<>();
        int skip = 0;
        for (int i = parts.length - 1; i >= 0; i--) {
            if (parts[i].isEmpty() || parts[i].equals(".")) continue;
            if (parts[i].equals("..")) skip++;
            else if (skip > 0) skip--;
            else names.addFirst(parts[i]);
        }
        return "/" + String.join("/", names);
    }
}
''',
trace=r'''
function run(p) {
  const P = p.split('/').filter(x => x), N = []; let k = 0; const H = {}; A.step('Split at the slashes and begin at the end.', A.arr('parts', P)); for (let i = P.length - 1; i >= 0; i--) { const x = P[i]; let t; if (x === '.') { t = 'A single dot changes nothing.'; H[i] = 'sel'; } else if (x === '..') { k++; t = 'Two dots: skip one more name.'; H[i] = 'alt'; } else if (k) { k--; t = `${x} is removed by two dots further right.`; H[i] = 'bad'; } else { N.unshift(x); t = `${x} belongs to the path.`; H[i] = 'ok'; } A.step(t, A.arr('parts', P, { hl: { ...H } }), A.arr('names', N, { noIdx: true }), A.vars({ skip: k })); } A.step(`/${N.join('/')}.`, A.text('Result', `/${N.join('/')}`, 'ok'));
}
A.scenario('Up and down', '/a/./b/../../c/', () => run('/a/./b/../../c/'));
A.scenario('Three dots are a name', '/.../a/../b//c/', () => run('/.../a/../b//c/'));
''',
)], },
208: {"variants": [dict(
name="Sorted set of words",
idea="All words with a common prefix stand next to each other.",
approach=r'''
**Use the order.** A `TreeSet` keeps the words sorted. The first word that is not smaller than the prefix is found with `ceiling`; if any word has the prefix, it is this one.

* Time: **O(L · log n)** — `n` words, comparisons of length `L`.
* Space: **O(total letters)** — all words are stored completely, common beginnings as well.
''',
tc="logn", sc="n",
java=r'''
public class Trie {

    private final TreeSet<String> words = new TreeSet<>();

    public void insert(String word) {
        words.add(word);
    }

    public boolean search(String word) {
        return words.contains(word);
    }

    public boolean startsWith(String prefix) {
        String next = words.ceiling(prefix);
        return next != null && next.startsWith(prefix);
    }
}
''',
trace=r'''
function run(W, Q) {
  const S = []; A.step('The set is sorted.', A.arr('words', S)); W.forEach(w => { if (!S.includes(w)) S.push(w); S.sort(); A.step(`insert ${w}.`, A.arr('words', S, { hl: { [S.indexOf(w)]: 'cur' } })); }); for (const [t, q] of Q) { if (t === 'search') { const i = S.indexOf(q); A.step(`search ${q}: ${i >= 0 ? 'found' : 'not there'}.`, A.arr('words', S, { hl: { [i]: 'ok' } }), A.text('Returned', i >= 0, i >= 0 ? 'ok' : 'bad')); } else { const i = S.findIndex(w => w >= q), o = i >= 0 && S[i].startsWith(q); A.step(i < 0 ? `startsWith ${q}: every word is smaller.` : `startsWith ${q}: the next word is ${S[i]}, ${o ? 'it fits' : 'it does not begin this way'}.`, A.arr('words', S, { hl: { [i]: o ? 'ok' : 'bad' } }), A.text('Returned', o, o ? 'ok' : 'bad')); } }
}
A.scenario('Common beginnings', 'apple, app, apt', () => run(['apple', 'app', 'apt'], [['search', 'app'], ['search', 'ap'], ['startsWith', 'ap'], ['startsWith', 'b']]));
''',
)], },
424: {"variants": [dict(
name="Extend from each start",
idea="Count letters while going right, and stop when too many must be replaced.",
approach=r'''
**Brute force.** In a part, all letters except the most frequent one must be replaced. The largest count can be updated with each new letter.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)** — 26 counters.
''',
tc="n2", sc="1",
java=r'''
public class LongestRepeatingReplacement {

    public int characterReplacement(String s, int k) {
        int best = 0;
        for (int start = 0; start < s.length(); start++) {
            int[] count = new int[26];
            int most = 0;
            for (int end = start; end < s.length(); end++) {
                most = Math.max(most, ++count[s.charAt(end) - 'A']);
                int length = end - start + 1;
                if (length - most > k) break;
                best = Math.max(best, length);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(s, k) {
  let b = 0; A.step(`At most ${k} letter${k === 1 ? '' : 's'} may be replaced.`, A.chars('s', s)); for (let i = 0; i < s.length; i++) { const C = {}; let m = 0, j = i; for (; j < s.length; j++) { C[s[j]] = (C[s[j]] || 0) + 1; m = Math.max(m, C[s[j]]); if (j - i + 1 - m > k) break; } const n = j - i > b; b = Math.max(b, j - i); A.step(`Start ${i}: ${j < s.length ? `at ${j}, too many letters differ` : 'the end is reached'}, length ${j - i}${n ? ', a new maximum' : ''}.`, A.chars('s', s, { range: [i, j - 1], hl: { [i]: 'cur', [j]: 'bad' } }), A.map('count', C), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One replacement', '"AABABBA"', () => run('AABABBA', 1));
A.scenario('Two replacements', '"ABAB"', () => run('ABAB', 2));
''',
)], },
}
