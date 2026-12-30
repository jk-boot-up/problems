package com.jk.explore.problems.leetcode.p0026.v1;

import java.util.TreeSet;

public class RemoveDuplicates {

    public int removeDuplicates(int[] nums) {
        TreeSet<Integer> unique = new TreeSet<>();
        for (int x : nums) unique.add(x);
        int k = 0;
        for (int x : unique) nums[k++] = x;
        return k;
    }
}
