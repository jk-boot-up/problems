package com.jk.explore.problems.leetcode.p1727.v1;

import java.util.Arrays;

public class LargestRearrangedSubmatrix {

    public int largestSubmatrix(int[][] matrix) {
        int n = matrix[0].length, best = 0;
        int[] height = new int[n];
        for (int[] row : matrix) {
            for (int c = 0; c < n; c++) height[c] = row[c] == 0 ? 0 : height[c] + 1;
            int[] sorted = height.clone();
            Arrays.sort(sorted);
            for (int i = 0; i < n; i++) best = Math.max(best, sorted[i] * (n - i));
        }
        return best;
    }
}
