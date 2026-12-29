package com.jk.explore.problems.leetcode.p1323.v1;

import java.util.*;

public class Maximum69Number {

    public int maximum69Number(int num) {
        return Integer.parseInt(String.valueOf(num).replaceFirst("6", "9"));
    }
}
