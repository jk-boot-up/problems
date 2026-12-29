package com.jk.explore.problems.leetcode.p2038.v1;

import java.util.*;

public class ColoredPieces {

    public boolean winnerOfGame(String colors) {
        StringBuilder line = new StringBuilder(colors);
        for (boolean alice = true; ; alice = !alice) {
            int at = line.indexOf(alice ? "AAA" : "BBB");
            if (at < 0) return !alice;
            line.deleteCharAt(at + 1);
        }
    }
}
