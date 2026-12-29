package com.jk.explore.problems.leetcode.p2270.v1;

import java.util.*;

public class WaysToSplit {

    public int waysToSplitArray(int[] nums) {
        int ways = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            long difference = 0;
            for (int j = 0; j < nums.length; j++) difference += j <= i ? nums[j] : -nums[j];
            if (difference >= 0) ways++;
        }
        return ways;
    }
}
