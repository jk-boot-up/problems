package com.jk.explore.problems.leetcode.p0930.v3;

import java.util.*;

public class BinarySubarraysWithSum {

    public int numSubarraysWithSum(int[] nums, int goal) {
        return atMost(nums, goal) - atMost(nums, goal - 1);
    }

    private int atMost(int[] nums, int k) {
        if (k < 0) return 0;
        int count = 0, sum = 0;
        for (int from = 0, to = 0; to < nums.length; to++) {
            sum += nums[to];
            while (sum > k) sum -= nums[from++];
            count += to - from + 1;
        }
        return count;
    }
}
