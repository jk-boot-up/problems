package com.jk.explore.problems.leetcode.p2542.v1;

import java.util.*;

public class MaximumSubsequenceScore {

    public long maxScore(int[] nums1, int[] nums2, int k) {
        return best(nums1, nums2, 0, k, 0, Integer.MAX_VALUE);
    }

    private long best(int[] a, int[] b, int i, int left, long sum, int least) {
        if (left == 0) return sum * least;
        if (i == a.length) return -1;
        long take = best(a, b, i + 1, left - 1, sum + a[i], Math.min(least, b[i]));
        return Math.max(take, best(a, b, i + 1, left, sum, least));
    }
}
