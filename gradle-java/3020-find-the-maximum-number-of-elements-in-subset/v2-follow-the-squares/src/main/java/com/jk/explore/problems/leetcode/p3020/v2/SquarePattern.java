package com.jk.explore.problems.leetcode.p3020.v2;

import java.util.*;

public class SquarePattern {

    public int maximumLength(int[] nums) {
        MyHashMap<Long, Integer> count = new MyHashMap<>();
        for (int x : nums) count.merge((long) x, 1, Integer::sum);
        int ones = count.getOrDefault(1L, 0), best = ones % 2 == 1 ? ones : ones - 1;
        for (long start : count.keys()) {
            if (start == 1) continue;
            int length = 0;
            long x = start;
            for (; count.getOrDefault(x, 0) >= 2; x *= x) length += 2;
            best = Math.max(best, count.containsKey(x) ? length + 1 : length - 1);
        }
        return best;
    }
}
