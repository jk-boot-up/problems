package com.jk.explore.problems.leetcode.p2962.v2;

import java.util.*;

public class MaximumAtLeastK {

    public long countSubarrays(int[] nums, int k) {
        int max = 0, inside = 0, from = 0;
        for (int x : nums) max = Math.max(max, x);
        long total = 0;
        for (int x : nums) {
            if (x == max) inside++;
            while (inside == k) if (nums[from++] == max) inside--;
            total += from;
        }
        return total;
    }
}
