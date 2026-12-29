package com.jk.explore.problems.leetcode.p3484.v1;

import java.util.*;

public class Spreadsheet {

    private final int[][] sheet;

    public Spreadsheet(int rows) {
        sheet = new int[rows + 1][26];
    }

    public void setCell(String cell, int value) {
        sheet[Integer.parseInt(cell.substring(1))][cell.charAt(0) - 'A'] = value;
    }

    public void resetCell(String cell) {
        setCell(cell, 0);
    }

    public int getValue(String formula) {
        int sum = 0;
        for (String s : formula.substring(1).split("\\+"))
            sum += Character.isLetter(s.charAt(0)) ? sheet[Integer.parseInt(s.substring(1))][s.charAt(0) - 'A'] : Integer.parseInt(s);
        return sum;
    }
}
