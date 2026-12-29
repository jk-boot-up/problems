package com.jk.explore.problems.leetcode.p1248.v2;

import java.util.*;

public class NiceSubarrays {

    public int numberOfSubarrays(int[] nums, int k) {
        int[] seen = new int[nums.length + 1];
        seen[0] = 1;
        int odd = 0, total = 0;
        for (int x : nums) {
            odd += x % 2;
            if (odd >= k) total += seen[odd - k];
            seen[odd]++;
        }
        return total;
    }
}
