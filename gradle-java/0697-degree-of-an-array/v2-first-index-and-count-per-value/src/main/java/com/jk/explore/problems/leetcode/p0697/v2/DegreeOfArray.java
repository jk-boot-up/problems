package com.jk.explore.problems.leetcode.p0697.v2;

import java.util.*;

public class DegreeOfArray {

    public int findShortestSubArray(int[] nums) {
        MyHashMap<Integer, Integer> first = new MyHashMap<>(), count = new MyHashMap<>();
        int degree = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            first.putIfAbsent(nums[i], i);
            int c = count.merge(nums[i], 1, Integer::sum), length = i - first.get(nums[i]) + 1;
            if (c > degree || c == degree && length < best) {
                degree = c;
                best = length;
            }
        }
        return best;
    }
}
