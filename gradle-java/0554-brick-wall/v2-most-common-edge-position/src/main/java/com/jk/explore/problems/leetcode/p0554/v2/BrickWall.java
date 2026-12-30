package com.jk.explore.problems.leetcode.p0554.v2;

import java.util.List;

public class BrickWall {

    public int leastBricks(List<List<Integer>> wall) {
        MyHashMap<Integer, Integer> edges = new MyHashMap<>();
        int most = 0;
        for (List<Integer> row : wall) {
            int at = 0;
            for (int i = 0; i < row.size() - 1; i++) {
                at += row.get(i);
                most = Math.max(most, edges.merge(at, 1, Integer::sum));
            }
        }
        return wall.size() - most;
    }
}
