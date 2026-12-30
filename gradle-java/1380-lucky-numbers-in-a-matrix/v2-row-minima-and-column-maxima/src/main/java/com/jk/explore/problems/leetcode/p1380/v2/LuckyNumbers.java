package com.jk.explore.problems.leetcode.p1380.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class LuckyNumbers {

    public List<Integer> luckyNumbers(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[] rowMin = new int[m], colMax = new int[n];
        Arrays.fill(rowMin, Integer.MAX_VALUE);
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                rowMin[r] = Math.min(rowMin[r], matrix[r][c]);
                colMax[c] = Math.max(colMax[c], matrix[r][c]);
            }
        }
        List<Integer> lucky = new ArrayList<>();
        for (int min : rowMin) for (int max : colMax) if (min == max) lucky.add(min);
        return lucky;
    }
}
