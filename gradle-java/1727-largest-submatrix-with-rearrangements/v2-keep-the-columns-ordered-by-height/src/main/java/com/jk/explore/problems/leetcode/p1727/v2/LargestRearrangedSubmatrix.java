package com.jk.explore.problems.leetcode.p1727.v2;

import java.util.ArrayList;
import java.util.List;

public class LargestRearrangedSubmatrix {

    public int largestSubmatrix(int[][] matrix) {
        int best = 0;
        List<int[]> columns = new ArrayList<>(); // column and height, highest first
        for (int[] row : matrix) {
            List<int[]> next = new ArrayList<>();
            boolean[] kept = new boolean[row.length];
            for (int[] c : columns) {
                if (row[c[0]] == 0) continue;
                next.add(new int[]{c[0], c[1] + 1});
                kept[c[0]] = true;
            }
            for (int c = 0; c < row.length; c++) if (row[c] == 1 && !kept[c]) next.add(new int[]{c, 1});
            for (int i = 0; i < next.size(); i++) best = Math.max(best, (i + 1) * next.get(i)[1]);
            columns = next;
        }
        return best;
    }
}
