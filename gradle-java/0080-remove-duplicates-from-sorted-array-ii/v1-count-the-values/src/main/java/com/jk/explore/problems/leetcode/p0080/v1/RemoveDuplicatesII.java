package com.jk.explore.problems.leetcode.p0080.v1;

import java.util.*;

public class RemoveDuplicatesII {

    public int removeDuplicates(int[] nums) {
        MyHashMap<Integer, Integer> kept = new MyHashMap<>();
        int size = 0;
        for (int x : nums) {
            if (kept.getOrDefault(x, 0) == 2) continue;
            kept.merge(x, 1, Integer::sum);
            nums[size++] = x;
        }
        return size;
    }
}
