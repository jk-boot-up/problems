package com.jk.explore.problems.leetcode.p0837.v2;

import java.util.*;

public class TwentyOneGame {

    public double new21Game(int n, int k, int maxPts) {
        if (k == 0) return 1;
        double[] reach = new double[n + 1];
        reach[0] = 1;
        double window = 1, result = 0;
        for (int i = 1; i <= n; i++) {
            reach[i] = window / maxPts;
            if (i < k) window += reach[i];
            else result += reach[i];
            if (i >= maxPts && i - maxPts < k) window -= reach[i - maxPts];
        }
        return result;
    }
}
