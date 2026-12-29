package com.jk.explore.problems.leetcode.p1791.v1;

import java.util.*;

public class FindCenterOfStar {

    public int findCenter(int[][] edges) {
        int[] degree = new int[edges.length + 2];
        for (int[] edge : edges) {
            degree[edge[0]]++;
            degree[edge[1]]++;
        }
        int center = 1;
        while (degree[center] < edges.length) center++;
        return center;
    }
}
