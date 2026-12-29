package com.jk.explore.problems.leetcode.p0837.v1;

import java.util.*;

public class TwentyOneGame {

    public double new21Game(int n, int k, int maxPts) {
        double[] win = new double[k + maxPts];
        for (int p = k; p < win.length; p++) win[p] = p <= n ? 1 : 0;
        for (int p = k - 1; p >= 0; p--) {
            for (int draw = 1; draw <= maxPts; draw++) win[p] += win[p + draw];
            win[p] /= maxPts;
        }
        return win[0];
    }
}
