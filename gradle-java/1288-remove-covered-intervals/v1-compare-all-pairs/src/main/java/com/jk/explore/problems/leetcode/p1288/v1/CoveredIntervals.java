package com.jk.explore.problems.leetcode.p1288.v1;

import java.util.*;

public class CoveredIntervals {

    public int removeCoveredIntervals(int[][] intervals) {
        int left = 0;
        for (int[] a : intervals) {
            boolean covered = false;
            for (int[] b : intervals) covered |= a != b && b[0] <= a[0] && a[1] <= b[1];
            if (!covered) left++;
        }
        return left;
    }
}
