package com.jk.explore.problems.leetcode.p2418.v1;

import java.util.*;

public class SortPeople {

    public String[] sortPeople(String[] names, int[] heights) {
        String[] out = new String[names.length];
        for (int i = 0; i < names.length; i++) {
            int taller = 0;
            for (int h : heights) if (h > heights[i]) taller++;
            out[taller] = names[i];
        }
        return out;
    }
}
