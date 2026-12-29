package com.jk.explore.problems.leetcode.p1466.v1;

import java.util.*;

public class ReorderRoutes {

    public int minReorder(int n, int[][] connections) {
        boolean[] reached = new boolean[n];
        reached[0] = true;
        int count = 1, turned = 0;
        while (count < n) {
            for (int[] road : connections) {
                if (reached[road[0]] == reached[road[1]]) continue;
                if (reached[road[0]]) turned++;
                reached[road[0]] = reached[road[1]] = true;
                count++;
            }
        }
        return turned;
    }
}
