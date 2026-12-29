package com.jk.explore.problems.leetcode.p0567.v1;

import java.util.*;

public class PermutationInString {

    public boolean checkInclusion(String s1, String s2) {
        for (int start = 0; start + s1.length() <= s2.length(); start++) {
            StringBuilder rest = new StringBuilder(s1);
            for (int i = start; !rest.isEmpty(); i++) {
                int found = rest.indexOf(s2.substring(i, i + 1));
                if (found < 0) break;
                rest.deleteCharAt(found);
            }
            if (rest.isEmpty()) return true;
        }
        return false;
    }
}
