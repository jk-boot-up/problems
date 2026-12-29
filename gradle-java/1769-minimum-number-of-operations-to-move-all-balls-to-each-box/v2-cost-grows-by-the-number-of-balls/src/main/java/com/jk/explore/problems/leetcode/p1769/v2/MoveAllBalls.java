package com.jk.explore.problems.leetcode.p1769.v2;

import java.util.*;

public class MoveAllBalls {

    public int[] minOperations(String boxes) {
        int n = boxes.length();
        int[] out = new int[n];
        for (int i = 0, balls = 0, cost = 0; i < n; i++) {
            out[i] += cost;
            balls += boxes.charAt(i) - '0';
            cost += balls;
        }
        for (int i = n - 1, balls = 0, cost = 0; i >= 0; i--) {
            out[i] += cost;
            balls += boxes.charAt(i) - '0';
            cost += balls;
        }
        return out;
    }
}
