package com.jk.explore.problems.leetcode.p0327.v2;

import java.util.*;

public class CountRangeSums {

    public int countRangeSum(int[] nums, int lower, int upper) {
        long[] prefix = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
        return sort(prefix, new long[prefix.length], 0, prefix.length, lower, upper);
    }

    private int sort(long[] p, long[] buffer, int from, int to, int lower, int upper) {
        if (to - from < 2) return 0;
        int mid = (from + to) / 2;
        int count = sort(p, buffer, from, mid, lower, upper) + sort(p, buffer, mid, to, lower, upper);
        for (int i = from, lo = mid, hi = mid; i < mid; i++) {
            while (lo < to && p[lo] - p[i] < lower) lo++;
            while (hi < to && p[hi] - p[i] <= upper) hi++;
            count += hi - lo;
        }
        for (int i = from, l = from, r = mid; i < to; i++) buffer[i] = r == to || l < mid && p[l] <= p[r] ? p[l++] : p[r++];
        System.arraycopy(buffer, from, p, from, to - from);
        return count;
    }
}
