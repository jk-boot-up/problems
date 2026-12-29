package com.jk.explore.problems.leetcode.p0096.v1;

import java.util.*;

public class UniqueBSTs {

    public int numTrees(int n) {
        if (n <= 1) return 1;
        int count = 0;
        for (int root = 1; root <= n; root++) count += numTrees(root - 1) * numTrees(n - root);
        return count;
    }
}
