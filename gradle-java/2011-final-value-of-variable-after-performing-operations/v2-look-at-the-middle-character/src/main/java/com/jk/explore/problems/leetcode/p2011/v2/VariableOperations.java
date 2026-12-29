package com.jk.explore.problems.leetcode.p2011.v2;

import java.util.*;

public class VariableOperations {

    public int finalValueAfterOperations(String[] operations) {
        int x = 0;
        for (String operation : operations) x += 44 - operation.charAt(1);
        return x;
    }
}
