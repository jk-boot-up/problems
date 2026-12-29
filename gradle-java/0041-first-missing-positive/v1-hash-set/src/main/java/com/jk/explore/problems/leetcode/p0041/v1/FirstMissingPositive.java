package com.jk.explore.problems.leetcode.p0041.v1;

import java.util.*;

public class FirstMissingPositive {

    public int firstMissingPositive(int[] nums) {
        MyHashSet<Integer> present = new MyHashSet<>();
        for (int x : nums) present.add(x);
        int candidate = 1;
        while (present.contains(candidate)) candidate++;
        return candidate;
    }
}
