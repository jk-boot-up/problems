package com.jk.explore.problems.leetcode.p0682.v2;

import java.util.*;

public class BaseballGame {

    public int calPoints(String[] operations) {
        int[] scores = new int[operations.length];
        int size = 0, total = 0;
        for (String op : operations) {
            if (op.equals("C")) {
                total -= scores[--size];
                continue;
            }
            scores[size] = switch (op) {
                case "D" -> 2 * scores[size - 1];
                case "+" -> scores[size - 1] + scores[size - 2];
                default -> Integer.parseInt(op);
            };
            total += scores[size++];
        }
        return total;
    }
}
