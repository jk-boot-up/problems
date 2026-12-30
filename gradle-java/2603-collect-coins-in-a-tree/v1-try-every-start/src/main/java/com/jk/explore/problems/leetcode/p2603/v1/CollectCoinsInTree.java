package com.jk.explore.problems.leetcode.p2603.v1;

import java.util.ArrayList;
import java.util.List;

public class CollectCoinsInTree {

    private List<List<Integer>> adj;
    private int[] coins;
    private int walked;

    public int collectTheCoins(int[] coins, int[][] edges) {
        this.coins = coins;
        adj = new ArrayList<>();
        for (int i = 0; i < coins.length; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        int best = Integer.MAX_VALUE;
        for (int root = 0; root < coins.length; root++) {
            walked = 0;
            deepestCoin(root, -1);
            best = Math.min(best, 2 * walked);
        }
        return best;
    }

    /** Depth of the deepest coin below x (0 = x itself), or -1; counts the edges that must be walked. */
    private int deepestCoin(int x, int parent) {
        int deepest = coins[x] == 1 ? 0 : -1;
        for (int y : adj.get(x)) {
            if (y == parent) continue;
            int d = deepestCoin(y, x);
            if (d >= 2) walked++;
            if (d >= 0) deepest = Math.max(deepest, d + 1);
        }
        return deepest;
    }
}
