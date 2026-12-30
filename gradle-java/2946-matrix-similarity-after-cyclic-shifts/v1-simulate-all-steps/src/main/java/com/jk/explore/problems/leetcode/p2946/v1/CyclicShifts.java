package com.jk.explore.problems.leetcode.p2946.v1;

import java.util.Arrays;

public class CyclicShifts {

    public boolean areSimilar(int[][] mat, int k) {
        for (int r = 0; r < mat.length; r++) {
            int[] row = mat[r].clone();
            int last = row.length - 1;
            for (int step = 0; step < k; step++) {
                if (r % 2 == 0) {
                    int first = row[0];
                    System.arraycopy(row, 1, row, 0, last);
                    row[last] = first;
                } else {
                    int end = row[last];
                    System.arraycopy(row, 0, row, 1, last);
                    row[0] = end;
                }
            }
            if (!Arrays.equals(row, mat[r])) return false;
        }
        return true;
    }
}
