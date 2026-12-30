package com.jk.explore.problems.leetcode.p0498.v1;

import java.util.ArrayList;
import java.util.List;

public class DiagonalTraverse {

    public int[] findDiagonalOrder(int[][] mat) {
        List<List<Integer>> diagonals = new ArrayList<>();
        for (int d = 0; d < mat.length + mat[0].length - 1; d++) diagonals.add(new ArrayList<>());
        for (int r = 0; r < mat.length; r++)
            for (int c = 0; c < mat[0].length; c++) diagonals.get(r + c).add(mat[r][c]);
        int[] out = new int[mat.length * mat[0].length];
        int k = 0;
        for (int d = 0; d < diagonals.size(); d++)
            for (int x : d % 2 == 0 ? diagonals.get(d).reversed() : diagonals.get(d)) out[k++] = x;
        return out;
    }
}
