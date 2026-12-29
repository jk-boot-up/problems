package com.jk.explore.problems.leetcode.p2390.v2;

import java.util.*;

public class RemovingStars {

    public String removeStars(String s) {
        StringBuilder out = new StringBuilder();
        int stars = 0;
        for (int i = s.length() - 1; i >= 0; i--) {
            if (s.charAt(i) == '*') stars++;
            else if (stars > 0) stars--;
            else out.append(s.charAt(i));
        }
        return out.reverse().toString();
    }
}
