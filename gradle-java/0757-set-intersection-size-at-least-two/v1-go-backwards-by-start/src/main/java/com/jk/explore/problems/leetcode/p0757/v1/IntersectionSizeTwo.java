package com.jk.explore.problems.leetcode.p0757.v1;

import java.util.Arrays;

public class IntersectionSizeTwo {

    public int intersectionSizeTwo(int[][] intervals) {
        int[][] sorted = intervals.clone();
        Arrays.sort(sorted, (a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(a[1], b[1]));
        int[] needed = new int[sorted.length];
        Arrays.fill(needed, 2);
        int size = 0;
        for (int i = 0; i < sorted.length; i++) {
            int amount = needed[i];
            size += amount;
            for (int point = sorted[i][0]; point < sorted[i][0] + amount; point++)
                for (int j = i; j < sorted.length; j++) if (needed[j] > 0 && point <= sorted[j][1]) needed[j]--;
        }
        return size;
    }
}
