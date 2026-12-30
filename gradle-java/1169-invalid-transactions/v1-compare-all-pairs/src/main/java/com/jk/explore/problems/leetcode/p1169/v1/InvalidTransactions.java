package com.jk.explore.problems.leetcode.p1169.v1;

import java.util.ArrayList;
import java.util.List;

public class InvalidTransactions {

    public List<String> invalidTransactions(String[] transactions) {
        String[][] p = new String[transactions.length][];
        for (int i = 0; i < p.length; i++) p[i] = transactions[i].split(",");
        List<String> invalid = new ArrayList<>();
        for (int i = 0; i < p.length; i++) {
            boolean bad = Integer.parseInt(p[i][2]) > 1000;
            for (int j = 0; j < p.length && !bad; j++)
                bad = p[i][0].equals(p[j][0]) && !p[i][3].equals(p[j][3]) && Math.abs(Integer.parseInt(p[i][1]) - Integer.parseInt(p[j][1])) <= 60;
            if (bad) invalid.add(transactions[i]);
        }
        return invalid;
    }
}
