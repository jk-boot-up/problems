package com.jk.explore.problems.leetcode.p2270.v2;

import java.util.*;

public class WaysToSplit {

    public int waysToSplitArray(int[] nums) {
        long left = 0, right = 0;
        for (int x : nums) right += x;
        int ways = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            left += nums[i];
            right -= nums[i];
            if (left >= right) ways++;
        }
        return ways;
    }
}
