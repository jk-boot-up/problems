package com.jk.explore.problems.leetcode.p1814.v2;

import java.util.*;

public class NicePairs {

    public int countNicePairs(int[] nums) {
        MyHashMap<Integer, Integer> seen = new MyHashMap<>();
        long pairs = 0;
        for (int x : nums) {
            int reversed = 0;
            for (int rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
            int before = seen.getOrDefault(x - reversed, 0);
            pairs += before;
            seen.put(x - reversed, before + 1);
        }
        return (int) (pairs % 1_000_000_007);
    }
}
