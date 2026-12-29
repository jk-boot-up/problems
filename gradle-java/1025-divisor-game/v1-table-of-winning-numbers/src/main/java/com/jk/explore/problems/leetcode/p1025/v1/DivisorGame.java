package com.jk.explore.problems.leetcode.p1025.v1;

import java.util.*;

public class DivisorGame {

    public boolean divisorGame(int n) {
        boolean[] wins = new boolean[n + 1];
        for (int m = 2; m <= n; m++)
            for (int x = 1; x < m && !wins[m]; x++) wins[m] = m % x == 0 && !wins[m - x];
        return wins[n];
    }
}
