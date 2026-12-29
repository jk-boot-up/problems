package com.jk.explore.problems.leetcode.p1537.v1;

import java.util.*;

public class MaximumPathScore {

    public int maxSum(int[] nums1, int[] nums2) {
        int m = nums1.length, n = nums2.length;
        MyHashMap<Integer, Integer> place = new MyHashMap<>();
        for (int j = 0; j < n; j++) place.put(nums2[j], j);
        long[] a = new long[m + 1], b = new long[n + 1];
        int j = n - 1;
        for (int i = m - 1; i >= 0; i--) {
            Integer partner = place.get(nums1[i]);
            if (partner == null) {
                a[i] = nums1[i] + a[i + 1];
                continue;
            }
            for (; j > partner; j--) b[j] = nums2[j] + b[j + 1];
            a[i] = b[partner] = nums1[i] + Math.max(a[i + 1], b[partner + 1]);
            j = partner - 1;
        }
        for (; j >= 0; j--) b[j] = nums2[j] + b[j + 1];
        return (int) (Math.max(a[0], b[0]) % 1_000_000_007);
    }
}
