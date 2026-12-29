package com.jk.explore.problems.leetcode.p2747.v1;

import java.util.*;

public class ZeroRequestServers {

    public int[] countServers(int n, int[][] logs, int x, int[] queries) {
        int[] answer = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            boolean[] active = new boolean[n + 1];
            answer[i] = n;
            for (int[] l : logs) {
                if (l[1] < queries[i] - x || l[1] > queries[i] || active[l[0]]) continue;
                active[l[0]] = true;
                answer[i]--;
            }
        }
        return answer;
    }
}
