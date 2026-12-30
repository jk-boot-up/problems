package com.jk.explore.problems.leetcode.p0986.v1;

import java.util.ArrayList;
import java.util.List;

public class IntervalIntersections {

    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        List<int[]> out = new ArrayList<>();
        for (int[] a : firstList) {
            for (int[] b : secondList) {
                int start = Math.max(a[0], b[0]), end = Math.min(a[1], b[1]);
                if (start <= end) out.add(new int[]{start, end});
            }
        }
        return out.toArray(new int[0][]);
    }
}
