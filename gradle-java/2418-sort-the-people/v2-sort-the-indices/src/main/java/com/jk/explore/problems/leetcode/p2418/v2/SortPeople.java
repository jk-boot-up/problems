package com.jk.explore.problems.leetcode.p2418.v2;

import java.util.Arrays;
import java.util.Comparator;

public class SortPeople {

    public String[] sortPeople(String[] names, int[] heights) {
        Integer[] order = new Integer[names.length];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> -heights[i]));
        String[] out = new String[names.length];
        for (int i = 0; i < out.length; i++) out[i] = names[order[i]];
        return out;
    }
}
