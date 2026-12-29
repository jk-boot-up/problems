package com.jk.explore.problems.leetcode.p0835.v1;

import java.util.*;

public class ImageOverlap {

    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length, best = 0;
        for (int dy = -n + 1; dy < n; dy++) {
            for (int dx = -n + 1; dx < n; dx++) {
                int overlap = 0;
                for (int r = Math.max(0, -dy); r < Math.min(n, n - dy); r++)
                    for (int c = Math.max(0, -dx); c < Math.min(n, n - dx); c++) overlap += img1[r][c] & img2[r + dy][c + dx];
                best = Math.max(best, overlap);
            }
        }
        return best;
    }
}
