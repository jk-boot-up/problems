package com.jk.explore.problems.leetcode.p0406.v2;

import java.util.Arrays;

public class QueueReconstruction {

    public int[][] reconstructQueue(int[][] people) {
        int[][] sorted = people.clone(), queue = new int[people.length][];
        Arrays.sort(sorted, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        for (int[] person : sorted) {
            int place = 0;
            for (int free = person[1]; free > 0 || queue[place] != null; place++) if (queue[place] == null) free--;
            queue[place] = person;
        }
        return queue;
    }
}
