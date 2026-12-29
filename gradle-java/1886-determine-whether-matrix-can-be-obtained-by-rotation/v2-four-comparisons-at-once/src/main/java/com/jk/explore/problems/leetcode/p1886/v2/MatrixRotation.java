package com.jk.explore.problems.leetcode.p1886.v2;

import java.util.*;

public class MatrixRotation {

    public boolean findRotation(int[][] mat, int[][] target) {
        int last = mat.length - 1;
        boolean by0 = true, by90 = true, by180 = true, by270 = true;
        for (int r = 0; r <= last; r++) {
            for (int c = 0; c <= last; c++) {
                by0 &= mat[r][c] == target[r][c];
                by90 &= mat[r][c] == target[c][last - r];
                by180 &= mat[r][c] == target[last - r][last - c];
                by270 &= mat[r][c] == target[last - c][r];
            }
        }
        return by0 || by90 || by180 || by270;
    }
}
