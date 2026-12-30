package com.jk.explore.problems.leetcode.p0715.v1;

import java.util.ArrayList;
import java.util.List;

public class RangeModule {

    private List<int[]> ranges = new ArrayList<>();

    public void addRange(int left, int right) {
        List<int[]> next = new ArrayList<>();
        for (int[] r : ranges) {
            if (r[1] < left || r[0] > right) next.add(r);
            else {
                left = Math.min(left, r[0]);
                right = Math.max(right, r[1]);
            }
        }
        next.add(new int[]{left, right});
        ranges = next;
    }

    public boolean queryRange(int left, int right) {
        for (int[] r : ranges) if (r[0] <= left && right <= r[1]) return true;
        return false;
    }

    public void removeRange(int left, int right) {
        List<int[]> next = new ArrayList<>();
        for (int[] r : ranges) {
            if (r[0] < Math.min(r[1], left)) next.add(new int[]{r[0], Math.min(r[1], left)});
            if (Math.max(r[0], right) < r[1]) next.add(new int[]{Math.max(r[0], right), r[1]});
        }
        ranges = next;
    }
}
