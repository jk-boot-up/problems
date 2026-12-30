package com.jk.explore.problems.leetcode.p0566.v1;

import java.util.Arrays;

public class ReshapeMatrix {

    public int[][] matrixReshape(int[][] mat, int r, int c) {
        int n = mat[0].length;
        if (mat.length * n != r * c) return mat;
        int[] flat = new int[r * c];
        for (int i = 0; i < mat.length; i++) System.arraycopy(mat[i], 0, flat, i * n, n);
        int[][] out = new int[r][];
        for (int i = 0; i < r; i++) out[i] = Arrays.copyOfRange(flat, i * c, (i + 1) * c);
        return out;
    }
}
