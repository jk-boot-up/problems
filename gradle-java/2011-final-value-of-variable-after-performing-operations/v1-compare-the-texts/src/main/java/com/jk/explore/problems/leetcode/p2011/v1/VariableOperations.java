package com.jk.explore.problems.leetcode.p2011.v1;

import java.util.*;

public class VariableOperations {

    public int finalValueAfterOperations(String[] operations) {
        int x = 0;
        for (String operation : operations) {
            switch (operation) {
                case "++X", "X++" -> x++;
                case "--X", "X--" -> x--;
                default -> throw new IllegalArgumentException(operation);
            }
        }
        return x;
    }
}
