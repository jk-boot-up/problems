package com.jk.explore.problems.leetcode.p2169.v2;

import java.util.*;

public class OperationsToZero {

    public int countOperations(int num1, int num2) {
        int operations = 0;
        while (num1 > 0 && num2 > 0) {
            operations += num1 / num2;
            int rest = num1 % num2;
            num1 = num2;
            num2 = rest;
        }
        return operations;
    }
}
