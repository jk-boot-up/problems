package com.jk.explore.problems.leetcode.p1672.v1;

import java.util.Arrays;

public class RichestCustomerWealth {

    public int maximumWealth(int[][] accounts) {
        int[] wealth = new int[accounts.length];
        for (int bank = 0; bank < accounts[0].length; bank++)
            for (int customer = 0; customer < accounts.length; customer++) wealth[customer] += accounts[customer][bank];
        return Arrays.stream(wealth).max().getAsInt();
    }
}
