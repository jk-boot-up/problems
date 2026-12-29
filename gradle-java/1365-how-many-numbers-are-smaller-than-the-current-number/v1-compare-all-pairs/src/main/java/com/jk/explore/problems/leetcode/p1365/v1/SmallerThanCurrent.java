package com.jk.explore.problems.leetcode.p1365.v1;

import java.util.*;

public class SmallerThanCurrent {

    public int[] smallerNumbersThanCurrent(int[] nums) {
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) for (int x : nums) if (x < nums[i]) out[i]++;
        return out;
    }
}
