package com.jk.explore.problems.leetcode.p1411.v1;

import java.util.*;

public class PaintGrid {

    public int numOfWays(int n) {
        long aba = 6, abc = 6;
        for (int row = 1; row < n; row++) {
            long next = (3 * aba + 2 * abc) % 1_000_000_007;
            abc = 2 * (aba + abc) % 1_000_000_007;
            aba = next;
        }
        return (int) ((aba + abc) % 1_000_000_007);
    }
}
