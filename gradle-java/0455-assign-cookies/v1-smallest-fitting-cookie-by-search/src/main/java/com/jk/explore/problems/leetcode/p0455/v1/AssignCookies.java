package com.jk.explore.problems.leetcode.p0455.v1;

import java.util.*;

public class AssignCookies {

    public int findContentChildren(int[] g, int[] s) {
        boolean[] used = new boolean[s.length];
        int content = 0;
        for (int greed : g) {
            int best = -1;
            for (int j = 0; j < s.length; j++)
                if (!used[j] && s[j] >= greed && (best < 0 || s[j] < s[best])) best = j;
            if (best < 0) continue;
            used[best] = true;
            content++;
        }
        return content;
    }
}
