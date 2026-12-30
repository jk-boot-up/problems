package com.jk.explore.problems.leetcode.p0403.v1;

import java.util.Arrays;

public class FrogJump {

    public boolean canCross(int[] stones) {
        return cross(stones, 0, 0);
    }

    private boolean cross(int[] stones, int i, int k) {
        if (i == stones.length - 1) return true;
        for (int next = Math.max(1, k - 1); next <= k + 1; next++) {
            int j = Arrays.binarySearch(stones, i + 1, stones.length, stones[i] + next);
            if (j > 0 && cross(stones, j, next)) return true;
        }
        return false;
    }
}
