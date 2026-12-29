package com.jk.explore.problems.leetcode.p0719.v1;

import java.util.*;

public class KthSmallestPairDistance {

    public int smallestDistancePair(int[] nums, int k) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1];
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < i; j++) count[Math.abs(nums[i] - nums[j])]++;
        int distance = 0;
        while (k > count[distance]) k -= count[distance++];
        return distance;
    }
}
