package com.jk.explore.problems.leetcode.p2366.v2;

import java.util.*;

public class MinimumReplacements {

    public long minimumReplacement(int[] nums) {
        long operations = 0;
        int limit = nums[nums.length - 1];
        for (int i = nums.length - 2; i >= 0; i--) {
            int parts = (nums[i] + limit - 1) / limit;
            operations += parts - 1;
            limit = nums[i] / parts;
        }
        return operations;
    }
}
