package com.jk.explore.problems.leetcode.p1423.v2;

import java.util.*;

public class MaxPointsFromCards {

    public int maxScore(int[] cardPoints, int k) {
        int sum = 0;
        for (int i = 0; i < k; i++) sum += cardPoints[i];
        int best = sum;
        for (int back = 1; back <= k; back++) {
            sum += cardPoints[cardPoints.length - back] - cardPoints[k - back];
            best = Math.max(best, sum);
        }
        return best;
    }
}
