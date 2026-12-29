package com.jk.explore.problems.leetcode.p1824.v2;

import java.util.*;

public class MinSidewayJumps {

    public int minSideJumps(int[] obstacles) {
        int blocked = 1_000_000;
        int[] cost = {1, 0, 1};
        for (int o : obstacles) {
            if (o > 0) cost[o - 1] = blocked;
            int jump = Math.min(cost[0], Math.min(cost[1], cost[2])) + 1;
            for (int lane = 0; lane < 3; lane++) if (lane != o - 1) cost[lane] = Math.min(cost[lane], jump);
        }
        return Math.min(cost[0], Math.min(cost[1], cost[2]));
    }
}
