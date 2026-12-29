package com.jk.explore.problems.leetcode.p1611.v1;

import java.util.*;

public class OneBitOperations {

    public int minimumOneBitOperations(int n) {
        if (n == 0) return 0;
        int high = Integer.highestOneBit(n);
        return 2 * high - 1 - minimumOneBitOperations(n ^ high);
    }
}
