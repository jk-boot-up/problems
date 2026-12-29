package com.jk.explore.problems.leetcode.p0921.v2;

import java.util.*;

public class MinAddParentheses {

    public int minAddToMakeValid(String s) {
        int open = 0, added = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') open++;
            else if (open > 0) open--;
            else added++;
        }
        return added + open;
    }
}
