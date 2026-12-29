package com.jk.explore.problems.leetcode.p1901.v2;

import java.util.*;

public class PeakInGrid {

    public int[] findPeakGrid(int[][] mat) {
        int lo = 0, hi = mat[0].length - 1;
        while (true) {
            int c = (lo + hi) / 2, r = 0;
            for (int i = 1; i < mat.length; i++) if (mat[i][c] > mat[r][c]) r = i;
            if (c > lo && mat[r][c - 1] > mat[r][c]) hi = c - 1;
            else if (c < hi && mat[r][c + 1] > mat[r][c]) lo = c + 1;
            else return new int[]{r, c};
        }
    }
}
