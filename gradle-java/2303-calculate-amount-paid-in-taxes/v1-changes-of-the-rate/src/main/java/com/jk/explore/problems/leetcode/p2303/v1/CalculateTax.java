package com.jk.explore.problems.leetcode.p2303.v1;

import java.util.*;

public class CalculateTax {

    public double calculateTax(int[][] brackets, int income) {
        int tax = 0, limit = 0, rate = 0;
        for (int[] b : brackets) {
            tax += Math.max(0, income - limit) * (b[1] - rate);
            limit = b[0];
            rate = b[1];
        }
        return tax / 100.0;
    }
}
