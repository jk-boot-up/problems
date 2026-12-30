package com.jk.explore.problems.leetcode.p0735.v1;

import java.util.ArrayList;
import java.util.List;

public class AsteroidCollision {

    public int[] asteroidCollision(int[] asteroids) {
        List<Integer> row = new ArrayList<>();
        for (int a : asteroids) row.add(a);
        int i;
        while ((i = nextCollision(row)) >= 0) {
            int sum = row.get(i) + row.get(i + 1); // the sign shows the winner
            if (sum >= 0) row.remove(i + 1);
            if (sum <= 0) row.remove(i);
        }
        return row.stream().mapToInt(Integer::intValue).toArray();
    }

    private int nextCollision(List<Integer> row) {
        for (int i = 0; i + 1 < row.size(); i++) if (row.get(i) > 0 && row.get(i + 1) < 0) return i;
        return -1;
    }
}
