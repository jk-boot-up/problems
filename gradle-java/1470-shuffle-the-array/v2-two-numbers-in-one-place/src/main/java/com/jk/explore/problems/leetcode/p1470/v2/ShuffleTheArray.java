package com.jk.explore.problems.leetcode.p1470.v2;

import java.util.*;

public class ShuffleTheArray {

    public int[] shuffle(int[] nums, int n) {
        for (int i = 0; i < n; i++) nums[i] |= nums[i + n] << 10;
        for (int i = n - 1; i >= 0; i--) {
            int pair = nums[i];
            nums[2 * i + 1] = pair >> 10;
            nums[2 * i] = pair & 1023;
        }
        return nums;
    }
}
