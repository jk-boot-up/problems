package com.jk.explore.problems.leetcode.p0390.v2;

import java.util.*;

public class EliminationGame {

    public int lastRemaining(int n) {
        int first = 1, step = 1;
        boolean fromLeft = true;
        for (int count = n; count > 1; count /= 2) {
            if (fromLeft || count % 2 == 1) first += step;
            step *= 2;
            fromLeft = !fromLeft;
        }
        return first;
    }
}
