package com.jk.explore.problems.leetcode.p0835.v2;

import java.util.ArrayList;
import java.util.List;

public class ImageOverlap {

    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length, best = 0;
        List<int[]> a = ones(img1), b = ones(img2);
        int[][] count = new int[2 * n][2 * n];
        for (int[] p : a) for (int[] q : b) best = Math.max(best, ++count[q[0] - p[0] + n][q[1] - p[1] + n]);
        return best;
    }

    private List<int[]> ones(int[][] image) {
        List<int[]> cells = new ArrayList<>();
        for (int r = 0; r < image.length; r++)
            for (int c = 0; c < image.length; c++) if (image[r][c] == 1) cells.add(new int[]{r, c});
        return cells;
    }
}
