package com.jk.explore.problems.leetcode.p0354.v1;

import java.util.Arrays;
import java.util.Comparator;

public class RussianDollEnvelopes {

    public int maxEnvelopes(int[][] envelopes) {
        int[][] e = envelopes.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[0]));
        int[] dp = new int[e.length];
        int best = 0;
        for (int i = 0; i < e.length; i++) {
            for (int j = 0; j < i; j++)
                if (e[j][0] < e[i][0] && e[j][1] < e[i][1]) dp[i] = Math.max(dp[i], dp[j]);
            best = Math.max(best, ++dp[i]);
        }
        return best;
    }
}
