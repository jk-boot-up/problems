package com.jk.explore.problems.leetcode.p0452.v1;

import java.util.Arrays;
import java.util.Comparator;

public class MinimumArrows {

    public int findMinArrowShots(int[][] points) {
        Arrays.sort(points, Comparator.comparingInt(p -> p[0]));
        int arrows = 1, end = points[0][1];
        for (int[] p : points) {
            if (p[0] > end) {
                arrows++;
                end = p[1];
            } else {
                end = Math.min(end, p[1]);
            }
        }
        return arrows;
    }
}
