package com.jk.explore.problems.leetcode.p1590.v2;

import java.util.*;

public class SumDivisibleByP {

    public int minSubarray(int[] nums, int p) {
        int target = 0, prefix = 0, best = nums.length;
        for (int x : nums) target = (int) (((long) target + x) % p);
        if (target == 0) return 0;
        MyHashMap<Integer, Integer> last = new MyHashMap<>();
        last.put(0, -1);
        for (int i = 0; i < nums.length; i++) {
            prefix = (int) (((long) prefix + nums[i]) % p);
            Integer before = last.get((prefix - target + p) % p);
            if (before != null) best = Math.min(best, i - before);
            last.put(prefix, i);
        }
        return best == nums.length ? -1 : best;
    }
}
