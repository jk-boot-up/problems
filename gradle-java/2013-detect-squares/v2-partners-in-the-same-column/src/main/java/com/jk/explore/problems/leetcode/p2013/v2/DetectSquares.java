package com.jk.explore.problems.leetcode.p2013.v2;

import java.util.*;

public class DetectSquares {

    private final int[][] at = new int[1001][1001];

    public DetectSquares() {
    }

    public void add(int[] point) {
        at[point[0]][point[1]]++;
    }

    public int count(int[] point) {
        int x = point[0], y = point[1], total = 0;
        for (int y2 = 0; y2 <= 1000; y2++) {
            int side = Math.abs(y2 - y);
            if (side == 0 || at[x][y2] == 0) continue;
            if (x >= side) total += at[x][y2] * at[x - side][y] * at[x - side][y2];
            if (x + side <= 1000) total += at[x][y2] * at[x + side][y] * at[x + side][y2];
        }
        return total;
    }
}
