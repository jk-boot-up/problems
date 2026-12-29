package com.jk.explore.problems.leetcode.p2040.v2;

import java.util.*;

public class KthProduct {

    public long kthSmallestProduct(int[] nums1, int[] nums2, long k) {
        long lo = -10_000_000_000L, hi = 10_000_000_000L;
        while (lo < hi) {
            long v = lo + (hi - lo) / 2;
            if (count(nums1, nums2, v) >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }

    private long count(int[] nums1, int[] nums2, long v) {
        long total = 0;
        for (long a : nums1) {
            int lo = 0, hi = nums2.length; // first index where "product <= v" changes
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (a * nums2[mid] <= v == a >= 0) lo = mid + 1;
                else hi = mid;
            }
            total += a >= 0 ? lo : nums2.length - lo;
        }
        return total;
    }
}
