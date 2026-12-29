package com.jk.explore.problems.leetcode.p0974.v2;

import java.util.*;

public class SubarraysDivisibleByK {

    public int subarraysDivByK(int[] nums, int k) {
        int[] seen = new int[k];
        seen[0] = 1;
        int remainder = 0, total = 0;
        for (int x : nums) {
            remainder = Math.floorMod(remainder + x, k);
            total += seen[remainder]++;
        }
        return total;
    }
}
