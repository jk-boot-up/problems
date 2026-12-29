package com.jk.explore.problems.leetcode.p0657.v2;

import java.util.*;

public class RobotReturnToOrigin {

    public boolean judgeCircle(String moves) {
        int x = 0, y = 0;
        for (int i = 0; i < moves.length(); i++) {
            switch (moves.charAt(i)) {
                case 'U' -> y++;
                case 'D' -> y--;
                case 'R' -> x++;
                default -> x--;
            }
        }
        return x == 0 && y == 0;
    }
}
