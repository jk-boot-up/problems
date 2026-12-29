package com.jk.explore.problems.leetcode.p2560.v2;

import java.util.*;

public class HouseRobberFour {

    public int minCapability(int[] nums, int k) {
        int lo = 1, hi = 0;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2, houses = 0;
            for (int i = 0; i < nums.length; i++) {
                if (nums[i] > mid) continue;
                houses++;
                i++; // skip the neighbour
            }
            if (houses >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
