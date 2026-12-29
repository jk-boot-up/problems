package com.jk.explore.problems.leetcode.p3069.v1;

import java.util.*;

public class DistributeElements {

    public int[] resultArray(int[] nums) {
        int n = nums.length, left = 0, right = n - 1;
        int[] out = new int[n];
        out[left] = nums[0];
        out[right] = nums[1];
        for (int i = 2; i < n; i++) {
            if (out[left] > out[right]) out[++left] = nums[i];
            else out[--right] = nums[i];
        }
        for (int i = right, j = n - 1; i < j; i++, j--) {
            int t = out[i];
            out[i] = out[j];
            out[j] = t;
        }
        return out;
    }
}
