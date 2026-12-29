package com.jk.explore.problems.leetcode.p2483.v2;

import java.util.*;

public class BestClosingTime {

    public int bestClosingTime(String customers) {
        int score = 0, best = 0, hour = 0;
        for (int i = 0; i < customers.length(); i++) {
            score += customers.charAt(i) == 'Y' ? 1 : -1;
            if (score > best) {
                best = score;
                hour = i + 1;
            }
        }
        return hour;
    }
}
