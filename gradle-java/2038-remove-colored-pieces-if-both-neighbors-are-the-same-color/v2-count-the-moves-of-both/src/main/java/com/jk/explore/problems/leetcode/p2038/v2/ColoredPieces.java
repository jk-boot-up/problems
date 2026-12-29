package com.jk.explore.problems.leetcode.p2038.v2;

import java.util.*;

public class ColoredPieces {

    public boolean winnerOfGame(String colors) {
        int difference = 0;
        for (int i = 1; i + 1 < colors.length(); i++) {
            char c = colors.charAt(i);
            if (c == colors.charAt(i - 1) && c == colors.charAt(i + 1)) difference += c == 'A' ? 1 : -1;
        }
        return difference > 0;
    }
}
