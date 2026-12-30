package com.jk.explore.problems.leetcode.p0056.v1;

import java.util.ArrayList;
import java.util.List;

public class MergeIntervals {

    public int[][] merge(int[][] intervals) {
        List<int[]> merged = new ArrayList<>();
        for (int[] interval : intervals) merged = insert(merged, interval[0], interval[1]);
        return merged.toArray(new int[0][]);
    }

    private List<int[]> insert(List<int[]> list, int start, int end) {
        List<int[]> before = new ArrayList<>(), after = new ArrayList<>();
        for (int[] other : list) {
            if (other[1] < start) before.add(other);
            else if (other[0] > end) after.add(other);
            else {
                start = Math.min(start, other[0]);
                end = Math.max(end, other[1]);
            }
        }
        before.add(new int[]{start, end});
        before.addAll(after);
        return before;
    }
}
