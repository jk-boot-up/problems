package com.jk.explore.problems.leetcode.p1052.v1;

import java.util.*;

public class GrumpyBookstoreOwner {

    public int maxSatisfied(int[] customers, int[] grumpy, int minutes) {
        int best = 0;
        for (int from = 0; from + minutes <= customers.length; from++) {
            int sum = 0;
            for (int i = 0; i < customers.length; i++)
                if (grumpy[i] == 0 || i >= from && i < from + minutes) sum += customers[i];
            best = Math.max(best, sum);
        }
        return best;
    }
}
