package com.jk.explore.problems.leetcode.p2276.v1;

import java.util.ArrayList;
import java.util.List;

public class CountIntervals {

    private List<int[]> intervals = new ArrayList<>();
    private int count;

    public void add(int left, int right) {
        List<int[]> rest = new ArrayList<>();
        int newLeft = left, newRight = right;
        for (int[] other : intervals) {
            if (other[1] < left || other[0] > right) {
                rest.add(other);
                continue;
            }
            newLeft = Math.min(newLeft, other[0]);
            newRight = Math.max(newRight, other[1]);
            count -= other[1] - other[0] + 1;
        }
        rest.add(new int[]{newLeft, newRight});
        count += newRight - newLeft + 1;
        intervals = rest;
    }

    public int count() {
        return count;
    }
}
