package com.jk.explore.problems.leetcode.p3191.v2;

import java.util.*;

public class FlipThreeToOnes {

    public int minOperations(int[] nums) {
        int operations = 0, last = 0, beforeLast = 0;
        for (int i = 0; i < nums.length; i++) {
            int now = 1 ^ nums[i] ^ last ^ beforeLast; // 1 if a group has to start here
            if (now == 1 && i + 2 >= nums.length) return -1;
            operations += now;
            beforeLast = last;
            last = now;
        }
        return operations;
    }
}
