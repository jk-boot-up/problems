package com.jk.explore.problems.leetcode.p1769.v1;

import java.util.*;

public class MoveAllBalls {

    public int[] minOperations(String boxes) {
        int n = boxes.length();
        int[] out = new int[n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) if (boxes.charAt(j) == '1') out[i] += Math.abs(i - j);
        return out;
    }
}
