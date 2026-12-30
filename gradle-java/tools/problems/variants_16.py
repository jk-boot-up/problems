"""Further approaches for problems of the first 50 batches."""
VARIANTS = {
24: {"variants": [dict(
name="Recursion",
idea="Swap the first two nodes and let a call handle the rest.",
approach=r'''
**Pair plus solved rest.** The second node becomes the new head and points to the first. The first one points to the result for everything behind the pair. With fewer than two nodes, nothing changes.

* Time: **O(n)** — one call per pair.
* Space: **O(n)** — recursion depth `n / 2`.
''',
tc="n", sc="n",
java=r'''
public class SwapNodesInPairs {

    public ListNode swapPairs(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode second = head.next;
        head.next = swapPairs(second.next);
        second.next = head;
        return second;
    }
}
''',
trace=r'''
function run(L) {
  const n = L.length, K = []; A.step('Take two nodes per call.', A.list('list', L)); let i = 0; for (; i + 1 < n; i += 2) { K.push(`${L[i]}, ${L[i + 1]}`); A.step(`${L[i]} and ${L[i + 1]} wait until the rest is solved.`, A.list('list', L, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.stack('open calls', K.slice())); } let R = L.slice(i); A.step(R.length ? `${R[0]} is alone: return it.` : 'The end: return nothing.', A.list('solved rest', R), A.stack('open calls', K.slice())); for (i -= 2; i >= 0; i -= 2) { K.pop(); R = [L[i + 1], L[i], ...R]; A.step(`${L[i + 1]} points to ${L[i]}, and ${L[i]} to the solved rest.`, A.list('solved rest', R, { hl: { 0: 'ok', 1: 'ok' } }), A.stack('open calls', K.slice())); } A.step('Done.', A.list('Result', R));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
A.scenario('Four nodes', '1→2→3→4', () => run([1, 2, 3, 4]));
''',
)], },
240: {"variants": [dict(
name="Binary search in each row",
idea="Every row is sorted, so search each one on its own.",
approach=r'''
**Row by row.** A row can be skipped if its first number is too large; then all following rows are too large as well. The sorted columns are used only for this end condition.

* Time: **O(m · log n)** — one binary search per row.
* Space: **O(1)**
''',
tc="nlogn", sc="1",
java=r'''
public class Search2DMatrixII {

    public boolean searchMatrix(int[][] matrix, int target) {
        for (int[] row : matrix) {
            if (row[0] > target) return false;
            if (Arrays.binarySearch(row, target) >= 0) return true;
        }
        return false;
    }
}
''',
trace=r'''
function run(M, t) {
  A.step(`Search ${t} in each row.`, A.grid('matrix', M)); for (let r = 0; r < M.length; r++) { if (M[r][0] > t) { A.step(`Row ${r} begins with ${M[r][0]}: this and all later rows are too large.`, A.grid('matrix', M, { hl: { [`${r},0`]: 'bad' } })); break; } let l = 0, h = M[r].length - 1; while (l <= h) { const m = (l + h) >> 1, v = M[r][m], H = {}; for (let c = l; c <= h; c++) H[`${r},${c}`] = 'sel'; H[`${r},${m}`] = v === t ? 'ok' : 'cur'; A.step(`Row ${r}, column ${m}: ${v} ${v === t ? 'is the target' : v < t ? 'is too small, go right' : 'is too large, go left'}.`, A.grid('matrix', M, { hl: H })); if (v === t) { A.step('Present.', A.text('Result', true, 'ok')); return; } if (v < t) l = m + 1; else h = m - 1; } } A.step('No row contains it.', A.text('Result', false, 'bad'));
}
const M = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]];
A.scenario('Present', 'target = 14', () => run(M, 14));
A.scenario('Absent', 'target = 0', () => run(M, 0));
''',
)], },
973: {"variants": [dict(
name="Sort all points",
idea="Order the points by distance and take the first k.",
approach=r'''
**Library sort.** The root of the distance is not needed: comparing the squares gives the same order.

* Time: **O(n log n)** — sorting all points.
* Space: **O(n)** — a copy of the array.
''',
tc="nlogn", sc="n",
java=r'''
public class KClosestPoints {

    public int[][] kClosest(int[][] points, int k) {
        int[][] sorted = points.clone();
        Arrays.sort(sorted, Comparator.comparingInt(p -> p[0] * p[0] + p[1] * p[1]));
        return Arrays.copyOf(sorted, k);
    }
}
''',
trace=r'''
function run(P, k) {
  const D = P.map(p => p[0] ** 2 + p[1] ** 2), N = P.map(p => `(${p})`), Q = []; A.step('Compute the squared distances.', A.arr('points', N)); P.forEach((p, i) => { Q.push(`${N[i]}: ${D[i]}`); A.step(`${N[i]}: ${p[0] ** 2} + ${p[1] ** 2} = ${D[i]}.`, A.arr('points', N, { hl: { [i]: 'cur' } }), A.arr('point: squared distance', Q)); }); const I = P.map((_, i) => i).sort((a, b) => D[a] - D[b]); A.step('Sort by distance.', A.arr('sorted', I.map(i => Q[i]), { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'ok'])) })); A.step(`Take the first ${k}.`, A.arr('Result', I.slice(0, k).map(i => N[i])));
}
A.scenario('Two of four', 'k = 2', () => run([[3, 3], [5, -1], [-2, 4], [1, 1]], 2));
''',
)], "after": [dict(
name="Quickselect",
idea="Split by a pivot distance and continue only on the side with position k.",
approach=r'''
**Partition.** Move points that are closer than the pivot to the front. If the pivot lands at position `k`, the first `k` points are the closest ones. Otherwise, only one side is examined further. The order inside does not matter.

* Time: **O(n)** — on average with a random pivot; O(n²) in the worst case.
* Space: **O(1)** — the points are swapped in the array.
''',
tc="n", sc="1",
java=r'''
public class KClosestPoints {

    public int[][] kClosest(int[][] points, int k) {
        int left = 0, right = points.length - 1;
        Random random = new Random(1);
        while (left < right) {
            swap(points, left + random.nextInt(right - left + 1), right);
            int pivot = distance(points[right]), next = left;
            for (int i = left; i < right; i++) if (distance(points[i]) < pivot) swap(points, i, next++);
            swap(points, next, right);
            if (next == k) break;
            if (next < k) left = next + 1;
            else right = next - 1;
        }
        return Arrays.copyOf(points, k);
    }

    private int distance(int[] p) {
        return p[0] * p[0] + p[1] * p[1];
    }

    private void swap(int[][] a, int i, int j) {
        int[] t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
''',
trace=r'''
function run(P, k) {
  const a = P.map(p => ({ n: `(${p})`, d: p[0] ** 2 + p[1] ** 2 })), V = (l, r, h) => A.arr('point: squared distance', a.map(x => `${x.n}: ${x.d}`), { range: [l, r], hl: h }); let l = 0, r = a.length - 1; A.step(`Bring the ${k} closest points to the front.`, V(l, r, {})); while (l < r) { const p = a[r].d; let q = l; A.step(`Pivot ${a[r].n} with distance ${p} (here always the last one).`, V(l, r, { [r]: 'alt' })); for (let i = l; i < r; i++) if (a[i].d < p) { [a[i], a[q]] = [a[q], a[i]]; q++; } [a[q], a[r]] = [a[r], a[q]]; A.step(`Closer points move to the front, the pivot lands at ${q}.`, V(l, r, { ...Object.fromEntries([...Array(q - l).keys()].map(i => [l + i, 'sel'])), [q]: 'ok' })); if (q === k) break; if (q < k) { l = q + 1; A.step(`${q} is before ${k}: continue on the right.`, V(l, r, {})); } else { r = q - 1; A.step(`${q} is after ${k}: continue on the left.`, V(l, r, {})); } } A.step(`The first ${k} are the closest.`, A.arr('Result', a.slice(0, k).map(x => x.n)));
}
A.scenario('Two of five', 'k = 2', () => run([[3, 3], [5, -1], [-2, 4], [1, 1], [0, 4]], 2));
A.scenario('Three of six', 'k = 3', () => run([[1, 0], [6, 0], [2, 2], [5, 5], [0, 3], [4, 1]], 3));
''',
)], },
605: {"variants": [dict(
name="Count the gaps",
idea="A gap of empty places has room for a number that follows directly from its length.",
approach=r'''
**Formula per gap.** Between two flowers, a gap of `z` empty places has room for `(z - 1) / 2` new flowers. At the edges, there is no neighbour outside: imagine one more empty place there, so that `z` grows by 1. Starting with `z = 1` and adding 1 at the end covers both edges.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class CanPlaceFlowers {

    public boolean canPlaceFlowers(int[] flowerbed, int n) {
        int empty = 1, room = 0;
        for (int place : flowerbed) {
            if (place == 0) {
                empty++;
            } else {
                room += (empty - 1) / 2;
                empty = 0;
            }
        }
        room += empty / 2;
        return room >= n;
    }
}
''',
trace=r'''
function run(F, n) {
  let e = 1, r = 0; A.step('Imagine an empty place before the first one.', A.arr('flowerbed', F), A.vars({ empty: e, room: r })); F.forEach((x, i) => { if (!x) { e++; A.step(`Empty: ${e} in this gap.`, A.arr('flowerbed', F, { hl: { [i]: 'cur' } }), A.vars({ empty: e, room: r })); } else { const g = e ? Math.floor((e - 1) / 2) : 0; r += g; A.step(`A flower ends the gap: (${e} - 1) / 2 gives room for ${g}.`, A.arr('flowerbed', F, { hl: { [i]: 'ok' } }), A.vars({ empty: e, room: r })); e = 0; } }); const g = Math.floor(e / 2); r += g; A.step(`The last gap with ${e} and one imagined place: room for ${g}.`, A.arr('flowerbed', F), A.vars({ room: r, n })); const o = r >= n; A.step(`Room for ${r}, wanted ${n}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Two flowers at the edges', '[0,0,1,0,0], n = 2', () => run([0, 0, 1, 0, 0], 2));
A.scenario('Not enough room', '[1,0,0,0,1], n = 2', () => run([1, 0, 0, 0, 1], 2));
''',
)], },
349: {"variants": [dict(
name="Compare everything",
idea="Search each number of the first array in the second and skip repeated results.",
approach=r'''
**Brute force.** Before adding a number, check that it is not in the result yet.

* Time: **O(m · n)** — one search per number.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class IntersectionOfTwoArrays {

    public int[] intersection(int[] nums1, int[] nums2) {
        int[] out = new int[Math.min(nums1.length, nums2.length)];
        int size = 0;
        for (int x : nums1) if (!contains(out, size, x) && contains(nums2, nums2.length, x)) out[size++] = x;
        return Arrays.copyOf(out, size);
    }

    private boolean contains(int[] a, int length, int x) {
        for (int i = 0; i < length; i++) if (a[i] == x) return true;
        return false;
    }
}
''',
trace=r'''
function run(a, b) {
  const O = []; A.step('Search each number of nums1 in nums2.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const k = O.includes(x), j = b.indexOf(x), o = !k && j >= 0; if (o) O.push(x); A.step(k ? `${x} is already in the result.` : o ? `${x} is in nums2 at ${j}.` : `${x} is not in nums2.`, A.arr('nums1', a, { hl: { [i]: k ? 'alt' : o ? 'ok' : 'bad' } }), A.arr('nums2', b, { hl: o ? { [j]: 'ok' } : {} }), A.arr('result', O, { noIdx: true })); }); A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Repeated numbers', '[4,9,5] and [9,4,9,8,4]', () => run([4, 9, 5], [9, 4, 9, 8, 4]));
A.scenario('Same number again', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
''',
), dict(
name="Sort and walk together",
idea="Two pointers move through both sorted arrays.",
approach=r'''
**Merge pattern.** The smaller number cannot be in the other array any more, so its pointer moves on. Equal numbers are a hit; it counts only if it differs from the last result.

* Time: **O(m log m + n log n)** — sorting; the walk is linear.
* Space: **O(m + n)** — sorted copies.
''',
tc="nlogn", sc="n",
java=r'''
public class IntersectionOfTwoArrays {

    public int[] intersection(int[] nums1, int[] nums2) {
        int[] a = nums1.clone(), b = nums2.clone();
        Arrays.sort(a);
        Arrays.sort(b);
        int[] out = new int[Math.min(a.length, b.length)];
        int size = 0;
        for (int i = 0, j = 0; i < a.length && j < b.length; ) {
            if (a[i] < b[j]) {
                i++;
            } else if (a[i] > b[j]) {
                j++;
            } else {
                if (size == 0 || out[size - 1] != a[i]) out[size++] = a[i];
                i++;
                j++;
            }
        }
        return Arrays.copyOf(out, size);
    }
}
''',
trace=r'''
function run(a, b) {
  a = a.slice().sort((x, y) => x - y); b = b.slice().sort((x, y) => x - y); const O = []; let i = 0, j = 0; A.step('Sort both arrays.', A.arr('nums1', a), A.arr('nums2', b)); while (i < a.length && j < b.length) { const x = a[i], y = b[j], e = x === y, n = e && O.at(-1) !== x; if (n) O.push(x); A.step(e ? `${x} on both sides${n ? '' : ', but it is known'}.` : `${Math.min(x, y)} is smaller: move this pointer.`, A.arr('nums1', a, { hl: { [i]: e ? 'ok' : x < y ? 'bad' : 'cur' } }), A.arr('nums2', b, { hl: { [j]: e ? 'ok' : y < x ? 'bad' : 'cur' } }), A.arr('result', O, { noIdx: true })); if (x <= y) i++; if (y <= x) j++; } A.step('One array is finished.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Repeated numbers', '[4,9,5] and [9,4,9,8,4]', () => run([4, 9, 5], [9, 4, 9, 8, 4]));
A.scenario('One common number', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
''',
)], },
503: {"variants": [dict(
name="Walk around for each number",
idea="Go right from every index, around the end, until a larger number appears.",
approach=r'''
**Brute force.** The remainder `% n` continues at the front after the last index. After `n - 1` steps, every other number was seen.

* Time: **O(n²)** — up to `n` steps per number.
* Space: **O(1)** — besides the result.
''',
tc="n2", sc="1",
java=r'''
public class NextGreaterElementII {

    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            out[i] = -1;
            for (int step = 1; step < n; step++) {
                int next = nums[(i + step) % n];
                if (next > nums[i]) {
                    out[i] = next;
                    break;
                }
            }
        }
        return out;
    }
}
''',
trace=r'''
function run(a) {
  const n = a.length, R = a.map(() => ''); A.step('After the last number, the first one follows.', A.arr('nums', a)); a.forEach((x, i) => { let s = 1; const H = {}; while (s < n && a[(i + s) % n] <= x) { H[(i + s) % n] = 'sel'; s++; } const f = s < n, j = (i + s) % n; R[i] = f ? a[j] : -1; if (f) H[j] = 'ok'; A.step(f ? `${x} at ${i}: ${a[j]} at ${j} is larger${j < i ? ', found after the turn' : ''}.` : `${x} at ${i}: no number is larger.`, A.arr('nums', a, { hl: { ...H, [i]: 'cur' } }), A.arr('next greater', R, { hl: { [i]: f ? 'ok' : 'bad' } })); }); A.step('All numbers.', A.arr('Result', R));
}
A.scenario('Around the end', '[1,2,3,4,3]', () => run([1, 2, 3, 4, 3]));
A.scenario('Falling numbers', '[5,3,2]', () => run([5, 3, 2]));
''',
)], },
415: {"variants": [dict(
name="Pad with zeros first",
idea="Make both texts equally long, then fill an array from the right.",
approach=r'''
**Same length.** Leading zeros do not change a number. With equal lengths, one index is enough and no conditions are needed. The array has one more place for the last carry.

* Time: **O(max(m, n))** — one step per place.
* Space: **O(max(m, n))** — padded texts and the array.
''',
tc="n", sc="n",
java=r'''
public class AddStrings {

    public String addStrings(String num1, String num2) {
        int n = Math.max(num1.length(), num2.length());
        String a = "0".repeat(n - num1.length()) + num1, b = "0".repeat(n - num2.length()) + num2;
        char[] sum = new char[n + 1];
        int carry = 0;
        for (int i = n - 1; i >= 0; i--) {
            carry += a.charAt(i) - '0' + b.charAt(i) - '0';
            sum[i + 1] = (char) ('0' + carry % 10);
            carry /= 10;
        }
        sum[0] = '1';
        return carry == 1 ? new String(sum) : new String(sum, 1, n);
    }
}
''',
trace=r'''
function run(x, y) {
  const n = Math.max(x.length, y.length), a = x.padStart(n, '0'), b = y.padStart(n, '0'), S = new Array(n + 1).fill(' '); let c = 0; A.step(x.length === y.length ? 'Both have the same length.' : 'Fill up the shorter number with zeros.', A.chars('num1', a), A.chars('num2', b)); for (let i = n - 1; i >= 0; i--) { const t = +a[i] + +b[i] + c; S[i + 1] = String(t % 10); A.step(`${a[i]} + ${b[i]} + ${c} = ${t}: write ${t % 10}, carry ${t > 9 ? 1 : 0}.`, A.chars('num1', a, { hl: { [i]: 'cur' } }), A.chars('num2', b, { hl: { [i]: 'cur' } }), A.chars('sum', S, { hl: { [i + 1]: 'ok' } })); c = t > 9 ? 1 : 0; } if (c) S[0] = '1'; A.step(c ? 'The last carry takes the first place.' : 'The first place stays unused.', A.chars('sum', S)); const r = S.join('').trim(); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Different lengths', '456 + 77', () => run('456', '77'));
A.scenario('One more place', '999 + 1', () => run('999', '1'));
''',
)], },
451: {"variants": [dict(
name="Sort the characters",
idea="Count each character and sort all of them by their counts.",
approach=r'''
**Library sort.** Sort the characters of the text by descending count. Equal counts are ordered by the character itself, so that copies stay together.

* Time: **O(n log n)** — sorting all characters.
* Space: **O(n)** — the list of characters.
''',
tc="nlogn", sc="n",
java=r'''
public class FrequencySort {

    public String frequencySort(String s) {
        int[] count = new int[128];
        List<Character> letters = new ArrayList<>();
        for (char c : s.toCharArray()) {
            count[c]++;
            letters.add(c);
        }
        letters.sort((a, b) -> count[a] != count[b] ? Integer.compare(count[b], count[a]) : Integer.compare(a, b));
        StringBuilder out = new StringBuilder();
        for (char c : letters) out.append(c);
        return out.toString();
    }
}
''',
trace=r'''
function run(s) {
  const C = {}; A.step('Count the characters.', A.chars('s', s)); [...s].forEach((c, i) => { C[c] = (C[c] || 0) + 1; A.step(`${c}: ${C[c]}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('count', C, { hl: c })); }); const r = [...s].sort((a, b) => C[b] - C[a] || (a < b ? -1 : a > b ? 1 : 0)); A.step('Sort by count, equal counts by character.', A.chars('sorted', r), A.map('count', C)); A.step(`${r.join('')}.`, A.text('Result', r.join(''), 'ok'));
}
A.scenario('One letter twice', '"tree"', () => run('tree'));
A.scenario('Digits and letters', '"2a554442"', () => run('2a554442'));
''',
)], },
525: {"variants": [dict(
name="Test all parts",
idea="Keep the balance of ones and zeros for each start.",
approach=r'''
**Brute force.** A one counts +1 and a zero counts -1. Whenever the balance is 0, the part contains equally many of both.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class ContiguousArray {

    public int findMaxLength(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int balance = 0;
            for (int end = start; end < nums.length; end++) {
                balance += nums[end] == 1 ? 1 : -1;
                if (balance == 0) best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(a) {
  let b = 0; A.step('A one counts +1, a zero -1.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = 0, e = -1; const B = a.map(() => ''); for (let j = i; j < a.length; j++) { s += a[j] ? 1 : -1; B[j] = s; if (!s) e = j; } const l = e < 0 ? 0 : e - i + 1, n = l > b; b = Math.max(b, l); A.step(e < 0 ? `From ${i}: the balance never becomes 0.` : `From ${i}: balance 0 for the last time at ${e}, length ${l}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, e < 0 ? a.length - 1 : e], hl: { [i]: 'cur' } }), A.arr('balance', B, { hl: { [e]: 'ok' } }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Not the whole array', '[0,1,1,1,0,0,1]', () => run([0, 1, 1, 1, 0, 0, 1]));
A.scenario('Only ones', '[1,1,1]', () => run([1, 1, 1]));
''',
)], },
752: {"after": [dict(
name="Search from both ends",
idea="Two searches meet in the middle and see far fewer combinations.",
approach=r'''
**Bidirectional BFS.** Keep one ring of combinations around `0000` and one around the target. In each round, turn the smaller ring one step further. If a new combination lies in the other ring, the ways meet. Two small circles cover less area than one large circle.

* Time: **O(10⁴ · 8 · 4)** — in the worst case as before; usually only a small part of it.
* Space: **O(10⁴)** — visited combinations.
''',
tc="exp", sc="exp",
java=r'''
public class OpenTheLock {

    public int openLock(String[] deadends, String target) {
        MyHashSet<String> closed = new MyHashSet<>();
        for (String d : deadends) closed.add(d);
        if (closed.contains("0000") || closed.contains(target)) return -1;
        if (target.equals("0000")) return 0;
        MyHashSet<String> near = new MyHashSet<>(), far = new MyHashSet<>();
        near.add("0000");
        far.add(target);
        for (int turns = 1; !near.isEmpty() && !far.isEmpty(); turns++) {
            if (near.size() > far.size()) {
                MyHashSet<String> t = near;
                near = far;
                far = t;
            }
            MyHashSet<String> next = new MyHashSet<>();
            for (String lock : near) {
                closed.add(lock);
                for (int i = 0; i < 4; i++) {
                    for (int d : new int[]{1, 9}) {
                        char digit = (char) ('0' + (lock.charAt(i) - '0' + d) % 10);
                        String turned = lock.substring(0, i) + digit + lock.substring(i + 1);
                        if (far.contains(turned)) return turns;
                        if (!closed.contains(turned)) next.add(turned);
                    }
                }
            }
            near = next;
        }
        return -1;
    }
}
''',
trace=r'''
function run(D, t) {
  const C = new Set(D); let N = new Set(['0000']), F = new Set([t]), nm = 'start', fm = 'target'; const short = S => { const a = [...S]; return a.length > 6 ? [...a.slice(0, 6), `… ${a.length - 6} more`] : a; }; const V = () => [A.arr(`ring from the ${nm}`, short(N), { noIdx: true }), A.arr(`ring from the ${fm}`, short(F), { noIdx: true })]; A.step('One search begins at 0000, the other at the target.', A.arr('deadends', D, { noIdx: true }), V()); for (let k = 1; N.size && F.size; k++) { if (N.size > F.size) { [N, F] = [F, N]; [nm, fm] = [fm, nm]; A.step(`The ring from the ${nm} is smaller: continue there.`, V(), A.vars({ turns: k - 1 })); } const X = new Set(); let hit = null; for (const l of N) { C.add(l); for (let i = 0; i < 4 && !hit; i++) for (const d of [1, 9]) { const q = l.slice(0, i) + (+l[i] + d) % 10 + l.slice(i + 1); if (F.has(q)) { hit = [l, q]; break; } if (!C.has(q)) X.add(q); } if (hit) break; } if (hit) { A.step(`Turn ${hit[0]} to ${hit[1]}: it is in the other ring.`, V(), A.vars({ turns: k })); A.step(`${k} turn${k === 1 ? '' : 's'}.`, A.text('Result', k, 'ok')); return; } N = X; A.step(`After ${k} turn${k === 1 ? '' : 's'} in total, this ring has ${N.size} combination${N.size === 1 ? '' : 's'}.`, V(), A.vars({ turns: k })); } A.step('One ring is empty: the ways never meet.', A.text('Result', -1, 'bad'));
}
A.scenario('Way around dead ends', 'target 0202', () => run(['0201', '0101', '0102', '1212', '2002'], '0202'));
A.scenario('Target is walled in', 'target 8888', () => run(['8887', '8889', '8878', '8898', '8788', '8988', '7888', '9888'], '8888'));
''',
)], },
392: {"variants": [dict(
name="Recursion",
idea="Compare the first characters and continue with the rests.",
approach=r'''
**Two rules.** An empty `s` is always contained. If the first characters are equal, both move on; otherwise, only `t` does.

* Time: **O(n)** — `n` is the length of `t`; one call per character.
* Space: **O(n)** — recursion depth.
''',
tc="n", sc="n",
java=r'''
public class IsSubsequence {

    public boolean isSubsequence(String s, String t) {
        return contained(s, 0, t, 0);
    }

    private boolean contained(String s, int i, String t, int j) {
        if (i == s.length()) return true;
        if (j == t.length()) return false;
        return contained(s, s.charAt(i) == t.charAt(j) ? i + 1 : i, t, j + 1);
    }
}
''',
trace=r'''
function run(s, t) {
  A.step('Compare the first characters.', A.chars('s', s), A.chars('t', t)); const f = (i, j) => { if (i === s.length) { A.step('s is used up.', A.chars('s', s, { hl: Object.fromEntries([...s].map((_, k) => [k, 'ok'])) })); return true; } if (j === t.length) { A.step(`t is used up, but ${s.slice(i)} is still missing.`, A.chars('s', s, { hl: { [i]: 'bad' } })); return false; } const e = s[i] === t[j]; A.step(e ? `${s[i]} found: both move on.` : `${t[j]} is not ${s[i]}: only t moves on.`, A.chars('s', s, { hl: { [i]: e ? 'ok' : 'cur' } }), A.chars('t', t, { hl: { [j]: e ? 'ok' : 'bad' } }), A.vars({ depth: j })); return f(e ? i + 1 : i, j + 1); }; const r = f(0, 0); A.step(r ? 'A subsequence.' : 'Not a subsequence.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Contained', '"abc" in "ahbgdc"', () => run('abc', 'ahbgdc'));
A.scenario('Letter is missing', '"axc" in "ahbgdc"', () => run('axc', 'ahbgdc'));
''',
)], "after": [dict(
name="Positions of each letter",
idea="Prepare sorted positions, then jump with a binary search.",
approach=r'''
**Good for many questions.** For each letter, store where it occurs in `t`. For the next character of `s`, search the first position behind the current one. With many texts `s` for the same `t`, the preparation happens only once.

* Time: **O(n + m log n)** — preparation, then one search for each of the `m` characters.
* Space: **O(n)** — all positions.
''',
tc="logn", sc="n",
java=r'''
public class IsSubsequence {

    public boolean isSubsequence(String s, String t) {
        List<List<Integer>> positions = new ArrayList<>();
        for (int c = 0; c < 26; c++) positions.add(new ArrayList<>());
        for (int j = 0; j < t.length(); j++) positions.get(t.charAt(j) - 'a').add(j);
        int next = 0;
        for (char c : s.toCharArray()) {
            List<Integer> places = positions.get(c - 'a');
            int k = Collections.binarySearch(places, next);
            if (k < 0) k = -k - 1;
            if (k == places.size()) return false;
            next = places.get(k) + 1;
        }
        return true;
    }
}
''',
trace=r'''
function run(s, t) {
  const P = {}; [...t].forEach((c, j) => (P[c] ??= []).push(j)); const M = c => A.map('positions', Object.fromEntries(Object.entries(P).map(([k, v]) => [k, v.join(', ')])), { hl: c }); A.step('Store the positions of each letter.', A.chars('t', t), M('')); let n = 0; const H = {}; for (let i = 0; i < s.length; i++) { const p = (P[s[i]] || []).find(x => x >= n), o = p !== undefined; if (o) H[p] = 'ok'; A.step(o ? `${s[i]}: the first position from ${n} on is ${p}.` : `${s[i]}: no position from ${n} on.`, A.chars('s', s, { hl: { [i]: o ? 'ok' : 'bad' } }), A.chars('t', t, { hl: { ...H } }), M(s[i])); if (!o) { A.step('Not a subsequence.', A.text('Result', false, 'bad')); return; } n = p + 1; } A.step('All letters were found in order.', A.text('Result', true, 'ok'));
}
A.scenario('Contained', '"abc" in "ahbgdc"', () => run('abc', 'ahbgdc'));
A.scenario('Letter too early', '"acb" in "abac"', () => run('acb', 'abac'));
''',
)], },
57: {"variants": [dict(
name="Append, sort and merge",
idea="Treat the new interval like all others and merge everything.",
approach=r'''
**Reduce to a known problem.** After adding the new interval, this is "Merge Intervals": sort by start and extend the last result while the next one overlaps. It does not use that the input is sorted.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the extended list.
''',
tc="nlogn", sc="n",
java=r'''
public class InsertInterval {

    public int[][] insert(int[][] intervals, int[] newInterval) {
        int[][] all = Arrays.copyOf(intervals, intervals.length + 1);
        all[intervals.length] = newInterval;
        Arrays.sort(all, Comparator.comparingInt(x -> x[0]));
        List<int[]> out = new ArrayList<>();
        for (int[] x : all) {
            if (!out.isEmpty() && out.getLast()[1] >= x[0]) out.getLast()[1] = Math.max(out.getLast()[1], x[1]);
            else out.add(x.clone());
        }
        return out.toArray(new int[0][]);
    }
}
''',
trace=r'''
function run(I, w) {
  const L = v => v.map(x => `${x[0]}–${x[1]}`); let a = [...I, w]; A.step('Append the new interval.', A.arr('intervals', L(a), { hl: { [I.length]: 'alt' } })); a.sort((x, y) => x[0] - y[0]); A.step('Sort by start.', A.arr('intervals', L(a), { hl: { [a.indexOf(w)]: 'alt' } })); const O = []; a.forEach((x, i) => { const l = O.at(-1), o = l && l[1] >= x[0]; if (o) l[1] = Math.max(l[1], x[1]); else O.push(x.slice()); A.step(o ? `${L([x])[0]} overlaps: the last result is now ${L([l])[0]}.` : `${L([x])[0]} begins a new result.`, A.arr('intervals', L(a), { hl: { [i]: 'cur' } }), A.arr('merged', L(O), { hl: { [O.length - 1]: 'ok' } })); }); A.step('Done.', A.arr('Result', L(O)));
}
A.scenario('Joins several', 'new interval 4–8', () => run([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]));
A.scenario('Joins none', 'new interval 4–5', () => run([[1, 3], [6, 9]], [4, 5]));
''',
)], },
153: {"variants": [dict(
name="Look for the break",
idea="Go right until a number is smaller than the one before.",
approach=r'''
**Linear search.** In a rotated sorted array, there is at most one falling place, and the minimum stands directly behind it. Without such a place, the first number is the minimum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
''',
tc="n", sc="1",
java=r'''
public class FindMinimumRotated {

    public int findMin(int[] nums) {
        for (int i = 1; i < nums.length; i++) if (nums[i] < nums[i - 1]) return nums[i];
        return nums[0];
    }
}
''',
trace=r'''
function run(a) {
  A.step('Search a falling place.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { const o = a[i] < a[i - 1]; A.step(o ? `${a[i]} is smaller than ${a[i - 1]}: the break.` : `${a[i - 1]} to ${a[i]} rises.`, A.arr('nums', a, { hl: { [i - 1]: 'sel', [i]: o ? 'ok' : 'cur' } })); if (o) { A.step(`Minimum ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } } A.step(`No break: the first number ${a[0]} is the minimum.`, A.arr('nums', a, { hl: { 0: 'ok' } }), A.text('Result', a[0], 'ok'));
}
A.scenario('Rotated', '[4,5,6,7,0,1,2]', () => run([4, 5, 6, 7, 0, 1, 2]));
A.scenario('Not rotated', '[11,13,15,17]', () => run([11, 13, 15, 17]));
''',
)], },
67: {"variants": [dict(
name="Large integers",
idea="Parse both numbers in base 2, add them, and convert back.",
approach=r'''
**Library arithmetic.** `BigInteger` reads and writes any base. The texts can have 10,000 places, so `Integer.parseInt` would overflow.

* Time: **O(n²)** — `n` is the longer length; the library reads the text in groups and multiplies the whole number so far for each group.
* Space: **O(n)** — the numbers.
''',
tc="n2", sc="n",
java=r'''
public class AddBinary {

    public String addBinary(String a, String b) {
        return new java.math.BigInteger(a, 2).add(new java.math.BigInteger(b, 2)).toString(2);
    }
}
''',
trace=r'''
function run(a, b) {
  const p = BigInt('0b' + a), q = BigInt('0b' + b), W = (s) => [...s].map((c, i) => (c === '1' ? 2 ** (s.length - 1 - i) : 0)); A.step('Read both texts in base 2.', A.chars('a', a), A.chars('b', b)); A.step(`${a} = ${W(a).filter(x => x).join(' + ') || 0} = ${p}.`, A.chars('a', a, { hl: Object.fromEntries([...a].flatMap((c, i) => (c === '1' ? [[i, 'ok']] : []))) })); A.step(`${b} = ${W(b).filter(x => x).join(' + ') || 0} = ${q}.`, A.chars('b', b, { hl: Object.fromEntries([...b].flatMap((c, i) => (c === '1' ? [[i, 'ok']] : []))) })); const s = p + q, r = s.toString(2); A.step(`${p} + ${q} = ${s}.`, A.vars({ sum: String(s) })); A.step(`${s} in base 2 is ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Four places', '1010 + 1011', () => run('1010', '1011'));
A.scenario('One more place', '11 + 1', () => run('11', '1'));
''',
)], },
123: {"variants": [dict(
name="Split the time",
idea="Choose a day, trade once before it and once after it.",
approach=r'''
**Brute force over the split.** Two trades never overlap, so some day separates them. For each day, solve the simple problem with one trade on both sides. One side may also bring no profit.

* Time: **O(n²)** — two passes per split.
* Space: **O(1)**
''',
tc="n2", sc="1",
java=r'''
public class BestTimeToBuyAndSellStockIII {

    public int maxProfit(int[] prices) {
        int best = 0;
        for (int split = 0; split < prices.length; split++)
            best = Math.max(best, single(prices, 0, split) + single(prices, split, prices.length - 1));
        return best;
    }

    private int single(int[] prices, int from, int to) {
        int lowest = prices[from], profit = 0;
        for (int i = from; i <= to; i++) {
            lowest = Math.min(lowest, prices[i]);
            profit = Math.max(profit, prices[i] - lowest);
        }
        return profit;
    }
}
''',
trace=r'''
function run(P) {
  const n = P.length, S = (f, t) => { let l = f, B = [0, f, f]; for (let i = f; i <= t; i++) { if (P[i] < P[l]) l = i; if (P[i] - P[l] > B[0]) B = [P[i] - P[l], l, i]; } return B; }; let b = 0; A.step('Trade once before and once after a split.', A.arr('prices', P)); for (let s = 0; s < n; s++) { const x = S(0, s), y = S(s, n - 1), t = x[0] + y[0], m = t > b; b = Math.max(b, t); A.step(`Split at day ${s}: ${x[0]} + ${y[0]} = ${t}${m ? ', a new maximum' : ''}.`, A.arr('prices', P, { hl: { [s]: 'cur', ...(x[0] ? { [x[1]]: 'sel', [x[2]]: 'ok' } : {}), ...(y[0] ? { [y[1]]: 'sel', [y[2]]: 'ok' } : {}) } }), A.vars({ before: x[0], after: y[0], best: b })); } A.step(`Largest profit ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two trades', '[3,3,5,0,0,3,1,4]', () => run([3, 3, 5, 0, 0, 3, 1, 4]));
A.scenario('Only falling', '[7,6,4,3,1]', () => run([7, 6, 4, 3, 1]));
''',
), dict(
name="Best trade before and after",
idea="Compute both sides for all splits with one pass each.",
approach=r'''
**Prefix and suffix.** `before[i]` is the best single trade up to day `i`; it grows from the left with the lowest price. The best trade from day `i` on is built from the right with the highest price, so it can be combined at once.

* Time: **O(n)** — two passes.
* Space: **O(n)** — one array.
''',
tc="n", sc="n",
java=r'''
public class BestTimeToBuyAndSellStockIII {

    public int maxProfit(int[] prices) {
        int n = prices.length;
        int[] before = new int[n];
        int lowest = prices[0];
        for (int i = 1; i < n; i++) {
            lowest = Math.min(lowest, prices[i]);
            before[i] = Math.max(before[i - 1], prices[i] - lowest);
        }
        int highest = 0, after = 0, best = 0;
        for (int i = n - 1; i >= 0; i--) {
            highest = Math.max(highest, prices[i]);
            after = Math.max(after, highest - prices[i]);
            best = Math.max(best, before[i] + after);
        }
        return best;
    }
}
''',
trace=r'''
function run(P) {
  const n = P.length, B = [0]; let l = P[0]; A.step('From the left: the best trade up to each day.', A.arr('prices', P)); for (let i = 1; i < n; i++) { l = Math.min(l, P[i]); B[i] = Math.max(B[i - 1], P[i] - l); A.step(`Day ${i}: lowest price ${l}, best trade ${B[i]}.`, A.arr('prices', P, { hl: { [i]: 'cur' } }), A.arr('before', B, { hl: { [i]: 'ok' } })); } let h = 0, a = 0, b = 0; for (let i = n - 1; i >= 0; i--) { h = Math.max(h, P[i]); a = Math.max(a, h - P[i]); const s = B[i] + a, m = s > b; b = Math.max(b, s); A.step(`Day ${i} from the right: ${B[i]} before + ${a} after = ${s}${m ? ', a new maximum' : ''}.`, A.arr('prices', P, { hl: { [i]: 'cur' } }), A.arr('before', B, { hl: { [i]: m ? 'ok' : 'sel' } }), A.vars({ after: a, best: b })); } A.step(`Largest profit ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two trades', '[3,3,5,0,0,3,1,4]', () => run([3, 3, 5, 0, 0, 3, 1, 4]));
A.scenario('One trade is enough', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
''',
)], },
344: {"variants": [dict(
name="Second array",
idea="Write the characters backwards into a copy.",
approach=r'''
**Copy.** The original stays readable while the copy is filled. Afterwards, the copy is written back.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the copy.
''',
tc="n", sc="n",
java=r'''
public class ReverseString {

    public void reverseString(char[] s) {
        char[] copy = s.clone();
        for (int i = 0; i < s.length; i++) s[i] = copy[s.length - 1 - i];
    }
}
''',
trace=r'''
function run(t) {
  const c = [...t], s = c.slice(), n = c.length; A.step('Make a copy.', A.chars('s', s), A.chars('copy', c)); for (let i = 0; i < n; i++) { s[i] = c[n - 1 - i]; A.step(`Index ${i} gets ${s[i]} from the copy at ${n - 1 - i}.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.chars('copy', c, { hl: { [n - 1 - i]: 'cur' } })); } A.step(`${s.join('')}.`, A.text('Result', s.join(''), 'ok'));
}
A.scenario('Odd length', '"hello"', () => run('hello'));
A.scenario('Even length', '"Hannah"', () => run('Hannah'));
''',
)], },
85: {"variants": [dict(
name="Widths from the right",
idea="For each lower right corner, go up and keep the smallest width.",
approach=r'''
**Direct search.** `width[r][c]` counts the ones to the left, including the cell. With the lower right corner at `(r, c)`, go up row by row; the narrowest row limits the rectangle.

* Time: **O(m² · n)** — up to `m` steps upwards per cell.
* Space: **O(m · n)** — the widths.
''',
tc="n3", sc="n2",
java=r'''
public class MaximalRectangle {

    public int maximalRectangle(char[][] matrix) {
        int m = matrix.length, n = matrix[0].length, best = 0;
        int[][] width = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (matrix[r][c] == '0') continue;
                width[r][c] = c == 0 ? 1 : width[r][c - 1] + 1;
                int narrow = n;
                for (int top = r; top >= 0 && width[top][c] > 0; top--) {
                    narrow = Math.min(narrow, width[top][c]);
                    best = Math.max(best, narrow * (r - top + 1));
                }
            }
        }
        return best;
    }
}
''',
trace=r'''
function run(M) {
  M = M.map(r => [...r].map(Number)); const W = M.map(r => r.map(() => 0)), n = M[0].length; let b = 0; A.step('Count the ones to the left for each cell.', A.grid('matrix', M)); M.forEach((q, r) => q.forEach((x, c) => { if (!x) return; W[r][c] = c ? W[r][c - 1] + 1 : 1; let k = n, B = [0, 0, 0]; for (let t = r; t >= 0 && W[t][c]; t--) { k = Math.min(k, W[t][c]); const a = k * (r - t + 1); if (a > B[0]) B = [a, k, r - t + 1]; } const o = B[0] > b; b = Math.max(b, B[0]); const H = {}; for (let i = 0; i < B[2]; i++) for (let j = 0; j < B[1]; j++) H[`${r - i},${c - j}`] = o ? 'ok' : 'cur'; A.step(`Corner (${r}, ${c}): largest is ${B[2]} high and ${B[1]} wide, area ${B[0]}.`, A.grid('matrix', M, { hl: H }), A.grid('width', W, { hl: { [`${r},${c}`]: 'cur' } }), A.vars({ best: b })); })); A.step(`Largest area ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two rows, three columns', '4 × 5', () => run(['10100', '10111', '11111', '10010']));
A.scenario('One long row', '2 × 4', () => run(['0100', '1111']));
''',
)], },
143: {"variants": [dict(
name="Nodes in an array",
idea="Store all nodes and link them alternately from both ends.",
approach=r'''
**Two pointers on an array.** With direct access to each node, take one from the front and one from the back in turn. The last node must point to nothing, or a circle arises.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the list of nodes.
''',
tc="n", sc="n",
java=r'''
public class ReorderList {

    public void reorderList(ListNode head) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        int i = 0, j = nodes.size() - 1;
        while (i < j) {
            nodes.get(i++).next = nodes.get(j);
            if (i < j) nodes.get(j--).next = nodes.get(i);
        }
        nodes.get(i).next = null;
    }
}
''',
trace=r'''
function run(L) {
  let i = 0, j = L.length - 1; const O = [L[0]]; A.step('Store all nodes.', A.list('list', L)); const V = h => [A.arr('nodes', L, { hl: h }), A.list('linked so far', O)]; A.step(`Begin with ${L[0]}.`, V({ 0: 'ok' })); while (i < j) { O.push(L[j]); A.step(`${L[i]} points to ${L[j]} from the back.`, V({ [i]: 'cur', [j]: 'ok' })); i++; if (i < j) { O.push(L[i]); A.step(`${L[j]} points to ${L[i]} from the front.`, V({ [j]: 'cur', [i]: 'ok' })); j--; } } A.step(`${L[i]} is the end and points to nothing.`, V({ [i]: 'alt' })); A.step('Done.', A.list('Result', O));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
A.scenario('Four nodes', '1→2→3→4', () => run([1, 2, 3, 4]));
''',
)], },
416: {"variants": [dict(
name="Take or leave",
idea="Search a selection whose sum is half of the total.",
approach=r'''
**Recursion.** Both parts must have half of the total, so an odd total is impossible. For each number, try with and without it.

* Time: **O(2ⁿ)** — two choices per number.
* Space: **O(n)** — recursion depth.
''',
tc="exp", sc="n",
java=r'''
public class PartitionEqualSubsetSum {

    public boolean canPartition(int[] nums) {
        int total = Arrays.stream(nums).sum();
        return total % 2 == 0 && reach(nums, 0, total / 2);
    }

    private boolean reach(int[] nums, int i, int left) {
        if (left == 0) return true;
        if (left < 0 || i == nums.length) return false;
        return reach(nums, i + 1, left - nums[i]) || reach(nums, i + 1, left);
    }
}
''',
trace=r'''
function run(a) {
  const T = a.reduce((x, y) => x + y); A.step(`The total is ${T}.`, A.arr('nums', a)); if (T % 2) { A.step('An odd total cannot be halved.', A.vars({ total: T })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } const P = [], V = (l, c) => [A.arr('nums', a, { hl: Object.fromEntries(P.map(i => [i, c])) }), A.vars({ 'still needed': l })]; A.step(`Search a selection with the sum ${T / 2}.`, V(T / 2, 'sel')); const f = (i, l) => { if (!l) { A.step('The half is reached exactly.', V(l, 'ok')); return true; } if (l < 0) { A.step('Too much: go back.', V(l, 'bad')); return false; } if (i === a.length) { A.step('No number is left: go back.', V(l, 'bad')); return false; } P.push(i); A.step(`Take ${a[i]}.`, V(l - a[i], 'cur')); if (f(i + 1, l - a[i])) return true; P.pop(); A.step(`Leave ${a[i]}.`, V(l, 'sel')); return f(i + 1, l); }; const r = f(0, T / 2); A.step(r ? 'The other numbers have the same sum.' : 'No selection works.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Possible', '[1,5,11,5]', () => run([1, 5, 11, 5]));
A.scenario('Odd total', '[1,2,4]', () => run([1, 2, 4]));
A.scenario('Even total, but impossible', '[1,2,5]', () => run([1, 2, 5]));
''',
)], },
881: {"after": [dict(
name="Count the weights",
idea="Counting sort replaces the comparison sort before the same pairing.",
approach=r'''
**Weights as indices.** No person is heavier than `limit`, so one counter per weight is enough. The two pointers move over weights instead of persons: the heaviest one takes the lightest one along if both fit.

* Time: **O(n + limit)** — counting, and each pointer moves over all weights once.
* Space: **O(limit)** — the counters.
''',
tc="n", sc="n",
java=r'''
public class BoatsToSavePeople {

    public int numRescueBoats(int[] people, int limit) {
        int[] count = new int[limit + 1];
        for (int weight : people) count[weight]++;
        int boats = 0, left = people.length, light = 1, heavy = limit;
        while (left > 0) {
            while (count[heavy] == 0) heavy--;
            count[heavy]--;
            left--;
            boats++;
            while (left > 0 && count[light] == 0) light++;
            if (left > 0 && light + heavy <= limit) {
                count[light]--;
                left--;
            }
        }
        return boats;
    }
}
''',
trace=r'''
function run(P, L) {
  const C = new Array(L + 1).fill(0); A.step('Count each weight.', A.arr('people', P)); P.forEach((w, i) => { C[w]++; A.step(`Weight ${w}: ${C[w]}.`, A.arr('people', P, { hl: { [i]: 'cur' } }), A.arr('count', C, { hl: { [w]: 'ok' } })); }); let n = P.length, b = 0, l = 1, h = L; while (n) { while (!C[h]) h--; C[h]--; n--; b++; while (n && !C[l]) l++; const two = n && l + h <= L; if (two) { C[l]--; n--; } A.step(two ? `Boat ${b}: ${h} and ${l} together weigh ${h + l}.` : `Boat ${b}: ${h} goes alone${n ? `, ${h} + ${l} is too much` : ''}.`, A.arr('count', C, { hl: { ...(two ? { [l]: 'ok' } : {}), [h]: 'cur' } }), A.vars({ boats: b, 'people left': n })); } A.step(`${b} boats.`, A.text('Result', b, 'ok'));
}
A.scenario('Limit 3', '[3,2,2,1]', () => run([3, 2, 2, 1], 3));
A.scenario('Limit 5', '[3,5,3,4]', () => run([3, 5, 3, 4], 5));
''',
)], },
}
