package com.jk.explore.problems.leetcode.p0166.v1;

import java.util.ArrayList;
import java.util.List;

public class FractionToDecimal {

    public String fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        long a = Math.abs((long) numerator), b = Math.abs((long) denominator);
        String whole = (numerator < 0 != denominator < 0 ? "-" : "") + a / b;
        List<Long> remainders = new ArrayList<>();
        StringBuilder digits = new StringBuilder();
        long rest = a % b;
        while (rest != 0 && !remainders.contains(rest)) {
            remainders.add(rest);
            digits.append(10 * rest / b);
            rest = 10 * rest % b;
        }
        if (rest != 0) digits.insert(remainders.indexOf(rest), '(').append(')');
        return digits.isEmpty() ? whole : whole + "." + digits;
    }
}
