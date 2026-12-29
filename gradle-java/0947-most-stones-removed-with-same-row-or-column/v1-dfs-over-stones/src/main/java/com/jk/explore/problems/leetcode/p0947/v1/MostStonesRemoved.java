package com.jk.explore.problems.leetcode.p0947.v1;

import java.util.*;

public class MostStonesRemoved {

    public int removeStones(int[][] stones) {
        boolean[] seen = new boolean[stones.length];
        int groups = 0;
        for (int i = 0; i < stones.length; i++) {
            if (seen[i]) continue;
            groups++;
            visit(stones, i, seen);
        }
        return stones.length - groups;
    }

    private void visit(int[][] stones, int i, boolean[] seen) {
        seen[i] = true;
        for (int j = 0; j < stones.length; j++)
            if (!seen[j] && (stones[i][0] == stones[j][0] || stones[i][1] == stones[j][1])) visit(stones, j, seen);
    }
}
