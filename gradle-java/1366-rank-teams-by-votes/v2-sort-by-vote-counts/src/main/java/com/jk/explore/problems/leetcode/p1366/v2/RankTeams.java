package com.jk.explore.problems.leetcode.p1366.v2;

import java.util.ArrayList;
import java.util.List;

public class RankTeams {

    public String rankTeams(String[] votes) {
        int[][] count = new int[26][26];
        for (String v : votes) for (int p = 0; p < v.length(); p++) count[v.charAt(p) - 'A'][p]++;
        List<Character> teams = new ArrayList<>();
        for (char c : votes[0].toCharArray()) teams.add(c);
        teams.sort((a, b) -> {
            int[] x = count[a - 'A'], y = count[b - 'A'];
            for (int p = 0; p < 26; p++) if (x[p] != y[p]) return y[p] - x[p];
            return a - b;
        });
        StringBuilder out = new StringBuilder();
        for (char c : teams) out.append(c);
        return out.toString();
    }
}
