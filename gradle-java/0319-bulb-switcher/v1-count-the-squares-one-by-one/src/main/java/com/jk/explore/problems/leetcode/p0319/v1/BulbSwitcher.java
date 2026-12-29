package com.jk.explore.problems.leetcode.p0319.v1;

import java.util.*;

public class BulbSwitcher {

    public int bulbSwitch(int n) {
        int count = 0;
        for (long square = 1; square <= n; square += 2L * count + 1) count++;
        return count;
    }
}
