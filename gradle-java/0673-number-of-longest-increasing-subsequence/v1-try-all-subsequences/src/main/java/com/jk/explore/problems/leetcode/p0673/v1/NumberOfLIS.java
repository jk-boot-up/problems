package com.jk.explore.problems.leetcode.p0673.v1;

import java.util.*;

public class NumberOfLIS {

    private int longest, count;

    public int findNumberOfLIS(int[] nums) {
        longest = count = 0;
        for (int i = 0; i < nums.length; i++) extend(nums, i, 1);
        return count;
    }

    private void extend(int[] nums, int last, int length) {
        if (length > longest) {
            longest = length;
            count = 0;
        }
        if (length == longest) count++;
        for (int i = last + 1; i < nums.length; i++) if (nums[i] > nums[last]) extend(nums, i, length + 1);
    }
}
