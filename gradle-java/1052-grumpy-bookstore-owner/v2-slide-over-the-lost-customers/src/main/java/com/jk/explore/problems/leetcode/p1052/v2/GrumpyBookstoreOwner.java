package com.jk.explore.problems.leetcode.p1052.v2;

import java.util.*;

public class GrumpyBookstoreOwner {

    public int maxSatisfied(int[] customers, int[] grumpy, int minutes) {
        int calm = 0, saved = 0, best = 0;
        for (int i = 0; i < customers.length; i++) {
            if (grumpy[i] == 0) calm += customers[i];
            else saved += customers[i];
            if (i >= minutes && grumpy[i - minutes] == 1) saved -= customers[i - minutes];
            best = Math.max(best, saved);
        }
        return calm + best;
    }
}
