package com.jk.explore.problems.leetcode.p2574.v2;

import java.util.*;

public class LeftRightDifferences {

    public int[] leftRightDifference(int[] nums) {
        int left = 0, right = 0;
        for (int x : nums) right += x;
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            right -= nums[i];
            out[i] = Math.abs(left - right);
            left += nums[i];
        }
        return out;
    }
}
