package com.jk.explore.problems.leetcode.p0718.v2;

import java.util.Arrays;

public class LongestRepeatedSubarray {

    private static final long MOD = (1L << 31) - 1, BASE = 1_000_003;

    public int findLength(int[] nums1, int[] nums2) {
        int lo = 0, hi = Math.min(nums1.length, nums2.length);
        while (lo < hi) {
            int length = (lo + hi + 1) >>> 1;
            if (common(nums1, nums2, length)) lo = length;
            else hi = length - 1;
        }
        return lo;
    }

    private boolean common(int[] a, int[] b, int length) {
        long[] ha = hashes(a, length), hb = hashes(b, length);
        MyHashMap<Long, Integer> start = new MyHashMap<>();
        for (int i = 0; i < ha.length; i++) start.putIfAbsent(ha[i], i);
        for (int j = 0; j < hb.length; j++) {
            Integer i = start.get(hb[j]);
            if (i != null && Arrays.equals(a, i, i + length, b, j, j + length)) return true;
        }
        return false;
    }

    private long[] hashes(int[] a, int length) {
        long[] out = new long[a.length - length + 1];
        long hash = 0, top = 1;
        for (int i = 1; i < length; i++) top = top * BASE % MOD;
        for (int i = 0; i < a.length; i++) {
            if (i >= length) hash = (hash + MOD - (a[i - length] + 1) * top % MOD) % MOD;
            hash = (hash * BASE + a[i] + 1) % MOD;
            if (i >= length - 1) out[i - length + 1] = hash;
        }
        return out;
    }
}
