package com.jk.explore.problems.leetcode.p2965.v2;

import java.util.*;

public class MissingAndRepeated {

    public int[] findMissingAndRepeatedValues(int[][] grid) {
        long d = 0, q = 0, expected = 1;
        for (int[] row : grid) {
            for (int x : row) {
                d += x - expected;
                q += (long) x * x - expected * expected;
                expected++;
            }
        }
        long sum = q / d;
        return new int[]{(int) (sum + d) / 2, (int) (sum - d) / 2};
    }
}
