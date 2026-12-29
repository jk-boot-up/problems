package com.jk.explore.problems.leetcode.p0765.v2;

import java.util.*;

public class CouplesHoldingHands {

    public int minSwapsCouples(int[] row) {
        int[] seat = new int[row.length];
        for (int i = 0; i < row.length; i++) seat[row[i]] = i;
        int swaps = 0;
        for (int i = 0; i < row.length; i += 2) {
            int partner = row[i] ^ 1, other = row[i + 1];
            if (other == partner) continue;
            int from = seat[partner];
            row[from] = other;
            seat[other] = from;
            row[i + 1] = partner;
            seat[partner] = i + 1;
            swaps++;
        }
        return swaps;
    }
}
