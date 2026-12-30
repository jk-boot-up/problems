package com.jk.explore.problems.leetcode.p1366.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class RankTeams {

    public String rankTeams(String[] votes) {
        int n = votes[0].length();
        int[][] count = new int[26][n];
        for (String v : votes) for (int p = 0; p < n; p++) count[v.charAt(p) - 'A'][p]++;
        List<Character> teams = new ArrayList<>();
        for (char c : votes[0].toCharArray()) teams.add(c);
        Collections.sort(teams);
        for (int p = n - 1; p >= 0; p--) {
            int place = p;
            teams.sort(Comparator.comparingInt(t -> -count[t - 'A'][place]));
        }
        StringBuilder out = new StringBuilder();
        for (char c : teams) out.append(c);
        return out.toString();
    }
}
