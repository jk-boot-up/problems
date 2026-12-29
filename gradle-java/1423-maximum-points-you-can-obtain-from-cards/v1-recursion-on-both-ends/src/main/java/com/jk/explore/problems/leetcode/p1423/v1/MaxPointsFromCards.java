package com.jk.explore.problems.leetcode.p1423.v1;

import java.util.*;

public class MaxPointsFromCards {

    public int maxScore(int[] cardPoints, int k) {
        return take(cardPoints, 0, cardPoints.length - 1, k);
    }

    private int take(int[] c, int l, int r, int k) {
        if (k == 0) return 0;
        return Math.max(c[l] + take(c, l + 1, r, k - 1), c[r] + take(c, l, r - 1, k - 1));
    }
}
