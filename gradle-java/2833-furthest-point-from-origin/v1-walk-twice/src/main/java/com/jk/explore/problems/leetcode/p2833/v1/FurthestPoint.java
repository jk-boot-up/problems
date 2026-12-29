package com.jk.explore.problems.leetcode.p2833.v1;

import java.util.*;

public class FurthestPoint {

    public int furthestDistanceFromOrigin(String moves) {
        return Math.max(walk(moves, 1), walk(moves, -1));
    }

    private int walk(String moves, int blank) {
        int position = 0;
        for (char c : moves.toCharArray()) position += c == 'R' ? 1 : c == 'L' ? -1 : blank;
        return Math.abs(position);
    }
}
