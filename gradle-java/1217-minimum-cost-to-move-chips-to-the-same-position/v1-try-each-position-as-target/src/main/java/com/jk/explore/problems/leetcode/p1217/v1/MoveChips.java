package com.jk.explore.problems.leetcode.p1217.v1;

import java.util.*;

public class MoveChips {

    public int minCostToMoveChips(int[] position) {
        int best = position.length;
        for (int target : position) {
            int cost = 0;
            for (int p : position) cost += Math.abs(p - target) % 2;
            best = Math.min(best, cost);
        }
        return best;
    }
}
