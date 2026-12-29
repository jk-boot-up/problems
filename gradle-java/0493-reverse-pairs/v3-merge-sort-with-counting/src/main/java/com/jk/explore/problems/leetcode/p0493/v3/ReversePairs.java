package com.jk.explore.problems.leetcode.p0493.v3;

import java.util.*;

public class ReversePairs {

    public int reversePairs(int[] nums) {
        return sort(nums.clone(), new int[nums.length], 0, nums.length);
    }

    private int sort(int[] a, int[] buffer, int from, int to) {
        if (to - from < 2) return 0;
        int mid = (from + to) >>> 1;
        int pairs = sort(a, buffer, from, mid) + sort(a, buffer, mid, to);
        for (int i = from, j = mid; i < mid; i++) {
            while (j < to && a[i] > 2L * a[j]) j++;
            pairs += j - mid;
        }
        for (int k = from, i = from, j = mid; k < to; k++) buffer[k] = j == to || i < mid && a[i] <= a[j] ? a[i++] : a[j++];
        System.arraycopy(buffer, from, a, from, to - from);
        return pairs;
    }
}
