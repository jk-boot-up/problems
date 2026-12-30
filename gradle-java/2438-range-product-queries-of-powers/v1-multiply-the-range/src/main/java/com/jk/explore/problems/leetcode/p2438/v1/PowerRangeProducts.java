package com.jk.explore.problems.leetcode.p2438.v1;

import java.util.ArrayList;
import java.util.List;

public class PowerRangeProducts {

    public int[] productQueries(int n, int[][] queries) {
        List<Integer> powers = new ArrayList<>();
        for (int rest = n; rest > 0; rest &= rest - 1) powers.add(rest & -rest);
        int[] out = new int[queries.length];
        for (int i = 0; i < out.length; i++) {
            long product = 1;
            for (int j = queries[i][0]; j <= queries[i][1]; j++) product = product * powers.get(j) % 1_000_000_007;
            out[i] = (int) product;
        }
        return out;
    }
}
