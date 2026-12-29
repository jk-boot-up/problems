package com.jk.explore.problems.leetcode.p0013.v1;

import java.util.*;

public class RomanToInteger {

    public int romanToInt(String s) {
        int sum = 0;
        for (char c : s.toCharArray()) {
            sum += switch (c) {
                case 'I' -> 1;
                case 'V' -> 5;
                case 'X' -> 10;
                case 'L' -> 50;
                case 'C' -> 100;
                case 'D' -> 500;
                default -> 1000;
            };
        }
        if (s.contains("IV") || s.contains("IX")) sum -= 2;
        if (s.contains("XL") || s.contains("XC")) sum -= 20;
        if (s.contains("CD") || s.contains("CM")) sum -= 200;
        return sum;
    }
}
