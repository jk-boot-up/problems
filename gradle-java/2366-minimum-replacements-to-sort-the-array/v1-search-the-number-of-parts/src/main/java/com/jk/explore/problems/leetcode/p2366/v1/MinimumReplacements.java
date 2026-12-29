package com.jk.explore.problems.leetcode.p2366.v1;

import java.util.*;

public class MinimumReplacements {

    public long minimumReplacement(int[] nums) {
        long operations = 0;
        int limit = nums[nums.length - 1];
        for (int i = nums.length - 2; i >= 0; i--) {
            int parts = 1;
            while (nums[i] > (long) parts * limit) parts++;
            operations += parts - 1;
            limit = nums[i] / parts;
        }
        return operations;
    }
}
