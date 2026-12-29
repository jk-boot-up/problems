package com.jk.explore.problems.leetcode.p2672.v2;

import java.util.*;

public class AdjacentSameColor {

    public int[] colorTheArray(int n, int[][] queries) {
        int[] color = new int[n + 2], out = new int[queries.length]; // a 0 on both sides
        int same = 0;
        for (int q = 0; q < queries.length; q++) {
            int i = queries[q][0] + 1;
            same -= matches(color, i);
            color[i] = queries[q][1];
            same += matches(color, i);
            out[q] = same;
        }
        return out;
    }

    private int matches(int[] color, int i) {
        if (color[i] == 0) return 0;
        return (color[i - 1] == color[i] ? 1 : 0) + (color[i + 1] == color[i] ? 1 : 0);
    }
}
