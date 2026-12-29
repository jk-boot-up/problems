package com.jk.explore.problems.leetcode.p3477.v1;

import java.util.*;

public class FruitsIntoBaskets {

    public int numOfUnplacedFruits(int[] fruits, int[] baskets) {
        boolean[] used = new boolean[baskets.length];
        int unplaced = 0;
        for (int fruit : fruits) {
            int b = 0;
            while (b < baskets.length && (used[b] || baskets[b] < fruit)) b++;
            if (b == baskets.length) unplaced++;
            else used[b] = true;
        }
        return unplaced;
    }
}
