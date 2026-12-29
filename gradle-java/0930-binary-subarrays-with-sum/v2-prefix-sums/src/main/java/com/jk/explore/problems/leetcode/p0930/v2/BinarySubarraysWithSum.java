package com.jk.explore.problems.leetcode.p0930.v2;

import java.util.*;

public class BinarySubarraysWithSum {

    public int numSubarraysWithSum(int[] nums, int goal) {
        int[] seen = new int[nums.length + 1];
        seen[0] = 1;
        int sum = 0, count = 0;
        for (int x : nums) {
            sum += x;
            if (sum >= goal) count += seen[sum - goal];
            seen[sum]++;
        }
        return count;
    }
}
