package com.jk.explore.problems.leetcode.p0096.v3;

import java.util.*;

public class UniqueBSTs {

    public int numTrees(int n) {
        long catalan = 1;
        for (int k = 0; k < n; k++) catalan = catalan * 2 * (2 * k + 1) / (k + 2);
        return (int) catalan;
    }
}
