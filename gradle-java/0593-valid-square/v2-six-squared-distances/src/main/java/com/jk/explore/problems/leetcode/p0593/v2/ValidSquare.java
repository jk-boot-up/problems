package com.jk.explore.problems.leetcode.p0593.v2;

import java.util.Arrays;

public class ValidSquare {

    public boolean validSquare(int[] p1, int[] p2, int[] p3, int[] p4) {
        int[] d = {square(p1, p2), square(p1, p3), square(p1, p4), square(p2, p3), square(p2, p4), square(p3, p4)};
        Arrays.sort(d);
        return d[0] > 0 && d[0] == d[3] && d[4] == 2 * d[0] && d[5] == 2 * d[0];
    }

    private int square(int[] a, int[] b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
}
