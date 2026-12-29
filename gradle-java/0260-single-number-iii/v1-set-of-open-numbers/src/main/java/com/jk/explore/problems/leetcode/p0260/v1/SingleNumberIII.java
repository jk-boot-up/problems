package com.jk.explore.problems.leetcode.p0260.v1;

import java.util.*;

public class SingleNumberIII {

    public int[] singleNumber(int[] nums) {
        MyHashSet<Integer> open = new MyHashSet<>();
        for (int x : nums) if (!open.add(x)) open.remove(x);
        int[] out = new int[2];
        int i = 0;
        for (int x : open) out[i++] = x;
        return out;
    }
}
