package com.jk.explore.problems.leetcode.p1015.v1;

import java.util.*;

public class SmallestRepunit {

    public int smallestRepunitDivByK(int k) {
        boolean[] seen = new boolean[k];
        int remainder = 0;
        for (int length = 1; ; length++) {
            remainder = (10 * remainder + 1) % k;
            if (remainder == 0) return length;
            if (seen[remainder]) return -1;
            seen[remainder] = true;
        }
    }
}
