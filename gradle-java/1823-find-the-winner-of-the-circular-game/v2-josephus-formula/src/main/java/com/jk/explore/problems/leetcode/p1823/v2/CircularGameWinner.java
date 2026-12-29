package com.jk.explore.problems.leetcode.p1823.v2;

import java.util.*;

public class CircularGameWinner {

    public int findTheWinner(int n, int k) {
        int winner = 0;
        for (int m = 2; m <= n; m++) winner = (winner + k) % m;
        return winner + 1;
    }
}
