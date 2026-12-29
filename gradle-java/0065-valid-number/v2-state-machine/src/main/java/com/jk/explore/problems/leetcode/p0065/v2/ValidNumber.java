package com.jk.explore.problems.leetcode.p0065.v2;

import java.util.*;

public class ValidNumber {

    private static final int[][] NEXT = {
            {1, 2, 3, -1},
            {-1, 2, 3, -1},
            {-1, 2, 4, 5},
            {-1, 4, -1, -1},
            {-1, 4, -1, 5},
            {6, 7, -1, -1},
            {-1, 7, -1, -1},
            {-1, 7, -1, -1}};

    public boolean isNumber(String s) {
        int state = 0;
        for (char c : s.toCharArray()) {
            int kind;
            if (c == '+' || c == '-') kind = 0;
            else if (c >= '0' && c <= '9') kind = 1;
            else if (c == '.') kind = 2;
            else if (c == 'e' || c == 'E') kind = 3;
            else return false;
            state = NEXT[state][kind];
            if (state < 0) return false;
        }
        return state == 2 || state == 4 || state == 7;
    }
}
