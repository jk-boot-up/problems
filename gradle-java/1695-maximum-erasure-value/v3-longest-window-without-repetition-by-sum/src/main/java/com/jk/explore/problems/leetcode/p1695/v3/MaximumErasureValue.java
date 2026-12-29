package com.jk.explore.problems.leetcode.p1695.v3;

import java.util.*;

public class MaximumErasureValue {

    public int maximumUniqueSubarray(int[] nums) {
        MyHashSet<Integer> window = new MyHashSet<>();
        int sum = 0, best = 0, from = 0;
        for (int x : nums) {
            while (window.contains(x)) {
                window.remove(nums[from]);
                sum -= nums[from++];
            }
            window.add(x);
            sum += x;
            best = Math.max(best, sum);
        }
        return best;
    }
}
