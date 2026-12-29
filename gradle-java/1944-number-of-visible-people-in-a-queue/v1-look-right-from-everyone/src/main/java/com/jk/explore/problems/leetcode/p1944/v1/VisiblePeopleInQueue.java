package com.jk.explore.problems.leetcode.p1944.v1;

import java.util.*;

public class VisiblePeopleInQueue {

    public int[] canSeePersonsCount(int[] heights) {
        int n = heights.length;
        int[] seen = new int[n];
        for (int i = 0; i < n; i++) {
            int tallest = 0;
            for (int j = i + 1; j < n && tallest < heights[i]; j++) {
                if (heights[j] > tallest) {
                    seen[i]++;
                    tallest = heights[j];
                }
            }
        }
        return seen;
    }
}
