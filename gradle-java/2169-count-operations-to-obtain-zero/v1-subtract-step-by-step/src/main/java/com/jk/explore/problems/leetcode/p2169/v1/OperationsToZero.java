package com.jk.explore.problems.leetcode.p2169.v1;

import java.util.*;

public class OperationsToZero {

    public int countOperations(int num1, int num2) {
        int operations = 0;
        while (num1 > 0 && num2 > 0) {
            if (num1 >= num2) num1 -= num2;
            else num2 -= num1;
            operations++;
        }
        return operations;
    }
}
