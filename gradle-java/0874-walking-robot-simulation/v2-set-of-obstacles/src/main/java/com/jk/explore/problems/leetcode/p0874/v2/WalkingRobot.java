package com.jk.explore.problems.leetcode.p0874.v2;

import java.util.*;

public class WalkingRobot {

    public int robotSim(int[] commands, int[][] obstacles) {
        MyHashSet<Long> blocked = new MyHashSet<>();
        for (int[] o : obstacles) blocked.add(key(o[0], o[1]));
        int[] dx = {0, 1, 0, -1}, dy = {1, 0, -1, 0};
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c == -1) d = (d + 1) % 4;
            else if (c == -2) d = (d + 3) % 4;
            for (; c > 0 && !blocked.contains(key(x + dx[d], y + dy[d])); c--) {
                x += dx[d];
                y += dy[d];
            }
            best = Math.max(best, x * x + y * y);
        }
        return best;
    }

    private long key(int x, int y) {
        return x * 1_000_003L + y;
    }
}
