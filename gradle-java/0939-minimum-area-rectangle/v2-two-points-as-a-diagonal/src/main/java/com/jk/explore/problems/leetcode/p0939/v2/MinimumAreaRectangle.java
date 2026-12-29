package com.jk.explore.problems.leetcode.p0939.v2;

import java.util.*;

public class MinimumAreaRectangle {

    public int minAreaRect(int[][] points) {
        MyHashSet<Integer> set = new MyHashSet<>();
        for (int[] p : points) set.add(p[0] * 40_001 + p[1]);
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < points.length; i++) {
            for (int j = i + 1; j < points.length; j++) {
                int[] a = points[i], b = points[j];
                int area = Math.abs(a[0] - b[0]) * Math.abs(a[1] - b[1]);
                if (area == 0 || area >= best) continue;
                if (set.contains(a[0] * 40_001 + b[1]) && set.contains(b[0] * 40_001 + a[1])) best = area;
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }
}
