package com.jk.explore.problems.leetcode.p0485.v1;

import java.util.*;

public class MaxConsecutiveOnes {

    public int findMaxConsecutiveOnes(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int end = start;
            while (end < nums.length && nums[end] == 1) end++;
            best = Math.max(best, end - start);
        }
        return best;
    }
}
