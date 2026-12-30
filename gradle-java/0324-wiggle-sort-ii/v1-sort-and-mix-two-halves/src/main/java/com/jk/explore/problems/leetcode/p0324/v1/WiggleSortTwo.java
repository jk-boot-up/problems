package com.jk.explore.problems.leetcode.p0324.v1;

import java.util.Arrays;

public class WiggleSortTwo {

    public void wiggleSort(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int low = (nums.length - 1) / 2, high = nums.length - 1;
        for (int i = 0; i < nums.length; i++) nums[i] = i % 2 == 0 ? sorted[low--] : sorted[high--];
    }
}
