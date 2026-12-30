package com.jk.explore.problems.leetcode.p0077.v1;

import java.util.ArrayList;
import java.util.List;

public class Combinations {

    public List<List<Integer>> combine(int n, int k) {
        List<List<Integer>> out = new ArrayList<>();
        for (int mask = (1 << n) - 1; mask >= 0; mask--) {
            if (Integer.bitCount(mask) != k) continue;
            List<Integer> chosen = new ArrayList<>();
            for (int x = 1; x <= n; x++) if ((mask >> (n - x) & 1) == 1) chosen.add(x);
            out.add(chosen);
        }
        return out;
    }
}
