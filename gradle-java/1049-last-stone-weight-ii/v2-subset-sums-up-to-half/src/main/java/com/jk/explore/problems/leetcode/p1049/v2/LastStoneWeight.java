package com.jk.explore.problems.leetcode.p1049.v2;

import java.util.*;

public class LastStoneWeight {

    public int lastStoneWeightII(int[] stones) {
        int total = 0;
        for (int s : stones) total += s;
        boolean[] reachable = new boolean[total / 2 + 1];
        reachable[0] = true;
        for (int s : stones)
            for (int sum = total / 2; sum >= s; sum--) reachable[sum] |= reachable[sum - s];
        int half = total / 2;
        while (!reachable[half]) half--;
        return total - 2 * half;
    }
}
