package com.jk.explore.problems.leetcode.p1925.v2;

import java.util.*;

public class CountSquareTriples {

    public int countTriples(int n) {
        int count = 0;
        for (int a = 1; a <= n; a++) {
            for (int b = a + 1; a * a + b * b <= n * n; b++) {
                int c = (int) Math.round(Math.sqrt(a * a + b * b));
                if (c * c == a * a + b * b) count += 2;
            }
        }
        return count;
    }
}
