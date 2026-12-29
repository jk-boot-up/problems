package com.jk.explore.problems.leetcode.p2441.v1;

import java.util.*;

public class LargestWithNegative {

    public int findMaxK(int[] nums) {
        int best = -1;
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < i; j++) if (nums[i] + nums[j] == 0) best = Math.max(best, Math.abs(nums[i]));
        return best;
    }
}
