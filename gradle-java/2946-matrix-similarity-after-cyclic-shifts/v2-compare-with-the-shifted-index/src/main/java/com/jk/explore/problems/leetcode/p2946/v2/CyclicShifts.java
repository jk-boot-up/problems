package com.jk.explore.problems.leetcode.p2946.v2;

import java.util.*;

public class CyclicShifts {

    public boolean areSimilar(int[][] mat, int k) {
        for (int[] row : mat)
            for (int c = 0; c < row.length; c++) if (row[c] != row[(c + k) % row.length]) return false;
        return true;
    }
}
