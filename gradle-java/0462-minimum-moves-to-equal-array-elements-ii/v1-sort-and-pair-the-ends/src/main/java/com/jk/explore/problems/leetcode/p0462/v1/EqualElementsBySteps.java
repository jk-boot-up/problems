package com.jk.explore.problems.leetcode.p0462.v1;

import java.util.Arrays;

public class EqualElementsBySteps {

    public int minMoves2(int[] nums) {
        Arrays.sort(nums);
        int moves = 0;
        for (int l = 0, r = nums.length - 1; l < r; l++, r--) moves += nums[r] - nums[l];
        return moves;
    }
}
