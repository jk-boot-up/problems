package com.jk.explore.problems.leetcode.p0992.v1;

import java.util.*;

public class SubarraysKDistinct {

    public int subarraysWithKDistinct(int[] nums, int k) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            boolean[] seen = new boolean[nums.length + 1];
            int distinct = 0;
            for (int j = i; j < nums.length; j++) {
                if (!seen[nums[j]]) {
                    seen[nums[j]] = true;
                    distinct++;
                }
                if (distinct > k) break;
                if (distinct == k) total++;
            }
        }
        return total;
    }
}
