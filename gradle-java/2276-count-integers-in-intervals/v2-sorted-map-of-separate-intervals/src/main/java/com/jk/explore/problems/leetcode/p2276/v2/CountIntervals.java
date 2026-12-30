package com.jk.explore.problems.leetcode.p2276.v2;

import java.util.Map;
import java.util.TreeMap;

public class CountIntervals {

    private final TreeMap<Integer, Integer> intervals = new TreeMap<>();
    private int count;

    public void add(int left, int right) {
        Map.Entry<Integer, Integer> other = intervals.floorEntry(right);
        while (other != null && other.getValue() >= left) {
            left = Math.min(left, other.getKey());
            right = Math.max(right, other.getValue());
            count -= other.getValue() - other.getKey() + 1;
            intervals.remove(other.getKey());
            other = intervals.floorEntry(right);
        }
        intervals.put(left, right);
        count += right - left + 1;
    }

    public int count() {
        return count;
    }
}
