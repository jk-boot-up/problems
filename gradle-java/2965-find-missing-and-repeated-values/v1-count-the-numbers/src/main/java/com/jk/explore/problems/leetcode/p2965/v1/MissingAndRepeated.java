package com.jk.explore.problems.leetcode.p2965.v1;

import java.util.*;

public class MissingAndRepeated {

    public int[] findMissingAndRepeatedValues(int[][] grid) {
        int[] count = new int[grid.length * grid.length + 1], out = new int[2];
        for (int[] row : grid) for (int x : row) count[x]++;
        for (int x = 1; x < count.length; x++) {
            if (count[x] == 2) out[0] = x;
            if (count[x] == 0) out[1] = x;
        }
        return out;
    }
}
