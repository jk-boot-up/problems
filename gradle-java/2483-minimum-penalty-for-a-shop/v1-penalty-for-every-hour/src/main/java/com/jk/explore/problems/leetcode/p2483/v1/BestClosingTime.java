package com.jk.explore.problems.leetcode.p2483.v1;

import java.util.*;

public class BestClosingTime {

    public int bestClosingTime(String customers) {
        int n = customers.length(), best = n + 1, hour = 0;
        for (int j = 0; j <= n; j++) {
            int penalty = 0;
            for (int i = 0; i < n; i++) if (customers.charAt(i) == (i < j ? 'N' : 'Y')) penalty++;
            if (penalty < best) {
                best = penalty;
                hour = j;
            }
        }
        return hour;
    }
}
