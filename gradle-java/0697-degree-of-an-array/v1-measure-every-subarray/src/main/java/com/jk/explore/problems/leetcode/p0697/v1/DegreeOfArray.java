package com.jk.explore.problems.leetcode.p0697.v1;

import java.util.*;

public class DegreeOfArray {

    public int findShortestSubArray(int[] nums) {
        int degree = 0, best = nums.length;
        MyHashMap<Integer, Integer> all = new MyHashMap<>();
        for (int x : nums) degree = Math.max(degree, all.merge(x, 1, Integer::sum));
        for (int i = 0; i < nums.length; i++) {
            MyHashMap<Integer, Integer> count = new MyHashMap<>();
            for (int j = i; j < nums.length; j++) {
                if (count.merge(nums[j], 1, Integer::sum) == degree) {
                    best = Math.min(best, j - i + 1);
                    break;
                }
            }
        }
        return best;
    }
}
