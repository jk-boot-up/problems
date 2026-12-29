package com.jk.explore.problems.leetcode.p0905.v1;

import java.util.*;

public class SortArrayByParity {

    public int[] sortArrayByParity(int[] nums) {
        int[] out = new int[nums.length];
        int k = 0;
        for (int parity = 0; parity < 2; parity++)
            for (int x : nums) if (x % 2 == parity) out[k++] = x;
        return out;
    }
}
