package com.jk.explore.problems.leetcode.p0887.v2;

import java.util.*;

public class SuperEggDrop {

    public int superEggDrop(int k, int n) {
        int[] floors = new int[k + 1];
        int moves = 0;
        for (; floors[k] < n; moves++)
            for (int e = k; e > 0; e--) floors[e] += floors[e - 1] + 1;
        return moves;
    }
}
