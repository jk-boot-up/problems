package com.jk.explore.problems.leetcode.p0006.v1;

import java.util.*;

public class ZigzagConversion {

    public String convert(String s, int numRows) {
        if (numRows == 1) return s;
        char[][] grid = new char[numRows][s.length()];
        int r = 0, c = 0;
        boolean down = true;
        for (char letter : s.toCharArray()) {
            grid[r][c] = letter;
            if (r == numRows - 1) down = false;
            else if (r == 0) down = true;
            if (down) {
                r++;
            } else {
                r--;
                c++;
            }
        }
        StringBuilder out = new StringBuilder();
        for (char[] row : grid) for (char letter : row) if (letter != 0) out.append(letter);
        return out.toString();
    }
}
