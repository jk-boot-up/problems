package com.jk.explore.problems.leetcode.p3010.v2;

import java.util.*;

public class ThreePartsMinimumCost {

    public int minimumCost(int[] nums) {
        int first = Integer.MAX_VALUE, second = Integer.MAX_VALUE;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] < first) {
                second = first;
                first = nums[i];
            } else second = Math.min(second, nums[i]);
        }
        return nums[0] + first + second;
    }
}
