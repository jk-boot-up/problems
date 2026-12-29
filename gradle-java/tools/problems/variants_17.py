"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
1047: {"variants": [dict(
name="Delete pairs repeatedly",
idea="Search two equal neighbours, remove them, and begin from the front.",
approach=r'''
**Simulation.** A deletion brings two new letters together, which may be equal again. Starting from the front each time is simple, but repeats much work.

* Time: **O(n²)** — up to `n / 2` deletions with one pass each.
* Space: **O(n)** — the text.
''',
tc="n2", sc="n",
java=r'''
public class RemoveAdjacentDuplicates {

    public String removeDuplicates(String s) {
        StringBuilder text = new StringBuilder(s);
        int i = 1;
        while (i < text.length()) {
            if (text.charAt(i) == text.charAt(i - 1)) {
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
  A.step('Search two equal neighbours.', A.chars('s', s)); for (;;) { let i = 1; while (i < s.length && s[i] !== s[i - 1]) i++; if (i >= s.length) break; A.step(`${s[i]}${s[i]} at ${i - 1}: delete the pair.`, A.chars('s', s, { hl: { [i - 1]: 'bad', [i]: 'bad' } })); s = s.slice(0, i - 1) + s.slice(i + 1); A.step(`${s.length} letters are left.`, A.chars('s', s || ' ')); } A.step('No pair is left.', A.chars('s', s || ' ')); A.step(`"${s}".`, A.text('Result', `"${s}"`, 'ok'));
}
A.scenario('Deletions in a row', '"azxxzy"', () => run('azxxzy'));
A.scenario('Two separate pairs', '"abbaca"', () => run('abbaca'));
''',
)], },
1438: {"variants": [dict(
name="Extend from each start",
idea="Keep the largest and the smallest number until the difference is too big.",
approach=r'''
**Brute force.** The difference can only grow when more numbers are added, so stop at the first violation.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class LongestSubarrayWithinLimit {

    public int longestSubarray(int[] nums, int limit) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int low = nums[start], high = nums[start], end = start;
            while (end < nums.length) {
                low = Math.min(low, nums[end]);
                high = Math.max(high, nums[end]);
                if (high - low > limit) break;
                end++;
            }
            best = Math.max(best, end - start);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  let b = 0; A.step(`The difference may be at most ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let e = i, l = a[i], h = a[i]; while (e < a.length) { const L = Math.min(l, a[e]), H = Math.max(h, a[e]); if (H - L > k) break; l = L; h = H; e++; } const n = e - i > b; b = Math.max(b, e - i); A.step(`Start ${i}: ${l} to ${h}, length ${e - i}${e < a.length ? `; ${a[e]} differs too much` : ''}${n ? '. A new maximum' : ''}.`, A.arr('nums', a, { range: [i, e - 1], hl: { [i]: 'cur', ...(e < a.length ? { [e]: 'bad' } : {}) } }), A.vars({ low: l, high: h, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Limit 5', '[10,1,2,4,7,2]', () => run([10, 1, 2, 4, 7, 2], 5));
A.scenario('Limit 4', '[8,2,4,7]', () => run([8, 2, 4, 7], 4));
''',
), dict(
name="Window with a sorted map",
idea="A TreeMap knows the smallest and the largest number of the window.",
approach=r'''
**Sliding window.** Add the right number with its count. While the largest and smallest keys differ too much, remove numbers on the left. Each number enters and leaves once.

* Time: **O(n log n)** — one insertion and one removal per number.
* Space: **O(n)** — the numbers of the window.
''',
tc="nlogn", sc="n",
java=r'''
public class LongestSubarrayWithinLimit {

    public int longestSubarray(int[] nums, int limit) {
        TreeMap<Integer, Integer> window = new TreeMap<>();
        int left = 0, best = 0;
        for (int right = 0; right < nums.length; right++) {
            window.merge(nums[right], 1, Integer::sum);
            while (window.lastKey() - window.firstKey() > limit)
                window.computeIfPresent(nums[left++], (key, count) -> count == 1 ? null : count - 1);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
trace=r'''
function run(a, k) {
  const W = []; let l = 0, b = 0; const V = (r, c) => [A.arr('nums', a, { range: [l, r], hl: { [r]: c } }), A.arr('window, sorted', W.slice().sort((x, y) => x - y), { noIdx: true })]; A.step(`The difference may be at most ${k}.`, A.arr('nums', a)); a.forEach((x, r) => { W.push(x); const d = () => Math.max(...W) - Math.min(...W); if (d() > k) A.step(`Add ${x}: the difference ${d()} is too large.`, V(r, 'bad')); let m = 0; while (d() > k) { W.splice(W.indexOf(a[l]), 1); l++; m++; } const n = W.length > b; b = Math.max(b, W.length); A.step(`${m ? `Remove ${m} on the left` : `Add ${x}`}: difference ${d()}, length ${W.length}${n ? ', a new maximum' : ''}.`, V(r, 'ok'), A.vars({ best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Limit 5', '[10,1,2,4,7,2]', () => run([10, 1, 2, 4, 7, 2], 5));
A.scenario('Limit 0', '[4,2,2,2,4,4,2,2]', () => run([4, 2, 2, 2, 4, 4, 2, 2], 0));
''',
)], },
383: {"variants": [dict(
name="Strike out letters",
idea="Search each needed letter in the magazine and delete it there.",
approach=r'''
**Direct simulation.** Each letter of the magazine can be used once, so it disappears after use. If a letter is not found, the note is impossible.

* Time: **O(m · n)** — one search with deletion per letter.
* Space: **O(m)** — a changeable copy of the magazine.
''',
tc="n2", sc="n",
java=r'''
public class RansomNote {

    public boolean canConstruct(String ransomNote, String magazine) {
        StringBuilder letters = new StringBuilder(magazine);
        for (char c : ransomNote.toCharArray()) {
            int i = letters.indexOf(String.valueOf(c));
            if (i < 0) return false;
            letters.deleteCharAt(i);
        }
        return true;
    }
}
''',
trace=r'''
function run(r, m) {
  let L = [...m]; A.step('Search each letter of the note.', A.chars('ransomNote', r), A.chars('magazine', L)); for (let k = 0; k < r.length; k++) { const i = L.indexOf(r[k]); if (i < 0) { A.step(`No ${r[k]} is left.`, A.chars('ransomNote', r, { hl: { [k]: 'bad' } }), A.chars('magazine', L)); A.step('Impossible.', A.text('Result', false, 'bad')); return; } A.step(`${r[k]} found at ${i}: cut it out.`, A.chars('ransomNote', r, { hl: { [k]: 'cur' } }), A.chars('magazine', L, { hl: { [i]: 'ok' } })); L.splice(i, 1); } A.step('All letters were found.', A.chars('left over', L.length ? L : ' ')); A.step('Possible.', A.text('Result', true, 'ok'));
}
A.scenario('Enough letters', '"aab" from "baac"', () => run('aab', 'baac'));
A.scenario('A letter is missing', '"aa" from "ab"', () => run('aa', 'ab'));
''',
)], },
211: {"variants": [dict(
name="Words by length",
idea="Compare the pattern with all words of the same length.",
approach=r'''
**Groups.** A point stands for exactly one letter, so only words with equal length can match. They stand in one list, which is scanned letter by letter.

* Time: **O(k · L)** — for `search` with `k` words of length `L`; `addWord` takes O(L).
* Space: **O(total letters)** — all words.
''',
tc="n", sc="n",
java=r'''
public class WordDictionary {

    private final MyHashMap<Integer, List<String>> byLength = new MyHashMap<>();

    public void addWord(String word) {
        byLength.computeIfAbsent(word.length(), length -> new ArrayList<>()).add(word);
    }

    public boolean search(String word) {
        for (String candidate : byLength.getOrDefault(word.length(), List.of())) if (matches(word, candidate)) return true;
        return false;
    }

    private boolean matches(String pattern, String word) {
        for (int i = 0; i < word.length(); i++)
            if (pattern.charAt(i) != '.' && pattern.charAt(i) != word.charAt(i)) return false;
        return true;
    }
}
''',
trace=r'''
function run(W, Q) {
  const G = {}; const M = k => A.map('words by length', Object.fromEntries(Object.entries(G).map(([a, b]) => [a, b.join(', ')])), { hl: String(k) }); A.step('Group the words by length.', M(0)); W.forEach(w => { (G[w.length] ??= []).push(w); A.step(`addWord ${w}: length ${w.length}.`, M(w.length)); }); for (const q of Q) { const L = G[q.length] || []; let hit = false; if (!L.length) A.step(`search ${q}: no word has length ${q.length}.`, M(q.length)); for (const w of L) { const k = [...q].findIndex((c, i) => c !== '.' && c !== w[i]); A.step(k < 0 ? `search ${q}: ${w} fits.` : `search ${q}: ${w} differs at ${k}.`, A.chars('pattern', q), A.chars('word', w, { hl: k < 0 ? Object.fromEntries([...w].map((_, i) => [i, 'ok'])) : { [k]: 'bad' } })); if (k < 0) { hit = true; break; } } A.step(`search ${q}: ${hit}.`, A.text('Returned', hit, hit ? 'ok' : 'bad')); }
}
A.scenario('Searches with points', 'bad, dad, me', () => run(['bad', 'dad', 'me'], ['.ad', 'd..', 'pad', 'b...']));
''',
)], },
35: {"variants": [dict(
name="Linear search",
idea="Stop at the first number that is not smaller than the target.",
approach=r'''
**One rule for both cases.** This place is the target itself or its insertion position. If all numbers are smaller, the position is behind the end.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class SearchInsertPosition {

    public int searchInsert(int[] nums, int target) {
        for (int i = 0; i < nums.length; i++) if (nums[i] >= target) return i;
        return nums.length;
    }
}
''',
trace=r'''
function run(a, t) {
  A.step(`Search the first number that is at least ${t}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const o = a[i] >= t; A.step(o ? `${a[i]} is ${a[i] === t ? 'the target' : `larger than ${t}: insert here`}.` : `${a[i]} is smaller.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step(`Position ${i}.`, A.text('Result', i, 'ok')); return; } } A.step(`All are smaller: position ${a.length}.`, A.text('Result', a.length, 'ok'));
}
A.scenario('Present', 'target = 5', () => run([1, 3, 5, 6], 5));
A.scenario('Between two numbers', 'target = 7', () => run([1, 3, 5, 6, 8, 10], 7));
A.scenario('Behind the end', 'target = 9', () => run([1, 3, 5, 6], 9));
''',
)], },
160: {"variants": [dict(
name="Remember the nodes",
idea="Store all nodes of one list and look up those of the other.",
approach=r'''
**Hash set of nodes.** The set compares the nodes themselves, not their values, since equal values do not mean the same node. The first node of list B that is in the set is the intersection.

* Time: **O(m + n)** — each node is handled once.
* Space: **O(m)** — the nodes of list A.
''',
tc="n", sc="n",
java=r'''
public class IntersectionOfTwoLists {

    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        MyHashSet<ListNode> seen = new MyHashSet<>();
        for (ListNode node = headA; node != null; node = node.next) seen.add(node);
        for (ListNode node = headB; node != null; node = node.next) if (seen.contains(node)) return node;
        return null;
    }
}
''',
trace=r'''
function run(a, b, s) {
  const P = [...a, ...s], Q = [...b, ...s], m = P.length; const S = []; A.step('Store the nodes of list A.', A.list('list A', P), A.list('list B', Q)); P.forEach((x, i) => { S.push(`node ${x} (A${i})`); A.step(`Store the node ${x}.`, A.list('list A', P, { hl: { [i]: 'cur' } }), A.arr('set of nodes', S, { noIdx: true })); }); for (let j = 0; j < Q.length; j++) { const o = j >= b.length; A.step(o ? `The node ${Q[j]} is in the set.` : `The node ${Q[j]} is not in the set${P.includes(Q[j]) ? ', only another node with this value' : ''}.`, A.list('list B', Q, { hl: { [j]: o ? 'ok' : 'bad' } }), A.arr('set of nodes', S, { noIdx: true, hl: o ? { [a.length]: 'ok' } : {} })); if (o) { A.step(`Intersection at ${Q[j]}.`, A.text('Result', Q[j], 'ok')); return; } } A.step('No node is shared.', A.text('Result', 'null', 'bad'));
}
A.scenario('Common end', 'three shared nodes', () => run([4, 1], [5, 6, 1], [8, 4, 5]));
A.scenario('No common node', 'separate lists', () => run([2, 6, 4], [1, 5], []));
''',
), dict(
name="Equal rests",
idea="Skip the extra nodes of the longer list, then walk together.",
approach=r'''
**Compare the lengths.** From the intersection on, both lists are equally long. If the longer list starts later by the difference, both pointers arrive there at the same time.

* Time: **O(m + n)** — two passes over each list.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class IntersectionOfTwoLists {

    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        int extra = length(headA) - length(headB);
        for (; extra > 0; extra--) headA = headA.next;
        for (; extra < 0; extra++) headB = headB.next;
        while (headA != headB) {
            headA = headA.next;
            headB = headB.next;
        }
        return headA;
    }

    private int length(ListNode node) {
        int length = 0;
        for (; node != null; node = node.next) length++;
        return length;
    }
}
''',
trace=r'''
function run(a, b, s) {
  const P = [...a, ...s], Q = [...b, ...s], m = P.length, n = Q.length; let i = 0, j = 0; const V = c => [A.list('list A', P, { hl: { [i]: c } }), A.list('list B', Q, { hl: { [j]: c } })]; A.step('Count the nodes.', V('cur'), A.vars({ 'length A': m, 'length B': n })); while (m - i > n - j) { i++; A.step('List A is longer: move its pointer.', V('cur')); } while (n - j > m - i) { j++; A.step('List B is longer: move its pointer.', V('cur')); } A.step(`Both rests have ${m - i} nodes.`, V('sel')); while (i < m && m - i > s.length) { A.step(`${P[i]} and ${Q[j]} are different nodes${P[i] === Q[j] ? ', although the values are equal' : ''}.`, V('bad')); i++; j++; } if (i < m) { A.step(`Both pointers are at the same node ${P[i]}.`, V('ok')); A.step(`Intersection at ${P[i]}.`, A.text('Result', P[i], 'ok')); } else A.step('Both pointers have left the lists together: no intersection.', A.text('Result', 'null', 'bad'));
}
A.scenario('Common end', 'three shared nodes', () => run([4, 1], [5, 6, 1], [8, 4, 5]));
A.scenario('No common node', 'separate lists', () => run([2, 6, 4], [1, 5], []));
''',
)], },
518: {"variants": [dict(
name="Recursion over the coins",
idea="Use the current coin once more, or go to the next one.",
approach=r'''
**Two choices.** By never returning to an earlier coin, each combination is counted in only one order. The same pair of coin and rest is solved many times.

* Time: **O(2^(c + a))** — `c` coins and amount `a`, with two calls per step.
* Space: **O(c + a)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class CoinChangeII {

    public int change(int amount, int[] coins) {
        return count(coins, 0, amount);
    }

    private int count(int[] coins, int i, int left) {
        if (left == 0) return 1;
        if (left < 0 || i == coins.length) return 0;
        return count(coins, i, left - coins[i]) + count(coins, i + 1, left);
    }
}
''',
trace=r'''
function run(t, C) {
  let n = 0; const P = [], O = []; const V = (i, l) => [A.arr('coins', C, { hl: { [i]: 'cur' } }), A.arr('used', P, { noIdx: true }), A.vars({ left: l, found: n })]; A.step(`Pay ${t}.`, V(-1, t)); const f = (i, l) => { if (!l) { n++; O.push(P.join('+') || 'nothing'); A.step(`${P.join(' + ') || 'Nothing'} is exact.`, V(-1, l), A.arr('combinations', O, { noIdx: true })); return; } if (l < 0) { A.step(`${P.join(' + ')} is too much.`, V(i, l)); return; } if (i === C.length) return; P.push(C[i]); f(i, l - C[i]); P.pop(); f(i + 1, l); }; f(0, t); A.step(`${n} combination${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Amount 5', 'coins 1, 2, 5', () => run(5, [1, 2, 5]));
A.scenario('Not payable', 'amount 3, coin 2', () => run(3, [2]));
''',
)], },
516: {"variants": [dict(
name="Recursion from both ends",
idea="Equal ends count together; otherwise, drop one of them.",
approach=r'''
**Direct translation.** For the part from `i` to `j`: equal ends belong to the palindrome and add 2. If they differ, solve the part without the left or without the right letter. The same parts appear many times.

* Time: **O(2ⁿ)** — two calls per difference.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class LongestPalindromicSubsequence {

    public int longestPalindromeSubseq(String s) {
        return longest(s, 0, s.length() - 1);
    }

    private int longest(String s, int i, int j) {
        if (i > j) return 0;
        if (i == j) return 1;
        if (s.charAt(i) == s.charAt(j)) return longest(s, i + 1, j - 1) + 2;
        return Math.max(longest(s, i + 1, j), longest(s, i, j - 1));
    }
}
''',
trace=r'''
function run(s) {
  let n = 0; const D = new Set(); A.step('Compare both ends.', A.chars('s', s)); const f = (i, j) => { n++; if (i > j) return 0; const k = s.slice(i, j + 1), old = D.has(`${i},${j}`), e = s[i] === s[j]; D.add(`${i},${j}`); A.step(`${k}: ${i === j ? 'one letter, length 1' : e ? 'equal ends, count 2' : 'different ends, try both sides'}.${old ? ' This part was already solved.' : ''}`, A.chars('s', s, { range: [i, j], hl: { [i]: e ? 'ok' : 'bad', [j]: e ? 'ok' : 'bad' } }), A.vars({ calls: n })); if (i === j) return 1; return e ? f(i + 1, j - 1) + 2 : Math.max(f(i + 1, j), f(i, j - 1)); }; const r = f(0, s.length - 1); A.step(`Length ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('One foreign letter', '"bbbab"', () => run('bbbab'));
A.scenario('Pair in the middle', '"cbbd"', () => run('cbbd'));
''',
)], },
1046: {"variants": [dict(
name="Sort again each time",
idea="Sort the stones, smash the two last ones, and repeat.",
approach=r'''
**Simulation.** After sorting, the two heaviest stones are at the end. Only one new stone comes in per round, but the list is sorted again.

* Time: **O(n² log n)** — up to `n` rounds with sorting; nearly sorted lists are faster in practice.
* Space: **O(n)** — the list.
''',
tc="n2", sc="n",
java=r'''
public class LastStoneWeight {

    public int lastStoneWeight(int[] stones) {
        List<Integer> list = new ArrayList<>();
        for (int stone : stones) list.add(stone);
        while (list.size() > 1) {
            Collections.sort(list);
            int rest = list.removeLast() - list.removeLast();
            if (rest > 0) list.add(rest);
        }
        return list.isEmpty() ? 0 : list.getFirst();
    }
}
''',
trace=r'''
function run(a) {
  a = a.slice(); A.step('Take the two heaviest stones each time.', A.arr('stones', a)); while (a.length > 1) { a.sort((x, y) => x - y); const n = a.length, r = a[n - 1] - a[n - 2]; A.step(`Sorted. ${a[n - 1]} meets ${a[n - 2]}: ${r ? `${r} is left` : 'both disappear'}.`, A.arr('stones', a, { hl: { [n - 1]: 'cur', [n - 2]: 'cur' } })); a.splice(n - 2, 2); if (r) a.push(r); A.step(r ? `Append ${r}.` : 'Nothing is appended.', A.arr('stones', a, { hl: r ? { [a.length - 1]: 'ok' } : {} })); } A.step(a.length ? `The last stone weighs ${a[0]}.` : 'No stone is left.', A.text('Result', a[0] || 0, 'ok'));
}
A.scenario('Six stones', '[2,7,4,1,8,1]', () => run([2, 7, 4, 1, 8, 1]));
A.scenario('Two equal stones', '[3,3]', () => run([3, 3]));
''',
)], },
16: {"variants": [dict(
name="Test all triples",
idea="Compute every sum of three numbers and keep the closest one.",
approach=r'''
**Brute force.** No order is needed, and an exact hit cannot be improved.

* Time: **O(n³)** — all groups of three.
* Space: **O(1)**
''',
tc="n3", sc="1",
java=r'''
public class ThreeSumClosest {

    public int threeSumClosest(int[] nums, int target) {
        int n = nums.length, best = nums[0] + nums[1] + nums[2];
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    int sum = nums[i] + nums[j] + nums[k];
                    if (Math.abs(sum - target) < Math.abs(best - target)) best = sum;
                }
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a, t) {
  let b = null; A.step(`Which sum is closest to ${t}?`, A.arr('nums', a)); const n = a.length; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) { const s = a[i] + a[j] + a[k], d = Math.abs(s - t), o = b === null || d < Math.abs(b - t); if (o) b = s; A.step(`${a[i]} + ${a[j]} + ${a[k]} = ${s}, distance ${d}${o ? ', the closest so far' : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad', [k]: o ? 'ok' : 'bad' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[-1,2,1,-4], target 1', () => run([-1, 2, 1, -4], 1));
A.scenario('Five numbers', '[4,0,5,-5,3], target 6', () => run([4, 0, 5, -5, 3], 6));
''',
)], },
485: {"variants": [dict(
name="Count from each index",
idea="Start at every index and count until a zero appears.",
approach=r'''
**Brute force.** The ones in a block are counted again for each start inside the block.

* Time: **O(n²)** — for an array of ones only.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaxConsecutiveOnes {

    public int findMaxConsecutiveOnes(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int end = start;
            while (end < nums.length && nums[end] == 1) end++;
            best = Math.max(best, end - start);
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('Count the ones from every start.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let e = i; while (a[e] === 1) e++; const n = e - i > b; b = Math.max(b, e - i); A.step(`From ${i}: ${e - i} one${e - i === 1 ? '' : 's'}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(e - i).keys()].map(k => [i + k, n ? 'ok' : 'sel'])), ...(e < a.length ? { [e]: 'bad' } : {}) } }), A.vars({ best: b })); } A.step(`Longest block: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two blocks', '[1,1,0,1,1,1]', () => run([1, 1, 0, 1, 1, 1]));
A.scenario('No one', '[0,0,0]', () => run([0, 0, 0]));
''',
)], },
496: {"variants": [dict(
name="Search and look right",
idea="Find each number in nums2 and go right until a larger one appears.",
approach=r'''
**Brute force.** Two loops in a row: first find the position, then the next larger number.

* Time: **O(m · n)** — one pass over `nums2` per number.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class NextGreaterElementI {

    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        int[] out = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) {
            int j = 0;
            while (nums2[j] != nums1[i]) j++;
            while (j < nums2.length && nums2[j] <= nums1[i]) j++;
            out[i] = j < nums2.length ? nums2[j] : -1;
        }
        return out;
    }
}
''',
trace=r'''
function run(a, b) {
  const R = a.map(() => ''); A.step('Find each number in nums2 first.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const p = b.indexOf(x); let j = p; while (j < b.length && b[j] <= x) j++; const f = j < b.length; R[i] = f ? b[j] : -1; A.step(`${x} is at ${p}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('nums2', b, { hl: { [p]: 'cur' } })); A.step(f ? `The next larger number is ${b[j]}.` : 'No larger number follows.', A.arr('nums2', b, { range: [p, Math.min(j, b.length - 1)], hl: { [p]: 'cur', ...(f ? { [j]: 'ok' } : {}) } }), A.arr('result', R, { hl: { [i]: f ? 'ok' : 'bad' } })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Three questions', '[4,1,2] in [1,3,4,2]', () => run([4, 1, 2], [1, 3, 4, 2]));
''',
)], },
680: {"variants": [dict(
name="Delete each letter once",
idea="Test the text itself and all texts with one letter less.",
approach=r'''
**Brute force.** Build each shortened text and compare it with its reverse.

* Time: **O(n²)** — `n` texts with a comparison each.
* Space: **O(n)** — one shortened text.
''',
tc="n2", sc="n",
java=r'''
public class ValidPalindromeII {

    public boolean validPalindrome(String s) {
        if (isPalindrome(s)) return true;
        for (int i = 0; i < s.length(); i++)
            if (isPalindrome(s.substring(0, i) + s.substring(i + 1))) return true;
        return false;
    }

    private boolean isPalindrome(String text) {
        return new StringBuilder(text).reverse().toString().equals(text);
    }
}
''',
trace=r'''
function run(s) {
  const p = t => t === [...t].reverse().join(''); const o = p(s); A.step('First test the whole text.', A.chars('s', s)); A.step(o ? `${s} is a palindrome.` : `${s} is no palindrome.`, A.chars('s', s), A.text('reversed', [...s].reverse().join(''))); if (o) { A.step('No deletion is needed.', A.vars({ deleted: 0 })); A.step('Possible.', A.text('Result', true, 'ok')); return; } for (let i = 0; i < s.length; i++) { const t = s.slice(0, i) + s.slice(i + 1), q = p(t); A.step(`Without ${s[i]} at ${i}: ${t} is ${q ? 'a' : 'no'} palindrome.`, A.chars('s', s, { hl: { [i]: q ? 'ok' : 'bad' } }), A.text('text', t, q ? 'ok' : 'bad')); if (q) { A.step('Possible.', A.text('Result', true, 'ok')); return; } } A.step('No deletion helps.', A.text('Result', false, 'bad'));
}
A.scenario('One deletion', '"abca"', () => run('abca'));
A.scenario('Impossible', '"abc"', () => run('abc'));
A.scenario('Already a palindrome', '"aba"', () => run('aba'));
''',
)], },
876: {"variants": [dict(
name="Count first",
idea="Count the nodes, then walk half of the way again.",
approach=r'''
**Two passes.** The middle is at index `n / 2`; for an even length, this is the second middle node, as required.

* Time: **O(n)** — one and a half passes.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class MiddleOfLinkedList {

    public ListNode middleNode(ListNode head) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode middle = head;
        for (int i = 0; i < n / 2; i++) middle = middle.next;
        return middle;
    }
}
''',
trace=r'''
function run(L) {
  const n = L.length, m = n >> 1; A.step('Count the nodes first.', A.list('list', L)); L.forEach((x, i) => A.step(`Node ${x}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.vars({ count: i + 1 }))); A.step(`${n} nodes: walk ${m} steps from the front.`, A.list('list', L, { hl: { 0: 'cur' } })); for (let i = 1; i <= m; i++) A.step(`Step ${i}.`, A.list('list', L, { hl: { [i]: i === m ? 'ok' : 'cur' } })); A.step('Return the list from here on.', A.list('Result', L.slice(m)));
}
A.scenario('Even length', 'six nodes', () => run([1, 2, 3, 4, 5, 6]));
A.scenario('Odd length', 'five nodes', () => run([1, 2, 3, 4, 5]));
''',
)], },
130: {"variants": [dict(
name="Test each region",
idea="Collect a region completely, and capture it if it never touched the border.",
approach=r'''
**One search per region.** A breadth-first search collects the cells of a region and notes whether one of them is on the border. The decision is possible only after the whole region is known. Marks avoid a second visit.

* Time: **O(m · n)** — each cell is collected at most once.
* Space: **O(m · n)** — marks and one region.
''',
tc="n2", sc="n",
java=r'''
public class SurroundedRegions {

    public void solve(char[][] board) {
        int m = board.length, n = board[0].length;
        boolean[][] seen = new boolean[m][n];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) if (board[r][c] == 'O' && !seen[r][c]) check(board, seen, r, c);
    }

    private void check(char[][] board, boolean[][] seen, int startRow, int startColumn) {
        int m = board.length, n = board[0].length;
        List<int[]> region = new ArrayList<>(List.of(new int[]{startRow, startColumn}));
        seen[startRow][startColumn] = true;
        boolean border = false;
        for (int i = 0; i < region.size(); i++) {
            int r = region.get(i)[0], c = region.get(i)[1];
            if (r == 0 || c == 0 || r == m - 1 || c == n - 1) border = true;
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int a = r + d[0], b = c + d[1];
                if (a < 0 || b < 0 || a == m || b == n || board[a][b] != 'O' || seen[a][b]) continue;
                seen[a][b] = true;
                region.add(new int[]{a, b});
            }
        }
        if (!border) for (int[] cell : region) board[cell[0]][cell[1]] = 'X';
    }
}
''',
trace=r'''
function run(B) {
  const G = B.map(r => [...r]), m = G.length, n = G[0].length, S = {}; A.step('Collect each region of O.', A.grid('board', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { if (G[r][c] !== 'O' || S[`${r},${c}`]) continue; const R = [[r, c]]; S[`${r},${c}`] = 1; let e = false; for (let i = 0; i < R.length; i++) { const [x, y] = R[i], b = !x || !y || x === m - 1 || y === n - 1; if (b) e = true; for (const [p, q] of [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]]) if (G[p]?.[q] === 'O' && !S[`${p},${q}`]) { S[`${p},${q}`] = 1; R.push([p, q]); } A.step(`Collect (${x}, ${y})${b ? ': it is on the border' : ''}.`, A.grid('board', G, { hl: { ...Object.fromEntries(R.map(k => [k.join(','), 'sel'])), [`${x},${y}`]: b ? 'alt' : 'cur' } }), A.vars({ 'touches the border': e })); } const H = Object.fromEntries(R.map(k => [k.join(','), e ? 'ok' : 'bad'])); if (!e) R.forEach(([x, y]) => (G[x][y] = 'X')); A.step(e ? 'The region touches the border and stays.' : 'The region is surrounded: capture it.', A.grid('board', G, { hl: H })); } A.step('All regions are decided.', A.grid('Result', G));
}
A.scenario('One region is captured', '4 × 4 board', () => run(['XXXX', 'XOOX', 'XXOX', 'XOXX']));
A.scenario('Region with an exit', '4 × 5 board', () => run(['XXXXX', 'XOOXX', 'XXOOO', 'XOXXX']));
''',
)], },
918: {"variants": [dict(
name="All starts and lengths",
idea="Begin at each number and go at most once around.",
approach=r'''
**Brute force.** The remainder `% n` continues at the front. A part may contain every number at most once, so its length ends at `n`.

* Time: **O(n²)** — `n` starts with `n` lengths.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class MaximumCircularSubarray {

    public int maxSubarraySumCircular(int[] nums) {
        int n = nums.length, best = nums[0];
        for (int start = 0; start < n; start++) {
            int sum = 0;
            for (int length = 0; length < n; length++) {
                sum += nums[(start + length) % n];
                best = Math.max(best, sum);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length; let b = a[0]; A.step('The first number follows after the last one.', A.arr('nums', a)); for (let i = 0; i < n; i++) { let s = 0; for (let l = 0; l < n; l++) { s += a[(i + l) % n]; const m = s > b || (!i && !l); b = Math.max(b, s); A.step(`Start ${i}, length ${l + 1}: sum ${s}${m ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(l + 1).keys()].map(k => [(i + k) % n, m ? 'ok' : 'sel'])), [i]: 'cur' } }), A.vars({ best: b })); } } A.step(`Largest sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Around the end', '[5,-3,5]', () => run([5, -3, 5]));
A.scenario('Only negative numbers', '[-3,-2,-3]', () => run([-3, -2, -3]));
''',
)], },
131: {"variants": [dict(
name="All cuts as bits",
idea="Each gap is cut or not; test the parts of every combination.",
approach=r'''
**Brute force.** `n` letters have `n - 1` gaps, so there are 2ⁿ⁻¹ ways to cut. The highest bit stands for the first gap, and a set bit means no cut, so counting down brings short first parts to the front.

* Time: **O(n · 2ⁿ)** — all ways, each tested in linear time.
* Space: **O(n)** — the parts of one way, besides the result.
''',
tc="exp", sc="n",
java=r'''
public class PalindromePartitioning {

    public List<List<String>> partition(String s) {
        int gaps = s.length() - 1;
        List<List<String>> out = new ArrayList<>();
        for (int cuts = (1 << gaps) - 1; cuts >= 0; cuts--) {
            List<String> parts = new ArrayList<>();
            int start = 0;
            for (int i = 0; i <= gaps; i++) {
                if (i < gaps && (cuts >> (gaps - 1 - i) & 1) == 0) continue;
                parts.add(s.substring(start, i + 1));
                start = i + 1;
            }
            if (parts.stream().allMatch(p -> new StringBuilder(p).reverse().toString().equals(p))) out.add(parts);
        }
        return out;
    }
}
''',
trace=r'''
function run(s) {
  const g = s.length - 1, O = []; A.step(`${g} gaps, so ${2 ** g} ways to cut.`, A.chars('s', s)); for (let c = 2 ** g - 1; c >= 0; c--) { const P = []; let b = 0; for (let i = 0; i <= g; i++) if (i === g || (c >> (g - 1 - i)) & 1) { P.push(s.slice(b, i + 1)); b = i + 1; } const x = P.findIndex(p => p !== [...p].reverse().join('')), o = x < 0; if (o) O.push(P.join(' | ')); A.step(o ? `${P.join(' | ')}: all parts are palindromes.` : `${P.join(' | ')}: ${P[x]} is no palindrome.`, A.arr('parts', P, { hl: o ? Object.fromEntries(P.map((_, i) => [i, 'ok'])) : { [x]: 'bad' } }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} way${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two ways', '"aab"', () => run('aab'));
A.scenario('Four letters', '"abba"', () => run('abba'));
''',
)], },
115: {"variants": [dict(
name="Recursion",
idea="Use the current letter of s for t, or skip it.",
approach=r'''
**Direct translation.** If all letters of `t` are found, one way is complete. Equal letters allow both choices, different ones only skipping. The same pairs of rests are counted many times.

* Time: **O(2^m)** — `m` is the length of `s`.
* Space: **O(m)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class DistinctSubsequences {

    public int numDistinct(String s, String t) {
        return count(s, 0, t, 0);
    }

    private int count(String s, int i, String t, int j) {
        if (j == t.length()) return 1;
        if (s.length() - i < t.length() - j) return 0;
        int ways = count(s, i + 1, t, j);
        if (s.charAt(i) == t.charAt(j)) ways += count(s, i + 1, t, j + 1);
        return ways;
    }
}
''',
trace=r'''
function run(s, t) {
  let n = 0; const P = []; const V = (i, c, j) => [A.chars('s', s, { hl: { ...Object.fromEntries(P.map(k => [k, 'sel'])), [i]: c } }), A.chars('t', t, { hl: { [j]: 'cur' } }), A.vars({ found: n })]; A.step('Go through s and look for the letters of t.', V(-1, 'cur', 0)); const f = (i, j) => { if (j === t.length) { n++; A.step(`Indices ${P.join(', ')} spell ${t}.`, A.chars('s', s, { hl: Object.fromEntries(P.map(k => [k, 'ok'])) }), A.vars({ found: n })); return; } if (s.length - i < t.length - j) { A.step(`Too few letters are left for ${t.slice(j)}.`, V(-1, 'cur', j)); return; } if (s[i] === t[j]) { A.step(`${s[i]} at ${i} fits: use it or skip it.`, V(i, 'cur', j)); P.push(i); f(i + 1, j + 1); P.pop(); } f(i + 1, j); }; f(0, 0); A.step(`${n} way${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Three choices for one pair', '"rabbbit", "rabbit"', () => run('rabbbit', 'rabbit'));
A.scenario('Letters spread out', '"babgbag", "bag"', () => run('babgbag', 'bag'));
''',
)], },
309: {"variants": [dict(
name="Recursion over the days",
idea="On each day, trade or wait, and skip one day after a sale.",
approach=r'''
**Two states.** With a share in hand, sell it and continue the day after tomorrow, or keep it. Without one, buy or wait. The same day with the same state is examined many times.

* Time: **O(2ⁿ)** — two choices per day.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class StockWithCooldown {

    public int maxProfit(int[] prices) {
        return best(prices, 0, false);
    }

    private int best(int[] prices, int day, boolean share) {
        if (day >= prices.length) return 0;
        int wait = best(prices, day + 1, share);
        int trade = share ? prices[day] + best(prices, day + 2, false) : -prices[day] + best(prices, day + 1, true);
        return Math.max(wait, trade);
    }
}
''',
trace=r'''
function run(P) {
  const n = P.length; let c = 0; A.step('Decide day by day.', A.arr('prices', P)); const f = (d, s) => { c++; if (d >= n) return [0, []]; const [w, W] = f(d + 1, s), [y, Y] = s ? f(d + 2, false) : f(d + 1, true), t = (s ? P[d] : -P[d]) + y, o = t > w, r = o ? [t, [[d, s ? 'sell' : 'buy'], ...Y]] : [w, W]; if (d >= n - 3 || d === 0) A.step(`Day ${d} ${s ? 'with' : 'without'} a share: waiting brings ${w}, ${s ? 'selling' : 'buying'} brings ${t}. Best ${r[0]}.`, A.arr('prices', P, { range: [d, n - 1], hl: { [d]: 'cur', ...Object.fromEntries(r[1].map(([k, a]) => [k, a === 'buy' ? 'sel' : 'ok'])) } }), A.vars({ calls: c })); return r; }; const [v, L] = f(0, false); A.step(L.length ? `Best plan: ${L.map(([d, a]) => `${a} on day ${d}`).join(', ')}.` : 'It is best not to trade.', A.arr('prices', P, { hl: Object.fromEntries(L.map(([d, a]) => [d, a === 'buy' ? 'sel' : 'ok'])) })); A.step(`Largest profit ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Two trades with a pause', '[1,2,3,0,2]', () => run([1, 2, 3, 0, 2]));
A.scenario('One trade', '[2,1,4]', () => run([2, 1, 4]));
''',
)], },
337: {"variants": [dict(
name="Recursion with grandchildren",
idea="Rob a node and its grandchildren, or both children's subtrees.",
approach=r'''
**Direct translation.** If a house is robbed, its children are forbidden, so continue with the grandchildren. Otherwise, add the best results of both children. The grandchildren are solved twice each time: once directly and once through their parents.

* Time: **O(2ʰ · n)** — in the worst case, the repeated calls double with each level.
* Space: **O(h)** — recursion depth, up to `n` for a chain.
''',
tc="exp", sc="n",
java=r'''
public class HouseRobberIII {

    public int rob(TreeNode root) {
        if (root == null) return 0;
        int with = root.val;
        if (root.left != null) with += rob(root.left.left) + rob(root.left.right);
        if (root.right != null) with += rob(root.right.left) + rob(root.right.right);
        return Math.max(with, rob(root.left) + rob(root.right));
    }
}
''',
trace=r'''
function run(V) {
  const R = A.mkTree(V); let c = 0; const g = x => { if (!x) return [0, []]; c++; let w = x.val, W = [x.id]; for (const k of [x.left, x.right]) if (k) for (const e of [k.left, k.right]) { const [v, I] = g(e); w += v; W.push(...I); } const [a, P] = g(x.left), [b, Q] = g(x.right); return w > a + b ? [w, W, w, a + b] : [a + b, [...P, ...Q], w, a + b]; }; A.step('Compare robbing a node with leaving it.', A.tree('tree', R)); const f = x => { if (!x) return; f(x.left); f(x.right); const [v, I, w, o] = g(x); A.step(`Node ${x.val}: with it ${w}, without it ${o}. Best ${v}.`, A.tree('tree', R, { hl: { [x.id]: 'cur', ...Object.fromEntries(I.map(i => [i, 'ok'])) } })); }; f(R); c = 0; const r = g(R); A.step(`The recursion from the root alone needs ${c} calls on nodes.`, A.vars({ calls: c })); A.step(`Largest sum ${r[0]}.`, A.tree('tree', R, { hl: Object.fromEntries(r[1].map(i => [i, 'ok'])) }), A.text('Result', r[0], 'ok'));
}
A.scenario('Leave the root', '[3,4,5,1,3,null,1]', () => run([3, 4, 5, 1, 3, null, 1]));
A.scenario('Rob the root', '[3,2,3,null,3,null,1]', () => run([3, 2, 3, null, 3, null, 1]));
''',
)], },
}
