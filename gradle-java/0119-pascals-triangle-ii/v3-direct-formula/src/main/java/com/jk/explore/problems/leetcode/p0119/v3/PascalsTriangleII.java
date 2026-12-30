package com.jk.explore.problems.leetcode.p0119.v3;

import java.util.ArrayList;
import java.util.List;

public class PascalsTriangleII {

    public List<Integer> getRow(int rowIndex) {
        List<Integer> row = new ArrayList<>();
        long value = 1;
        row.add(1);
        for (int c = 1; c <= rowIndex; c++) {
            value = value * (rowIndex - c + 1) / c;
            row.add((int) value);
        }
        return row;
    }
}
