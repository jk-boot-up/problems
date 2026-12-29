package com.jk.explore.problems.leetcode.p0464.v2;

import java.util.*;

public class CanIWin {

    private Boolean[] memo;
    private int max;

    public boolean canIWin(int maxChoosableInteger, int desiredTotal) {
        max = maxChoosableInteger;
        if (desiredTotal <= 0) return true;
        if (max * (max + 1) / 2 < desiredTotal) return false;
        memo = new Boolean[1 << max];
        return wins(0, desiredTotal);
    }

    private boolean wins(int used, int missing) {
        if (memo[used] != null) return memo[used];
        boolean win = false;
        for (int x = max; x > 0 && !win; x--) {
            int bit = 1 << x - 1;
            if ((used & bit) == 0) win = x >= missing || !wins(used | bit, missing - x);
        }
        return memo[used] = win;
    }
}
