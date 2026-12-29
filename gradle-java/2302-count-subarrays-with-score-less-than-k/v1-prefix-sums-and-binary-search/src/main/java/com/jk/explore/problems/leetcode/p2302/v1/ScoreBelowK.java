package com.jk.explore.problems.leetcode.p2302.v1;

import java.util.*;

public class ScoreBelowK {

    public long countSubarrays(int[] nums, long k) {
        long[] prefix = new long[nums.length + 1];
        long total = 0;
        for (int end = 1; end <= nums.length; end++) {
            prefix[end] = prefix[end - 1] + nums[end - 1];
            int lo = 0, hi = end;
            while (lo < hi) {
                int start = (lo + hi) / 2;
                if ((prefix[end] - prefix[start]) * (end - start) < k) hi = start;
                else lo = start + 1;
            }
            total += end - lo;
        }
        return total;
    }
}
