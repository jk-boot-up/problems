package com.jk.explore.problems.leetcode.p1925.v1;

import java.util.*;

public class CountSquareTriples {

    public int countTriples(int n) {
        int count = 0;
        for (int c = 1; c <= n; c++) {
            for (int a = 1, b = c - 1; a < b; ) {
                int difference = a * a + b * b - c * c;
                if (difference == 0) count += 2;
                if (difference <= 0) a++;
                if (difference >= 0) b--;
            }
        }
        return count;
    }
}
