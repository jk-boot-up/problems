package com.jk.explore.problems.leetcode.p1266.v1;

import java.util.*;

public class VisitAllPoints {

    public int minTimeToVisitAllPoints(int[][] points) {
        int x = points[0][0], y = points[0][1], time = 0;
        for (int[] p : points) {
            while (x != p[0] || y != p[1]) {
                x += Integer.compare(p[0], x);
                y += Integer.compare(p[1], y);
                time++;
            }
        }
        return time;
    }
}
