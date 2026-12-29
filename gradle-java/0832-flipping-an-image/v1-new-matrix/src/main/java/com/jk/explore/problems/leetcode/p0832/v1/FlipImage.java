package com.jk.explore.problems.leetcode.p0832.v1;

import java.util.*;

public class FlipImage {

    public int[][] flipAndInvertImage(int[][] image) {
        int n = image.length;
        int[][] out = new int[n][n];
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) out[r][c] = 1 - image[r][n - 1 - c];
        return out;
    }
}
