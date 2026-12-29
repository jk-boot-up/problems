package com.jk.explore.problems.leetcode.p0961.v1;

import java.util.*;

public class RepeatedNTimes {

    public int repeatedNTimes(int[] nums) {
        MyHashSet<Integer> seen = new MyHashSet<>();
        for (int x : nums) {
            if (seen.contains(x)) return x;
            seen.add(x);
        }
        return -1;
    }
}
