package com.jk.explore.problems.leetcode.p1824.v1;

import java.util.*;

public class MinSidewayJumps {

    public int minSideJumps(int[] obstacles) {
        int lane = 2, jumps = 0;
        for (int i = 0; i + 1 < obstacles.length; i++) {
            if (obstacles[i + 1] != lane) continue;
            jumps++;
            int k = i + 1, here = obstacles[i];
            if (here != 0) lane = 6 - lane - here; // only one lane is free at this point
            else {
                while (k < obstacles.length && (obstacles[k] == lane || obstacles[k] == 0)) k++;
                lane = k == obstacles.length ? lane % 3 + 1 : 6 - lane - obstacles[k];
            }
        }
        return jumps;
    }
}
