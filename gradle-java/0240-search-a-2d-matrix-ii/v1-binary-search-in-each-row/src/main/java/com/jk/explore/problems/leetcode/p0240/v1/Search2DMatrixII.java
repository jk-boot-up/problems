package com.jk.explore.problems.leetcode.p0240.v1;

import java.util.Arrays;

public class Search2DMatrixII {

    public boolean searchMatrix(int[][] matrix, int target) {
        for (int[] row : matrix) {
            if (row[0] > target) return false;
            if (Arrays.binarySearch(row, target) >= 0) return true;
        }
        return false;
    }
}
