package com.jk.explore.problems.leetcode.p1610.v1;

import java.util.ArrayList;
import java.util.List;

public class MaxVisiblePoints {

    public int visiblePoints(List<List<Integer>> points, int angle, List<Integer> location) {
        List<Double> d = new ArrayList<>();
        for (List<Integer> p : points) {
            int dx = p.get(0) - location.get(0), dy = p.get(1) - location.get(1);
            if (dx != 0 || dy != 0) d.add(Math.toDegrees(Math.atan2(dy, dx)));
        }
        int best = 0;
        for (double from : d) {
            int count = 0;
            for (double x : d) if ((x - from + 360) % 360 <= angle + 1e-9) count++;
            best = Math.max(best, count);
        }
        return best + points.size() - d.size();
    }
}
