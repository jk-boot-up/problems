package com.jk.explore.problems.leetcode.p1464.v1;

import java.util.*;

public class MaxProductOfTwo {

    public int maxProduct(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) best = Math.max(best, (nums[i] - 1) * (nums[j] - 1));
        return best;
    }
}
