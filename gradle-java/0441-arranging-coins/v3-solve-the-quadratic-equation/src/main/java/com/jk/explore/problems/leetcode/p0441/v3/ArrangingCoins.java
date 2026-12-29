package com.jk.explore.problems.leetcode.p0441.v3;

import java.util.*;

public class ArrangingCoins {

    public int arrangeCoins(int n) {
        return (int) ((Math.sqrt(8.0 * n + 1) - 1) / 2);
    }
}
