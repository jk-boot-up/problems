package com.jk.explore.problems.leetcode.p0376.v1;

import java.util.*;

public class WiggleSubsequence {

    public int wiggleMaxLength(int[] nums) {
        int n = nums.length, best = 1;
        int[] up = new int[n], down = new int[n];
        for (int i = 0; i < n; i++) {
            up[i] = down[i] = 1;
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) up[i] = Math.max(up[i], down[j] + 1);
                if (nums[j] > nums[i]) down[i] = Math.max(down[i], up[j] + 1);
            }
            best = Math.max(best, Math.max(up[i], down[i]));
        }
        return best;
    }
}
