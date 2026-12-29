package com.jk.explore.problems.leetcode.p0494.v2;

import java.util.*;

public class TargetSum {

    public int findTargetSumWays(int[] nums, int target) {
        MyHashMap<Integer, Integer> ways = new MyHashMap<>();
        ways.put(0, 1);
        for (int x : nums) {
            MyHashMap<Integer, Integer> next = new MyHashMap<>();
            for (int sum : ways.keys()) {
                next.merge(sum + x, ways.get(sum), Integer::sum);
                next.merge(sum - x, ways.get(sum), Integer::sum);
            }
            ways = next;
        }
        return ways.getOrDefault(target, 0);
    }
}
