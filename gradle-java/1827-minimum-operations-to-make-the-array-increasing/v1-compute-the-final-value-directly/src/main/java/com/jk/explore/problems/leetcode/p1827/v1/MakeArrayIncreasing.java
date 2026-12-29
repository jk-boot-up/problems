package com.jk.explore.problems.leetcode.p1827.v1;

import java.util.*;

public class MakeArrayIncreasing {

    public int minOperations(int[] nums) {
        int operations = 0, max = Integer.MIN_VALUE;
        for (int i = 0; i < nums.length; i++) {
            max = Math.max(max, nums[i] - i);
            operations += max + i - nums[i];
        }
        return operations;
    }
}
