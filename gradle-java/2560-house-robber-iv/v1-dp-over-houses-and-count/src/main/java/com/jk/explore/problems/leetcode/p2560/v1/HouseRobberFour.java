package com.jk.explore.problems.leetcode.p2560.v1;

import java.util.Arrays;

public class HouseRobberFour {

    public int minCapability(int[] nums, int k) {
        int none = Integer.MAX_VALUE;
        int[] before = new int[k + 1], last = new int[k + 1];
        Arrays.fill(before, 1, k + 1, none);
        Arrays.fill(last, 1, k + 1, none);
        for (int x : nums) {
            int[] now = new int[k + 1];
            for (int j = 1; j <= k; j++) now[j] = Math.min(last[j], Math.max(x, before[j - 1]));
            before = last;
            last = now;
        }
        return last[k];
    }
}
