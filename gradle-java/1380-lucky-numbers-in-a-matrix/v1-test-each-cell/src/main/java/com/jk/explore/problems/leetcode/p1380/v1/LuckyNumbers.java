package com.jk.explore.problems.leetcode.p1380.v1;

import java.util.ArrayList;
import java.util.List;

public class LuckyNumbers {

    public List<Integer> luckyNumbers(int[][] matrix) {
        List<Integer> lucky = new ArrayList<>();
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++) if (isLucky(matrix, r, c)) lucky.add(matrix[r][c]);
        return lucky;
    }

    private boolean isLucky(int[][] matrix, int r, int c) {
        for (int x : matrix[r]) if (x < matrix[r][c]) return false;
        for (int[] row : matrix) if (row[c] > matrix[r][c]) return false;
        return true;
    }
}
