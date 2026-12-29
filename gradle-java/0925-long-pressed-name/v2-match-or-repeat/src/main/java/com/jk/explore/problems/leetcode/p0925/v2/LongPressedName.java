package com.jk.explore.problems.leetcode.p0925.v2;

import java.util.*;

public class LongPressedName {

    public boolean isLongPressedName(String name, String typed) {
        int i = 0;
        for (int j = 0; j < typed.length(); j++) {
            if (i < name.length() && name.charAt(i) == typed.charAt(j)) i++;
            else if (j == 0 || typed.charAt(j) != typed.charAt(j - 1)) return false;
        }
        return i == name.length();
    }
}
