package com.jk.explore.problems.leetcode.p0338.v1;

import java.util.*;

public class CountingBits {

    public int[] countBits(int n) {
        int[] count = new int[n + 1];
        for (int i = 0; i <= n; i++) for (int x = i; x != 0; x &= x - 1) count[i]++;
        return count;
    }
}
