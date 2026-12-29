package com.jk.explore.problems.leetcode.p2009.v1;

import java.util.*;

public class MakeArrayContinuous {

    public int minOperations(int[] nums) {
        MyHashSet<Integer> values = new MyHashSet<>();
        for (int x : nums) values.add(x);
        int keep = 0;
        for (int x : values) {
            int inside = 0;
            for (int y : values) if (y >= x && y - x < nums.length) inside++;
            keep = Math.max(keep, inside);
        }
        return nums.length - keep;
    }
}
