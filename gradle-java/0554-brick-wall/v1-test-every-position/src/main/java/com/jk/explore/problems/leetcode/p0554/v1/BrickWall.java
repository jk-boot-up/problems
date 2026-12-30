package com.jk.explore.problems.leetcode.p0554.v1;

import java.util.List;

public class BrickWall {

    public int leastBricks(List<List<Integer>> wall) {
        int best = wall.size();
        for (List<Integer> row : wall) {
            int at = 0;
            for (int i = 0; i < row.size() - 1; i++) {
                at += row.get(i);
                best = Math.min(best, crossed(wall, at));
            }
        }
        return best;
    }

    private int crossed(List<List<Integer>> wall, int position) {
        int count = 0;
        for (List<Integer> row : wall) {
            int at = 0;
            for (int width : row) if ((at += width) >= position) break;
            if (at != position) count++;
        }
        return count;
    }
}
