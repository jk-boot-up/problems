package com.jk.explore.problems.leetcode.p1610.v2;

import java.util.Arrays;
import java.util.List;

public class MaxVisiblePoints {

    public int visiblePoints(List<List<Integer>> points, int angle, List<Integer> location) {
        int here = 0, n = 0, best = 0;
        double[] d = new double[2 * points.size()];
        for (List<Integer> p : points) {
            int dx = p.get(0) - location.get(0), dy = p.get(1) - location.get(1);
            if (dx == 0 && dy == 0) here++;
            else d[n++] = Math.toDegrees(Math.atan2(dy, dx));
        }
        Arrays.sort(d, 0, n);
        for (int i = 0; i < n; i++) d[n + i] = d[i] + 360;
        for (int from = 0, to = 0; from < n; from++) {
            while (to < 2 * n && d[to] - d[from] <= angle + 1e-9) to++;
            best = Math.max(best, to - from);
        }
        return best + here;
    }
}
