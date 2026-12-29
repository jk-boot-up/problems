package com.jk.explore.problems.leetcode.p0403.v2;

import java.util.*;

public class FrogJump {

    public boolean canCross(int[] stones) {
        int n = stones.length;
        MyHashMap<Integer, Integer> index = new MyHashMap<>();
        for (int i = 0; i < n; i++) index.put(stones[i], i);
        boolean[][] lands = new boolean[n][n + 1]; // lands[i][k]: a jump of k can land on stone i
        lands[0][0] = true;
        for (int i = 0; i < n; i++) {
            for (int k = 0; k <= i; k++) {
                if (!lands[i][k]) continue;
                for (int next = Math.max(1, k - 1); next <= k + 1; next++) {
                    Integer j = index.get(stones[i] + next);
                    if (j != null) lands[j][next] = true;
                }
            }
        }
        for (boolean b : lands[n - 1]) if (b) return true;
        return false;
    }
}
