package com.jk.explore.problems.leetcode.p2948.v2;

import java.util.Arrays;
import java.util.Comparator;

public class SmallestArrayBySwapping {

    public int[] lexicographicallySmallestArray(int[] nums, int limit) {
        int n = nums.length;
        Integer[] byValue = new Integer[n];
        for (int i = 0; i < n; i++) byValue[i] = i;
        Arrays.sort(byValue, Comparator.comparingInt(i -> nums[i]));
        int[] out = new int[n];
        for (int from = 0, to; from < n; from = to) {
            to = from + 1;
            while (to < n && nums[byValue[to]] - nums[byValue[to - 1]] <= limit) to++;
            Integer[] places = Arrays.copyOfRange(byValue, from, to);
            Arrays.sort(places);
            for (int k = from; k < to; k++) out[places[k - from]] = nums[byValue[k]];
        }
        return out;
    }
}
