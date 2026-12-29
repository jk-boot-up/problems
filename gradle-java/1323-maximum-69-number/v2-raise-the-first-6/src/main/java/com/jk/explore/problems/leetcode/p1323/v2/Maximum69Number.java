package com.jk.explore.problems.leetcode.p1323.v2;

import java.util.*;

public class Maximum69Number {

    public int maximum69Number(int num) {
        int place = 0;
        for (int p = 1, rest = num; rest > 0; p *= 10, rest /= 10) if (rest % 10 == 6) place = p;
        return num + 3 * place;
    }
}
