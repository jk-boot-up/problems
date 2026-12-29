package com.jk.explore.problems.leetcode.p1217.v2;

import java.util.*;

public class MoveChips {

    public int minCostToMoveChips(int[] position) {
        int odd = 0;
        for (int p : position) odd += p % 2;
        return Math.min(odd, position.length - odd);
    }
}
