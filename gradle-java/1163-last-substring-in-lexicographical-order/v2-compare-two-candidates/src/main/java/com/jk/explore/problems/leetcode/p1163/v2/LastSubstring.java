package com.jk.explore.problems.leetcode.p1163.v2;

import java.util.*;

public class LastSubstring {

    public String lastSubstring(String s) {
        int best = 0, next = 1, same = 0;
        while (next + same < s.length()) {
            char a = s.charAt(best + same), b = s.charAt(next + same);
            if (a == b) {
                same++;
                continue;
            }
            if (a > b) next += same + 1;
            else {
                best = Math.max(best + same + 1, next);
                next = best + 1;
            }
            same = 0;
        }
        return s.substring(best);
    }
}
