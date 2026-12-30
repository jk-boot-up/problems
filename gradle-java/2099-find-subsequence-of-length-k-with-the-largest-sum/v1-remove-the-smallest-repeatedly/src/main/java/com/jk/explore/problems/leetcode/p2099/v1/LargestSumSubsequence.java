package com.jk.explore.problems.leetcode.p2099.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class LargestSumSubsequence {

    public int[] maxSubsequence(int[] nums, int k) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        while (list.size() > k) list.remove(Collections.min(list));
        int[] out = new int[k];
        for (int i = 0; i < k; i++) out[i] = list.get(i);
        return out;
    }
}
