package com.jk.explore.problems.leetcode.p0780.v2;

import java.util.*;

public class ReachingPoints {

    public boolean reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx >= sx && ty >= sy) {
            if (tx == sx && ty == sy) return true;
            if (tx > ty) tx -= ty;
            else ty -= tx;
        }
        return false;
    }
}
