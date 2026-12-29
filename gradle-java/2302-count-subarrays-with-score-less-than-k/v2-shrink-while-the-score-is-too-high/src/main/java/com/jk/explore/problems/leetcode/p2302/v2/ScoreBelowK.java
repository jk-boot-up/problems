package com.jk.explore.problems.leetcode.p2302.v2;

import java.util.*;

public class ScoreBelowK {

    public long countSubarrays(int[] nums, long k) {
        long sum = 0, total = 0;
        for (int left = 0, right = 0; right < nums.length; right++) {
            sum += nums[right];
            while (sum * (right - left + 1) >= k) sum -= nums[left++];
            total += right - left + 1;
        }
        return total;
    }
}
