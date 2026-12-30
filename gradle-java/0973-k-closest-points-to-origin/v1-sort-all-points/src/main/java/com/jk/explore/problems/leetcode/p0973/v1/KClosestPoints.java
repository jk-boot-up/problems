package com.jk.explore.problems.leetcode.p0973.v1;

import java.util.Arrays;
import java.util.Comparator;

public class KClosestPoints {

    public int[][] kClosest(int[][] points, int k) {
        int[][] sorted = points.clone();
        Arrays.sort(sorted, Comparator.comparingInt(p -> p[0] * p[0] + p[1] * p[1]));
        return Arrays.copyOf(sorted, k);
    }
}
