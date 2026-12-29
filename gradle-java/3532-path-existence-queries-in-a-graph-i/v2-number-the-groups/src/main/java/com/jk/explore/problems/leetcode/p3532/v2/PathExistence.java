package com.jk.explore.problems.leetcode.p3532.v2;

import java.util.*;

public class PathExistence {

    public boolean[] pathExistenceQueries(int n, int[] nums, int maxDiff, int[][] queries) {
        int[] group = new int[n];
        for (int i = 1; i < n; i++) group[i] = group[i - 1] + (nums[i] - nums[i - 1] > maxDiff ? 1 : 0);
        boolean[] out = new boolean[queries.length];
        for (int i = 0; i < out.length; i++) out[i] = group[queries[i][0]] == group[queries[i][1]];
        return out;
    }
}
