package com.jk.explore.problems.leetcode.p1840.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class MaximumBuildingHeight {

    public int maxBuilding(int n, int[][] restrictions) {
        List<int[]> limits = new ArrayList<>(List.of(restrictions));
        limits.add(new int[]{1, 0});
        limits.sort(Comparator.comparingInt(x -> x[0]));
        int best = 0, lastId = 1, lastHeight = 0;
        for (int[] a : limits) {
            int height = a[1];
            for (int[] b : limits) height = Math.min(height, b[1] + Math.abs(a[0] - b[0]));
            best = Math.max(best, (height + lastHeight + a[0] - lastId) / 2);
            lastId = a[0];
            lastHeight = height;
        }
        return Math.max(best, lastHeight + n - lastId);
    }
}
