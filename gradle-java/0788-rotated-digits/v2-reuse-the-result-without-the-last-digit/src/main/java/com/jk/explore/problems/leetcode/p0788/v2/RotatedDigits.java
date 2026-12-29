package com.jk.explore.problems.leetcode.p0788.v2;

import java.util.*;

public class RotatedDigits {

    public int rotatedDigits(int n) {
        int[] digit = {0, 0, 1, 2, 2, 1, 1, 2, 0, 1}, state = new int[n + 1];
        int good = 0;
        for (int i = 1; i <= n; i++) {
            state[i] = Math.max(state[i / 10], digit[i % 10]);
            if (state[i] == 1) good++;
        }
        return good;
    }
}
