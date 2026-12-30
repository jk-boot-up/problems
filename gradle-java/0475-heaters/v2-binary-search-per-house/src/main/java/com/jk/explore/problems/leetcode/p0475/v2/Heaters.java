package com.jk.explore.problems.leetcode.p0475.v2;

import java.util.Arrays;

public class Heaters {

    public int findRadius(int[] houses, int[] heaters) {
        Arrays.sort(heaters);
        int radius = 0;
        for (int h : houses) {
            int i = Arrays.binarySearch(heaters, h);
            if (i >= 0) continue;
            i = -i - 1;
            int left = i > 0 ? h - heaters[i - 1] : Integer.MAX_VALUE;
            int right = i < heaters.length ? heaters[i] - h : Integer.MAX_VALUE;
            radius = Math.max(radius, Math.min(left, right));
        }
        return radius;
    }
}
