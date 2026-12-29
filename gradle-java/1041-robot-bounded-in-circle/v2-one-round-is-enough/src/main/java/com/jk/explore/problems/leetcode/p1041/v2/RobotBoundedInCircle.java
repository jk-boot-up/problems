package com.jk.explore.problems.leetcode.p1041.v2;

import java.util.*;

public class RobotBoundedInCircle {

    public boolean isRobotBounded(String instructions) {
        int x = 0, y = 0, dx = 0, dy = 1;
        for (char c : instructions.toCharArray()) {
            if (c == 'G') {
                x += dx;
                y += dy;
            } else {
                int turn = c == 'L' ? 1 : -1, old = dx;
                dx = -dy * turn;
                dy = old * turn;
            }
        }
        return x == 0 && y == 0 || dy != 1;
    }
}
