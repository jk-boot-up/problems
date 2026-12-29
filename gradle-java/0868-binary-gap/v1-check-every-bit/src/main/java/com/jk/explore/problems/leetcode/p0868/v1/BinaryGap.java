package com.jk.explore.problems.leetcode.p0868.v1;

import java.util.*;

public class BinaryGap {

    public int binaryGap(int n) {
        int best = 0, last = -1;
        for (int at = 0; at < 31; at++) {
            if ((n >> at & 1) == 0) continue;
            if (last >= 0) best = Math.max(best, at - last);
            last = at;
        }
        return best;
    }
}
