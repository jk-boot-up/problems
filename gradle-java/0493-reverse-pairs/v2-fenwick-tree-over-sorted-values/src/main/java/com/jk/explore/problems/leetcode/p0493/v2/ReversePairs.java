package com.jk.explore.problems.leetcode.p0493.v2;

import java.util.Arrays;

public class ReversePairs {

    public int reversePairs(int[] nums) {
        int n = nums.length, pairs = 0;
        int[] sorted = nums.clone(), tree = new int[n + 1];
        Arrays.sort(sorted);
        for (int j = 0; j < n; j++) {
            pairs += j - sum(tree, firstAbove(sorted, 2L * nums[j]));
            for (int i = firstAbove(sorted, nums[j] - 1L) + 1; i <= n; i += i & -i) tree[i]++;
        }
        return pairs;
    }

    /** The number of values that are at most x. */
    private int firstAbove(int[] sorted, long x) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (sorted[mid] > x) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int sum(int[] tree, int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += tree[i];
        return s;
    }
}
