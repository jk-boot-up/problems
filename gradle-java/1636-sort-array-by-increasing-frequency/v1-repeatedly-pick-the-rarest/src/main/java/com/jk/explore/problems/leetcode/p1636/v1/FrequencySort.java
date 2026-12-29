package com.jk.explore.problems.leetcode.p1636.v1;

import java.util.*;

public class FrequencySort {

    public int[] frequencySort(int[] nums) {
        int[] count = new int[201], out = new int[nums.length];
        for (int x : nums) count[x + 100]++;
        for (int k = 0; k < out.length; ) {
            int best = -1;
            for (int v = 0; v < 201; v++)
                if (count[v] > 0 && (best < 0 || count[v] <= count[best])) best = v;
            for (; count[best] > 0; count[best]--) out[k++] = best - 100;
        }
        return out;
    }
}
