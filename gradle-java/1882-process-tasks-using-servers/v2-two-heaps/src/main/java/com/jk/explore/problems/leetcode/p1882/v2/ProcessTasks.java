package com.jk.explore.problems.leetcode.p1882.v2;

import java.util.Comparator;
import java.util.PriorityQueue;

public class ProcessTasks {

    public int[] assignTasks(int[] servers, int[] tasks) {
        PriorityQueue<int[]> free = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1])); // weight, index
        PriorityQueue<long[]> busy = new PriorityQueue<>(Comparator.comparingLong(a -> a[0])); // finish, index
        for (int i = 0; i < servers.length; i++) free.add(new int[]{servers[i], i});
        int[] answer = new int[tasks.length];
        long time = 0;
        for (int j = 0; j < tasks.length; j++) {
            time = Math.max(time, j);
            if (free.isEmpty()) time = Math.max(time, busy.peek()[0]);
            while (!busy.isEmpty() && busy.peek()[0] <= time) {
                int i = (int) busy.poll()[1];
                free.add(new int[]{servers[i], i});
            }
            answer[j] = free.poll()[1];
            busy.add(new long[]{time + tasks[j], answer[j]});
        }
        return answer;
    }
}
