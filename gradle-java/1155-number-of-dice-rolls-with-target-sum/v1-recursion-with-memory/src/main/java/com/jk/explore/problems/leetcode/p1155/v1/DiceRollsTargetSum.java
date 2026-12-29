package com.jk.explore.problems.leetcode.p1155.v1;

import java.util.*;

public class DiceRollsTargetSum {

    public int numRollsToTarget(int n, int k, int target) {
        return count(n, k, target, new Integer[n + 1][target + 1]);
    }

    private int count(int dice, int k, int rest, Integer[][] memo) {
        if (rest < 0) return 0;
        if (dice == 0) return rest == 0 ? 1 : 0;
        if (memo[dice][rest] != null) return memo[dice][rest];
        int ways = 0;
        for (int face = 1; face <= k; face++) ways = (ways + count(dice - 1, k, rest - face, memo)) % 1_000_000_007;
        return memo[dice][rest] = ways;
    }
}
