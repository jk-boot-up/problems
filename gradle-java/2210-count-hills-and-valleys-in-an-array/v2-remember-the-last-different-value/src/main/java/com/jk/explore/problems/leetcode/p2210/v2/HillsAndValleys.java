package com.jk.explore.problems.leetcode.p2210.v2;

import java.util.*;

public class HillsAndValleys {

    public int countHillValley(int[] nums) {
        int count = 0, left = nums[0];
        for (int i = 1; i < nums.length - 1; i++) {
            int x = nums[i], right = nums[i + 1];
            if (x == right) continue;
            if (left < x && right < x || left > x && right > x) count++;
            left = x;
        }
        return count;
    }
}
