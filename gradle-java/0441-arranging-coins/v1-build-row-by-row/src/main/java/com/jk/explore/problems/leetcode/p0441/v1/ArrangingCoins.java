package com.jk.explore.problems.leetcode.p0441.v1;

public class ArrangingCoins {

    public int arrangeCoins(int n) {
        int row = 0;
        while (n > row) n -= ++row;
        return row;
    }
}
