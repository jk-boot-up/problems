package com.jk.explore.problems.leetcode.p1901.v1;

import java.util.*;

public class PeakInGrid {

    public int[] findPeakGrid(int[][] mat) {
        int r = 0, c = 0, m = mat.length, n = mat[0].length;
        while (true) {
            int x = mat[r][c];
            if (r > 0 && mat[r - 1][c] > x) r--;
            else if (r + 1 < m && mat[r + 1][c] > x) r++;
            else if (c > 0 && mat[r][c - 1] > x) c--;
            else if (c + 1 < n && mat[r][c + 1] > x) c++;
            else return new int[]{r, c};
        }
    }
}
