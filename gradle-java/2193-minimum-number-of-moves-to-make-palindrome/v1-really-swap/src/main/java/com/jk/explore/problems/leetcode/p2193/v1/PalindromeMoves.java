package com.jk.explore.problems.leetcode.p2193.v1;

import java.util.*;

public class PalindromeMoves {

    public int minMovesToMakePalindrome(String s) {
        StringBuilder t = new StringBuilder(s);
        int moves = 0;
        while (t.length() > 1) {
            int last = t.length() - 1, partner = t.lastIndexOf(t.substring(0, 1));
            if (partner == 0) moves += last / 2;
            else {
                moves += last - partner;
                t.deleteCharAt(partner);
            }
            t.deleteCharAt(0);
        }
        return moves;
    }
}
