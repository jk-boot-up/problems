package com.jk.explore.problems.leetcode.p1049.v1;

import java.util.*;

public class LastStoneWeight {

    public int lastStoneWeightII(int[] stones) {
        return smallest(stones, 0, 0);
    }

    private int smallest(int[] stones, int i, int difference) {
        if (i == stones.length) return difference;
        return Math.min(smallest(stones, i + 1, difference + stones[i]), smallest(stones, i + 1, Math.abs(difference - stones[i])));
    }
}
