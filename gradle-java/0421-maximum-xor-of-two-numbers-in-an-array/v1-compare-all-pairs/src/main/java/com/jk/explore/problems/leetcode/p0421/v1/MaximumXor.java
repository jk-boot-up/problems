package com.jk.explore.problems.leetcode.p0421.v1;

import java.util.*;

public class MaximumXor {

    public int findMaximumXOR(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < i; j++) best = Math.max(best, nums[i] ^ nums[j]);
        return best;
    }
}
