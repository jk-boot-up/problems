package com.jk.explore.problems.leetcode.p1710.v1;

import java.util.Arrays;

public class MaximumUnitsOnTruck {

    public int maximumUnits(int[][] boxTypes, int truckSize) {
        Arrays.sort(boxTypes, (a, b) -> Integer.compare(b[1], a[1]));
        int units = 0;
        for (int[] type : boxTypes) {
            int boxes = Math.min(type[0], truckSize);
            units += boxes * type[1];
            truckSize -= boxes;
        }
        return units;
    }
}
