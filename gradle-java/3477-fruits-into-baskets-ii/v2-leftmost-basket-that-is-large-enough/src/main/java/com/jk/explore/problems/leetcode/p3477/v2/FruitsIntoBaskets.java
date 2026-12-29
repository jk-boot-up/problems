package com.jk.explore.problems.leetcode.p3477.v2;

import java.util.*;

public class FruitsIntoBaskets {

    public int numOfUnplacedFruits(int[] fruits, int[] baskets) {
        int size = 1;
        while (size < baskets.length) size *= 2;
        int[] max = new int[2 * size];
        System.arraycopy(baskets, 0, max, size, baskets.length);
        for (int i = size - 1; i > 0; i--) max[i] = Math.max(max[2 * i], max[2 * i + 1]);
        int unplaced = 0;
        for (int fruit : fruits) {
            if (max[1] < fruit) {
                unplaced++;
                continue;
            }
            int node = 1;
            while (node < size) node = max[2 * node] >= fruit ? 2 * node : 2 * node + 1;
            max[node] = 0;
            while ((node /= 2) > 0) max[node] = Math.max(max[2 * node], max[2 * node + 1]);
        }
        return unplaced;
    }
}
