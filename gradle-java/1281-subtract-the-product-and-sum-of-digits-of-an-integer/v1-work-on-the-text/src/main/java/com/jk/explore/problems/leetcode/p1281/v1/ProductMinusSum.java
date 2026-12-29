package com.jk.explore.problems.leetcode.p1281.v1;

import java.util.*;

public class ProductMinusSum {

    public int subtractProductAndSum(int n) {
        int product = 1, sum = 0;
        for (char c : String.valueOf(n).toCharArray()) {
            product *= c - '0';
            sum += c - '0';
        }
        return product - sum;
    }
}
