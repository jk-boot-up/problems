package com.jk.explore.problems.leetcode.p0747.v1;

import java.util.*;

public class LargestAtLeastTwice {

    public int dominantIndex(int[] nums) {
        for (int i = 0; i < nums.length; i++) {
            int j = 0;
            while (j < nums.length && (j == i || nums[i] >= 2 * nums[j])) j++;
            if (j == nums.length) return i;
        }
        return -1;
    }
}
