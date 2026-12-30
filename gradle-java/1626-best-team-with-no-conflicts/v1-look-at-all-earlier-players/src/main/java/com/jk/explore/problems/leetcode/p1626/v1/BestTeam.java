package com.jk.explore.problems.leetcode.p1626.v1;

import java.util.Arrays;

public class BestTeam {

    public int bestTeamScore(int[] scores, int[] ages) {
        int n = scores.length, best = 0;
        int[][] players = new int[n][];
        for (int i = 0; i < n; i++) players[i] = new int[]{ages[i], scores[i]};
        Arrays.sort(players, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        int[] team = new int[n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) if (players[j][1] <= players[i][1]) team[i] = Math.max(team[i], team[j]);
            team[i] += players[i][1];
            best = Math.max(best, team[i]);
        }
        return best;
    }
}
