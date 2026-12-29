package com.jk.explore.problems.leetcode.p0886.v2;

import java.util.*;

public class PossibleBipartition {

    public boolean possibleBipartition(int n, int[][] dislikes) {
        int[] parent = new int[n + 1], enemy = new int[n + 1];
        for (int i = 0; i <= n; i++) parent[i] = i;
        for (int[] d : dislikes) {
            int a = d[0], b = d[1];
            if (find(parent, a) == find(parent, b)) return false;
            if (enemy[a] == 0) enemy[a] = b;
            else parent[find(parent, b)] = find(parent, enemy[a]);
            if (enemy[b] == 0) enemy[b] = a;
            else parent[find(parent, a)] = find(parent, enemy[b]);
        }
        return true;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
