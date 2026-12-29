package com.jk.explore.problems.leetcode.p0367.v1;

import java.util.*;

public class ValidPerfectSquare {

    public boolean isPerfectSquare(int num) {
        for (int odd = 1; num > 0; odd += 2) num -= odd;
        return num == 0;
    }
}
