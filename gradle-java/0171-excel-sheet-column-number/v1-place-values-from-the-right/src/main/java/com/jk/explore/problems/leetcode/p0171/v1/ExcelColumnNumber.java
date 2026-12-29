package com.jk.explore.problems.leetcode.p0171.v1;

import java.util.*;

public class ExcelColumnNumber {

    public int titleToNumber(String columnTitle) {
        long number = 0, power = 1;
        for (int i = columnTitle.length() - 1; i >= 0; i--) {
            number += (columnTitle.charAt(i) - 'A' + 1) * power;
            power *= 26;
        }
        return (int) number;
    }
}
