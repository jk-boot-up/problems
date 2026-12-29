package com.jk.explore.problems.leetcode.p0801.v1;

import java.util.*;

public class SwapsForIncreasing {

    public int minSwap(int[] nums1, int[] nums2) {
        return from(nums1, nums2, 0, -1, -1);
    }

    private int from(int[] a, int[] b, int i, int lastA, int lastB) {
        if (i == a.length) return 0;
        int best = a.length + 1;
        if (a[i] > lastA && b[i] > lastB) best = from(a, b, i + 1, a[i], b[i]);
        if (b[i] > lastA && a[i] > lastB) best = Math.min(best, 1 + from(a, b, i + 1, b[i], a[i]));
        return best;
    }
}
