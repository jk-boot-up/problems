package com.jk.explore.problems.leetcode.p0779.v2;

public class KthSymbolInGrammar {

    public int kthGrammar(int n, int k) {
        return Integer.bitCount(k - 1) & 1;
    }
}
