package com.jk.explore.problems.leetcode.p0765.v1;

import java.util.*;

public class CouplesHoldingHands {

    public int minSwapsCouples(int[] row) {
        int[] parent = new int[row.length / 2];
        for (int i = 0; i < parent.length; i++) parent[i] = i;
        int swaps = 0;
        for (int i = 0; i < row.length; i += 2) {
            int a = find(parent, row[i] / 2), b = find(parent, row[i + 1] / 2);
            if (a == b) continue;
            parent[a] = b;
            swaps++;
        }
        return swaps;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
