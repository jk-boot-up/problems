package com.jk.explore.problems.leetcode.p0868.v2;

import java.util.*;

public class BinaryGap {

    public int binaryGap(int n) {
        int best = 0, last = Integer.numberOfTrailingZeros(n);
        for (n &= n - 1; n != 0; n &= n - 1) {
            int at = Integer.numberOfTrailingZeros(n);
            best = Math.max(best, at - last);
            last = at;
        }
        return best;
    }
}
