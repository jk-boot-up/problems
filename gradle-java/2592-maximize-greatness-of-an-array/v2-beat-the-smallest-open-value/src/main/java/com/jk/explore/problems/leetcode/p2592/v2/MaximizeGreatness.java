package com.jk.explore.problems.leetcode.p2592.v2;

import java.util.Arrays;

public class MaximizeGreatness {

    public int maximizeGreatness(int[] nums) {
        Arrays.sort(nums);
        int beaten = 0;
        for (int x : nums) if (x > nums[beaten]) beaten++;
        return beaten;
    }
}
