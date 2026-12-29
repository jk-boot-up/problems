package com.jk.explore.problems.leetcode.p0371.v1;

import java.util.*;

public class SumOfTwoIntegers {

    public int getSum(int a, int b) {
        int sum = 0, carry = 0;
        for (int mask = 1; mask != 0; mask <<= 1) {
            int x = a & mask, y = b & mask;
            sum |= x ^ y ^ carry;
            carry = (x & y | x & carry | y & carry) << 1;
        }
        return sum;
    }
}
