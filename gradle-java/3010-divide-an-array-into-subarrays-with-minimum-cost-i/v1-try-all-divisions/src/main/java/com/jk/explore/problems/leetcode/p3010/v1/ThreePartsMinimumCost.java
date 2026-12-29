package com.jk.explore.problems.leetcode.p3010.v1;

import java.util.*;

public class ThreePartsMinimumCost {

    public int minimumCost(int[] nums) {
        int best = Integer.MAX_VALUE;
        for (int i = 1; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) best = Math.min(best, nums[0] + nums[i] + nums[j]);
        return best;
    }
}
