package com.jk.explore.problems.leetcode.p3021.v1;

import java.util.*;

public class FlowerGame {

    public long flowerGame(int n, int m) {
        long wins = 0;
        for (int x = 1; x <= n; x++)
            for (int y = 1; y <= m; y++) if ((x + y) % 2 == 1) wins++;
        return wins;
    }
}
