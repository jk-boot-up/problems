package com.jk.explore.problems.leetcode.p1041.v1;

import java.util.*;

public class RobotBoundedInCircle {

    public boolean isRobotBounded(String instructions) {
        int[][] step = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
        int x = 0, y = 0, d = 0;
        for (int round = 0; round < 4; round++) {
            for (char c : instructions.toCharArray()) {
                if (c == 'L') d = (d + 3) % 4;
                else if (c == 'R') d = (d + 1) % 4;
                else {
                    x += step[d][0];
                    y += step[d][1];
                }
            }
        }
        return x == 0 && y == 0;
    }
}
