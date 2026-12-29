package com.jk.explore.problems.leetcode.p0168.v1;

import java.util.*;

public class ExcelColumnTitle {

    public String convertToTitle(int columnNumber) {
        long index = columnNumber - 1L, size = 26;
        int length = 1;
        while (index >= size) {
            index -= size;
            size *= 26;
            length++;
        }
        char[] title = new char[length];
        for (int i = length - 1; i >= 0; i--) {
            title[i] = (char) ('A' + index % 26);
            index /= 26;
        }
        return new String(title);
    }
}
