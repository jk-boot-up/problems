package com.jk.explore.problems.leetcode.p2149.v2;

import java.util.*;

public class RearrangeBySign {

    public int[] rearrangeArray(int[] nums) {
        int[] out = new int[nums.length];
        int positive = 0, negative = 1;
        for (int x : nums) {
            if (x > 0) {
                out[positive] = x;
                positive += 2;
            } else {
                out[negative] = x;
                negative += 2;
            }
        }
        return out;
    }
}
