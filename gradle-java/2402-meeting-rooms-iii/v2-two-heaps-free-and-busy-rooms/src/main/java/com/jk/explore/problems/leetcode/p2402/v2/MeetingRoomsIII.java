package com.jk.explore.problems.leetcode.p2402.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class MeetingRoomsIII {

    public int mostBooked(int n, int[][] meetings) {
        int[][] m = meetings.clone();
        Arrays.sort(m, Comparator.comparingInt(x -> x[0]));
        PriorityQueue<Integer> free = new PriorityQueue<>();
        PriorityQueue<long[]> busy = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Long.compare(a[0], b[0]) : Long.compare(a[1], b[1]));
        for (int i = 0; i < n; i++) free.add(i);
        int[] count = new int[n];
        for (int[] x : m) {
            while (!busy.isEmpty() && busy.peek()[0] <= x[0]) free.add((int) busy.poll()[1]);
            int room;
            long end = x[1];
            if (!free.isEmpty()) room = free.poll();
            else {
                long[] first = busy.poll();
                room = (int) first[1];
                end = first[0] + x[1] - x[0];
            }
            count[room]++;
            busy.add(new long[]{end, room});
        }
        int best = 0;
        for (int i = 1; i < n; i++) if (count[i] > count[best]) best = i;
        return best;
    }
}
