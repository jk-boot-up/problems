package com.jk.explore.problems.leetcode.p2747.v2;

import java.util.Arrays;
import java.util.Comparator;

public class ZeroRequestServers {

    public int[] countServers(int n, int[][] logs, int x, int[] queries) {
        int[][] byTime = logs.clone();
        Arrays.sort(byTime, Comparator.comparingInt(l -> l[1]));
        Integer[] order = new Integer[queries.length];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> queries[i]));
        int[] count = new int[n + 1], answer = new int[queries.length];
        int from = 0, to = 0, active = 0;
        for (int i : order) {
            for (; to < byTime.length && byTime[to][1] <= queries[i]; to++) if (count[byTime[to][0]]++ == 0) active++;
            for (; from < to && byTime[from][1] < queries[i] - x; from++) if (--count[byTime[from][0]] == 0) active--;
            answer[i] = n - active;
        }
        return answer;
    }
}
