package com.jk.explore.problems.leetcode.p0546.v2;

import java.util.*;

public class RemoveBoxes {

    private int[] boxes;
    private int[][][] memo;

    public int removeBoxes(int[] boxes) {
        int n = boxes.length;
        this.boxes = boxes;
        memo = new int[n][n][n];
        return best(0, n - 1, 0);
    }

    private int best(int l, int r, int k) {
        if (l > r) return 0;
        if (memo[l][r][k] > 0) return memo[l][r][k];
        int start = l, group = k;
        while (l < r && boxes[l + 1] == boxes[l]) { // equal neighbours always go together
            l++;
            k++;
        }
        int points = (k + 1) * (k + 1) + best(l + 1, r, 0);
        for (int m = l + 1; m <= r; m++)
            if (boxes[m] == boxes[l]) points = Math.max(points, best(l + 1, m - 1, 0) + best(m, r, k + 1));
        return memo[start][r][group] = points;
    }
}
