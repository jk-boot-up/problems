package com.jk.explore.problems.leetcode.p1248.v1;

import java.util.*;

public class NiceSubarrays {

    public int numberOfSubarrays(int[] nums, int k) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            int odd = 0;
            for (int j = i; j < nums.length && odd <= k; j++) {
                odd += nums[j] % 2;
                if (odd == k) total++;
            }
        }
        return total;
    }
}
