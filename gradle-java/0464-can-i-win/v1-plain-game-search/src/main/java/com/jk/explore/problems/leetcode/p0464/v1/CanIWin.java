package com.jk.explore.problems.leetcode.p0464.v1;

import java.util.*;

public class CanIWin {

    public boolean canIWin(int maxChoosableInteger, int desiredTotal) {
        if (desiredTotal <= 0) return true;
        if (maxChoosableInteger * (maxChoosableInteger + 1) / 2 < desiredTotal) return false;
        return wins(new boolean[maxChoosableInteger + 1], desiredTotal);
    }

    private boolean wins(boolean[] used, int missing) {
        for (int x = used.length - 1; x > 0; x--) {
            if (used[x]) continue;
            if (x >= missing) return true;
            used[x] = true;
            boolean win = !wins(used, missing - x);
            used[x] = false;
            if (win) return true;
        }
        return false;
    }
}
