package com.jk.explore.problems.leetcode.p0057.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

public class InsertInterval {

    public int[][] insert(int[][] intervals, int[] newInterval) {
        int[][] all = Arrays.copyOf(intervals, intervals.length + 1);
        all[intervals.length] = newInterval;
        Arrays.sort(all, Comparator.comparingInt(x -> x[0]));
        List<int[]> out = new ArrayList<>();
        for (int[] x : all) {
            if (!out.isEmpty() && out.getLast()[1] >= x[0]) out.getLast()[1] = Math.max(out.getLast()[1], x[1]);
            else out.add(x.clone());
        }
        return out.toArray(new int[0][]);
    }
}
