package com.jk.explore.problems.leetcode.p0763.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class PartitionLabels {

    public List<Integer> partitionLabels(String s) {
        List<int[]> areas = new ArrayList<>();
        for (char c = 'a'; c <= 'z'; c++) if (s.indexOf(c) >= 0) areas.add(new int[]{s.indexOf(c), s.lastIndexOf(c)});
        areas.sort(Comparator.comparingInt(a -> a[0]));
        List<Integer> sizes = new ArrayList<>();
        int start = 0, end = areas.getFirst()[1];
        for (int[] area : areas) {
            if (area[0] > end) {
                sizes.add(end - start + 1);
                start = area[0];
            }
            end = Math.max(end, area[1]);
        }
        sizes.add(end - start + 1);
        return sizes;
    }
}
