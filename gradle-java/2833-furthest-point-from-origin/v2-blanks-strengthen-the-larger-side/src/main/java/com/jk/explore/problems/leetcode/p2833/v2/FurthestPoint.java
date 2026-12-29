package com.jk.explore.problems.leetcode.p2833.v2;

import java.util.*;

public class FurthestPoint {

    public int furthestDistanceFromOrigin(String moves) {
        int position = 0, blanks = 0;
        for (char c : moves.toCharArray()) {
            if (c == 'R') position++;
            else if (c == 'L') position--;
            else blanks++;
        }
        return Math.abs(position) + blanks;
    }
}
