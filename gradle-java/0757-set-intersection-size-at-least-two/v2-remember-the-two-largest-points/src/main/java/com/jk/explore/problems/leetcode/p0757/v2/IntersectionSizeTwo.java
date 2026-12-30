package com.jk.explore.problems.leetcode.p0757.v2;

import java.util.Arrays;

public class IntersectionSizeTwo {

    public int intersectionSizeTwo(int[][] intervals) {
        int[][] sorted = intervals.clone();
        Arrays.sort(sorted, (a, b) -> a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(b[0], a[0]));
        int size = 0, second = -1, last = -1;
        for (int[] interval : sorted) {
            if (interval[0] <= second) continue;
            if (interval[0] <= last) {
                size++;
                second = last;
            } else {
                size += 2;
                second = interval[1] - 1;
            }
            last = interval[1];
        }
        return size;
    }
}
