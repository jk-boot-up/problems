package com.jk.explore.problems.leetcode.p2672.v1;

import java.util.*;

public class AdjacentSameColor {

    public int[] colorTheArray(int n, int[][] queries) {
        int[] color = new int[n], out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            color[queries[q][0]] = queries[q][1];
            for (int i = 1; i < n; i++) if (color[i] != 0 && color[i] == color[i - 1]) out[q]++;
        }
        return out;
    }
}
