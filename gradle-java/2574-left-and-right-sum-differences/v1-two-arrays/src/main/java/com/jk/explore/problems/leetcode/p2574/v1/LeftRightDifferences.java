package com.jk.explore.problems.leetcode.p2574.v1;

import java.util.*;

public class LeftRightDifferences {

    public int[] leftRightDifference(int[] nums) {
        int n = nums.length;
        int[] left = new int[n], right = new int[n], out = new int[n];
        for (int i = 1; i < n; i++) left[i] = left[i - 1] + nums[i - 1];
        for (int i = n - 2; i >= 0; i--) right[i] = right[i + 1] + nums[i + 1];
        for (int i = 0; i < n; i++) out[i] = Math.abs(left[i] - right[i]);
        return out;
    }
}
