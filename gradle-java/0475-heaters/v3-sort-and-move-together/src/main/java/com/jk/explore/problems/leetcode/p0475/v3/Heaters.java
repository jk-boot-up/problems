package com.jk.explore.problems.leetcode.p0475.v3;

import java.util.Arrays;

public class Heaters {

    public int findRadius(int[] houses, int[] heaters) {
        Arrays.sort(houses);
        Arrays.sort(heaters);
        int radius = 0, j = 0;
        for (int h : houses) {
            while (j + 1 < heaters.length && Math.abs(heaters[j + 1] - h) <= Math.abs(heaters[j] - h)) j++;
            radius = Math.max(radius, Math.abs(heaters[j] - h));
        }
        return radius;
    }
}
