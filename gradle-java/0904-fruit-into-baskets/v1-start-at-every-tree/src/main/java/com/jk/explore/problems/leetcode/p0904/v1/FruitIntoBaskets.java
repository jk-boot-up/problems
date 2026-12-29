package com.jk.explore.problems.leetcode.p0904.v1;

import java.util.*;

public class FruitIntoBaskets {

    public int totalFruit(int[] fruits) {
        int best = 0;
        for (int i = 0; i < fruits.length; i++) {
            int a = fruits[i], b = -1, j = i;
            for (; j < fruits.length; j++) {
                if (fruits[j] == a || fruits[j] == b) continue;
                if (b != -1) break;
                b = fruits[j];
            }
            best = Math.max(best, j - i);
        }
        return best;
    }
}
