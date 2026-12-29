package com.jk.explore.problems.leetcode.p0835.v3;

import java.util.*;

public class ImageOverlap {

    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length, mask = (1 << n) - 1, best = 0;
        int[] a = rows(img1), b = rows(img2);
        for (int dy = -n + 1; dy < n; dy++) {
            for (int dx = -n + 1; dx < n; dx++) {
                int overlap = 0;
                for (int r = Math.max(0, -dy); r < Math.min(n, n - dy); r++) {
                    int shifted = dx < 0 ? a[r] << -dx & mask : a[r] >> dx;
                    overlap += Integer.bitCount(shifted & b[r + dy]);
                }
                best = Math.max(best, overlap);
            }
        }
        return best;
    }

    private int[] rows(int[][] image) {
        int[] rows = new int[image.length];
        for (int r = 0; r < rows.length; r++) for (int cell : image[r]) rows[r] = rows[r] << 1 | cell;
        return rows;
    }
}
