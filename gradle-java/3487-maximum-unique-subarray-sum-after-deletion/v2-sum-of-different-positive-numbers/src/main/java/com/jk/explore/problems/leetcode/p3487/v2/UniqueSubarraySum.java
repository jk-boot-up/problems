package com.jk.explore.problems.leetcode.p3487.v2;

import java.util.*;

public class UniqueSubarraySum {

    public int maxSum(int[] nums) {
        boolean[] used = new boolean[101];
        int sum = 0, largest = nums[0];
        for (int x : nums) {
            largest = Math.max(largest, x);
            if (x <= 0 || used[x]) continue;
            used[x] = true;
            sum += x;
        }
        return largest > 0 ? sum : largest;
    }
}
