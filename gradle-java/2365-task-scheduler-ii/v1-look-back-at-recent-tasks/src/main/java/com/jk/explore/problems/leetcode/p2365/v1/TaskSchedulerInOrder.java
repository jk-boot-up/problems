package com.jk.explore.problems.leetcode.p2365.v1;

import java.util.*;

public class TaskSchedulerInOrder {

    public long taskSchedulerII(int[] tasks, int space) {
        long[] day = new long[tasks.length];
        for (int i = 0; i < tasks.length; i++) {
            day[i] = i == 0 ? 1 : day[i - 1] + 1;
            for (int j = i - 1; j >= Math.max(0, i - space); j--) {
                if (tasks[j] != tasks[i]) continue;
                day[i] = Math.max(day[i], day[j] + space + 1);
                break;
            }
        }
        return day[tasks.length - 1];
    }
}
