package com.jk.explore.problems.leetcode.p0657.v1;

import java.util.*;

public class RobotReturnToOrigin {

    public boolean judgeCircle(String moves) {
        int[] count = new int[128];
        for (char c : moves.toCharArray()) count[c]++;
        return count['U'] == count['D'] && count['L'] == count['R'];
    }
}
