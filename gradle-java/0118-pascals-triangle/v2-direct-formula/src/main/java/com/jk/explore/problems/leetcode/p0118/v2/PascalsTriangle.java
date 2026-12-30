package com.jk.explore.problems.leetcode.p0118.v2;

import java.util.ArrayList;
import java.util.List;

public class PascalsTriangle {

    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> triangle = new ArrayList<>();
        for (int n = 0; n < numRows; n++) {
            List<Integer> row = new ArrayList<>(List.of(1));
            long value = 1;
            for (int k = 1; k <= n; k++) {
                value = value * (n - k + 1) / k;
                row.add((int) value);
            }
            triangle.add(row);
        }
        return triangle;
    }
}
