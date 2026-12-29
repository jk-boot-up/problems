package com.jk.explore.problems.leetcode.p2078.v1;

import java.util.*;

public class FurthestHouses {

    public int maxDistance(int[] colors) {
        int best = 0;
        for (int i = 0; i < colors.length; i++)
            for (int j = i + 1; j < colors.length; j++) if (colors[i] != colors[j]) best = Math.max(best, j - i);
        return best;
    }
}
