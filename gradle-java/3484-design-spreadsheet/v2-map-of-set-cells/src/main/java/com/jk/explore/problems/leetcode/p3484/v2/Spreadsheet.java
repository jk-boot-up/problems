package com.jk.explore.problems.leetcode.p3484.v2;

import java.util.*;

public class Spreadsheet {

    private final MyHashMap<String, Integer> cells = new MyHashMap<>();

    public Spreadsheet(int rows) {
    }

    public void setCell(String cell, int value) {
        cells.put(cell, value);
    }

    public void resetCell(String cell) {
        cells.remove(cell);
    }

    public int getValue(String formula) {
        int plus = formula.indexOf('+');
        return operand(formula.substring(1, plus)) + operand(formula.substring(plus + 1));
    }

    private int operand(String s) {
        return Character.isLetter(s.charAt(0)) ? cells.getOrDefault(s, 0) : Integer.parseInt(s);
    }
}
