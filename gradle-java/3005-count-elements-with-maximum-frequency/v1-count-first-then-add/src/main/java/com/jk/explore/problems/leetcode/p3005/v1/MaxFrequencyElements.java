package com.jk.explore.problems.leetcode.p3005.v1;

import java.util.*;

public class MaxFrequencyElements {

    public int maxFrequencyElements(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : nums) count.merge(x, 1, Integer::sum);
        int most = 0, total = 0;
        for (int c : count.values()) most = Math.max(most, c);
        for (int c : count.values()) if (c == most) total += c;
        return total;
    }
}
