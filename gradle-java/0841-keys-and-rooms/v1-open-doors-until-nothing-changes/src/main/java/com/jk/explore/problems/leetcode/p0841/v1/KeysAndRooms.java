package com.jk.explore.problems.leetcode.p0841.v1;

import java.util.List;

public class KeysAndRooms {

    public boolean canVisitAllRooms(List<List<Integer>> rooms) {
        boolean[] open = new boolean[rooms.size()];
        open[0] = true;
        int count = 1, before = 0;
        while (count > before) {
            before = count;
            for (int room = 0; room < open.length; room++) {
                if (!open[room]) continue;
                for (int key : rooms.get(room)) {
                    if (!open[key]) count++;
                    open[key] = true;
                }
            }
        }
        return count == open.length;
    }
}
