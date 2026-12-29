package com.jk.explore.problems.leetcode.p0486.v2;

import java.util.*;

public class PredictTheWinner {

    public boolean predictTheWinner(int[] nums) {
        int n = nums.length;
        int[] lead = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            lead[i] = nums[i];
            for (int j = i + 1; j < n; j++) lead[j] = Math.max(nums[i] - lead[j], nums[j] - lead[j - 1]);
        }
        return lead[n - 1] >= 0;
    }
}
