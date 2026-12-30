package com.jk.explore.problems.leetcode.p0164.v3;

import java.util.Arrays;

public class MaximumGap {

    public int maximumGap(int[] nums) {
        int min = Integer.MAX_VALUE, max = 0;
        for (int x : nums) {
            min = Math.min(min, x);
            max = Math.max(max, x);
        }
        if (min == max) return 0;
        int width = Math.max(1, (max - min) / (nums.length - 1)), buckets = (max - min) / width + 1;
        int[] low = new int[buckets], high = new int[buckets];
        Arrays.fill(low, -1);
        for (int x : nums) {
            int b = (x - min) / width;
            low[b] = low[b] < 0 ? x : Math.min(low[b], x);
            high[b] = Math.max(high[b], x);
        }
        int gap = 0, last = min;
        for (int b = 0; b < buckets; b++) {
            if (low[b] < 0) continue;
            gap = Math.max(gap, low[b] - last);
            last = high[b];
        }
        return gap;
    }
}
