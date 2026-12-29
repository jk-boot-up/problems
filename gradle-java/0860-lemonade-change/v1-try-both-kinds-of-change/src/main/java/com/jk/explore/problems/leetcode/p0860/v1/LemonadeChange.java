package com.jk.explore.problems.leetcode.p0860.v1;

import java.util.*;

public class LemonadeChange {

    public boolean lemonadeChange(int[] bills) {
        return serve(bills, 0, 0, 0);
    }

    private boolean serve(int[] bills, int i, int fives, int tens) {
        if (fives < 0 || tens < 0) return false;
        if (i == bills.length) return true;
        if (bills[i] == 5) return serve(bills, i + 1, fives + 1, tens);
        if (bills[i] == 10) return serve(bills, i + 1, fives - 1, tens + 1);
        return serve(bills, i + 1, fives - 1, tens - 1) || serve(bills, i + 1, fives - 3, tens);
    }
}
