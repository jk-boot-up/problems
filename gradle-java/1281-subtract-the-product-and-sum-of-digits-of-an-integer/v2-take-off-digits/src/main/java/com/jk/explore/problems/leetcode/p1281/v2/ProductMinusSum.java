package com.jk.explore.problems.leetcode.p1281.v2;

import java.util.*;

public class ProductMinusSum {

    public int subtractProductAndSum(int n) {
        int product = 1, sum = 0;
        for (; n > 0; n /= 10) {
            product *= n % 10;
            sum += n % 10;
        }
        return product - sum;
    }
}
