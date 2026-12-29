package com.jk.explore.problems.leetcode.p2235.v1;

import java.util.*;

public class AddTwoIntegers {

    public int sum(int num1, int num2) {
        while (num2 != 0) {
            int carry = (num1 & num2) << 1;
            num1 ^= num2;
            num2 = carry;
        }
        return num1;
    }
}
