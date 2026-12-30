package com.jk.explore.problems.leetcode.p1552.v2;

import java.util.Arrays;

public class MagneticForce {

    public int maxDistance(int[] position, int m) {
        Arrays.sort(position);
        int lo = 1, hi = (position[position.length - 1] - position[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (fits(position, m, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean fits(int[] position, int m, int distance) {
        int placed = 1, last = position[0];
        for (int p : position) {
            if (p - last < distance) continue;
            placed++;
            last = p;
        }
        return placed >= m;
    }
}
