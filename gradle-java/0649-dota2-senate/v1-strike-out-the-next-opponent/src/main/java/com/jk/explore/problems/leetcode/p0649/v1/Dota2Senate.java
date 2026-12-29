package com.jk.explore.problems.leetcode.p0649.v1;

import java.util.*;

public class Dota2Senate {

    public String predictPartyVictory(String senate) {
        int n = senate.length();
        boolean[] banned = new boolean[n];
        for (int i = 0; ; i = (i + 1) % n) {
            if (banned[i]) continue;
            int j = (i + 1) % n;
            while (j != i && (banned[j] || senate.charAt(j) == senate.charAt(i))) j = (j + 1) % n;
            if (j == i) return senate.charAt(i) == 'R' ? "Radiant" : "Dire";
            banned[j] = true;
        }
    }
}
