package com.jk.explore.problems.leetcode.p2603.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class CollectCoinsInTree {

    public int collectTheCoins(int[] coins, int[][] edges) {
        int n = coins.length, left = n - 1;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] degree = new int[n];
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
            degree[e[0]]++;
            degree[e[1]]++;
        }
        Deque<Integer> leaves = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (degree[i] == 1 && coins[i] == 0) leaves.add(i);
        while (!leaves.isEmpty()) { // branches without coins
            int x = leaves.poll();
            if (degree[x] == 0) continue;
            degree[x] = 0;
            left--;
            for (int y : adj.get(x)) if (degree[y] > 0 && --degree[y] == 1 && coins[y] == 0) leaves.add(y);
        }
        for (int round = 0; round < 2; round++) { // coins can be reached from two steps away
            List<Integer> layer = new ArrayList<>();
            for (int i = 0; i < n; i++) if (degree[i] == 1) layer.add(i);
            for (int x : layer) {
                if (degree[x] == 0) continue;
                degree[x] = 0;
                left--;
                for (int y : adj.get(x)) if (degree[y] > 0) degree[y]--;
            }
        }
        return Math.max(0, left) * 2;
    }
}
