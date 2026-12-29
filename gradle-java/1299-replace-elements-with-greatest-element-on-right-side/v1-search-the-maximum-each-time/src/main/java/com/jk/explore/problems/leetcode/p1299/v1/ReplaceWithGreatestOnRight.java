package com.jk.explore.problems.leetcode.p1299.v1;

import java.util.*;

public class ReplaceWithGreatestOnRight {

    public int[] replaceElements(int[] arr) {
        for (int i = 0; i < arr.length; i++) {
            int best = -1;
            for (int j = i + 1; j < arr.length; j++) best = Math.max(best, arr[j]);
            arr[i] = best;
        }
        return arr;
    }
}
