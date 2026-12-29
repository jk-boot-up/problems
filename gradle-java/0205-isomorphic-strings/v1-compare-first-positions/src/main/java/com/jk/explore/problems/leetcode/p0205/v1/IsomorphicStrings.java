package com.jk.explore.problems.leetcode.p0205.v1;

import java.util.*;

public class IsomorphicStrings {

    public boolean isIsomorphic(String s, String t) {
        for (int i = 0; i < s.length(); i++)
            if (s.indexOf(s.charAt(i)) != t.indexOf(t.charAt(i))) return false;
        return true;
    }
}
