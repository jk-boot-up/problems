package com.jk.explore.problems.leetcode.p0273.v1;

import java.util.*;

public class IntegerToEnglish {

    private static final String[] SMALL = {"", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
            "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    private static final String[] TENS = {"", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    private static final int[] VALUES = {1_000_000_000, 1_000_000, 1000, 100};
    private static final String[] UNITS = {"Billion", "Million", "Thousand", "Hundred"};

    public String numberToWords(int num) {
        return num == 0 ? "Zero" : words(num);
    }

    private String words(int num) {
        for (int i = 0; i < VALUES.length; i++)
            if (num >= VALUES[i]) return (words(num / VALUES[i]) + " " + UNITS[i] + " " + words(num % VALUES[i])).trim();
        if (num < 20) return SMALL[num];
        return (TENS[num / 10] + " " + SMALL[num % 10]).trim();
    }
}
