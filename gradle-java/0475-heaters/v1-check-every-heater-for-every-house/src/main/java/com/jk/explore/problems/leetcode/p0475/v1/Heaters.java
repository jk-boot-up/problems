package com.jk.explore.problems.leetcode.p0475.v1;

import java.util.*;

public class Heaters {

    public int findRadius(int[] houses, int[] heaters) {
        int radius = 0;
        for (int h : houses) {
            int nearest = Integer.MAX_VALUE;
            for (int x : heaters) nearest = Math.min(nearest, Math.abs(x - h));
            radius = Math.max(radius, nearest);
        }
        return radius;
    }
}
