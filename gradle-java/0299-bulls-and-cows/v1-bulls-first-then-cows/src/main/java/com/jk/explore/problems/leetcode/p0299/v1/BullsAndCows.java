package com.jk.explore.problems.leetcode.p0299.v1;

import java.util.*;

public class BullsAndCows {

    public String getHint(String secret, String guess) {
        int n = secret.length(), bulls = 0, cows = 0;
        boolean[] used = new boolean[n];
        for (int i = 0; i < n; i++) if (secret.charAt(i) == guess.charAt(i)) {
            used[i] = true;
            bulls++;
        }
        for (int i = 0; i < n; i++) {
            if (secret.charAt(i) == guess.charAt(i)) continue;
            int j = 0;
            while (j < n && (used[j] || secret.charAt(j) != guess.charAt(i))) j++;
            if (j == n) continue;
            used[j] = true;
            cows++;
        }
        return bulls + "A" + cows + "B";
    }
}
