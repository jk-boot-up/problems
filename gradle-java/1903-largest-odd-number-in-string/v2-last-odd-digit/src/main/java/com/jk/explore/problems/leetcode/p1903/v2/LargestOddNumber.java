package com.jk.explore.problems.leetcode.p1903.v2;

import java.util.*;

public class LargestOddNumber {

    public String largestOddNumber(String num) {
        int end = num.length();
        while (end > 0 && (num.charAt(end - 1) - '0') % 2 == 0) end--;
        return num.substring(0, end);
    }
}
