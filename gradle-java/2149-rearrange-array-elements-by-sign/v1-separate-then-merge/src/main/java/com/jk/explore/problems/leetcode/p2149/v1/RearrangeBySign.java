package com.jk.explore.problems.leetcode.p2149.v1;

import java.util.ArrayList;
import java.util.List;

public class RearrangeBySign {

    public int[] rearrangeArray(int[] nums) {
        List<Integer> positive = new ArrayList<>(), negative = new ArrayList<>();
        for (int x : nums) (x > 0 ? positive : negative).add(x);
        int[] out = new int[nums.length];
        for (int i = 0; i < positive.size(); i++) {
            out[2 * i] = positive.get(i);
            out[2 * i + 1] = negative.get(i);
        }
        return out;
    }
}
