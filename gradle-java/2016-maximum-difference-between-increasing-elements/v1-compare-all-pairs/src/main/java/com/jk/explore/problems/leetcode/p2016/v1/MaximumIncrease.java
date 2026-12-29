package com.jk.explore.problems.leetcode.p2016.v1;

import java.util.*;

public class MaximumIncrease {

    public int maximumDifference(int[] nums) {
        int best = -1;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (nums[j] > nums[i]) best = Math.max(best, nums[j] - nums[i]);
        return best;
    }
}
