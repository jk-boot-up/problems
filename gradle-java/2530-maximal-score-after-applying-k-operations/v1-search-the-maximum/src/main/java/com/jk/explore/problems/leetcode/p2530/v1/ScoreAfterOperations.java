package com.jk.explore.problems.leetcode.p2530.v1;

import java.util.*;

public class ScoreAfterOperations {

    public long maxKelements(int[] nums, int k) {
        long score = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < nums.length; i++) if (nums[i] > nums[best]) best = i;
            score += nums[best];
            nums[best] = (nums[best] + 2) / 3;
        }
        return score;
    }
}
