package com.jk.explore.problems.leetcode.p2161.v2;

import java.util.*;

public class PivotPartition {

    public int[] pivotArray(int[] nums, int pivot) {
        int n = nums.length, front = 0, back = n - 1;
        int[] out = new int[n];
        for (int i = 0, j = n - 1; i < n; i++, j--) {
            if (nums[i] < pivot) out[front++] = nums[i];
            if (nums[j] > pivot) out[back--] = nums[j];
        }
        while (front <= back) out[front++] = pivot;
        return out;
    }
}
