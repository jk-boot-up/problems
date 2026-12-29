package com.jk.explore.problems.leetcode.p0518.v1;

import java.util.*;

public class CoinChangeII {

    public int change(int amount, int[] coins) {
        return count(coins, 0, amount);
    }

    private int count(int[] coins, int i, int left) {
        if (left == 0) return 1;
        if (left < 0 || i == coins.length) return 0;
        return count(coins, i, left - coins[i]) + count(coins, i + 1, left);
    }
}
