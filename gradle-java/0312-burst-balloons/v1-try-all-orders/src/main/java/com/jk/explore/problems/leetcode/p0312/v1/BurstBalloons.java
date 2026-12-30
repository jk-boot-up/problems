package com.jk.explore.problems.leetcode.p0312.v1;

import java.util.ArrayList;
import java.util.List;

public class BurstBalloons {

    public int maxCoins(int[] nums) {
        List<Integer> row = new ArrayList<>();
        for (int x : nums) row.add(x);
        return best(row);
    }

    private int best(List<Integer> row) {
        int most = 0;
        for (int i = 0; i < row.size(); i++) {
            int coins = row.get(i) * (i > 0 ? row.get(i - 1) : 1) * (i + 1 < row.size() ? row.get(i + 1) : 1);
            List<Integer> rest = new ArrayList<>(row);
            rest.remove(i);
            most = Math.max(most, coins + best(rest));
        }
        return most;
    }
}
