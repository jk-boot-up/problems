package com.jk.explore.problems.leetcode.p0386.v2;

import java.util.ArrayList;
import java.util.List;

public class LexicographicalNumbers {

    public List<Integer> lexicalOrder(int n) {
        List<Integer> out = new ArrayList<>();
        for (int first = 1; first <= 9; first++) visit(first, n, out);
        return out;
    }

    private void visit(int x, int n, List<Integer> out) {
        if (x > n) return;
        out.add(x);
        for (int digit = 0; digit <= 9; digit++) visit(10 * x + digit, n, out);
    }
}
