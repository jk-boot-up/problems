package com.jk.explore.problems.leetcode.p0149.v1;

import java.util.*;

public class MaxPointsOnALine {

    public int maxPoints(int[][] points) {
        int n = points.length, best = Math.min(n, 2);
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                long dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int count = 2;
                for (int k = j + 1; k < n; k++)
                    if (dx * (points[k][1] - points[i][1]) == dy * (points[k][0] - points[i][0])) count++;
                best = Math.max(best, count);
            }
        }
        return best;
    }
}
