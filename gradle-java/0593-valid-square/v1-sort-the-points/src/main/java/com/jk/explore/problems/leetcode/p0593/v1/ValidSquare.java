package com.jk.explore.problems.leetcode.p0593.v1;

import java.util.Arrays;

public class ValidSquare {

    public boolean validSquare(int[] p1, int[] p2, int[] p3, int[] p4) {
        int[][] p = {p1, p2, p3, p4};
        Arrays.sort(p, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        int side = square(p[0], p[1]);
        return side > 0 && side == square(p[1], p[3]) && side == square(p[3], p[2]) && side == square(p[2], p[0])
                && square(p[0], p[3]) == square(p[1], p[2]);
    }

    private int square(int[] a, int[] b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
}
