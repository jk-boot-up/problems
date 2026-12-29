package com.jk.explore.problems.leetcode.p0377.v1;

import java.util.*;

public class CombinationSumIV {

    public int combinationSum4(int[] nums, int target) {
        return count(nums, target, new Integer[target + 1]);
    }

    private int count(int[] nums, int rest, Integer[] memo) {
        if (rest == 0) return 1;
        if (memo[rest] != null) return memo[rest];
        int ways = 0;
        for (int x : nums) if (x <= rest) ways += count(nums, rest - x, memo);
        return memo[rest] = ways;
    }
}
