package com.jk.explore.problems.leetcode.p0715.v2;

import java.util.Map;
import java.util.TreeMap;

public class RangeModule {

    private final TreeMap<Integer, Integer> ranges = new TreeMap<>();

    public void addRange(int left, int right) {
        Map.Entry<Integer, Integer> a = ranges.floorEntry(left), b = ranges.floorEntry(right);
        if (a != null && a.getValue() >= left) left = a.getKey();
        if (b != null && b.getValue() > right) right = b.getValue();
        ranges.subMap(left, true, right, true).clear();
        ranges.put(left, right);
    }

    public boolean queryRange(int left, int right) {
        Map.Entry<Integer, Integer> a = ranges.floorEntry(left);
        return a != null && a.getValue() >= right;
    }

    public void removeRange(int left, int right) {
        Map.Entry<Integer, Integer> a = ranges.lowerEntry(left), b = ranges.lowerEntry(right);
        if (b != null && b.getValue() > right) ranges.put(right, b.getValue());
        if (a != null && a.getValue() > left) ranges.put(a.getKey(), left);
        ranges.subMap(left, true, right, false).clear();
    }
}
