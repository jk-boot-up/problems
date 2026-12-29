package com.jk.explore.problems.leetcode.p0292.v1;

import java.util.*;

public class NimGame {

    public boolean canWinNim(int n) {
        boolean one = false, two = true, three = true;
        while (n-- > 0) {
            boolean wins = !one || !two || !three;
            three = two;
            two = one;
            one = wins;
        }
        return one;
    }
}
