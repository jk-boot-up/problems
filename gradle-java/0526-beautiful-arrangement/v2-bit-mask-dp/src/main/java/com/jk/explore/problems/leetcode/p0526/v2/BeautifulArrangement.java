package com.jk.explore.problems.leetcode.p0526.v2;

import java.util.*;

public class BeautifulArrangement {

    public int countArrangement(int n) {
        int[] ways = new int[1 << n];
        ways[0] = 1;
        for (int set = 0; set < ways.length; set++) {
            if (ways[set] == 0) continue;
            int position = Integer.bitCount(set) + 1;
            for (int x = 1; x <= n; x++)
                if ((set >> x - 1 & 1) == 0 && (x % position == 0 || position % x == 0)) ways[set | 1 << x - 1] += ways[set];
        }
        return ways[ways.length - 1];
    }
}
