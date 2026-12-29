package com.jk.explore.problems.leetcode.p2161.v1;

import java.util.*;

public class PivotPartition {

    public int[] pivotArray(int[] nums, int pivot) {
        int[] out = new int[nums.length];
        int next = 0;
        for (int group = -1; group <= 1; group++)
            for (int x : nums) if (Integer.compare(x, pivot) == group) out[next++] = x;
        return out;
    }
}
