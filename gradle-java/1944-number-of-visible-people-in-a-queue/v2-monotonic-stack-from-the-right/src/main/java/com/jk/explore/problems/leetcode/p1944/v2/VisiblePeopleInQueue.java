package com.jk.explore.problems.leetcode.p1944.v2;

import java.util.*;

public class VisiblePeopleInQueue {

    public int[] canSeePersonsCount(int[] heights) {
        int n = heights.length, top = -1;
        int[] seen = new int[n], stack = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            while (top >= 0 && stack[top] < heights[i]) {
                top--;
                seen[i]++;
            }
            if (top >= 0) seen[i]++;
            stack[++top] = heights[i];
        }
        return seen;
    }
}
