package com.jk.explore.problems.leetcode.p0611.v1;

import java.util.Arrays;

public class ValidTriangleNumber {

    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int total = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                for (int k = j + 1; k < nums.length; k++) if (nums[i] + nums[j] > nums[k]) total++;
        return total;
    }
}
