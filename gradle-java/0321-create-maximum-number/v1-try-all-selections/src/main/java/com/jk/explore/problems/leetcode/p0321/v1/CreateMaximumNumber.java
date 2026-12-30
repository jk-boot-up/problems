package com.jk.explore.problems.leetcode.p0321.v1;

import java.util.Arrays;

public class CreateMaximumNumber {

    private int[] best;

    public int[] maxNumber(int[] nums1, int[] nums2, int k) {
        best = null;
        pick(nums1, 0, nums2, 0, new int[k], 0);
        return best;
    }

    private void pick(int[] a, int i, int[] b, int j, int[] out, int size) {
        int k = out.length;
        if (size == k) {
            if (best == null || Arrays.compare(out, best) > 0) best = out.clone();
            return;
        }
        int spare = a.length - i + b.length - j - (k - size), top = -1;
        for (int x = i; x < a.length && x - i <= spare; x++) top = Math.max(top, a[x]);
        for (int x = j; x < b.length && x - j <= spare; x++) top = Math.max(top, b[x]);
        out[size] = top;
        for (int x = i; x < a.length && x - i <= spare; x++) if (a[x] == top) pick(a, x + 1, b, j, out, size + 1);
        for (int x = j; x < b.length && x - j <= spare; x++) if (b[x] == top) pick(a, i, b, x + 1, out, size + 1);
    }
}
