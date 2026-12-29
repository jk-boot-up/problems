package com.jk.explore.problems.leetcode.p0547.v1;

import java.util.*;

public class NumberOfProvinces {

    public int findCircleNum(int[][] isConnected) {
        boolean[] seen = new boolean[isConnected.length];
        int provinces = 0;
        for (int city = 0; city < seen.length; city++) {
            if (seen[city]) continue;
            provinces++;
            visit(isConnected, city, seen);
        }
        return provinces;
    }

    private void visit(int[][] isConnected, int city, boolean[] seen) {
        seen[city] = true;
        for (int next = 0; next < seen.length; next++) if (isConnected[city][next] == 1 && !seen[next]) visit(isConnected, next, seen);
    }
}
