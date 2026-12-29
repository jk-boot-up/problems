package com.jk.explore.problems.leetcode.p2303.v2;

import java.util.*;

public class CalculateTax {

    public double calculateTax(int[][] brackets, int income) {
        int tax = 0, lower = 0;
        for (int[] b : brackets) {
            if (income <= lower) break;
            tax += (Math.min(b[0], income) - lower) * b[1];
            lower = b[0];
        }
        return tax / 100.0;
    }
}
