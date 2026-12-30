package com.jk.explore.problems.leetcode.p0120.v1;

import java.util.List;

public class Triangle {

    public int minimumTotal(List<List<Integer>> triangle) {
        return best(triangle, 0, 0);
    }

    private int best(List<List<Integer>> triangle, int row, int i) {
        if (row == triangle.size()) return 0;
        return triangle.get(row).get(i) + Math.min(best(triangle, row + 1, i), best(triangle, row + 1, i + 1));
    }
}
