package com.jk.explore.problems.leetcode.p2592.v1;

import java.util.*;

public class MaximizeGreatness {

    public int maximizeGreatness(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int most = 0;
        for (int x : nums) most = Math.max(most, count.merge(x, 1, Integer::sum));
        return nums.length - most;
    }
}
