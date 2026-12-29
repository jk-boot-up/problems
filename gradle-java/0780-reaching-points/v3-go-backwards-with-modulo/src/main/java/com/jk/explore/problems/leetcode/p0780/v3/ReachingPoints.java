package com.jk.explore.problems.leetcode.p0780.v3;

import java.util.*;

public class ReachingPoints {

    public boolean reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx > sx && ty > sy) {
            if (tx > ty) tx %= ty;
            else ty %= tx;
        }
        if (tx == sx) return ty >= sy && (ty - sy) % sx == 0;
        if (ty == sy) return tx >= sx && (tx - sx) % sy == 0;
        return false;
    }
}
