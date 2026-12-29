package com.jk.explore.problems.leetcode.p2078.v2;

import java.util.*;

public class FurthestHouses {

    public int maxDistance(int[] colors) {
        int last = colors.length - 1, best = 0;
        for (int i = 0; i <= last; i++) {
            if (colors[i] != colors[0]) best = Math.max(best, i);
            if (colors[i] != colors[last]) best = Math.max(best, last - i);
        }
        return best;
    }
}
