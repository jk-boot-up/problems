package com.jk.explore.problems.leetcode.p0930.v1;

import java.util.*;

public class BinarySubarraysWithSum {

    public int numSubarraysWithSum(int[] nums, int goal) {
        int count = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = 0;
            for (int j = i; j < nums.length && sum <= goal; j++) {
                sum += nums[j];
                if (sum == goal) count++;
            }
        }
        return count;
    }
}
