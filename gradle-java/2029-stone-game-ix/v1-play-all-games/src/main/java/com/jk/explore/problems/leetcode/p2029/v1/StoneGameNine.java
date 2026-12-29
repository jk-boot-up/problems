package com.jk.explore.problems.leetcode.p2029.v1;

import java.util.*;

public class StoneGameNine {

    private Boolean[][][] memo;

    public boolean stoneGameIX(int[] stones) {
        int[] left = new int[3];
        for (int s : stones) left[s % 3]++;
        memo = new Boolean[left[0] + 1][left[1] + 1][left[2] + 1];
        return aliceWins(left, 0, true);
    }

    private boolean aliceWins(int[] left, int sum, boolean aliceMoves) {
        if (left[0] + left[1] + left[2] == 0) return false;
        Boolean known = memo[left[0]][left[1]][left[2]];
        if (known != null) return known;
        boolean winner = !aliceMoves; // without a good move, the other player wins
        for (int kind = 0; kind < 3; kind++) {
            if (left[kind] == 0 || (sum + kind) % 3 == 0) continue;
            left[kind]--;
            if (aliceWins(left, (sum + kind) % 3, !aliceMoves) == aliceMoves) winner = aliceMoves;
            left[kind]++;
        }
        return memo[left[0]][left[1]][left[2]] = winner;
    }
}
