package com.jk.explore.problems.leetcode.p0974.v1;

import java.util.*;

public class SubarraysDivisibleByK {

    public int subarraysDivByK(int[] nums, int k) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum % k == 0) total++;
            }
        }
        return total;
    }
}
