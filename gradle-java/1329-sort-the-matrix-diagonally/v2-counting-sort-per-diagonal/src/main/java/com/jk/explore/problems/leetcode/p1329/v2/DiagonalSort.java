package com.jk.explore.problems.leetcode.p1329.v2;

import java.util.*;

public class DiagonalSort {

    public int[][] diagonalSort(int[][] mat) {
        for (int c = 0; c < mat[0].length; c++) sort(mat, 0, c);
        for (int r = 1; r < mat.length; r++) sort(mat, r, 0);
        return mat;
    }

    private void sort(int[][] mat, int row, int col) {
        int[] count = new int[101];
        int length = Math.min(mat.length - row, mat[0].length - col);
        for (int i = 0; i < length; i++) count[mat[row + i][col + i]]++;
        for (int i = 0, value = 0; i < length; i++) {
            while (count[value] == 0) value++;
            count[value]--;
            mat[row + i][col + i] = value;
        }
    }
}
