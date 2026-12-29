package com.jk.explore.problems.leetcode.p1337.v2;

import java.util.*;

public class KWeakestRows {

    public int[] kWeakestRows(int[][] mat, int k) {
        int[] out = new int[k];
        int found = 0, n = mat[0].length;
        for (int c = 0; c <= n; c++) {
            for (int r = 0; r < mat.length && found < k; r++) {
                boolean endsHere = (c == n || mat[r][c] == 0) && (c == 0 || mat[r][c - 1] == 1);
                if (endsHere) out[found++] = r;
            }
        }
        return out;
    }
}
