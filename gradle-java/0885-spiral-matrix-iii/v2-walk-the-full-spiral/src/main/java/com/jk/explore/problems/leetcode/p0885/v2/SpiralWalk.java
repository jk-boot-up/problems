package com.jk.explore.problems.leetcode.p0885.v2;

import java.util.*;

public class SpiralWalk {

    public int[][] spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        int[][] out = new int[rows * cols][];
        int r = rStart, c = cStart, dr = 0, dc = 1, found = 0;
        out[found++] = new int[]{r, c};
        for (int side = 0; found < out.length; side++) {
            for (int step = 0; step < side / 2 + 1; step++) {
                r += dr;
                c += dc;
                if (r >= 0 && r < rows && c >= 0 && c < cols) out[found++] = new int[]{r, c};
            }
            int t = dr;
            dr = dc;
            dc = -t;
        }
        return out;
    }
}
