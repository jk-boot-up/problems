package com.jk.explore.problems.leetcode.p0020.v1;

import java.util.*;

public class ValidParentheses {

    public boolean isValid(String s) {
        int before;
        do {
            before = s.length();
            s = s.replace("()", "").replace("[]", "").replace("{}", "");
        } while (s.length() < before);
        return s.isEmpty();
    }
}
