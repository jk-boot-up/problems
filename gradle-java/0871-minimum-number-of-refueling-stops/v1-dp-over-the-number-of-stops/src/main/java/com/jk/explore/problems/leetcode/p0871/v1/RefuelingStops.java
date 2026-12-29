package com.jk.explore.problems.leetcode.p0871.v1;

import java.util.*;

public class RefuelingStops {

    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        int n = stations.length;
        long[] far = new long[n + 1];
        far[0] = startFuel;
        for (int i = 0; i < n; i++)
            for (int k = i; k >= 0; k--)
                if (far[k] >= stations[i][0]) far[k + 1] = Math.max(far[k + 1], far[k] + stations[i][1]);
        for (int k = 0; k <= n; k++) if (far[k] >= target) return k;
        return -1;
    }
}
