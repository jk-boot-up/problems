package com.jk.explore.problems.leetcode.p2210.v1;

import java.util.*;

public class HillsAndValleys {

    public int countHillValley(int[] nums) {
        int count = 0;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] == nums[i - 1]) continue;
            int right = i;
            while (right < nums.length && nums[right] == nums[i]) right++;
            if (right == nums.length) break;
            if (nums[i - 1] < nums[i] == nums[right] < nums[i]) count++;
        }
        return count;
    }
}
